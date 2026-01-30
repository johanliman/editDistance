
# Allow Edit.extend -> Edit as described in
# https://stackoverflow.com/questions/33533148/how-do-i-type-hint-a-method-with-the-type-of-the-enclosing-class
from __future__ import annotations

import abc
import collections  # for deque
import dataclasses

class AbstractOperation(abc.ABC):
    """Abstract class representing an editing operation (overwrite, insert,
       delete)."""

    @abc.abstractmethod
    def apply(self, s: str) -> str:
        """Apply this operation to the given string s, and return a string
           reflecting that operation. For example, if this is a delete
           operation, then return a string that is a copy of s with the
           appropriate character deleted.
           Raises ValueError if this operation cannot be applied to s.
           In particular, raises ValueError if this operation involves
           an index that is out of range for s."""
        raise NotImplemented

@dataclasses.dataclass
class Overwrite(AbstractOperation):
    """Overwrite operation: replace a character at a particular index, leaving
       the length unchanged."""
    index: int
    character: str

    def apply(self, s: str) -> str:
        if self.index < 0 or self.index >= len(s):
            raise ValueError("Index out of range")
        first = s[:self.index]
        last = s[self.index + 1:]
        return first + self.character + last

@dataclasses.dataclass
class Insert(AbstractOperation):
    """Insert operation: insert a character at a particular index, increasing
       the length of the string by one."""
    index: int
    character: str

    def apply(self, s):
        if self.index < 0 or self.index > len(s):
             raise ValueError("Index out of range")
        first = s[:self.index]
        last = s[self.index:]
        return first + self.character + last

@dataclasses.dataclass
class Delete(AbstractOperation):
    """Delete operation: remove a character at a particular index, decreasing
       the length of the string by one."""
    index: int

    def apply(self, s):
        if self.index < 0 or self.index >= len(s):
             raise ValueError("Index out of range")
        first = s[:self.index]
        last = s[self.index + 1:]
        return first + last

@dataclasses.dataclass
class Edit:
    """An Edit is a series of operations that change a string. It is
       represented by a list of AbstractOperation objects."""
    operations: list[AbstractOperation]

    def __len__(self) -> int:
        """The length of an Edit is the length of the operations list."""
        return len(self.operations)

    def apply(self, s: str) -> str:
        """Apply all of the operations in this Edit to the given string s.
           Each operation is applied one by one, in the same order as the
           self.operations list."""
        result = s
        for operation in self.operations:
            result = operation.apply(result)
        return result

    def with_first(self, additional_operation: AbstractOperation) -> Edit:
        """Create and return a copy of this Edit, that also has
           additional_operation added at the front of the operations list."""
        return Edit([additional_operation] + self.operations)

    def with_last(self, additional_operation: AbstractOperation) -> Edit:
        """Create and return a copy of this Edit, that also has
           additional_operation added at the back of the operations list."""
        return Edit(self.operations + [additional_operation])
    
def all_possible_operations(alphabet: str, s: str) -> list[AbstractOperation]:
    """Create and return a list of every possible AbstractOperation that may
       be legally applied to string s, using the given alphabet.
       alphabet is a string containing every character that may used in an
       Overwrite or Insert operation. The list contains:
       - An Overwrite for every valid index of s and every character in
         alphabet. When s is empty, there are no such operations.
       - An Insert for every valid index of s, as well as the end of s, and
         every character in alphabet. When s is empty, there is only one 
         such index.
       - A Delete for every valid index of s. When s is empty, there are
         no such operations.
    """
    operations = []

    for i in range(len(s)):
        for char in alphabet:
            operations.append(Overwrite(i, char))

    for i in range(len(s) + 1):
        for char in alphabet:
            operations.append(Insert(i, char))

    for i in range(len(s)):
        operations.append(Delete(i))
    return operations

def brute_force_edit(alphabet: str, start: str, end: str) -> Edit:
    """Compute and return a minimum-length Edit that transforms start into
       end, using the given alphabet. This function uses a brute force
       algorithm. """
    queue = collections.deque()
    queue.append(Edit([]))  
    
    while queue:
        candidate_edit = queue.popleft()
        result = candidate_edit.apply(start)
        
        if result == end:
            return candidate_edit

        possibles = all_possible_operations(alphabet, result)
        for possible in possibles:
            longer_edit = candidate_edit.with_last(possible)
            queue.append(longer_edit)

def delete_all_edit(start: str) -> Edit:
    """Compute and return an Edit that transforms start into an empty
       string. The Edit repeatedly deletes index 0 until the string is
       empty."""
    operations = []
    for i in range(len(start)):
        operations.append(Delete(0))
    return Edit(operations)

def insert_all_edit(end: str) -> Edit:
    """Compute and return an Edit that transforms an emtpy string into end.
       The Edit inserts end[0] at index 0, then end[1] at index 1, and
       so on until all characters are inserted."""
    operations = []
    for i in range(len(end)):
        char = end[i]
        o = Insert(i, char)
        operations.append(o)
    return Edit(operations)

def dynamic_edit(start: str, end: str) -> Edit:
    """Compute and return a minimum-length Edit that transforms start into
       end, using the given alphabet. This function uses a dynamic programming
       algorithm. """
    m = len(start)
    n = len(end)
  
    A = []
    for i in range(m + 1):
        row = []
        for j in range(n + 1):
            row.append(None)
        A.append(row)
  
    for i in range(m + 1):
        A[i][0] = delete_all_edit(start[:i])
    for j in range(n + 1):
        A[0][j] = insert_all_edit(end[:j])

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if start[i - 1] == end[j - 1]:
                A[i][j] = A[i - 1][j - 1]
            else:
                del_edit = A[i - 1][j].with_first(Delete(i - 1))

                ins_edit = A[i][j - 1].with_first(Insert(i - 1, end[j - 1]))

                ovr_edit = A[i - 1][j - 1].with_first(Overwrite(i - 1, end[j - 1]))

                A[i][j] = min(del_edit, ins_edit, ovr_edit, key=len)

    return A[m][n]

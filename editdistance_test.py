
import datetime
import string
import unittest

import editdistance

class TestEditDistance(unittest.TestCase):

    def test_Overwrite(self):
        op1 = editdistance.Overwrite(1, 'x')
        self.assertEqual(op1.index, 1)
        self.assertEqual(op1.character, 'x')
        self.assertEqual(op1.apply('green'), 'gxeen')
        self.assertEqual(op1.apply('eggs'), 'exgs')
        self.assertEqual(op1.apply('ham'), 'hxm')

        op2 = editdistance.Overwrite(2, 'y')
        self.assertEqual(op2.index, 2)
        self.assertEqual(op2.character, 'y')
        self.assertEqual(op2.apply('green'), 'gryen')
        self.assertEqual(op2.apply('eggs'), 'egys')
        self.assertEqual(op2.apply('ham'), 'hay')

        with self.assertRaises(ValueError):
            # index too large
            op2.apply('ab')  

        with self.assertRaises(ValueError):
            # index too small
            editdistance.Overwrite(-1, 'x').apply('ab')  

    def test_Insert(self):
        op1 = editdistance.Insert(1, 'x')
        self.assertEqual(op1.index, 1)
        self.assertEqual(op1.character, 'x')
        self.assertEqual(op1.apply('green'), 'gxreen')
        self.assertEqual(op1.apply('eggs'), 'exggs')
        self.assertEqual(op1.apply('ham'), 'hxam')

        op2 = editdistance.Insert(2, 'y')
        self.assertEqual(op2.index, 2)
        self.assertEqual(op2.character, 'y')
        self.assertEqual(op2.apply('green'), 'gryeen')
        self.assertEqual(op2.apply('eggs'), 'egygs')
        self.assertEqual(op2.apply('ham'), 'haym')

        # special case: insert at end of string
        self.assertEqual(op1.apply('a'), 'ax')
        self.assertEqual(op2.apply('ab'), 'aby')

        # special case: insert into empty string
        op3 = editdistance.Insert(0, 'z')
        self.assertEqual(op3.apply(''), 'z')

        with self.assertRaises(ValueError):
            # index too large
            op2.apply('a')  

        with self.assertRaises(ValueError):
            # index too small
            editdistance.Overwrite(-1, 'x').apply('ab')  

    def test_Delete(self):
        op1 = editdistance.Delete(1)
        self.assertEqual(op1.index, 1)
        self.assertEqual(op1.apply('green'), 'geen')
        self.assertEqual(op1.apply('eggs'), 'egs')
        self.assertEqual(op1.apply('ham'), 'hm')

        op2 = editdistance.Delete(2)
        self.assertEqual(op2.index, 2)
        self.assertEqual(op2.apply('green'), 'gren')
        self.assertEqual(op2.apply('eggs'), 'egs')
        self.assertEqual(op2.apply('ham'), 'ha')

        with self.assertRaises(ValueError):
            # index too large
            op2.apply('ab')  

        with self.assertRaises(ValueError):
            # index too small
            editdistance.Overwrite(-1, 'x').apply('ab')  

    def test_Edit(self):
        e = editdistance.Edit([
            editdistance.Insert(0, 'x'),
            editdistance.Delete(2)
        ])
        self.assertEqual(len(e.operations), 2)
        self.assertTrue(isinstance(e.operations[0], editdistance.Insert))
        self.assertEqual(e.operations[0].index, 0)
        self.assertEqual(e.operations[0].character, 'x')
        self.assertTrue(isinstance(e.operations[1], editdistance.Delete))
        self.assertEqual(e.operations[1].index, 2)

        self.assertEqual(len(e), 2)

    def test_Edit_apply(self):
        e1 = editdistance.Edit([
            editdistance.Insert(0, 'x'),
            editdistance.Delete(2)
        ])

        self.assertEqual(e1.apply('green'), 'xgeen')
        self.assertEqual(e1.apply('eggs'), 'xegs')
        self.assertEqual(e1.apply('ham'), 'xhm')

        e2 = editdistance.Edit([
            editdistance.Delete(0),
            editdistance.Delete(0),
            editdistance.Overwrite(0, 'y'),
        ])

        self.assertEqual(e2.apply('green'), 'yen')
        self.assertEqual(e2.apply('eggs'), 'ys')
        self.assertEqual(e2.apply('ham'), 'y')

    def test_Edit_with_first(self):
        addional_operation = editdistance.Delete(9)

        e1 = editdistance.Edit([
            editdistance.Insert(0, 'x'),
            editdistance.Delete(2)
        ])
        self.assertEqual(len(e1), 2)
        e1a = e1.with_first(addional_operation)
        self.assertTrue(e1a is not e1)
        self.assertEqual(len(e1), 2)
        self.assertEqual(len(e1a), 3)
        self.assertTrue(e1a.operations[0] is addional_operation)

        e2 = editdistance.Edit([
            editdistance.Delete(0),
            editdistance.Delete(0),
            editdistance.Overwrite(0, 'y'),
        ])
        self.assertEqual(len(e2), 3)
        e2a = e2.with_first(addional_operation)
        self.assertTrue(e2a is not e2)
        self.assertEqual(len(e2), 3)
        self.assertEqual(len(e2a), 4)
        self.assertTrue(e2a.operations[0] is addional_operation)

        self.assertTrue(e1a is not e2a)

    def test_Edit_with_last(self):
        addional_operation = editdistance.Delete(9)

        e1 = editdistance.Edit([
            editdistance.Insert(0, 'x'),
            editdistance.Delete(2)
        ])
        self.assertEqual(len(e1), 2)
        e1a = e1.with_last(addional_operation)
        self.assertTrue(e1a is not e1)
        self.assertEqual(len(e1), 2)
        self.assertEqual(len(e1a), 3)
        self.assertTrue(e1a.operations[-1] is addional_operation)

        e2 = editdistance.Edit([
            editdistance.Delete(0),
            editdistance.Delete(0),
            editdistance.Overwrite(0, 'y'),
        ])
        self.assertEqual(len(e2), 3)
        e2a = e2.with_last(addional_operation)
        self.assertTrue(e2a is not e2)
        self.assertEqual(len(e2), 3)
        self.assertEqual(len(e2a), 4)
        self.assertTrue(e2a.operations[-1] is addional_operation)

        self.assertTrue(e1a is not e2a)

    def test_all_possible_operations(self):
        lst = editdistance.all_possible_operations('abcde', 'cab')
        # there should be:
        #   overwrites: 3 indices x 5 characters = 15 edits
        #   inserts: 4 indices x 5 characters = 20 edits
        #   deletes: 3 indices = 3 edits
        # total = 15 + 20 + 3 = 38 edits
        self.assertEqual(len(lst), 38)

        # check count of each type of edit
        overwrites = [e for e in lst if isinstance(e, editdistance.Overwrite)]
        inserts = [e for e in lst if isinstance(e, editdistance.Insert)]
        deletes = [e for e in lst if isinstance(e, editdistance.Delete)]
        self.assertEqual(len(overwrites), 15)
        self.assertEqual(len(inserts), 20)
        self.assertEqual(len(deletes), 3)

        # Check presence of every single edit.
        # The length of the output list is unspecified, so search the list
        # rather than assuming a particular ordering.
        self.assertTrue(editdistance.Overwrite(0, 'a') in overwrites)
        self.assertTrue(editdistance.Overwrite(0, 'b') in overwrites)
        self.assertTrue(editdistance.Overwrite(0, 'c') in overwrites)
        self.assertTrue(editdistance.Overwrite(0, 'd') in overwrites)
        self.assertTrue(editdistance.Overwrite(0, 'e') in overwrites)
        self.assertTrue(editdistance.Overwrite(1, 'a') in overwrites)
        self.assertTrue(editdistance.Overwrite(1, 'b') in overwrites)
        self.assertTrue(editdistance.Overwrite(1, 'c') in overwrites)
        self.assertTrue(editdistance.Overwrite(1, 'd') in overwrites)
        self.assertTrue(editdistance.Overwrite(1, 'e') in overwrites)
        self.assertTrue(editdistance.Overwrite(2, 'a') in overwrites)
        self.assertTrue(editdistance.Overwrite(2, 'b') in overwrites)
        self.assertTrue(editdistance.Overwrite(2, 'c') in overwrites)
        self.assertTrue(editdistance.Overwrite(2, 'd') in overwrites)
        self.assertTrue(editdistance.Overwrite(2, 'e') in overwrites)

        self.assertTrue(editdistance.Insert(0, 'a') in inserts)
        self.assertTrue(editdistance.Insert(0, 'b') in inserts)
        self.assertTrue(editdistance.Insert(0, 'c') in inserts)
        self.assertTrue(editdistance.Insert(0, 'd') in inserts)
        self.assertTrue(editdistance.Insert(0, 'e') in inserts)
        self.assertTrue(editdistance.Insert(1, 'a') in inserts)
        self.assertTrue(editdistance.Insert(1, 'b') in inserts)
        self.assertTrue(editdistance.Insert(1, 'c') in inserts)
        self.assertTrue(editdistance.Insert(1, 'd') in inserts)
        self.assertTrue(editdistance.Insert(1, 'e') in inserts)
        self.assertTrue(editdistance.Insert(2, 'a') in inserts)
        self.assertTrue(editdistance.Insert(2, 'b') in inserts)
        self.assertTrue(editdistance.Insert(2, 'c') in inserts)
        self.assertTrue(editdistance.Insert(2, 'd') in inserts)
        self.assertTrue(editdistance.Insert(2, 'e') in inserts)
        self.assertTrue(editdistance.Insert(3, 'a') in inserts)
        self.assertTrue(editdistance.Insert(3, 'b') in inserts)
        self.assertTrue(editdistance.Insert(3, 'c') in inserts)
        self.assertTrue(editdistance.Insert(3, 'd') in inserts)
        self.assertTrue(editdistance.Insert(3, 'e') in inserts)

        self.assertTrue(editdistance.Delete(0) in deletes)
        self.assertTrue(editdistance.Delete(1) in deletes)
        self.assertTrue(editdistance.Delete(2) in deletes)

        # special case: the empy string only allows inserts at index 0
        lst = editdistance.all_possible_operations('abcde', '')
        self.assertEqual(len(lst), 5)
        self.assertTrue(editdistance.Insert(0, 'a') in lst)
        self.assertTrue(editdistance.Insert(0, 'b') in lst)
        self.assertTrue(editdistance.Insert(0, 'c') in lst)
        self.assertTrue(editdistance.Insert(0, 'd') in lst)
        self.assertTrue(editdistance.Insert(0, 'e') in lst)

        # stress test: all letters
        lst = editdistance.all_possible_operations(string.ascii_letters, 'computer')
        # there should be:
        #   overwrites: 8 indices x 52 characters = 416 edits
        #   inserts: 9 indices x 52 characters = 468 edits
        #   deletes: 8 indices = 8 edits
        # total = 416 + 468 + 8 = 892 edits
        self.assertEqual(len(lst), 892)
        overwrites = [e for e in lst if isinstance(e, editdistance.Overwrite)]
        inserts = [e for e in lst if isinstance(e, editdistance.Insert)]
        deletes = [e for e in lst if isinstance(e, editdistance.Delete)]
        self.assertEqual(len(overwrites), 416)
        self.assertEqual(len(inserts), 468)
        self.assertEqual(len(deletes), 8)

    def test_brute_force_edit_tiny_inputs(self):
        # insert 3 times
        solution = editdistance.brute_force_edit('01', '', '010')
        self.assertEqual(solution.apply(''), '010')
        self.assertEqual(len(solution), 3)

        # overwrite 3 times
        solution = editdistance.brute_force_edit('01', '000', '111')
        self.assertEqual(solution.apply('000'), '111')
        self.assertEqual(len(solution), 3)

        # make empty with 3 deletes
        solution = editdistance.brute_force_edit('01', '110', '')
        self.assertEqual(solution.apply('110'), '')
        self.assertEqual(len(solution), 3)

        # mix of operations
        solution = editdistance.brute_force_edit('01', '010', '11')
        self.assertEqual(solution.apply('010'), '11')
        self.assertEqual(len(solution), 2)

        # special case: no edits necessary
        solution = editdistance.brute_force_edit('01', '100', '100')
        self.assertEqual(solution.apply('100'), '100')
        self.assertEqual(len(solution), 0)

    def test_brute_force_edit_small_input(self):
        solution = editdistance.brute_force_edit('abcde', 'bade', 'cab')
        self.assertEqual(solution.apply('bade'), 'cab')
        # one solution:
        #  Overwrite(0, 'c') -> 'cade'
        #  Overwrite(2, 'b') -> 'cabe'
        #  Delete(3) -> 'cab' 
        self.assertEqual(len(solution), 3)

    def test_delete_all_edit(self):
        e = editdistance.delete_all_edit('cat')
        self.assertTrue(isinstance(e, editdistance.Edit))
        self.assertEqual(len(e), 3)
        self.assertEqual(e.apply('cat'), '')

        e = editdistance.delete_all_edit('computer')
        self.assertTrue(isinstance(e, editdistance.Edit))
        self.assertEqual(len(e), 8)
        self.assertEqual(e.apply('computer'), '')

    def test_insert_all_edit(self):
        e = editdistance.insert_all_edit('cat')
        self.assertTrue(isinstance(e, editdistance.Edit))
        self.assertEqual(len(e), 3)
        self.assertEqual(e.apply(''), 'cat')
        self.assertEqual(e.operations[0].index, 0)
        self.assertEqual(e.operations[1].index, 1)
        self.assertEqual(e.operations[2].index, 2)

        e = editdistance.insert_all_edit('computer')
        self.assertTrue(isinstance(e, editdistance.Edit))
        self.assertEqual(len(e), 8)
        self.assertEqual(e.apply(''), 'computer')
        self.assertEqual(e.operations[0].index, 0)
        self.assertEqual(e.operations[1].index, 1)
        self.assertEqual(e.operations[2].index, 2)
        self.assertEqual(e.operations[3].index, 3)
        self.assertEqual(e.operations[4].index, 4)
        self.assertEqual(e.operations[5].index, 5)
        self.assertEqual(e.operations[6].index, 6)
        self.assertEqual(e.operations[7].index, 7)

    def test_dynamic_edit_tiny_inputs(self):
        # insert 3 times
        solution = editdistance.dynamic_edit('', '010')
        self.assertEqual(solution.apply(''), '010')
        self.assertEqual(len(solution), 3)

        # overwrite 3 times
        solution = editdistance.dynamic_edit('000', '111')
        self.assertEqual(solution.apply('000'), '111')
        self.assertEqual(len(solution), 3)

        # make empty with 3 deletes
        solution = editdistance.dynamic_edit('110', '')
        self.assertEqual(solution.apply('110'), '')
        self.assertEqual(len(solution), 3)

        # mix of operations
        solution = editdistance.dynamic_edit('010', '11')
        self.assertEqual(solution.apply('010'), '11')
        self.assertEqual(len(solution), 2)

        # special case: no edits necessary
        solution = editdistance.dynamic_edit('100', '100')
        self.assertEqual(solution.apply('100'), '100')
        self.assertEqual(len(solution), 0)

    def test_dynamic_edit_small_input(self):
        solution = editdistance.dynamic_edit('bade', 'cab')
        self.assertEqual(solution.apply('bade'), 'cab')
        # one solution:
        #  Overwrite(0, 'c') -> 'cade'
        #  Overwrite(2, 'b') -> 'cabe'
        #  Delete(3) -> 'cab' 
        self.assertEqual(len(solution), 3)

    def test_dynamic_edit_medium_input(self):
        start = 'ComputerScienceAtCaliforniaStateUniversityFullerton'
        end = 'ExcellenceInExecution'
        solution = editdistance.dynamic_edit(start, end)
        self.assertEqual(solution.apply(start), end)
        self.assertEqual(len(solution), 41)

if __name__ == '__main__':
    unittest.main()

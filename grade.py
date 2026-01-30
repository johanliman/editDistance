
from gggg import *

a = Assignment(20, 10)
s = State(a)

horizontal_rule()

s.reject_if_missing_contributors()
s.reject_if_starter_contributors()

s.reject_unless_files_exist(['editdistance.py',
                             'editdistance_test.py'])

s.reject_if_file_unchanged('editdistance.py',
                           'a0d9dbd2276b96f8a86efcd71237fb63c25ad6eb070eacf952e9f26b8394ea05')

s.reject_if_file_changed('editdistance_test.py',
                         '94b4bfd122e512916efab77eb0079aee17161e0593a7cc3df401eea4aa487a22')
s.reject_if_file_changed('Makefile',
                         'ef1a526d70c0305062c54477a8c225c0c4f3344bf365210f805d699512dbeac8')
s.reject_if_file_changed('gggg.py',
                         '06c7be2a3446796b0909674f5ca55af31af36f487eb77411a5eba3b08049e750')

s.reject_unless_python_loads('editdistance.py')

s.string_removed_test('TODO comments removed', 1, 'TODO', ['editdistance.py'])

s.unittest_test('editdistance_test.TestEditDistance.test_Overwrite', 1)
s.unittest_test('editdistance_test.TestEditDistance.test_Insert', 1)
s.unittest_test('editdistance_test.TestEditDistance.test_Delete', 1)
s.unittest_test('editdistance_test.TestEditDistance.test_Edit', 1)

s.unittest_test('editdistance_test.TestEditDistance.test_Edit_apply', 1)
s.unittest_test('editdistance_test.TestEditDistance.test_Edit_with_first', 1)
s.unittest_test('editdistance_test.TestEditDistance.test_Edit_with_last', 1)

s.unittest_test('editdistance_test.TestEditDistance.test_all_possible_operations', 1)

s.unittest_test('editdistance_test.TestEditDistance.test_brute_force_edit_tiny_inputs', 2)
s.unittest_test('editdistance_test.TestEditDistance.test_brute_force_edit_small_input', 2)

s.unittest_test('editdistance_test.TestEditDistance.test_delete_all_edit', 1)
s.unittest_test('editdistance_test.TestEditDistance.test_insert_all_edit', 1)
s.unittest_test('editdistance_test.TestEditDistance.test_dynamic_edit_tiny_inputs', 2)
s.unittest_test('editdistance_test.TestEditDistance.test_dynamic_edit_small_input', 2)
s.unittest_test('editdistance_test.TestEditDistance.test_dynamic_edit_medium_input', 1)

s.summarize()

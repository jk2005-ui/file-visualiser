"""
Assignment 2 - Sample Tests

=== CSC148 Winter 2024 ===
This code is provided solely for the personal and private use of
students taking the CSC148 course at the University of Toronto.
Copying for purposes other than this use is expressly prohibited.
All forms of distribution of this code, whether as given or with
any changes, are expressly prohibited.

All of the files in this directory and all subdirectories are:
Copyright (c) 2024 Bogdan Simion, David Liu, Diane Horton, Jacqueline Smith

=== Module Description ===
This module contains sample tests for Assignment 2, Tasks 1 and 2.
The tests use the provided example-directory, so make sure you have downloaded
and extracted it into the same place as this test file.
This test suite is very small. You should plan to add to it significantly to
thoroughly test your code.

IMPORTANT NOTES:
    - If using PyCharm, go into your Settings window, and go to
      Editor -> General.
      Make sure the "Ensure line feed at file end on Save" is NOT checked.
      Then, make sure none of the example files have a blank line at the end.
      (If they do, the data size will be off.)

    - os.listdir behaves differently on different
      operating systems.  These tests expect the outcomes that one gets
      when running on the *Teaching Lab machines*.
      Please run all of your tests there - otherwise,
      you might get inaccurate test failures!

    - Depending on your operating system or other system settings, you
      may end up with other files in your example-directory that will cause
      inaccurate test failures. That will not happen on the Teachin Lab
      machines.  This is a second reason why you should run this test module
      there.
"""
import os

from hypothesis import given
from hypothesis.strategies import integers

from tm_trees import TMTree, FileSystemTree
from papers import PaperTree

# This should be the path to the "workshop" folder in the sample data.
# You may need to modify this, depending on where you downloaded and
# extracted the files.
EXAMPLE_PATH = os.path.join(os.getcwd(), 'example-directory', 'workshop')


def test_single_file() -> None:
    """Test a tree with a single file.
    """
    tree = FileSystemTree(os.path.join(EXAMPLE_PATH, 'draft.pptx'))
    assert tree._name == 'draft.pptx'
    assert tree._subtrees == []
    assert tree._parent_tree is None
    assert tree.data_size == 58
    assert is_valid_colour(tree._colour)


# EXAMPLE_PATH_2 = os.path.join(os.getcwd(), 'example-directory', 'workshop')
# EXAMPLE_PATH_3 = r'C:\\Users\\jiyak\\documents'

# Ensure that the directory structure exists
# os.makedirs(EXAMPLE_PATH_3, exist_ok=True)

#def test_empty_folder() -> None:

#GET RID OF ALL THESE


def test_change_size() -> None:
    """Tests functionality of change_size() method
    """
    tree = TMTree('baller', [], 50)
    tree.change_size(0.01)
    assert tree.data_size == 51
    tree2 = TMTree('hello', [], 10000)
    tree2.change_size(-0.01)
    assert tree2.data_size == 9900
    file = FileSystemTree(EXAMPLE_PATH)
    _sort_subtrees(file)
    assert file.data_size == 151
    assert file._subtrees[1].data_size == 58
    file._subtrees[1].change_size(0.05)
    assert file._subtrees[1].data_size == 61
    assert file.data_size == 154
    # test non-leaf size-changing
    file.change_size(100.0)
    assert file.data_size == 154


def test_move2() -> None:
    """Tests functionality of move() method
    """
    subsubtree = TMTree('item', [])
    subtree = TMTree('folder', [subsubtree])
    leaf = TMTree('leaf', [])
    tree = TMTree('tree', [subtree, leaf])

    print("Before move:", subtree._subtrees)
    leaf.move(subtree)
    print("After move:", subtree._subtrees)

    assert subtree._subtrees[-1] is leaf


def test_move3() -> None:
    """Tests functionality of move() method
    """
    subsubtree = TMTree('item', [])
    subtree = TMTree('folder', [subsubtree])
    leaf = TMTree('leaf', [])
    tree = TMTree('tree', [subtree, leaf])
    leaf.move(subtree)
    assert subtree._subtrees[-1] is leaf
    assert leaf not in tree._subtrees
    file = FileSystemTree(EXAMPLE_PATH)
    _sort_subtrees(file)
    draft_pptx = file._subtrees[1]
    folder = file._subtrees[2]
    print("Before move:", folder._subtrees)
    draft_pptx.move(folder)
    print("After move:", folder._subtrees)
    assert folder._subtrees[-1] is draft_pptx
    assert draft_pptx not in file._subtrees
    # test non-leaf subject
    file.move(tree)
    assert file not in tree._subtrees
    # test leaf destination
    draft_pptx.move(leaf)
    assert draft_pptx in folder._subtrees
    assert draft_pptx not in leaf._subtrees


def test_topdown_get_tree_functionality() -> None:
    tree1 = TMTree('folder', [TMTree('file1', [], 60), TMTree('file2', [], 60)])
    tree1.expand_all()
    tree1.update_rectangles((0, 0, 100, 200))
    rectangle = tree1.get_rectangles()
    outputs = [(0, 0, 100, 100), (0, 100, 100, 100)]
    assert len(rectangle) == 2
    for i in range(len(rectangle)):
        assert rectangle[i][0] == outputs[i]
    select_tree = tree1.get_tree_at_position((0, 100))
    select_tree1 = tree1.get_tree_at_position((50, 100))
    assert select_tree == tree1._subtrees[0]
    assert select_tree1 == tree1._subtrees[0]


def test_change_size_2() -> None:
    subfile1 = TMTree('file2', [], 0)
    subfile2 = TMTree('file1', [], 0)
    tree = TMTree('root', [subfile1, subfile2], 100)

    assert tree.data_size == 0
    tree.update_rectangles((0, 0, 100, 100))
    s1 = tree.get_tree_at_position((50, 50))
    assert s1 is None

    tree.change_size(.01)
    assert tree.data_size == 0
    subfile1.change_size(1000)
    assert subfile1.data_size == 0
    assert tree.data_size == 0
    subfile1.data_size = 0
    subfile1.change_size(-1000)
    assert subfile1.data_size == 1
    assert tree.data_size == 1
    subfile1.data_size = 50
    subfile1.change_size(0)
    assert subfile1.data_size == 50

    subfile1.data_size = 100
    subfile1.change_size(.01)
    assert subfile1.data_size == 101
    assert tree.data_size == 101

    subfile1.change_size(-.01)
    assert subfile1.data_size == 99
    assert tree.data_size == 99


def test_check_name_none() -> None:
    subfile1 = TMTree('', [], 100)
    subfile2 = TMTree('1', [], 0)
    tree = TMTree('root', [subfile1, subfile2])
    assert tree._subtrees[0].data_size == 100
    tree.update_rectangles((0, 0, 100, 100))
    tree.expand_all()
    a = tree.get_tree_at_position((50, 50))
    assert a is subfile1


def test_move() -> None:
    """Tests functionality of move() method
    """
    subsubtree = TMTree('item', [])
    subtree = TMTree('folder', [subsubtree])
    leaf = TMTree('leaf', [])
    tree = TMTree('tree', [subtree, leaf])
    leaf.move(subtree)
    assert subtree._subtrees[-1] is leaf
    assert leaf not in tree._subtrees
    file = FileSystemTree(EXAMPLE_PATH)
    _sort_subtrees(file)
    draft_pptx = file._subtrees[1]
    folder = file._subtrees[2]
    draft_pptx.move(folder)
    assert folder._subtrees[-1] is draft_pptx
    assert draft_pptx not in file._subtrees
    # test non-leaf subject
    file.move(tree)
    assert file not in tree._subtrees
    # test leaf destination
    draft_pptx.move(leaf)
    assert draft_pptx in folder._subtrees
    assert draft_pptx not in leaf._subtrees


def test_delete_self() -> None:
    """Tests functionality of delete_self()
    """
    subsubtree = TMTree('item', [])
    subtree = TMTree('folder', [subsubtree])
    leaf = TMTree('leaf', [])
    tree = TMTree('tree', [subtree, leaf])
    assert leaf.delete_self()
    assert leaf not in tree._subtrees
    assert subsubtree.delete_self()
    assert not subtree._subtrees
    # test trying to remove root
    assert not tree.delete_self()

# OK FROM HERE

@given(integers(min_value=100, max_value=1000),
       integers(min_value=100, max_value=1000),
       integers(min_value=100, max_value=1000),
       integers(min_value=100, max_value=1000))
def test_single_file_rectangles(x, y, width, height) -> None:
    """Test that the correct rectangle is produced for a single file."""
    tree = FileSystemTree(os.path.join(EXAMPLE_PATH, 'draft.pptx'))
    tree.update_rectangles((x, y, width, height))
    rects = tree.get_rectangles()

    # This should be just a single rectangle and colour returned.
    assert len(rects) == 1
    rect, colour = rects[0]
    assert rect == (x, y, width, height)
    assert is_valid_colour(colour)


def test_example_data_rectangles() -> None:
    """This test sorts the subtrees, because different operating systems have
    different behaviours with os.listdir.

    You should *NOT* do any sorting in your own code
    """
    tree = FileSystemTree(EXAMPLE_PATH)
    _sort_subtrees(tree)

    tree.update_rectangles((0, 0, 200, 100))
    rects = tree.get_rectangles()

    # IMPORTANT: This test should pass when you have completed Task 2, but
    # will fail once you have completed Task 5.
    # You should edit it as you make progress through the tasks,
    # and add further tests for the later task functionality.
    assert len(rects) == 1

    # UPDATED:
    # Here, we illustrate the correct order of the returned rectangles.
    # Note that this corresponds to the folder contents always being
    # sorted in alphabetical order. This is enforced in these sample tests
    # only so that you can run them on your own computer, rather than on
    # the Teaching Labs.
    actual_rects = [r[0] for r in rects]
    expected_rects = [(0, 0, 200, 100)]

    assert len(actual_rects) == len(expected_rects)
    for i in range(len(actual_rects)):
        assert expected_rects[i] == actual_rects[i]


@given(integers(min_value=100, max_value=1000),
       integers(min_value=100, max_value=1000),
       integers(min_value=100, max_value=1000),
       integers(min_value=100, max_value=1000))
def test_empty_rectangle(x, y, width, height) -> None:
    """Test handling of an empty rectangle."""
    tree = TMTree('A', [])
    tree.update_rectangles((x, y, width, height))
    # No rectangles should be produced
    assert len(tree.get_rectangles()) == 0


@given(integers(min_value=100, max_value=1000),
       integers(min_value=100, max_value=1000),
       integers(min_value=100, max_value=1000),
       integers(min_value=100, max_value=1000))
def test_zero_data_size(x, y, width, height) -> None:
    """Test handling of zero data size."""
    tree = TMTree('A', [])
    tree.data_size = 0
    tree.update_rectangles((x, y, width, height))
    # No rectangles should be produced
    assert len(tree.get_rectangles()) == 0


@given(integers(min_value=100, max_value=1000),
       integers(min_value=100, max_value=1000),
       integers(min_value=100, max_value=1000),
       integers(min_value=100, max_value=1000))
def test_non_integer_dimensions(x, y, width, height) -> None:
    """Test handling of non-integer dimensions."""
    path = os.path.join(os.getcwd(), 'example-directory')
    tree = FileSystemTree(path)
    tree.update_rectangles((x, y, width, height))
    # No rectangles should be produced
    assert len(tree.get_rectangles()) == 1

    subtree = FileSystemTree(EXAMPLE_PATH)
    subtree.data_size = 1085280
    tree._subtrees.append(subtree)
    tree.update_rectangles((x, y, width, height))
    # No rectangles should be produced
    assert len(tree.get_rectangles()) == 1


def test_subtrees_empty() -> None:
    """Test handling of empty subtrees."""
    tree = TMTree('A', [])
    tree._subtrees = []
    tree.update_rectangles((10, 20, 50, 30))
    # No rectangles should be produced
    assert len(tree.get_rectangles()) == 0


@given(integers(min_value=100, max_value=1000),
 integers(min_value=100, max_value=1000),
 integers(min_value=100, max_value=1000),
 integers(min_value=100, max_value=1000))
def test_rectangles_with_zero_area(x, y, width, height) -> None:
    """Test handling of rectangles with zero area."""
    tree = TMTree('A', [])
    tree.update_rectangles((x, y, 0, 30))
    # No rectangles should be produced
    assert len(tree.get_rectangles()) == 0

    tree.update_rectangles((x, y, 50, 0))
    # No rectangles should be produced
    assert len(tree.get_rectangles()) == 0
# TODO: RECTANGLES DEPENDENT ON DATA SIZE AND DATA SIZE CAN NEVER BE NEGATIVE


def test_position_outside_rectangle() -> None:
    """Test when position is outside the rectangle."""
    tree = TMTree('A', [], data_size=100)
    # Position (500, 500) lies outside the default rectangle (0, 0, 0, 0)
    assert tree.get_tree_at_position((500, 500)) is None


def test_shared_edge_between_rectangles() -> None:
    """Test when position is on the shared edge between two or more rectangles."""
    tree = TMTree('A', [], data_size=100)
    # Edge case where position lies on the top-left corner of the rectangle
    assert tree.get_tree_at_position((0, 0)) == tree


def test_position_inside_rectangle_not_on_subtree() -> None:
    """Test when position is inside the rectangle but not on any subtree's rectangle."""
    tree = TMTree('A', [], data_size=100)
    # Position (50, 50) lies within the default rectangle (0, 0, 0, 0) but not on any subtree's rectangle
    assert tree.get_tree_at_position((50, 50)) is None


def test_update_data_sizes_empty_tree() -> None:
    """Test update_data_sizes with an empty tree."""
    tree = TMTree(None, [])
    assert tree.update_data_sizes() == 0


def test_update_data_sizes_single_node_tree() -> None:
    """Test update_data_sizes with a single node tree."""
    tree = TMTree('A', [])
    tree.data_size = 50
    assert tree.update_data_sizes() == 50


def test_update_data_sizes_tree_with_no_subtrees() -> None:
    """Test update_data_sizes with a tree where each node is a leaf node."""
    subtree1 = TMTree('B', [], data_size=25)
    subtree2 = TMTree('C', [], data_size=30)
    tree = TMTree('A', [subtree1, subtree2])
    assert tree.update_data_sizes() == 55


def test_update_data_sizes_tree_with_subtrees() -> None:
    """Test update_data_sizes with a tree where each node has subtrees."""
    subtree1 = TMTree('B', [], data_size=25)
    subtree2 = TMTree('C', [], data_size=30)
    subtree3 = TMTree('D', [], data_size=20)
    subtree4 = TMTree('E', [], data_size=15)
    tree = TMTree('A', [subtree1, subtree2, subtree3, subtree4])
    assert tree.update_data_sizes() == 90


def test_update_data_sizes_negative_data_size() -> None:
    """Test update_data_sizes with nodes having negative data sizes."""
    subtree1 = TMTree('B', [], data_size=-25)
    subtree2 = TMTree('C', [], data_size=-30)
    tree = TMTree('A', [subtree1, subtree2])
    assert tree.update_data_sizes() == -55


def test_update_data_sizes_zero_data_size() -> None:
    """Test update_data_sizes with nodes having zero data size."""
    subtree1 = TMTree('B', [], data_size=0)
    subtree2 = TMTree('C', [], data_size=0)
    tree = TMTree('A', [subtree1, subtree2])
    assert tree.update_data_sizes() == 0


def test_update_data_sizes_recursion_depth() -> None:
    """Test update_data_sizes with a large depth to check recursion depth."""
    def create_subtree(depth: int) -> TMTree:
        if depth == 1:
            return TMTree(None, [])
        else:
            return TMTree('Node', [create_subtree(depth - 1)])

    depth = 100  # Adjust as needed
    tree = create_subtree(depth)
    assert tree.update_data_sizes() == 0


def test_move_leaf_to_itself() -> None:
    """Tests moving a leaf to itself (should not change anything)
    """
    leaf = TMTree('leaf', [])
    leaf.move(leaf)
    assert leaf._subtrees == []


def test_move_leaf_to_leaf() -> None:
    """Tests moving a leaf to another leaf (should not change anything)
    """
    leaf1 = TMTree('leaf1', [])
    leaf2 = TMTree('leaf2', [])
    leaf1.move(leaf2)
    assert leaf1._subtrees == []
    assert leaf2._subtrees == []


def test_move_leaf_to_empty_named_tree() -> None:
    """Tests moving a leaf to a tree with an empty name (should not change anything)
    """
    tree = TMTree('', [])
    leaf = TMTree('leaf', [])
    leaf.move(tree)
    assert tree._subtrees == []
    assert leaf._subtrees == []


def test_move_leaf_to_none_named_tree() -> None:
    """Tests moving a leaf to a tree with None name (should not change anything)
    """
    tree = TMTree(None, [])
    leaf = TMTree('leaf', [])
    leaf.move(tree)
    assert tree._subtrees == []
    assert leaf._subtrees == []


def test_paper_files_year_true() -> None:
    """Test a tree with multiple papers."""
    # Initialize PaperTree with the example path
    tree = PaperTree('Root', all_papers=True, subtrees=[])

    # Assertions
    assert len(tree._subtrees) == 45  # Ensure there are two subtrees
    assert tree._parent_tree is None  # Ensure the parent tree is None
    assert tree.data_size == 5048  # Ensure the data size is correct
    assert is_valid_colour(tree._colour)  # Ensure the color is valid


def test_paper_files_year_false() -> None:
    """Test the data size of the tree at a specific location."""
    # Initialize PaperTree with the example path
    paper_tree = PaperTree('CS1', [], all_papers=True, by_year=False)

    # Find the subtree at the specified location "FLP: specific paradigms"
    assert len(paper_tree._subtrees) == 9  # Ensure there are two subtrees
    assert paper_tree._parent_tree is None  # Ensure the parent tree is None
    assert paper_tree.data_size == 5048  # Ensure the data size is correct
    assert is_valid_colour(paper_tree._colour)  # Ensure the color is valid


def test_paper_files_test_by_year() -> None:
    """Test the data size of the tree at a specific location."""
    # Initialize PaperTree with the example path
    paper_tree = PaperTree('CS1', [], all_papers=True, by_year=True)

    # Find the subtree at the specified location "FLP: specific paradigms"
    assert paper_tree._name == 'CS1'
    assert len(paper_tree._subtrees) == 45  # Ensure there are two subtrees
    assert paper_tree._parent_tree is None  # Ensure the parent tree is None
    assert paper_tree.data_size == 5048  # Ensure the data size is correct
    assert is_valid_colour(paper_tree._colour)  # Ensure the color is valid
    for subtree in paper_tree._subtrees:
        if subtree._name == '2017':
            assert subtree._name == '2017'
            assert subtree._parent_tree is paper_tree
            assert len(subtree._subtrees) == 5
            assert subtree.data_size == 44


def test_paper_files_test_by_category() -> None:
    """Test the data size of the tree at a specific location."""
    # Initialize PaperTree with the example path
    paper_tree = PaperTree('CS1', [], all_papers=True, by_year=False)

    # Find the subtree at the specified location "FLP: specific paradigms"
    assert paper_tree._name == 'CS1'
    assert len(paper_tree._subtrees) == 9  # Ensure there are two subtrees
    assert paper_tree._parent_tree is None  # Ensure the parent tree is None
    assert paper_tree.data_size == 5048  # Ensure the data size is correct
    assert is_valid_colour(paper_tree._colour)  # Ensure the color is valid
    for subtree in paper_tree._subtrees:
        if subtree._name == 'FLP':
            assert subtree._name == 'FLP'
            assert subtree._parent_tree is paper_tree
            assert len(subtree._subtrees) == 4
            assert subtree.data_size == 599


def test_not_all_papers() -> None:
    """Test the data size of the tree at a specific location."""
    # Initialize PaperTree with the example path
    paper_tree = PaperTree('CS1', [], all_papers=False, by_year=False)

    # Find the subtree at the specified location "FLP: specific paradigms"
    assert paper_tree._name == 'CS1'
    assert len(paper_tree._subtrees) == 0  # Ensure there are two subtrees
    assert paper_tree._parent_tree is None  # Ensure the parent tree is None
    assert paper_tree.data_size == 0  # Ensure the data size is correct
    assert is_valid_colour(paper_tree._colour)  # Ensure the color is valid




##############################################################################
# Helpers
##############################################################################


def is_valid_colour(colour: tuple[int, int, int]) -> bool:
    """Return True iff <colour> is a valid colour. That is, if all of its
    values are between 0 and 255, inclusive.
    """
    for i in range(3):
        if not 0 <= colour[i] <= 255:
            return False
    return True


def _sort_subtrees(tree: TMTree) -> None:
    """Sort the subtrees of <tree> in alphabetical order.
    THIS IS FOR THE PURPOSES OF THE SAMPLE TEST ONLY; YOU SHOULD NOT SORT
    YOUR SUBTREES IN THIS WAY. This allows the sample test to run on different
    operating systems.

    This is recursive, and affects all levels of the tree.
    """
    if not tree.is_empty():
        for subtree in tree._subtrees:
            _sort_subtrees(subtree)

        tree._subtrees.sort(key=lambda t: t._name)


if __name__ == '__main__':
    import pytest

    pytest.main(['a2_sample_test.py'])

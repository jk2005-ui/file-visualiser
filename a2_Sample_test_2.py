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

def test_overide_datasize() -> None:
    """ Test to see if folders data size parameter is ignored (Task 1)
    """
    subtrees = [FileSystemTree(EXAMPLE_PATH)]
    tree = TMTree("hello", subtrees, 50)

    assert tree.data_size == 151


# Task 1
def test_TMTree_initializer() -> None:
    """ Tests the basic features of the initializer (Task 1)
    """
    # test if parent is assigned
    subtrees1 = [FileSystemTree(EXAMPLE_PATH)]
    tree1 = TMTree("Tree1", subtrees1, 50)
    assert subtrees1[0].get_parent() == tree1
    assert tree1.data_size == 151

    # test if single files data_size accurately assigns
    tree2 = TMTree("Tree2", [], 100)
    assert tree2.data_size == 100

    # checking that expanded starts off as false
    assert not tree2._expanded
    assert not tree1._expanded


# Task 2
def test_updating_empty_cases() -> None:
    """ Tests empty cases for updating rectangles (Task 2)
    """
    rectangle = (0, 0, 50, 100)

    # testing empty cases
    tree = TMTree(None, [], 0)
    assert tree.rect == (0, 0, 0, 0)
    assert tree.get_rectangles() == []
    tree.update_rectangles(rectangle)
    assert tree.rect == (0, 0, 0, 0)
    assert tree.get_rectangles() == []
    tree2 = TMTree("", [], 10)
    tree2.update_rectangles(rectangle)
    assert tree2.rect == (0, 0, 50, 100)
    tree3 = TMTree("tree3", [], 0)
    tree3.update_rectangles(rectangle)
    assert tree3.rect == (0, 0, 0, 0)
    assert tree3.get_rectangles() == []

    # testing empty rectangle
    rectangle = (0, 0, 0, 0)
    subtrees = [TMTree("sub1", [], 23),
                TMTree("sub2", [], 18)]
    tree = TMTree("tree", subtrees, 0)
    tree.rect = (0, 0, 40, 40)  # testing to make sure it over writes
    tree.update_rectangles(rectangle)
    assert tree.rect == (0, 0, 0, 0)
    assert subtrees[0].rect == (0, 0, 0, 0)
    assert subtrees[1].rect == (0, 0, 0, 0)


# Task 2
def test_updating_rectangles() -> None:
    """ Tests the basic features of updating rectangles (Task 2)
    """
    rectangle = (0, 0, 50, 100)
    # testing tree with two subtrees with the same name
    # Fails if the code compares name instead of index

    # testing single leaf tree
    tree = TMTree("tree", [], 1)
    tree.update_rectangles(rectangle)
    assert tree.rect == rectangle

    subtrees = [TMTree("sub1", [], 23),
                TMTree("sub2", [], 18),
                TMTree("sub1", [], 12)]
    tree = TMTree("tree", subtrees, 0)
    assert tree.rect == (0, 0, 0, 0)
    tree.update_rectangles(rectangle)
    assert tree.rect == rectangle
    assert subtrees[0].rect == (0, 0, 50, 43)
    assert subtrees[1].rect == (0, 43, 50, 33)
    assert subtrees[2].rect == (0, 76, 50, 24)

    # test to see left and right dividing
    subtrees = [TMTree("sub1", [], 23),
                TMTree("sub2", [], 18)]
    tree = TMTree("tree", subtrees, 0)
    tree.update_rectangles((0, 0, 50, 100))
    assert subtrees[0].rect == (0, 0, 50, 56)
    assert subtrees[1].rect == (0, 56, 50, 44)
    tree.update_rectangles((0, 0, 100, 50))
    assert subtrees[0].rect == (0, 0, 56, 50)
    assert subtrees[1].rect == (56, 0, 44, 50)

    # test to see if height == width works
    subtrees = [TMTree("sub1", [], 23),
                TMTree("sub2", [], 18)]
    tree = TMTree("tree", subtrees, 0)
    tree.update_rectangles((0, 0, 50, 50))
    assert subtrees[0].rect == (0, 0, 50, 28)
    assert subtrees[1].rect == (0, 28, 50, 22)

    assert tree.update_rectangles((0, 0, 50, 50)) is None


# Task 2
def test_updating_nested_rect() -> None:
    """ Tests the updating rectangles method against a randomly nested tree
    (Task 2)
    """
    sub_nested2 = [TMTree("sub_nest3", [], 23),
                   TMTree("sub_nest4", [], 18)]
    sub_nested = [TMTree("sub_nest1", sub_nested2, 23),
                  TMTree("sub_nest2", [], 18)]
    subtrees = [TMTree("sub1", [], 23),
                TMTree("sub2", sub_nested, 18),
                TMTree("sub3", [], 12)]
    tree_root = TMTree("tree", subtrees, 0)
    tree_root.update_rectangles((0, 0, 100, 100))
    assert tree_root.rect == (0, 0, 100, 100)
    assert subtrees[0].rect == (0, 0, 100, 24)
    assert sub_nested2[0].rect == (0, 24, 38, 62)
    assert sub_nested2[1].rect == (38, 24, 31, 62)
    # checks to make sure corner of last is aligned with rect
    assert subtrees[2].rect == (0, 86, 100, 14)


# Task 3
def test_getting_tree_pos() -> None:
    """ Tests the get_tree_at_position method against basic tests (Task 3)
    """
    # empty case
    tree1 = TMTree(None, [], 0)
    assert tree1.get_tree_at_position((0, 0)) == tree1

    nest1 = [TMTree("leaf1", [], 20),
             TMTree("leaf2", [], 20)]
    nest2 = [TMTree("leaf3", [], 20),
             TMTree("leaf4", [], 20)]
    subtrees = [TMTree("sub1", nest1, 20),
                TMTree("sub2", nest2, 20)]
    tree = TMTree("tree", subtrees, 0)
    tree.update_rectangles((0, 0, 50, 80))

    # test outside rectangle
    assert tree.get_tree_at_position((-1, -1)) is None
    assert tree.get_tree_at_position((51, 81)) is None

    # test edge cases
    assert tree.get_tree_at_position((25, 40)) == tree
    tree.expand()
    assert tree.get_tree_at_position((25, 40)) == subtrees[0]

    tree.expand_all()
    # test edge cases
    assert tree.get_tree_at_position((50, 80)) == nest2[1]
    assert tree.get_tree_at_position((25, 50)) == nest2[0]
    assert tree.get_tree_at_position((25, 40)) == nest1[0]

    # tests 0 data size
    tree = TMTree("tree", [], 0)
    tree.update_rectangles((0, 0, 50, 80))
    assert tree.get_tree_at_position((25, 40)) is None


# Task 4
def test_change_size_basics() -> None:
    """ Tests the basic features of change size method
    """
    # testing the empty case and return output
    tree1 = TMTree(None, [], 5)
    # assert tree1.change_size(0.01) is None
    tree1.change_size(0.01)
    assert tree1.data_size == 6

    tree2 = TMTree("tree2", [], 0)
    tree2.change_size(50)
    assert tree2.data_size == 0

    # testing basic features
    tree2 = TMTree("tree2", [], 2)
    tree2.change_size(0.01)
    assert tree2.data_size == 3
    tree2.change_size(-0.01)
    assert tree2.data_size == 2


# Task 4
def test_change_size_edge_cases() -> None:
    """ Tests the edge cases of change size method
    """
    tree1 = TMTree(None, [], 6)
    tree2 = TMTree("tree2", [], 0)

    # testing if size can go below 1
    tree3 = TMTree("tree3", [], 5)
    tree3.change_size(-500)
    assert tree3.data_size == 1

    # testing if subtrees exist, should not change anything
    subtrees1 = [tree1, tree2]
    tree4 = TMTree("tree4", subtrees1, 0)
    tree4.change_size(10)
    assert tree4.data_size == 6

    # edge case where factor is negative and data size is 0
    tree5 = TMTree("tree5", [], 0)
    tree5.change_size(-500)
    assert tree5.data_size == 1


# Task 4
def test_change_size_update_parent() -> None:
    """ Tests if change size updates the parent
    """
    tree1 = TMTree("hello", [], 6)
    tree2 = TMTree("tree2", [], 0)

    # testing if size can go below 1
    tree3 = TMTree("tree3", [tree1, tree2], 0)
    tree1.change_size(1)
    assert tree1.data_size == 12
    assert tree3.data_size == 12


# Task 4
def test_update_data_sizes() -> None:
    """ Tests if update data sizes works
    """
    # Check empty case
    tree = TMTree(None, [], 1)
    assert tree.update_data_sizes() == 1

    # updating on file
    tree1 = TMTree("tree1", [], 5)
    assert tree1.update_data_sizes() == 5

    subtree = [TMTree("sub1", [], 5)]
    tree3 = TMTree("tree3", subtree, 0)
    tree4 = TMTree("tree4", [TMTree("sub2", [], 5)], 0)
    parent = TMTree("parent", [tree3, tree4], 0)
    assert parent.update_data_sizes() == 10
    assert parent.data_size == 10
    assert tree3.data_size == 5
    assert tree4.data_size == 5


# Task 4
def test_move_rect() -> None:
    """ Tests if move rects works basic features and edge cases
    """
    subtree = [TMTree("sub1", [], 5)]
    tree1 = TMTree("tree1", subtree, 0)
    tree2 = TMTree("tree2", [TMTree("sub2", [], 5)], 0)
    subtree[0].move(tree2)
    assert tree1._expanded is False
    assert subtree[0]._parent_tree == tree2
    assert not tree1._subtrees

    # edge case testing
    # moving leaf to leaf
    subtree2 = [TMTree("sub1", [], 5)]
    tree3 = TMTree("tree1", subtree2, 0)
    tree4 = TMTree("tree2", [], 0)
    subtree2[0].move(tree4)
    assert subtree2[0]._parent_tree == tree3
    assert subtree2[0] not in tree4._subtrees

    # moving folder to leaf
    subtree3 = [TMTree("sub3", [], 5)]
    tree3 = TMTree("tree1", subtree3, 0)
    tree4 = TMTree("tree2", [], 0)
    parent = TMTree("parent", [tree3, tree4], 0)
    tree3.move(tree4)
    assert tree3._parent_tree == parent
    assert tree3 not in tree4._subtrees

    # moving folder to folder
    subtree4 = [TMTree("sub4", [], 5)]
    subtree5 = [TMTree("sub5", [], 5)]
    tree5 = TMTree("tree1", subtree4, 0)
    tree6 = TMTree("tree2", subtree5, 0)
    parent = TMTree("parent", [tree5, tree6], 0)
    tree5.move(tree6)
    assert tree5._parent_tree == parent
    assert tree5 not in tree4._subtrees


# Task 4
def test_delete_func() -> None:
    """ Tests the delete self method in TMTrees
    """
    # test delete parent is none
    sub1 = TMTree("sub1", [], 5)
    tree1 = TMTree("tree1", [sub1], 0)
    tree1.delete_self()
    assert sub1.get_parent() == tree1

    # tests is basic deletion works
    sub2 = TMTree("sub2", [], 5)
    tree2 = TMTree("tree2", [sub2], 0)
    tree2.expand_all()
    assert tree2.data_size == 5
    sub2.delete_self()
    assert tree2.data_size == 0
    assert not tree2._subtrees
    assert tree2._expanded is False

    # should not collapse
    sub3 = TMTree("sub3", [], 5)
    sub4 = TMTree("sub4", [], 5)
    tree3 = TMTree("tree2", [sub3, sub4], 0)
    tree3.expand_all()
    sub3.delete_self()
    assert tree3.data_size == 5
    assert tree3._subtrees == [sub4]
    assert tree3._expanded

    # tests to make sure parent is updated
    sub5 = TMTree("sub5", [], 5)
    sub6 = TMTree("sub6", [sub5], 0)
    tree4 = TMTree("tree4", [sub6], 0)
    tree4.expand_all()
    sub5.delete_self()
    assert tree4.data_size == 0
    assert sub6._expanded is False
    assert tree4._subtrees == [sub6]
    assert tree4._expanded


# Task 2 and Task 5
def test_get_rectangles() -> None:
    """  Tests the get rectangle method
    """
    # test the none case
    tree1 = TMTree(None, [], 0)
    assert tree1.get_rectangles() == []
    sub1 = TMTree("sub1", [], 5)
    sub2 = TMTree("sub2", [sub1], 0)
    sub3 = TMTree("sub3", [], 5)
    tree2 = TMTree("tree2", [sub2, sub3], 0)
    tree2.update_rectangles((0, 0, 50, 100))
    tree2.collapse_all()
    assert tree2.get_rectangles()[0][0] == (0, 0, 50, 100)
    assert is_valid_colour(tree2.get_rectangles()[0][1])
    assert len(tree2.get_rectangles()) == 1


# Task 4
def test_deletion_duplicates() -> None:
    """ tests if the code properly deletes when tree contains duplicates
    - to pass, the code must only delete one instance of the subtree
    """
    x = TMTree("dupe", [], 30)
    subtrees = [x, x]
    tree = TMTree("tree", subtrees, 0)
    x.delete_self()
    assert x in tree._subtrees
    x.delete_self()
    assert not (x in tree._subtrees)


# Task 5
def test_expand_method() -> None:
    """ Tests the expand method of TMTree
    """
    # tree is leaf
    tree = TMTree("tree", [], 20)
    assert tree._expanded is False
    tree.expand()
    assert tree._expanded is False

    # tests if parent is expanded
    sub1 = TMTree("sub1", [], 5)
    sub2 = TMTree("sub2", [], 5)
    tree1 = TMTree("tree1", [sub1, sub2], 5)
    tree_root = TMTree("tree_root", [tree1], 0)
    assert tree_root._expanded is False
    sub1.expand()
    assert not sub1._expanded and not sub2._expanded
    assert tree_root._expanded
    assert tree1._expanded

    sub1 = TMTree("sub1", [], 5)
    sub2 = TMTree("sub2", [], 5)
    tree1 = TMTree("tree1", [sub1, sub2], 5)
    tree_root = TMTree("tree_root", [tree1], 0)
    tree1.expand()
    assert not sub1._expanded and not sub2._expanded
    assert tree_root._expanded
    assert tree1._expanded


def test_example_data() -> None:
    """Test the root of the tree at the 'workshop' folder in the example data
    """
    tree = FileSystemTree(EXAMPLE_PATH)
    assert tree._name == 'workshop'
    assert tree._parent_tree is None
    assert tree.data_size == 151
    assert is_valid_colour(tree._colour)

    assert len(tree._subtrees) == 3
    for subtree in tree._subtrees:
        # Note the use of is rather than ==.
        # This checks ids rather than values.
        assert subtree._parent_tree is tree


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


def test_change_size() -> None:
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


#TODO remove these
#TODO Harvin
#TODO Harvin
#TODO Harvin
#TODO Harvin
#TODO Harvin

def test_single_file() -> None:
    """Test a tree with a single file.
    """
    tree = FileSystemTree(os.path.join(EXAMPLE_PATH, 'draft.pptx'))
    assert tree._name == 'draft.pptx'
    assert tree._subtrees == []
    assert tree._parent_tree is None
    assert tree.data_size == 58
    assert is_valid_colour(tree._colour)


def test_example_data() -> None:
    """Test the root of the tree at the 'workshop' folder in the example data
    """
    tree = FileSystemTree(EXAMPLE_PATH)
    assert tree._name == 'workshop'
    assert tree._parent_tree is None
    assert tree.data_size == 151
    assert is_valid_colour(tree._colour)

    assert len(tree._subtrees) == 3
    for subtree in tree._subtrees:
        # Note the use of is rather than ==.
        # This checks ids rather than values.
        assert subtree._parent_tree is tree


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


def test_empty_tree() -> None:
    # Since if size is 0 it prob shouldn't be changed
    x = TMTree('empty', [], 0)
    x.change_size(0.01)
    assert x.data_size == 0
    y = TMTree('sizeone', [], 1)
    y.change_size(-0.01)
    assert y.data_size == 1
    z = TMTree('sizeone', [], 20)
    z.change_size(-1)
    assert z.data_size == 1

    p = TMTree('empty', [], 0)
    p.change_size(-0.01)
    assert p.data_size == 1

    z = TMTree('sizeone', [], 20)
    z.change_size(0)
    assert z.data_size == 20


def test_empty_tree_rect() -> None:
    x = TMTree('empty', [], 0)
    x.update_rectangles((0, 0, 1200, 700))
    assert x.rect == (0, 0, 0, 0)

    y = TMTree('sizeone', [], 1)
    y.update_rectangles((0, 0, 1200, 700))
    assert y.rect == (0, 0, 1200, 700)


def test_collapse() -> None:
    tree = FileSystemTree(EXAMPLE_PATH)
    _sort_subtrees(tree)
    tree.expand_all()
    tree.update_rectangles((0, 0, 1200, 700))
    # Check if "Cats" parent images is expanded
    cats = tree.get_tree_at_position((1200, 0))
    assert cats._parent_tree._expanded is True
    reading = tree.get_tree_at_position((1200, 700))
    reading.collapse()
    # After reading is collapsed, the parent is shown (prep)
    # So cats parent which is images should be unexpanded
    assert cats._parent_tree._expanded is False


def test_change_manually() -> None:
    tree = FileSystemTree(EXAMPLE_PATH)
    _sort_subtrees(tree)
    tree.expand_all()
    tree.update_rectangles((0, 0, 1200, 700))

    cats = tree.get_tree_at_position((1200, 0))
    cats2 = tree.get_tree_at_position((1200, 350))
    assert cats == cats2
    cats.change_size(-1)
    assert cats.data_size == 1

    # Checks to see if instructor solution
    # updates the rect sizes in the change_size
    # function since if you manually call it, it's different
    # from calling it on pygame
    cats3 = tree.get_tree_at_position((1200, 350))
    assert cats == cats3
    readings = tree.get_tree_at_position((1200, 700))
    cats2 = tree.get_tree_at_position((1200, 350))
    assert readings != cats2


def test_delete_all() -> None:
    tree = FileSystemTree(EXAMPLE_PATH)
    _sort_subtrees(tree)
    tree.expand_all()
    rects = tree.get_rectangles()

    assert len(rects) == 6

    for i in rects:
        assert i[0] == (0, 0, 0, 0)
    # print(rects)
    for i in rects:
        y = tree.get_tree_at_position(((i[0][0] + i[0][2]) // 2,
                                       (i[0][1] + i[0][3]) // 2))
        y.delete_self()

    rects = tree.get_rectangles()
    assert len(rects) == 2

    # Check size
    i = rects[0]
    y = tree.get_tree_at_position(((i[0][0] + i[0][2]) // 2,
                                   (i[0][1] + i[0][3]) // 2))
    assert y.data_size == 16

    i = rects[1]
    y = tree.get_tree_at_position(((i[0][0] + i[0][2]) // 2,
                                   (i[0][1] + i[0][3]) // 2))
    assert y.data_size == 16


# NOTE TO SELF: FOR THIS TEST CASE MAKE IT WORK
# IT SUBTREES SORTED SO IT RUNS ON CTL
def test_move_size() -> None:
    tree = FileSystemTree(EXAMPLE_PATH)
    _sort_subtrees(tree)
    tree.update_rectangles((0, 0, 1200, 700))
    tree.expand_all()
    rect = tree.get_rectangles()

    rect_list = []
    rect_list2 = []
    for i in rect:
        rect_list.append(tree.get_tree_at_position(((i[0][0] + i[0][2]) // 2,
                                                    (i[0][1] + i[0][
                                                        3]) // 2))._name)
        rect_list2.append(tree.get_tree_at_position(((i[0][0] + i[0][2]) // 2,
                                                     (i[0][1] + i[0][
                                                         3]) // 2)))
    print(rect_list)
    x = rect_list2[1]
    print(x._name)
    y = rect_list2[2]
    tomove = rect_list2[-1]
    print(tomove._name)
    assert x.rect == (0, 19, 564, 197)
    assert y.rect == (0, 216, 564, 484)
    assert x.data_size == 20
    pos = x._parent_tree.rect
    x.collapse()
    # tree.update_data_sizes()
    # tree.update_rectangles((0, 0, 1200, 700))

    y = tree.get_tree_at_position((pos[0], pos[1]))
    # assert y.rect == (0, 0, 564, 680)
    print(y._parent_tree._subtrees)
    assert y.data_size == 2

    assert tomove.data_size == 58
    parent = tomove._parent_tree
    tomove.move(y)
    assert len(parent._subtrees) == 3
    assert len(y._subtrees) == 0
    assert parent.data_size == 151
    assert y.data_size == 2


def test_move() -> None:

    y = TMTree('child', [], 5)
    x = TMTree('parent', [y], 5)

    y.move(x)

    assert len(x._subtrees) == 1


def test_get_rects() -> None:
    tree = FileSystemTree(EXAMPLE_PATH)
    _sort_subtrees(tree)
    tree.update_rectangles((0, 0, 1200, 700))
    x = tree.get_rectangles()

    assert tree.rect == (0, 0, 1200, 700)
    assert len(x) == 1


def test_change_size() -> None:
    tree = FileSystemTree(EXAMPLE_PATH)
    tree.change_size(0.01)
    assert tree.data_size == 151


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

#TODO remove these
#TODO Nicolus
#TODO Nicolus
#TODO Nicolus
#TODO Nicolus
#TODO Nicolus


def test_zero_tree_rects() -> None:
    """Tests functionality of get_rectangles() method for empty
       and zero tree
    """
    tree = TMTree(None, [])
    rects = tree.get_rectangles()
    assert rects == []
    tree = TMTree('root', [TMTree('item', [])])
    assert tree.data_size == 0
    rects = tree.get_rectangles()
    assert rects == []


def test_normal_tree_rects() -> None:
    """Tests functionality of get_rectangles() method for
       a normal tree
    """
    sub1 = TMTree('sub1', [TMTree('leaf1', [], 33), TMTree('leaf2', [], 33)])
    sub2 = TMTree('sub2', [sub1, TMTree('leaf3', [], 33)])
    root = TMTree('root', [sub2])
    assert root.data_size == 99
    root.update_rectangles((0, 0, 100, 100))
    rects = root.get_rectangles()
    real_rects = (0, 0, 100, 100)
    assert len(rects) == 1
    assert rects[0][0] == real_rects
    root.expand_all()
    rects = root.get_rectangles()
    real_rects = [(0, 0, 50, 66), (50, 0, 50, 66), (0, 66, 100, 34)]
    assert len(rects) == 3
    for i in range(len(rects)):
        assert rects[i][0] == real_rects[i]
    sub1._subtrees[0].change_size(2)
    rects = root.get_rectangles()
    real_rects = [(0, 0, 50, 66), (50, 0, 50, 66), (0, 66, 100, 34)]
    assert len(rects) == 3
    for i in range(len(rects)):
        assert rects[i][0] == real_rects[i]


def test_example_directory_rects() -> None:
    """Tests functionality of get_rectangles method with
       example_directory
    """
    path = os.path.join(os.getcwd(), 'example-directory')
    tree = FileSystemTree(path)
    _sort_subtrees(tree)
    tree.update_rectangles((0, 0, 200, 100))
    tree.expand_all()
    rects = tree.get_rectangles()
    assert len(rects) == 6
    expected = [(0, 0, 94, 2), (0, 2, 94, 28), (0, 30, 94, 70),
                (94, 0, 76, 100), (170, 0, 30, 72), (170, 72, 30, 28)]
    for i in range(len(rects)):
        assert rects[i][0] == expected[i]
    for i in range(len(rects)):
        assert rects[i][0] == expected[i]
    # BEFORE UPDATING RECTS
    tree._subtrees[0]._subtrees[1].change_size(0.01)
    assert tree._subtrees[0]._subtrees[1].data_size == 59
    assert tree.data_size == 152
    rects = tree.get_rectangles()
    assert len(rects) == 6
    expected = [(0, 0, 94, 2),
                (0, 2, 94, 28),
                (0, 30, 94, 70),
                (94, 0, 76, 100),
                (170, 0, 30, 72),
                (170, 72, 30, 28)]
    for i in range(len(rects)):
        assert rects[i][0] == expected[i]
    # AFTER UPDATING RECTS
    tree.update_rectangles(tree.rect)
    rects = tree.get_rectangles()
    assert len(rects) == 6
    expected = [(0, 0, 93, 2),
                (0, 2, 93, 28),
                (0, 30, 93, 70),
                (93, 0, 77, 100),
                (170, 0, 30, 72),
                (170, 72, 30, 28)]
    for i in range(len(rects)):
        assert rects[i][0] == expected[i]
    tree._subtrees[0]._subtrees[1].delete_self()
    assert tree.data_size == 93
    rects = tree.get_rectangles()
    assert len(rects) == 5
    for rect in rects:
        print(rect[0])


def test_example_directory_rects_move() -> None:
    """Tests functionality of get_rectangles() method with
       example_directory after a file is moved.
    """
    path = os.path.join(os.getcwd(), 'example-directory')
    tree = FileSystemTree(path)
    _sort_subtrees(tree)
    tree.update_rectangles((0, 0, 200, 100))
    tree.expand()
    tree._subtrees[0].expand()
    tree._subtrees[0]._subtrees[1].move(tree._subtrees[0]._subtrees[0])
    tree.collapse_all()
    tree.expand_all()
    rects = tree.get_rectangles()
    expected = [(0, 0, 94, 2),
                (0, 2, 94, 28),
                (0, 30, 94, 70),
                (94, 0, 76, 100),
                (170, 0, 30, 72),
                (170, 72, 30, 28)]
    assert len(rects) == 6
    for i in range(len(rects)):
        assert rects[i][0] == expected[i]


def test_delete_all_files_in_folder() -> None:
    """Tests the edge case of removing all files within a folder
       to see what will happen to the rectangles
    """
    path = os.path.join(os.getcwd(), 'example-directory')
    tree = FileSystemTree(path)
    _sort_subtrees(tree)
    tree.update_rectangles((0, 0, 200, 100))
    tree.expand()
    workshop = tree._subtrees[0]
    workshop.expand()
    while workshop._subtrees[0]._subtrees:
        workshop._subtrees[0]._subtrees[0].delete_self()
    tree.update_rectangles(tree.rect)
    rects = tree.get_rectangles()
    expected = [(0, 0, 145, 100), (145, 0, 55, 100)]
    for i in range(len(rects)):
        assert rects[i][0] == expected[i]


def test_delete_all_files_in__last_folder() -> None:
    """Tests the edge case of removing all files within the last folder
       to see what will happen to the rectangles
    """
    path = os.path.join(os.getcwd(), 'example-directory')
    tree = FileSystemTree(path)
    _sort_subtrees(tree)
    tree.update_rectangles((0, 0, 200, 100))
    tree.expand()
    workshop = tree._subtrees[0]
    workshop.expand()
    while workshop._subtrees[2]._subtrees:
        workshop._subtrees[2]._subtrees[0].delete_self()
    tree.update_rectangles(tree.rect)
    rects = tree.get_rectangles()
    expected = [(0, 0, 110, 100), (110, 0, 89, 100)]
    for i in range(len(rects)):
        assert rects[i][0] == expected[i]


def test_delete_everything_rects() -> None:
    """Tests getting rectangles after everything is deleted
    """
    path = os.path.join(os.getcwd(), 'example-directory')
    tree = FileSystemTree(path)
    _sort_subtrees(tree)
    tree.update_rectangles((0, 0, 200, 100))
    tree.expand_all()
    workshop = tree._subtrees[0]
    activities = workshop._subtrees[0]
    draft = workshop._subtrees[1]
    prep = workshop._subtrees[2]
    while activities._subtrees:
        activities._subtrees[0].delete_self()
    while prep._subtrees:
        prep._subtrees[0].delete_self()
    draft.delete_self()
    tree.update_rectangles(tree.rect)
    assert tree.data_size == 0
    rects = tree.get_rectangles()
    expected = []
    assert rects == expected


def test_get_tree_at_position_middle() -> None:
    """Tests the functionality of get_tree_at_position() method
       when the cursor is in the middle of multiple rectangles
    """
    tree1 = TMTree('root', [TMTree('file1', [], 25), TMTree('file2', [], 25)])
    tree1.expand()
    tree1.update_rectangles((0, 0, 200, 100))
    rects = tree1.get_rectangles()
    expected = [(0, 0, 100, 100), (100, 0, 100, 100)]
    assert len(rects) == 2
    for i in range(len(rects)):
        assert rects[i][0] == expected[i]
    selected = tree1.get_tree_at_position((100, 50))
    assert tree1._subtrees[0]._name == 'file1'
    assert selected is tree1._subtrees[0]
    subfolder = TMTree('folder', [TMTree('file1', [], 25),
                                  TMTree('file2', [], 25)])
    tree2 = TMTree('root', [TMTree('first', [], 50),
                            subfolder, TMTree('last', [], 50)])
    tree2.expand()
    subfolder.expand()
    tree2.update_rectangles((0, 0, 100, 100))
    rects = tree2.get_rectangles()
    expected = [(0, 0, 100, 33),
                (0, 33, 50, 33),
                (50, 33, 50, 33),
                (0, 66, 100, 34)]
    assert len(rects) == 4
    for i in range(len(rects)):
        assert rects[i][0] == expected[i]
    selected = tree2.get_tree_at_position((50, 33))
    assert tree2._subtrees[0]._name == 'first'
    assert selected is tree2._subtrees[0]


def test_position_of_empty_rect() -> None:
    tree = TMTree('root', [TMTree('file1', [], 50), TMTree(None, []),
                           TMTree('file2', [], 50)])
    tree.expand()
    tree.update_rectangles((0, 0, 100, 100))
    rects = tree.get_rectangles()
    expected = [(0, 0, 100, 50), (0, 50, 100, 50)]
    assert len(rects) == 2
    for i in range(len(rects)):
        assert rects[i][0] == expected[i]
    assert tree._subtrees[1]._name is None
    assert tree._subtrees[1].rect == (0, 0, 0, 0)


def test_special_case_rects() -> None:
    """Same as another test, but we build the tree from scratch
    """
    tree = TMTree('root', [TMTree('dawgs', []), TMTree('money', [], 392827),
                           TMTree('penguins', [], 45399)])
    tree.expand()
    assert tree.data_size == 438226
    tree.update_rectangles((0, 0, 200, 100))
    rects = tree.get_rectangles()
    expected = [(0, 0, 179, 100), (179, 0, 21, 100)]
    for i in range(len(rects)):
        assert rects[i][0] == expected[i]


def test_empty_tree() -> None:
    """Tests functionality of update_rectangles() method for empty tree
    """
    tree = TMTree(None, [])
    tree.update_rectangles((0, 0, 100, 100))
    assert tree.rect == (0, 0, 0, 0)


def test_single_leaf() -> None:
    """Tests functionality of update_rectangles() method for single leaf
    """
    tree = TMTree('leaf', [], 50)
    tree.update_rectangles((0, 0, 100, 100))
    assert tree.rect == (0, 0, 100, 100)


def test_multiple_subtrees_width_greater() -> None:
    """Tests functionality of update_rectangles() method with width greater
    """
    sub1 = TMTree('sub1', [TMTree('leaf1', [], 10)])
    sub2 = TMTree('sub2', [TMTree('leaf2', [], 25)])
    leaf3 = TMTree('leaf3', [], 15)
    root = TMTree('root', [sub1, sub2, leaf3])
    root.update_rectangles((0, 0, 200, 100))
    assert root._subtrees[0].rect == (0, 0, 40, 100)
    assert root._subtrees[1].rect == (40, 0, 100, 100)
    assert root._subtrees[2].rect == (140, 0, 60, 100)


def test_multiple_subtrees_height_greater() -> None:
    """Tests functionality of update_rectangles() method with height greater
    """
    sub1 = TMTree('sub1', [TMTree('leaf1', [], 10)])
    sub2 = TMTree('sub2', [TMTree('leaf2', [], 25)])
    leaf3 = TMTree('leaf3', [TMTree('leaf3', [], 15)])
    root = TMTree('root', [sub1, sub2, leaf3])
    root.update_rectangles((0, 0, 100, 200))
    assert root._subtrees[0].rect == (0, 0, 100, 40)
    assert root._subtrees[1].rect == (0, 40, 100, 100)
    assert root._subtrees[2].rect == (0, 140, 100, 60)


def test_rounding_last_rect() -> None:
    """Tests functionality of update_rectangles() method for rounding
    """
    sub1 = TMTree('sub1', [TMTree('leaf1', [], 49)])
    leaf2 = TMTree('leaf2', [TMTree('leaf2', [], 51)])
    root = TMTree('root', [sub1, leaf2])
    root.update_rectangles((0, 0, 100, 100))
    assert root._subtrees[0].rect == (0, 0, 100, 49)
    assert root._subtrees[1].rect == (0, 49, 100, 51)


def test_top_rectangle_behaviour():
    """From the piazza post regarding the representation of
    """
    root = TMTree('root', [TMTree('leaf1', [], 25), TMTree('leaf2', [], 25)])
    root.update_rectangles((0, 0, 100, 100))
    assert root.rect == (0, 0, 100, 100)
    assert root._subtrees[0].rect == (0, 0, 100, 50)
    assert root._subtrees[1].rect == (0, 50, 100, 50)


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


def test_move() -> None:
    """Tests functionality of the move() method
    """
    subsubtree = TMTree('item', [])
    subtree = TMTree('folder', [subsubtree])
    leaf = TMTree('leaf', [])
    tree = TMTree('tree', [subtree, leaf])
    leaf.move(subtree)
    assert subtree._subtrees[-1] is leaf
    assert leaf not in tree._subtrees
    assert leaf._parent_tree is subtree
    file = FileSystemTree(EXAMPLE_PATH)
    _sort_subtrees(file)
    draft_pptx = file._subtrees[1]
    folder = file._subtrees[2]
    draft_pptx.move(folder)
    assert folder._subtrees[-1] is draft_pptx
    assert draft_pptx not in file._subtrees
    assert draft_pptx._parent_tree is folder
    # test non-leaf subject
    file.move(tree)
    assert file not in tree._subtrees
    assert file._parent_tree is not tree
    # test leaf destination
    draft_pptx.move(leaf)
    assert draft_pptx in folder._subtrees
    assert draft_pptx not in leaf._subtrees
    assert draft_pptx._parent_tree is not leaf


def test_delete_self() -> None:
    """Tests functionality of the delete_self() method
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


def test_expand() -> None:
    """Tests functionality of the expand() method
    """
    subsubtree = TMTree('item', [])
    subtree = TMTree('folder', [subsubtree])
    leaf = TMTree('leaf', [])
    tree = TMTree('tree', [subtree, leaf])
    assert not tree._expanded
    assert not subtree._expanded
    assert not leaf._expanded
    tree.expand()
    assert tree._expanded
    assert not subtree._expanded
    assert not leaf._expanded
    leaf.expand()
    # make sure it isn't expanding leaves
    assert not leaf._expanded


def test_collapse() -> None:
    """Tests functionality of the collapse() method
    """
    subsubtree = TMTree('item', [])
    subtree = TMTree('folder', [subsubtree])
    leaf = TMTree('leaf', [])
    tree = TMTree('tree', [subtree, leaf])
    tree._expanded = True
    subtree._expanded = True
    # test the do nothing case
    tree.collapse()
    assert not tree._expanded
    assert subtree._expanded
    subtree.collapse()
    assert not subtree._expanded
    # test with a real file
    file = FileSystemTree(EXAMPLE_PATH)
    _sort_subtrees(file)
    activities = file._subtrees[0]
    images = activities._subtrees[0]
    activities._expanded = True
    images._expanded = True
    activities.collapse()
    assert check_subtree_collapsed(activities)


def test_expand_all() -> None:
    """Tests functionality of the expand_all() method
    """
    subsubtree = TMTree('item', [])
    subtree = TMTree('folder', [subsubtree])
    leaf = TMTree('leaf', [])
    tree = TMTree('tree', [subtree, leaf])
    assert not tree._expanded
    assert not subtree._expanded
    assert not leaf._expanded
    tree.expand_all()
    assert tree._expanded
    assert subtree._expanded
    assert not leaf._expanded
    leaf.expand_all()
    # make sure it isn't expanding leaves
    assert not leaf._expanded
    # test with real file
    file = FileSystemTree(os.path.join(os.getcwd(), 'example-directory'))
    _sort_subtrees(file)
    file._subtrees[0].expand_all()
    assert check_subtree_expanded(file._subtrees[0])
    assert file._expanded


def test_collapse_all() -> None:
    """Tests functionality of the collapse_all() method
    """
    subsubtree = TMTree('item', [])
    subtree = TMTree('folder', [subsubtree])
    leaf = TMTree('leaf', [])
    tree = TMTree('tree', [subtree, leaf])
    tree.expand_all()
    assert check_subtree_expanded(tree)
    tree.collapse_all()
    assert check_subtree_collapsed(tree)
    # check with real file
    file = FileSystemTree(os.path.join(os.getcwd(), 'example-directory'))
    file.expand_all()
    assert check_subtree_expanded(file)
    file.collapse_all()
    assert check_subtree_collapsed(file)


def test_data_size_mutation() -> None:
    """Tests the changing of data_size in correlation to mutation
    """
    file = FileSystemTree(EXAMPLE_PATH)
    _sort_subtrees(file)
    activities = file._subtrees[0]
    draft_pptx = file._subtrees[1]
    prep = file._subtrees[2]
    assert activities.data_size == 71
    assert draft_pptx.data_size == 58
    assert prep.data_size == 22
    assert file.data_size == 151
    draft_pptx.move(activities)
    assert activities.data_size == 129
    assert file.data_size == 151
    draft_pptx.move(prep)
    assert activities.data_size == 71
    assert prep.data_size == 80
    assert file.data_size == 151
    prep.delete_self()
    assert file.data_size == 71


def test_change_size_less_than_1() -> None:
    """Tests functionality of change_size() method where
       data_size + change amount < 1
    """
    tree = TMTree('root', [TMTree('leaf', [], 2)])
    assert tree.data_size == 2
    tree._subtrees[0].change_size(-200)
    assert tree.data_size == 1
    tree2 = TMTree('ok', [], 0)
    tree2.change_size(43534566)
    assert tree2.data_size == 0
    tree2.change_size(-434)
    assert tree2.data_size == 1
    tree3 = TMTree('ball', [], 0.5)
    tree3.change_size(200)
    assert tree3.data_size == 100.5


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


def get_directory_size(path: str) -> int:
    """ Gets the total data size of all files in a directory.
    """
    total_size = 0
    if os.path.isdir(path):
        for subfile in os.listdir(path):
            total_size += get_directory_size(os.path.join(path, subfile))
    else:
        total_size += os.path.getsize(path)
    return total_size


def check_subtree_collapsed(file: TMTree) -> bool:
    """Checks to see if all the subdirectories of <file> are collapsed,
       as well as if the directory itself is collapsed
    """
    if not file._subtrees:
        return not file._expanded
    if file._expanded:
        return False
    for subtree in file._subtrees:
        if not check_subtree_collapsed(subtree):
            return False
    return True


def check_subtree_expanded(file: TMTree) -> bool:
    """Checks to see if all the subdirectories of <file> are expanded,
       as well as if the directory itself is expanded
    """
    if not file._subtrees:
        return not file._expanded
    if not file._expanded:
        return False
    for subtree in file._subtrees:
        if not check_subtree_expanded(subtree):
            return False
    return True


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
EXAMPLE_PATH_2 = os.path.join('C:\\', 'temp')


# def test_single_file_2() -> None:
#     """Test a tree with a single file.
#     """
#     tree = FileSystemTree(os.path.join(EXAMPLE_PATH_2, 'Writing_story.docx'))
#     assert tree._name == 'Writing_story.docx'
#     assert tree._subtrees == []
#     assert tree._parent_tree is None
#     assert tree.data_size == 16394
#     assert is_valid_colour(tree._colour)

#
# def test_given_csv_file() -> None:
#     """Test a tree with a single file.
#     """
#     tree = FileSystemTree(os.path.join('cs1_papers - backup.csv'))
#     assert tree._name == 'cs1_papers - backup.csv'
#     assert tree._subtrees == []
#     assert tree._parent_tree is None
#     assert tree.data_size == 700
#     assert is_valid_colour(tree._colour)
#
#
# EXAMPLE_PATH_EMPTY = os.path.join(os.getcwd(), 'example-directory-2')
#
#
# def test_empty_folder() -> None:
#     """Test an empty folder"""
#     tree = FileSystemTree(os.path.join(EXAMPLE_PATH_EMPTY))
#     assert tree._subtrees == []
#     assert tree._parent_tree is None
#     assert tree.data_size == 0
#     assert is_valid_colour(tree._colour)
#
#
# EXAMPLE_PATH_HUNDRED = os.path.join(os.getcwd(), 'example-directory-3')
#
#
# def test_empty_folder_hundreds() -> None:
#     """Test an empty folder"""
#     tree = FileSystemTree(os.path.join(EXAMPLE_PATH_HUNDRED))
#     assert tree._name == 'example-directory-3'
#     assert len(tree._subtrees) == 102
#     assert tree._parent_tree is None
#     assert tree.data_size == 0
#     assert is_valid_colour(tree._colour)


EXAMPLE_PATH_3 = os.path.join(os.getcwd(), 'example-directory', 'workshop', 'activities', 'images')


def test_multiple_files() -> None:
    """Test a tree with multiple files.
    """
    tree = FileSystemTree(EXAMPLE_PATH_3)
    assert len(tree._subtrees) == 2
    assert tree._parent_tree is None
    assert tree.data_size == 69
    assert is_valid_colour(tree._colour)


def test_hundred_files() -> None:
    """Test a tree with hundreds of files.
    """
    tree = FileSystemTree(EXAMPLE_PATH_3)
    assert len(tree._subtrees) == 2
    assert tree._parent_tree is None
    assert tree.data_size == 69
    assert is_valid_colour(tree._colour)


def test_example_directory_4() -> None:
    """Test the root of the tree at the '.ex-4' folder.
    100s of folders containing multiple files
    """
    path = os.path.join(os.getcwd(), 'example-directory-4')
    tree = FileSystemTree(path)
    assert tree._name == 'example-directory-4'
    assert tree._parent_tree is None
    # assert tree.data_size == get_directory_size(path)
    assert is_valid_colour(tree._colour)
    assert len(tree._subtrees) == 120
    assert tree.data_size == 1085280
    for subtree in tree._subtrees:
        assert subtree._parent_tree is tree
        assert len(subtree._subtrees) == 1


# GET RID OF THIS TEST
def test_hypothesis_folder() -> None:
    """Test the root of the tree at the '.hypothesis' folder.
    """
    path = os.path.join(os.getcwd(), '.hypothesis')
    tree = FileSystemTree(path)
    assert tree._name == '.hypothesis'
    assert tree._parent_tree is None
    # assert tree.data_size == get_directory_size(path)
    assert is_valid_colour(tree._colour)
    assert len(tree._subtrees) == 1
    for subtree in tree._subtrees:
        assert subtree._parent_tree is tree
        # assert len(subtree._subtrees) == 7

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
    tree = FileSystemTree(EXAMPLE_PATH)
    tree._subtrees = []
    tree.update_rectangles((10, 20, 50, 30))
    # No rectangles should be produced
    assert len(tree.get_rectangles()) == 1

# TODO: RECTANGLES DEPENDENT ON DATA SIZE AND DATA SIZE CAN NEVER BE NEGATIVE


# def test_negative_dimensions(x, y, width, height) -> None:
#     """Test handling of negative dimensions."""
#     tree = FileSystemTree(EXAMPLE_PATH)
#     tree.update_rectangles((x, y, width, height))
#     # No rectangles should be produced
#     assert len(tree.get_rectangles()) == 0
#
#     subtree = FileSystemTree(EXAMPLE_PATH)
#     subtree.data_size = -50
#     tree._subtrees.append(subtree)
#     tree.update_rectangles((x, y, width, height))
#     # No rectangles should be produced
#     assert len(tree.get_rectangles()) == 0

##############################################################################
# Helpers
##############################################################################


if __name__ == '__main__':
    import pytest

    pytest.main(['a2_sample_test.py'])

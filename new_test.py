import os

from hypothesis import given
from hypothesis.strategies import integers

from tm_trees import TMTree, FileSystemTree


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

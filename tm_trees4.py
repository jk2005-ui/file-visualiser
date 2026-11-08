"""
Assignment 2: Trees for Treemap

=== CSC148 Winter 2024 ===
This code is provided solely for the personal and private use of
students taking the CSC148 course at the University of Toronto.
Copying for purposes other than this use is expressly prohibited.
All forms of distribution of this code, whether as given or with
any changes, are expressly prohibited.

All of the files in this directory and all subdirectories are:
Copyright (c) 2024 Bogdan Simion, David Liu, Diane Horton,
                   Haocheng Hu, Jacqueline Smith

=== Module Description ===
This module contains the basic tree interface required by the treemap
visualiser. You will both add to the abstract class, and complete a
concrete implementation of a subclass to represent files and folders on your
computer's file system.
"""
from __future__ import annotations

import math
import os
from random import randint
from typing import List, Tuple, Optional


class TMTree:
    """A TreeMappableTree: a tree that is compatible with the treemap
    visualiser.

    This is an abstract class that should not be instantiated directly.

    You may NOT add any attributes, public or private, to this class.
    However, part of this assignment will involve you implementing new public
    *methods* for this interface.
    You should not add any new public methods other than those required by
    the client code.
    You can, however, freely add private methods as needed.

    === Public Attributes ===
    rect:
        The pygame rectangle representing this node in the treemap
        visualization.
    data_size:
        The size of the data represented by this tree.

    === Private Attributes ===
    _colour:
        The RGB colour value of the root of this tree.
    _name:
        The root value of this tree, or None if this tree is empty.
    _subtrees:
        The subtrees of this tree.
    _parent_tree:
        The parent tree of this tree; i.e., the tree that contains this tree
        as a subtree, or None if this tree is not part of a larger tree.
    _expanded:
        Whether or not this tree is considered expanded for visualization.

    === Representation Invariants ===
    - data_size >= 0
    - If _subtrees is not empty, then data_size is equal to the sum of the
      data_size of each subtree.

    - _colour's elements are each in the range 0-255.

    - If _name is None, then _subtrees is empty, _parent_tree is None, and
      data_size is 0.
      This setting of attributes represents an empty tree.

    - if _parent_tree is not None, then self is in _parent_tree._subtrees

    - if _expanded is True, then _parent_tree._expanded is True
    - if _expanded is False, then _expanded is False for every tree
      in _subtrees
    - if _subtrees is empty, then _expanded is False
    """

    rect: Tuple[int, int, int, int]
    data_size: int
    _colour: Tuple[int, int, int]
    _name: str
    _subtrees: List[TMTree]
    _parent_tree: Optional[TMTree]
    _expanded: bool

    def __init__(self, name: str, subtrees: List[TMTree],
                 data_size: int = 0) -> None:
        """Initialize a new TMTree with a random colour and the provided <name>.

        If <subtrees> is empty, use <data_size> to initialize this tree's
        data_size.

        If <subtrees> is not empty, ignore the parameter <data_size>,
        and calculate this tree's data_size instead.

        Set this tree as the parent for each of its subtrees.

        Precondition: if <name> is None, then <subtrees> is empty.
        """
        self.rect = (0, 0, 0, 0)
        self._name = name
        self._subtrees = subtrees[:]
        self._parent_tree = None

        self._expanded = False

        self._colour = (randint(0, 255), randint(0, 255),
                        randint(0, 255))  # randomizing colour

        for subtree in subtrees:  # making the tree parent of each subtrees
            subtree._parent_tree = self

        if not subtrees:  # no subtrees
            self.data_size = data_size
        else:
            self.data_size = 0
            for subtree in self._subtrees:  # calculating data size
                self.data_size += subtree.data_size

    def is_empty(self) -> bool:
        """Return True iff this tree is empty.
        """
        return self._name is None

    def get_parent(self) -> Optional[TMTree]:
        """Returns the parent of this tree.
        """
        return self._parent_tree

    def update_rectangles(self, rect: Tuple[int, int, int, int]) -> None:
        """Update the rectangles in this tree and its descendents using the
        treemap algorithm to fill the area defined by pygame rectangle <rect>.
        """

        x, y, width, height = rect
        if self.is_empty():
            self.rect = (0, 0, 0, 0)
        elif self.data_size == 0:
            self.rect = (0, 0, 0, 0)
        elif not self._subtrees:
            self.rect = rect
        else:
            self.rect = rect
            top_left = (x, y)
            if width > height:
                for index in range(len(self._subtrees)):
                    subtree = self._subtrees[index]
                    if index + 1 == len(self._subtrees):
                        new_width = self.rect[2] + self.rect[0] - top_left[0]
                    else:
                        parent = subtree._parent_tree
                        new_width = math.floor((subtree.data_size
                                                / parent.data_size)
                                               * width)
                    new_rect = (top_left[0], top_left[1],
                                new_width, height)
                    subtree.update_rectangles(new_rect)
                    top_left = (new_rect[0] + new_width, new_rect[1])
            else:
                for index in range(len(self._subtrees)):
                    subtree = self._subtrees[index]
                    if index + 1 == len(self._subtrees):
                        new_height = self.rect[3] + self.rect[1] - top_left[1]
                    else:
                        parent = subtree._parent_tree
                        new_height = math.floor((subtree.data_size
                                                 / parent.data_size)
                                                * height)

                    new_rect = (int(top_left[0]), int(top_left[1]), int(width),
                                new_height)
                    subtree.update_rectangles(new_rect)
                    top_left = (new_rect[0], new_rect[1] + new_height)

    def get_rectangles(self) -> List[Tuple[Tuple[int, int, int, int],
    Tuple[int, int, int]]]:
        """Return a list with tuples for every leaf in the displayed-tree
        rooted at this tree. Each tuple consists of a tuple that defines the
        appropriate pygame rectangle to display for a leaf, and the colour
        to fill it with.
        """
        if self.is_empty():
            return []
        elif self.data_size == 0:
            return []
        elif not self._subtrees or not self._expanded:
            return [(self.rect, self._colour)]
        else:
            lst = []
            for subtree in self._subtrees:
                lst.extend(subtree.get_rectangles())
            return lst

    def get_tree_at_position(self, pos: Tuple[int, int]) -> Optional[TMTree]:
        """Return the leaf in the displayed-tree rooted at this tree whose
        rectangle contains position <pos>, or None if <pos> is outside of this
        tree's rectangle.

        If <pos> is on the shared edge between two or more rectangles,
        always return the leftmost and topmost rectangle (wherever applicable).
        """
        if not self._subtrees or not self._expanded:
            top_left = (self.rect[0], self.rect[1])
            bot_right = (self.rect[0] + self.rect[2], self.rect[1]
                         + self.rect[3])
            if (top_left[0] <= pos[0] <= bot_right[0] and top_left[1] <= pos[1]
                    <= bot_right[1]):
                return self
            return None
        else:
            if self.data_size == 0:
                return None
            for subtree in self._subtrees:
                if subtree.get_tree_at_position(pos) is not None:
                    return subtree.get_tree_at_position(pos)
        return None

    def update_data_sizes(self) -> int:
        """Update the data_size for this tree and its subtrees, based on the
        size of their leaves, and return the new size.

        If this tree is a leaf, return its size unchanged.
        """
        if self.is_empty():
            return self.data_size
        elif not self._subtrees:
            return self.data_size
        else:
            total = 0
            for subtree in self._subtrees:
                total += subtree.update_data_sizes()
            self.data_size = total
            return total

    def move(self, destination: TMTree) -> None:
        """If this tree is a leaf, and <destination> is not a leaf, move this
        tree to be the last subtree of <destination>. Otherwise, do nothing.
        """
        if not destination._subtrees or self._subtrees:
            return None
        elif self._parent_tree:
            self._parent_tree._subtrees.remove(self)
            self._parent_tree.data_size -= self.data_size
            if not self._parent_tree._subtrees:
                self._parent_tree._expanded = False
            destination._subtrees.append(self)
            self._parent_tree = destination
            par = self
            while par._parent_tree:
                par = par._parent_tree
            par.update_data_sizes()
            return None
        else:
            destination._subtrees.append(self)
            self._parent_tree = destination
            par = self
            while par._parent_tree:
                par = par._parent_tree
            par.update_data_sizes()
            return None

    def change_size(self, factor: float) -> None:
        """Change the value of this tree's data_size attribute by <factor>.

        Always round up the amount to change, so that it's an int, and
        some change is made.

        Do nothing if this tree is not a leaf.
        """
        if self._subtrees:
            return None
        elif factor <= 0 and self.data_size == 0:
            self.data_size = 1
            par = self
            while par._parent_tree:
                par = par._parent_tree
            par.update_data_sizes()
            return None
        else:
            if factor >= 0:
                amount = math.ceil(self.data_size * factor)
            else:
                amount = math.floor(self.data_size * factor)
            if self.data_size + amount >= 1:
                self.data_size += amount
            elif self.data_size > 1:
                self.data_size = 1
            par = self
            while par._parent_tree:
                par = par._parent_tree
            par.update_data_sizes()
            return None

    def delete_self(self) -> bool:
        """Removes the current node from the visualization and
        returns whether the deletion was successful.

        Only do this if this node has a parent tree.

        Do not set self._parent_tree to None, because it might be used
        by the visualiser to go back to the parent folder.
        """

        if self.get_parent() is None:
            return False
        else:
            self._parent_tree.data_size -= self.data_size
            self._parent_tree._subtrees.remove(self)
            if not self._parent_tree._subtrees:
                self._parent_tree._expanded = False
            if self._subtrees:
                self._subtrees[0].collapse()
            self.data_size = 0
            par = self
            while par._parent_tree:
                par = par._parent_tree
            par.update_data_sizes()
            return True

    def expand(self) -> None:
        if self._subtrees and not self.is_empty():
            self._expanded = True
        if self._parent_tree and not self.is_empty():
            self._parent_tree.expand()
        return

    def expand_all(self) -> None:
        if self.is_empty() or not self._subtrees:
            self.expand()
        else:
            self.expand()
            for sub in self._subtrees:
                sub.expand_all()
            return

    def collapse(self) -> None:
        if self.is_empty():
            if self.get_parent():
                self._parent_tree._expanded = False
            self._expanded = False
            return None
        elif self.get_parent():
            self._parent_tree._expanded = False
            self._expanded = False
            curr = self.get_parent()
            curr.helper_collapse()
        return None

    def helper_collapse(self) -> None:
        if self.is_empty() or not self._subtrees:
            self._expanded = False
            return
        else:
            self._expanded = False
            for sub in self._subtrees:
                sub.helper_collapse()

    def collapse_all(self) -> None:
        if self.is_empty():
            return
        curr = self
        while curr.get_parent() is not None:
            curr = curr.get_parent()
        if curr._subtrees:
            curr._subtrees[0].collapse()

    # Methods for the string representation
    def get_path_string(self) -> str:
        """
        Return a string representing the path containing this tree
        and its ancestors, using the separator for this OS between each
        tree's name.
        """
        if self._parent_tree is None:
            return self._name
        else:
            return self._parent_tree.get_path_string() + \
                self.get_separator() + self._name

    def get_separator(self) -> str:
        """Return the string used to separate names in the string
        representation of a path from the tree root to this tree.
        """
        raise NotImplementedError

    def get_suffix(self) -> str:
        """Return the string used at the end of the string representation of
        a path from the tree root to this tree.
        """
        raise NotImplementedError


class FileSystemTree(TMTree):
    """A tree representation of files and folders in a file system.

    The internal nodes represent folders, and the leaves represent regular
    files (e.g., PDF documents, movie files, Python source code files, etc.).

    The _name attribute stores the *name* of the folder or file, not its full
    path. E.g., store 'assignments', not '/Users/Diane/csc148/assignments'

    The data_size attribute for regular files is simply the size of the file,
    as reported by os.path.getsize.
    """

    def __init__(self, path: str) -> None:
        """Store the file tree structure contained in the given file or folder.

        Precondition: <path> is a valid path for this computer.
        """

        if not os.path.isdir(path):
            TMTree.__init__(self, os.path.basename(path), [],
                            os.path.getsize(path))
        else:
            list_objs = os.listdir(path)
            list_subtrees = []
            for obj in list_objs:
                sub_path = os.path.join(path, obj)  # creates path of new file
                sub = FileSystemTree(sub_path)
                list_subtrees.append(sub)
            TMTree.__init__(self, os.path.basename(path), list_subtrees,
                            0)

    def get_separator(self) -> str:
        """Return the file separator for this OS.
        """
        return os.sep

    def get_suffix(self) -> str:
        """Return the final descriptor of this tree.
        """

        def convert_size(data_size: float, suffix: str = 'B') -> str:
            suffixes = {'B': 'kB', 'kB': 'MB', 'MB': 'GB', 'GB': 'TB'}
            if data_size < 1024 or suffix == 'TB':
                return f'{data_size:.2f}{suffix}'
            return convert_size(data_size / 1024, suffixes[suffix])

        components = []
        if len(self._subtrees) == 0:
            components.append('file')
        else:
            components.append('folder')
            components.append(f'{len(self._subtrees)} items')
        components.append(convert_size(self.data_size))
        return f' ({", ".join(components)})'


if __name__ == '__main__':
    import python_ta

    python_ta.check_all(config={
        'allowed-import-modules': [
            'python_ta', 'typing', 'math', 'random', 'os', '__future__'
        ]
    })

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

        # You will change this in Task 5
        self._expanded = False

        # 1. Initialize self._colour and self.data_size, according to the
        # docstring.
        # 2. Set this tree as the parent for each of its subtrees.

        self._colour = (randint(0, 255),
                        randint(0, 255),
                        randint(0, 255))

        if not self._subtrees:
            self.data_size = data_size
        else:
            size_counter = 0
            for subtree in subtrees:
                size_counter += subtree.data_size
                subtree._parent_tree = self
            self.data_size = size_counter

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
        # Read the handout carefully to help get started identifying base cases,
        # then write the outline of a recursive step.
        #
        # Programming tip: use "tuple unpacking assignment" to easily extract
        # elements of a rectangle, as follows.
        x, y, width, height = rect
        curr_x = x
        curr_y = y
        if not self.data_size:
            self.rect = (0, 0, 0, 0)
        else:
            self.rect = rect
            for sub_rect in self._subtrees:
                if width > height and sub_rect is self._subtrees[-1]:
                    sub_width = x + width - curr_x
                    sub_rect.update_rectangles((curr_x, y, sub_width, height))

                elif width > height and sub_rect is not self._subtrees[-1]:
                    sub_width = (math.floor(
                        width * (sub_rect.data_size / self.data_size)))
                    sub_rect.update_rectangles((curr_x, y, sub_width, height))
                    curr_x += sub_width

                elif sub_rect is self._subtrees[-1]:
                    sub_height = y + height - curr_y
                    sub_rect.update_rectangles((x, curr_y, width, sub_height))
                    curr_y += sub_height

                else:
                    sub_height = math.floor(
                        height * (sub_rect.data_size / self.data_size))
                    sub_rect.update_rectangles((x, curr_y, width, sub_height))
                    curr_y += sub_height

    def get_rectangles(self) -> (
            List)[Tuple[Tuple[int, int, int, int], Tuple[int, int, int]]]:
        """Return a list with tuples for every leaf in the displayed-tree
        rooted at this tree. Each tuple consists of a tuple that defines the
        appropriate pygame rectangle to display for a leaf, and the colour
        to fill it with.
        """
        if self.is_empty():
            return []
        elif not self._subtrees:
            return [(self.rect, self._colour)]
        else:
            rectangles_with_colors = []
            for sub_rect in self._subtrees:
                if not self._expanded:
                    rect, colour = self.rect, self._colour
                    rectangles_with_colors.append((rect, colour))
                else:
                    rectangles_with_colors.extend(sub_rect.get_rectangles())
            return rectangles_with_colors

    def get_tree_at_position(self, pos: Tuple[int, int]) -> Optional[TMTree]:
        """Return the leaf in the displayed-tree rooted at this tree whose
        rectangle contains position <pos>, or None if <pos> is outside of this
        tree's rectangle.

        If <pos> is on the shared edge between two or more rectangles,
        always return the leftmost and topmost rectangle (wherever applicable).
        """
        x, y = pos[0], pos[1]
        top_left_x, top_left_y = self.rect[0], self.rect[1]
        bottom_right_x, bottom_right_y = (self.rect[0] + self.rect[2],
                                          self.rect[1] + self.rect[3])
        if not (top_left_x <= x <= bottom_right_x
                and top_left_y <= y <= bottom_right_y):
            return None
        elif not self._expanded:
            return self
        else:
            for sub_rect in self._subtrees:
                curr_rect = sub_rect.get_tree_at_position(pos)
                if curr_rect:
                    return curr_rect
            return None

    def update_data_sizes(self) -> int:
        """Update the data_size for this tree and its subtrees, based on the
        size of their leaves, and return the new size.

        If this tree is a leaf, return its size unchanged.
        """
        if not self._subtrees:
            return self.data_size
        else:
            size_counter = 0
            for sub_tree in self._subtrees:
                size_counter += sub_tree.update_data_sizes()
            self.data_size = size_counter
            return self.data_size

    def move(self, destination: TMTree) -> None:
        """If this tree is a leaf, and <destination> is not a leaf, move this
        tree to be the last subtree of <destination>. Otherwise, do nothing.
        """
        if not self._subtrees and destination._subtrees:
            self._parent_tree._subtrees.remove(self)
            self._parent_tree = destination
            destination._subtrees.append(self)

    def change_size(self, factor: float) -> None:
        """Change the value of this tree's data_size attribute by <factor>.

        Always round up the amount to change, so that it's an int, and
        some change is made.

        Do nothing if this tree is not a leaf.
        """
        if not self._subtrees:
            size_change = math.ceil(abs(self.data_size * factor))
            if factor > 0:
                self.data_size += size_change
            else:
                if self.data_size - size_change < 1:
                    self.data_size = 1
                else:
                    self.data_size -= size_change

    def delete_self(self) -> bool:
        """Removes the current node from the visualization and
        returns whether the deletion was successful.

        Only do this if this node has a parent tree.

        Do not set self._parent_tree to None, because it might be used
        by the visualiser to go back to the parent folder.
        """
        if self._parent_tree:
            self._parent_tree._subtrees.remove(self)
            return True
        return False

    def expand(self) -> None:
        """
            TEMP
        """
        if self._subtrees:
            self._expanded = True

    def expand_all(self) -> None:
        """
            TEMP
        """
        if self._subtrees:
            self._expanded = True
            for sub_tree in self._subtrees:
                sub_tree.expand_all()

    def collapse(self) -> None:
        """
            TEMP
        """
        if self._parent_tree:
            self._parent_tree._expanded = False

    def collapse_all(self) -> None:
        """
            TEMP
        """
        if self._parent_tree or self._subtrees:
            self._expanded = False
            for sub_tree in self._subtrees:
                sub_tree.collapse_all()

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
        # Remember that you should recursively go through the file system
        # and create new FileSystemTree objects for each file and folder
        # encountered.
        #
        # Also remember to make good use of the superclass constructor!
        if os.path.isfile(path):
            TMTree.__init__(self, os.path.basename(path),
                            [], os.path.getsize(path))
        else:
            name = os.path.basename(path)
            subtree_tracker = []
            size_counter = 0
            for file in os.listdir(path):
                sub_path = os.path.join(path, file)
                subtree_tracker.append(FileSystemTree(sub_path))
                size_counter += os.path.getsize(sub_path)
            TMTree.__init__(self, name, subtree_tracker, size_counter)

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

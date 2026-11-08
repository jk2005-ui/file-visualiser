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
import random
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
        if len(self._subtrees) > 0:
            self._expanded = False
        else:
            self._expanded = False

        # TODO: (Task 1) Complete this initializer by doing two things:
        # 1. Initialize self._colour and self.data_size, according to the
        # docstring.
        # 2. Set this tree as the parent for each of its subtrees.

        # initializing data and setting this tree as the parent for each of its subtrees
        if len(self._subtrees) == 0:
            self.data_size = data_size
        else:
            total_data_size = 0
            for subtree in self._subtrees:
                total_data_size += subtree.data_size
            self.data_size = total_data_size
        for subtree in self._subtrees:
            subtree._parent_tree = self

        # generate random colour initializer using helper
        self._colour = self._random_colour_generator()

    def _random_colour_generator(self) -> Tuple[int, int, int]:
        """Generate a random RGB Colour"""
        return (random.randint(0, 255), random.randint(0, 255),
                random.randint(0, 255))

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
        # TODO: (Task 2) Complete the body of this method.
        # Read the handout carefully to help get started identifying base cases,
        # then write the outline of a recursive step.
        #
        # Programming tip: use "tuple unpacking assignment" to easily extract
        # elements of a rectangle, as follows.

        # x, y, width, height = rect
        # curr_x = x
        # curr_y = y
        # if not self.data_size:
        #     self.rect = (0, 0, 0, 0)
        # else:
        #     self.rect = rect
        #     for sub_rect in self._subtrees:
        #         if width > height and sub_rect is self._subtrees[-1]:
        #             sub_width = x + width - curr_x
        #             sub_rect.update_rectangles((curr_x, y, sub_width, height))
        #
        #         elif width > height and sub_rect is not self._subtrees[-1]:
        #             sub_width = (math.floor(
        #                 width * (sub_rect.data_size / self.data_size)))
        #             sub_rect.update_rectangles((curr_x, y, sub_width, height))
        #             curr_x += sub_width
        #
        #         elif sub_rect is self._subtrees[-1]:
        #             sub_height = y + height - curr_y
        #             sub_rect.update_rectangles((x, curr_y, width, sub_height))
        #             curr_y += sub_height
        #
        #         else:
        #             sub_height = math.floor(
        #                 height * (sub_rect.data_size / self.data_size))
        #             sub_rect.update_rectangles((x, curr_y, width, sub_height))
        #             curr_y += sub_height


        x, y, width, height = rect
        curr_x, curr_y = x, y

        if not self.data_size:
            self.rect = (0, 0, 0, 0)
        elif not self._subtrees:
            self.rect = rect
        else:
            self.rect = rect
            rect_width = 0
            rect_height = 0
            for index, subtree in enumerate(self._subtrees):
                if width > height:
                    if index == len(self._subtrees) - 1:
                        rect_width = x + width - curr_x
                    else:
                        rect_width = math.floor(width * (subtree.data_size / self.data_size))
                    subtree.update_rectangles((curr_x, y, rect_width, height))
                    curr_x += rect_width
                else:
                    if index == len(self._subtrees) - 1:
                        rect_height = y + height - curr_y
                    else:
                        rect_height = math.floor(height * (subtree.data_size / self.data_size))
                    subtree.update_rectangles((x, curr_y, width, rect_height))
                    curr_y += rect_height

    def get_rectangles(self) -> List[Tuple[Tuple[int, int, int, int], Tuple[int, int, int]]]:
        """Return a list with tuples for every leaf in the displayed-tree
        rooted at this tree. Each tuple consists of a tuple that defines the
        appropriate pygame rectangle to display for a leaf, and the colour
        to fill it with.
        """
        # TODO: (Task 2) Complete the body of this method.
        rectangles = []
        # BASE CASE
        if self.data_size == 0 or self.is_empty():
            return []
        # BASE CASE
        # if self._expanded:
        if not self._subtrees or not self._expanded:
            # if not self._subtrees:
            rectangles.append((self.rect, self._colour))
        else:
            for subtree in self._subtrees:
                recurse = subtree.get_rectangles()
                if recurse:
                    rectangles.extend(subtree.get_rectangles())
        return rectangles

    def get_tree_at_position(self, pos: Tuple[int, int]) -> Optional[TMTree]:
        """Return the leaf in the displayed-tree rooted at this tree whose
        rectangle contains position <pos>, or None if <pos> is outside of this
        tree's rectangle.

        If <pos> is on the shared edge between two or more rectangles,
        always return the leftmost and topmost rectangle (wherever applicable).
        """
        # TODO: (Task 3) Complete the body of this method
        # check if position of this rectangle is within the rectangle of this node

        x, y = pos
        top_left_x, top_left_y = self.rect[0], self.rect[1]
        bottom_right_x = self.rect[0] + self.rect[2]
        bottom_right_y = self.rect[1] + self.rect[3]

        if self._expanded:
            for sub_rect in self._subtrees:
                curr_rect = sub_rect.get_tree_at_position(pos)
                if curr_rect:
                    return curr_rect
        elif top_left_x <= x <= bottom_right_x and top_left_y <= y <= bottom_right_y:
            return self
        else:
            return None

    def update_data_sizes(self) -> int:
        """Update the data_size for this tree and its subtrees, based on the
        size of their leaves, and return the new size.

        If this tree is a leaf, return its size unchanged.
        """
        # TODO: (Task 4) Complete the body of this method.
        # if not self._subtrees:
        #     return self.data_size
        # else:
        #     # update data size for subtrees and compute it
        #     total_data_size = self.data_size # the roots initial data size
        #     for subtree in self._subtrees:
        #         total_data_size += subtree.update_data_sizes()
        #     # update data size for tree and return it
        #     self.data_size = total_data_size
        #     return total_data_size
        # if not self._subtrees:
        #     return self.data_size
        # else:
        #     size_counter = 0
        #     for sub_tree in self._subtrees:
        #         size_counter += sub_tree.update_data_sizes()
        #     self.data_size = size_counter
        #     return self.data_size
        if not self._subtrees:
            return self.data_size
        else:
            for index, subtree in enumerate(self._subtrees):
                self._subtrees[index].update_data_sizes()
            self.data_size = sum(subtree.data_size for subtree in self._subtrees)
            return self.data_size

    def move(self, destination: TMTree) -> None:
        """If this tree is a leaf, and <destination> is not a leaf, move this
        tree to be the last subtree of <destination>. Otherwise, do nothing.
        """
        # TODO: (Task 4) Complete the body of this method.
        if self._is_leaf() and not destination._is_leaf():
            # Remove this tree from its current parent's subtrees
            if self._parent_tree:
                self._parent_tree._subtrees.remove(self)
            # Move this tree to be the last subtree of the destination
            destination._subtrees.append(self)
            # Update the parent tree of this tree
            self._parent_tree = destination

    def _is_leaf(self) -> bool:
        """Return True iff this tree is a leaf.
        This is a helper for the move method
        """
        return not self._subtrees

    def change_size(self, factor: float) -> None:
        """Change the value of this tree's data_size attribute by <factor>.

        Always round up the amount to change, so that it's an int, and
        some change is made.

        Do nothing if this tree is not a leaf.
        """
        # TODO: (Task 4) Complete the body of this method
        if not self._subtrees:
            size_change = math.ceil(abs(self.data_size * factor))
            if factor > 0:
                self.data_size += size_change
            else:
                self.data_size = max(1, self.data_size - size_change)

            # update data size for ancestors
            current_tree = self._parent_tree
            while current_tree:
                current_tree.data_size += size_change if factor > 0 else - size_change
                current_tree.data_size = max(1, current_tree.data_size)
                current_tree = current_tree._parent_tree


        # if not self._subtrees:
        #     size_change = math.ceil(abs(self.data_size * factor))
        #     self.data_size += size_change if factor > 0 else -size_change
        #     self.data_size = max(1, self.data_size)

    # def delete_self(self) -> bool:
    #     """Removes the current node from the visualization and
    #     returns whether the deletion was successful.
    #
    #     Only do this if this node has a parent tree.
    #
    #     Do not set self._parent_tree to None, because it might be used
    #     by the visualiser to go back to the parent folder.
    #     """
    #     # TODO: (Task 4) Complete the body of this method
    #     if self._parent_tree:
    #         new_subtrees = []
    #         for subtree in self._parent_tree._subtrees:
    #             if subtree != self:
    #                 new_subtrees.append(subtree)
    #         self._parent_tree._subtrees = new_subtrees
    #         return True
    #     else:
    #         return False
    def delete_self(self) -> bool:
        """Removes the current node from the visualization and
        returns whether the deletion was successful.

        Only do this if this node has a parent tree.

        Do not set self._parent_tree to None, because it might be used
        by the visualiser to go back to the parent folder.
        """
        if not self._parent_tree:
            return False

        def update_sizes(node, size_change):
            node.data_size -= size_change
            if node._parent_tree:
                update_sizes(node._parent_tree, size_change)

        def remove_from_parent():
            parent = self._parent_tree
            parent._subtrees = [subtree for subtree in parent._subtrees if subtree is not self]
            update_sizes(parent, self.data_size)

        remove_from_parent()
        return True

    # TODO: (Task 5) Write the methods expand, expand_all, collapse, and
    # TODO: collapse_all, and add the displayed-tree functionality to the
    # TODO: methods from Tasks 2 and 3
    def expand(self) -> None:
        """expand current subtree to display its subtrees"""
        if self._subtrees:
            self._expanded = True

    def expand_all(self) -> None:
        """recursively expand all subtrees"""
        self.expand()
        for subtree in self._subtrees:
            subtree.expand_all()

    def collapse(self) -> None:
        """collapses the current tree to hide all its subtrees"""
        if self._parent_tree:
            self._parent_tree._expanded = False

    def collapse_all(self) -> None:
        """Recursively collapse all current subtrees"""
        self.collapse()
        for subtree in self._subtrees:
            subtree.collapse_all()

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
        return ": "

    def get_suffix(self) -> str:
        """Return the string used at the end of the string representation of
        a path from the tree root to this tree.
        """
        #raise NotImplementedError
        return ""


class FileSystemTree(TMTree):
    """A tree representation of files and folders in a file system.

    The internal nodes represent folders, and the leaves represent regular
    files (e.g., PDF documents, movie files, Python source code files, etc.).

    The _name attribute stores the *name* of the folder or file, not its full
    path. E.g., store 'assignments', not '/Users/Diane/csc148/assignments'

    The data_size attribute for regular files is simply the size of the file,
    as reported by os.path.getsize.
    """
    # TAKE CARE OF IF FILE NOT FOUND CASES. CAN NOT CRASH

    def __init__(self, path: str) -> None:
        """Store the file tree structure contained in the given file or folder.

        Precondition: <path> is a valid path for this computer.
        """
        # Remember that you should recursively go through the file system
        # and create new FileSystemTree objects for each file and folder
        # encountered.
        #
        # Also remember to make good use of the superclass constructor!
        # TODO: (Task 1) Implement the initializer
        # start by calling the superclass into this one

        # set name of current node (root) based on given path
        name = os.path.basename(path)
        super().__init__(name, [], 0)
        self._parent_tree = None
        # check if path is in directory or not
        self._subtrees = []
        if not os.path.isdir(path):
            # super().__init__(name, [], 0)
            # then return data size attribute as size of given file
            self.data_size = os.path.getsize(path)
            # super().__init__(name, [], data_size)

        elif os.path.isdir(path):
            # self._parent_tree = None
            # super().__init__(name, [], 0)
            #self._subtrees = []
            # directory, so we create file system objects for each item recursively
            for subtree in os.listdir(path):
                subtree_path = os.path.join(path, subtree)
                subtree_final_path = FileSystemTree(subtree_path)
                # append final subtree path to current file system
                self._subtrees.append(subtree_final_path)
                # set parent tree for each subtree
                subtree_final_path._parent_tree = self
                self.data_size += subtree_final_path.data_size
                # now update the data size of this subtree
            #super().__init__(name, [], 0)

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


#if __name__ == '__main__':
#    import python_ta

#    python_ta.check_all(config={
#        'allowed-import-modules': [
#            'python_ta', 'typing', 'math', 'random', 'os', '__future__'
#        ]
#    })

"""Assignment 2: Modelling CS Education research paper data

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
This module contains a new class, PaperTree, which is used to model data on
publications in a particular area of Computer Science Education research.
This data is adapted from a dataset presented at SIGCSE 2019.
You can find the full dataset here: https://www.brettbecker.com/sigcse2019/

Although this data is very different from filesystem data, it is still
hierarchical. This means we are able to model it using a TMTree subclass,
and we can then run it through our treemap visualisation tool to get a nice
interactive graphical representation of this data.

Recommended steps:
1. Start by reviewing the provided dataset in cs1_papers.csv. You can assume
   that any data used to generate this tree has this format,
   i.e., a csv file with the same columns (same column names, same order).
   The categories are all in one column, separated by colons (':').
   However, you should not make assumptions about what the categories are, how
   many categories there are, the maximum number of categories a paper can have,
   or the number of lines in the file.

2. Read through all the docstrings in this file once. There is a lot to take in,
   so don't feel like you need to understand it all the first time.
   Draw some pictures!
   We have provided the headers of the initializer as well as of some helper
   functions we suggest you implement. Note that we will not test any
   private top-level functions, so you can choose not to implement these
   functions, and you can add others if you want to for your solution.
   For this task, we will be testing that you are building the correct tree,
   not that you are doing it in a particular way. We will access your class
   in the same way as in the client code in the visualizer.

3. Plan out what you'll need to do to implement the PaperTree initializer.
   In particular, think about how to use the boolean parameters to do different
   things in setting up the tree. You may also find it helpful to review the
   Python documentation about the csv module, which you are permitted and
   encouraged to use. You should have a good plan, including what your subtasks
   are, before you begin writing any code.

4. Write the code for the PaperTree initializer and any helper functions you
   want to use in your design. You should not make any changes to the public
   interface of this module, or of the PaperTree class, but you can add private
   attributes and helpers as needed.

5. Tidy and test your code, and try it with the visualizer client code. Make
   sure you have documented any new private attributes, and that PyTA passes
   on your code.
"""
import csv
from typing import List, Dict
from tm_trees import TMTree

# Filename for the dataset
DATA_FILE = 'cs1_papers.csv'


class PaperTree(TMTree):
    """A tree representation of Computer Science Education research paper data.

    === Private Attributes ===
    rect: Tuple[int, int, int, int]
    data_size: int
    _colour: Tuple[int, int, int]
    _name: str
    _subtrees: List[TMTree]
    _parent_tree: Optional[TMTree]
    _expanded: bool

    These should store information about this paper's <authors> and <doi>.

    === Inherited Attributes ===
    rect:
        The pygame rectangle representing this node in the treemap
        visualization.
    data_size:
        The size of the data represented by this tree.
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
    - All TMTree RIs are inherited.
    """
    # rect: Tuple[int, int, int, int]
    # data_size: int
    # _colour: Tuple[int, int, int]
    # _name: str
    # _subtrees: List[TMTree]
    # _parent_tree: Optional[TMTree]
    # _expanded: bool

    def __init__(self, name: str, subtrees: List[TMTree], authors: str = '',
                 doi: str = '', citations: int = 0, by_year: bool = True,
                 all_papers: bool = True) -> None:
        """Initialize a new PaperTree with the given <name> and <subtrees>,
        <authors> and <doi>, and with <citations> as the size of the data.

        If <all_papers> is True, then this tree is to be the root of the paper
        tree. In that case, load data about papers from DATA_FILE to build the
        tree.

        If <all_papers> is False, Do NOT load new data.

        <by_year> indicates whether or not the first level of subtrees should be
        the years, followed by each category, subcategory, and so on. If
        <by_year> is False, then the year in the dataset is simply ignored.
        """
        # inherit from super class
        TMTree.__init__(self, name, [], 0)

        # Initialize new private attributes
        self._authors = authors
        self._doi = doi
        self._citations = citations
        self._title = None
        # self._subtrees = []

        # If all_papers is True, load data from DATA_FILE
        if all_papers:
            # read from the given csv file
            papers_list = []
            with open('cs1_papers.csv', newline='') as csvfile:
                reader = csv.reader(csvfile)
                # move to next line to skip headers in the file
                next(reader)
                for row in reader:
                    papers_list.append(row)

            data_dict = _load_papers_to_dict(by_year, papers_list)
            self._subtrees = _build_tree_from_dict(data_dict, papers_list, self)
            # print("Final data size: ", self.data_size)
            # self._subtrees = _build_tree_from_dict(data_dict)
            # If no subtrees were built, set data_size to citations
            # if not self._subtrees:
            #     self.data_size = self._citations
            # else:
            #     # Recursively calculate data_size
        if all_papers is False:
            return

    def get_separator(self) -> str:
        """Return the string used to separate names in the string
        representation of a path from the tree root to this tree.
        """
        return ": "

    def get_suffix(self) -> str:
        """Return the string used at the end of the string representation of
        a path from the tree root to this tree.
        """
        # raise NotImplementedError
        return ""

    def update_parent_tree(self, parent_tree: TMTree) -> None:
        self._parent_tree = parent_tree

    def update_name(self, name: str) -> None:
        self._name = name

    def update_subtrees(self, subtrees: List[TMTree]) -> None:
        self._subtrees = subtrees

    def update_author(self, authors: str) -> None:
        self._authors = authors

    def update_title(self, title: str) -> None:
        self._title = title

    def update_doi(self, doi: str) -> None:
        self._doi = doi

    def update_citations(self, citations: int) -> None:
        self._citations = citations

    @property
    def subtrees(self) -> list[TMTree]:
        """subtrees"""
        return self._subtrees


def _load_papers_to_dict(by_year: bool, papers_list: List) -> Dict:
    """Return a nested dictionary of the data read from the papers dataset file.

    If <by_year>, then use years as the roots of the subtrees of the root of
    the whole tree. Otherwise, ignore years and use categories only.
    """
    papers_dict = {}
    current_dict = {}
    # read from the given csv file
    # if by_year:
    for csv_index in range(len(papers_list)):
        year = papers_list[csv_index][2]
        # year = reader[row[2]]
        category = papers_list[csv_index][3]
        # doi = papers_list[csv_index][4]
        # citations = papers_list[csv_index][5]
        # author_name = papers_list[csv_index][0]
        # title = papers_list[csv_index][1]
        sub_category_list = []
        if by_year is True:
            sub_category_list.append(year)
        for substring in category.split(':'):
            sub_category_list.append(substring.strip())
        #     # remove

        # print(sub_category_list)

        current_dict = papers_dict
        for key in sub_category_list:
            # print(key)

            if current_dict.get(key) is not None:
                # print('key found so doing nothing')
                current_dict = current_dict.get(key)
                # print(current_dict)

            else:
                # print('key not found so adding new dict')
                current_dict[key] = {}
                current_dict = current_dict[key]
        # current_dict.setdefault(csv_index, papers_list[csv_index])
        current_dict.setdefault(csv_index)
    # print(papers_dict)
    return papers_dict


def _build_tree_from_dict(nested_dict: Dict, papers_list: List,
                          parent_tree: PaperTree) -> List[PaperTree]:
    """Return a list of trees from the nested dictionary <nested_dict>.
    """
    trees = []

    for key, value in nested_dict.items():
        # Create a PaperTree for each key in the nested dictionary
        paper_tree = PaperTree(name=key, subtrees=[], all_papers=False)
        # paper_tree.update_private_attributes()
        # paper_tree._parent_tree = parent_tree
        paper_tree.update_parent_tree(parent_tree)
        # print("parent tree is: ", paper_tree._parent_tree)
        # print("Processing key:", key, ',', "Value:", value)
        # Recursively build subtrees if the value is a dictionary
        # checks if the input is a dictionary value, means it is a subcategory
        if isinstance(value, dict):
            # print("Recursing...", key)
            paper_tree.update_name(key)
            # print("_name attribute: ", paper_tree._name)

            child_subtree = (_build_tree_from_dict
                             (value, papers_list, paper_tree))
            paper_tree.update_subtrees(child_subtree)
            # paper_tree.data_size += child_subtree
            parent_tree.data_size += paper_tree.data_size
            # key = int(key)
            # full_row = papers_list[key_int_val]
            # Set data_size to sum of subtrees' data_size
            # paper_tree.data_size = full_row[5]
            # Fix implementation of method below
        else:
            # If value is None, set data_size to 0
            if value is None:
                paper_tree.data_size = 0
                # print("This is the row number, leaf node: ", key)
                # print(papers_list[key])
                # TODO: CHECK NAME AND TITLE
                paper_tree.update_name(papers_list[key][1])
                paper_tree.update_author(papers_list[key][0])
                paper_tree.update_title(papers_list[key][1])
                paper_tree.update_doi(papers_list[key][4])
                paper_tree.update_citations(papers_list[key][5])
                # paper_tree._name = papers_list[key][1]
                # print("_name attribute: ", paper_tree._name)
                # paper_tree._authors = papers_list[key][0]
                # paper_tree._title = papers_list[key][1]
                # paper_tree._doi = papers_list[key][4]
                # paper_tree._citations = papers_list[key][5]
                paper_tree.data_size = int(paper_tree._citations)
                parent_tree.data_size += paper_tree.data_size

                # print("paper tree data size is: ", paper_tree.data_size)
                # print("parent tree data size is: ", parent_tree.data_size)
                # paper_tree._title = papers_list[key][1]
                # print(paper_tree._authors)
        trees.append(paper_tree)
    # print(trees)
    return trees


if __name__ == '__main__':
    import python_ta
    python_ta.check_all(config={
        'allowed-import-modules': ['python_ta', 'typing', 'csv', 'tm_trees'],
        'allowed-io': ['_load_papers_to_dict'],
        'max-args': 8
    })

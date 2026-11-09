# File Visualiser — Interactive Treemap Visualization
  
**Language:** Python  
**Technologies:** Python, Pygame, CSV Processing, Object-Oriented Programming

## Project Overview

This project explores hierarchical data structures through an interactive treemap visualization system.

It models both file system directories and computer science education research publications using tree-based data structures. Hierarchical information is represented visually through nested rectangular regions, allowing users to explore relationships between data elements.

## Key Features

- **File System Visualization:** Represents directories and files as hierarchical trees, with rectangle sizes corresponding to file sizes.
- **Treemap Rendering:** Converts tree structures into rectangular regions for graphical display.
- **Interactive Navigation:** Supports expanding and collapsing tree nodes.
- **Tree Manipulation:** Implements operations for resizing, moving, and deleting nodes.
- **Research Publication Visualization:** Processes CSV datasets of computer science education research papers and organizes them into hierarchical categories.
- **Graphical Interface:** Uses Pygame to render and interact with treemap representations.

## Technical Implementation

### Tree Data Structures

The `TMTree` class defines the shared interface for hierarchical data representation, including parent-child relationships, node sizes, and visualization properties.

The implementation uses recursive tree operations to maintain structural relationships and calculate rectangular layouts.

### File System Representation

The `FileSystemTree` subclass models directory structures, using recursive traversal to represent nested folders and files.

### Research Publication Data

The `PaperTree` subclass processes CSV datasets containing publication metadata and organizes papers into hierarchical categories.

This demonstrates how the same abstract data structure can represent different kinds of hierarchical information.

### Interactive Visualization

The `treemap_visualiser.py` module uses Pygame to display tree structures and respond to user interactions.

## Testing

The repository includes sample tests, additional test cases, and development files for evaluating tree operations and visualization behaviour.

Testing code uses assertions and the Hypothesis property-based testing library.

## Skills Demonstrated

- Recursive algorithms
- Tree data structures and traversal
- Object-oriented programming and inheritance
- Abstract classes and polymorphism
- Hierarchical data modelling
- CSV parsing and data organization
- Graphical visualization using Pygame
- Unit and property-based testing

## Project Files

- `tm_trees.py` — Tree abstraction and file system representation
- `papers.py` — Hierarchical modelling of research publication data
- `treemap_visualiser.py` — Interactive graphical interface
- `a2_sample_test.py` — Sample and additional test cases
- `cs1_papers.csv` and `cs2_papers.csv` — Research publication datasets

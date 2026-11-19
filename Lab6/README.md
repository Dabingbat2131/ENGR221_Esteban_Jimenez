# Lab 6

Esteban Jimenez Sierra, ENGR 221

Engineering Faculty Roster. Reads the faculty list into a dictionary, builds a tree of School of Engineering, then the 4 programs, then the professors, and draws it with pygame. You can type a professor's last name in the box and hit Enter to see their name, title, and office.

## Files

* engr_faculty.py: main file. I wrote add_prof() and build_structure()
* tree_node.py: the TreeNode class. I wrote add_child, remove_child, is_leaf, depth, height, and find
* faculty_visualizer.py: draws the tree and handles the text box. I wrote the lookup in show_info()
* professor.py: Professor class (given)
* preferences.py: constants (given)
* faculty_list.xlsx: the faculty info
* headshots/: the professor pictures
* tests/treenode_tests.py: tests for tree_node.py
* answers.txt: my answers for Part 2, Part 3, and Part 4

## How to run

Need pygame, pandas, and openpyxl first:

```
pip install pygame-ce pandas openpyxl
```

Then from the Lab6 folder run:

```
python engr_faculty.py
```

To run the tests:

```
py -m pytest -v .\tests\treenode_tests.py
```

Note: Zhang is in the spreadsheet twice (Electrical and Computer). Since the dictionary uses last name as the key, the second one overwrites the first, so Zhang only shows up under Computer.

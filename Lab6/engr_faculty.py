"""
Author: Esteban Jimenez Sierra
Date: 11/19/2026
Builds the Engineering faculty roster. Reads the faculty Excel file into
a dictionary (last name -> Professor), builds a general tree of
School -> Programs -> Faculty, and shows it with FacultyVisualizer.
"""

import pandas as pd

from professor import Professor
from faculty_visualizer import FacultyVisualizer
from tree_node import TreeNode
from preferences import Preferences

class ENGR_Faculty:
    def __init__(self):
        
        # Dictionary containing the faculty nodes
        # Keys are last names, values are Professors
        self.faculty_dict = self.import_faculty()

        # Tree representing the Engineering faculty
        self.program_structure = self.build_structure()

        # Visualize the faculty tree
        self.visualizer = FacultyVisualizer(
            self.program_structure, self.faculty_dict)

        
    def import_faculty(self):
        """ Reads the Excel file containing the faculty member information
            and adds them to the faculty dictionary """
        
        # The dictionary to store the faculty
        faculty_dict = {}

        # Read the Excel file into a pandas data frame
        df = pd.read_excel(Preferences.FACULTY_FILE)

        # Add each row of the data frame (professor) to the dictionary
        df.apply((lambda x: self.add_prof(x, faculty_dict)), axis=1)

        return faculty_dict


    def add_prof(self, prof, faculty_dict) -> None:
        """ Makes a Professor object from one row of the data frame and
            adds it to faculty_dict using the professor's last name as the key.
            If two profs have the same last name, the second one overwrites
            the first (that happens with Zhang) """
        # Build the Professor from the row's columns
        new_prof = Professor(prof["FirstName"], prof["LastName"],
                             prof["Rank"], prof["Program"], prof["Office"])
        # Key is the last name, value is the Professor object
        faculty_dict[new_prof.last_name] = new_prof


    def build_structure(self) -> TreeNode:
        """ Builds the faculty tree and returns the root.
            Root is the School of Engineering, its kids are the 4 programs,
            and each program's kids are the professors in that program.
            Faculty nodes store their Professor object as data so the
            headshots show up """

        # We are all under the School of Engineering
        root = TreeNode("School of Engineering", TreeNode.NodeType.SCHOOL)
        
        # Create a node for each SoE program
        # Keep track of each program node so profs can find their program fast
        program_nodes = {}
        for program in Professor.Program:
            program_node = TreeNode(program.value, TreeNode.NodeType.PROGAM)
            root.add_child(program_node)
            program_nodes[program] = program_node

        # Hook each professor up under their program
        for last_name, prof in self.faculty_dict.items():
            prof_node = TreeNode(last_name, TreeNode.NodeType.FACULTY, prof)
            program_nodes[prof.program].add_child(prof_node)

        return root


    def visualize_faculty(self):
        """ Build and show the tree visualizing the faculty """
        self.visualizer.run()
        

if __name__ == '__main__':
    f = ENGR_Faculty()
    f.visualize_faculty()
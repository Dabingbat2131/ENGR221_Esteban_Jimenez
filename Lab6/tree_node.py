"""
Author: Esteban Jimenez Sierra
Date: 11/19/2026
Defines a TreeNode, one spot in a general tree. Each node has a name,
a type (School, Program, or Faculty), optional data, a parent, and a
list of children. Has methods to add/remove kids, check if it's a leaf,
get depth and height, and find a node by name.
"""

from enum import Enum


class TreeNode:
    def __init__(self, name, node_type, data=None):
        self.name = name
        self.node_type = node_type
        self.data = data
        self.parent = None
        self.children = []


    def add_child(self, child) -> None:
        """ Adds the given node as a child of this node and sets
            the child's parent to this node """
        # Put the kid in this node's children list
        self.children.append(child)
        # Now the kid knows who its parent is
        child.parent = self


    def remove_child(self, child) -> None:
        """ Removes the given node from this node's children if it's
            there. If it's not a child, nothing happens """
        if child in self.children:
            self.children.remove(child)
            # The kid doesn't have a parent anymore
            child.parent = None


    def is_leaf(self) -> bool:
        """ Returns True if this node has no children, False if it does """
        # No kids means it's a leaf
        return len(self.children) == 0


    def depth(self) -> int:
        """ Returns how many steps (edges) this node is down from the root.
            The root has depth 0 """
        # Base case: the root has no parent so it's at depth 0
        if self.parent is None:
            return 0
        # Recursive case: 1 more than my parent's depth
        return 1 + self.parent.depth()


    def height(self) -> int:
        """ Returns how many steps (edges) it is from this node down to
            its farthest leaf. A leaf has height 0 """
        # Base case: a leaf has nothing under it
        if self.is_leaf():
            return 0
        # Recursive case: 1 more than my tallest kid's height
        return 1 + max(child.height() for child in self.children)


    def find(self, name):
        """ Searches this node and everything under it for a node with
            the given name. Returns that TreeNode, or None if it's not found.
            Checks the node first, then each kid (preorder / depth first) """
        # Check if this node is the one we want
        if self.name == name:
            return self
        # If not, search each kid and its whole subtree
        for child in self.children:
            found = child.find(name)
            if found is not None:
                return found
        # Searched everything under here and didn't find it
        return None


    def print_tree(self, indent=0):
        """ Prints the tree with indentation. """
        print("    " * indent + str(self))

        for child in self.children:
            child.print_tree(indent + 1)


    def __str__(self):
        """ Returns the node's name when it gets printed.
            (Starter code said self.last_name, but TreeNode doesn't have
            that, so I changed it to self.name) """
        return self.name
    

    class NodeType(Enum):
        SCHOOL = "School"
        PROGAM = "Program"
        FACULTY = "Faculty"

        @classmethod
        def init_from_str(cls, node_type):
            return cls[node_type.strip().upper()]

if __name__ == "__main__":
    root = TreeNode("Engineering", TreeNode.NodeType.SCHOOL)

    comp_e = TreeNode("CompE", TreeNode.NodeType.PROGAM)
    root.add_child(comp_e)

    ee = TreeNode("EE", TreeNode.NodeType.PROGAM)
    root.add_child(ee)

    kubota = TreeNode("Kubota", TreeNode.NodeType.FACULTY)
    comp_e.add_child(kubota)

    qin = TreeNode("Qin", TreeNode.NodeType.FACULTY)
    comp_e.add_child(qin)

    root.print_tree()

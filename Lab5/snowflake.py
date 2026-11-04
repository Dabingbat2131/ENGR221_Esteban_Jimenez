"""
Author: Esteban Jimenez Sierra
Date: 11/04/2026
Draws a Koch snowflake with turtle two ways: recursively and with a
stack (no recursion). Also compares the time and memory each way uses.
"""

import turtle
import time 
from memory_profiler import memory_usage

class KochSnowflake:
    def __init__(self, init_length=500, init_depth=3):
        # Initialize the turtle
        self.t = None  

        # Length of one edge at 0 depth
        self.init_length = init_length  
        # Number of "layers" to draw
        self.init_depth = init_depth    
    

    def init_turtle(self):
        """ Initialize the turtle and move it to the 
            appropriate location on the screen """
        
        t = turtle.Turtle() # Initialize the turtle
        t.speed(8) # Increase the turtle's speed
        # Move the turtle to the upper left corner
        t.teleport(-200, -200)
        self.t = t


    ######################
    # Draw curve methods #
    ######################

    def draw_curve_recursive(self):
        """ The 'entry point' into the recursive curve method """
        self.draw_curve_recursive_helper(self.init_length, self.init_depth)


    def draw_curve_recursive_helper(self, length, depth):
        """ Recursively draw one side of the snowflake. At depth 0 it
            draws a straight line. Otherwise it splits the side into 4
            smaller curves (1/3 the length, 1 less depth) with turns
            in between so the middle part bumps outward. """

        # Raise an error if depth is negative
        if depth < 0:
            raise ValueError("Depth cannot be negative")

        # Base case
        elif depth == 0:
            self.t.forward(length)

        # Recursive case
        else:
            new_length = length / 3
            # First third
            self.draw_curve_recursive_helper(new_length, depth - 1)
            # Turn out for the bump
            self.t.right(60)
            self.draw_curve_recursive_helper(new_length, depth - 1)
            # Turn back down from the tip of the bump
            self.t.left(120)
            self.draw_curve_recursive_helper(new_length, depth - 1)
            # Straighten back out
            self.t.right(60)
            # Last third
            self.draw_curve_recursive_helper(new_length, depth - 1)


    def draw_curve_stack(self):
        """ Draw one side of the snowflake without recursion. Uses a
            stack of commands: "add_curve" (draw a line or break it into
            smaller curves), "left", and "right" (turn the turtle).
            Commands get pushed in reverse so they pop in the right order. """
        
        # The stack starts with one job: draw the full side
        commands = [("add_curve", self.init_length, self.init_depth)]

        # Keep going until there are no commands left
        while commands:
            # Take the top command off (last in, first out)
            command = commands.pop()

            # Curve command: either draw it or break it down
            if command[0] == "add_curve":
                # Unpack the length and depth from the tuple
                _, length, depth = command

                if depth < 0:
                    raise ValueError("Depth cannot be negative")

                # Base case, just draw the line
                elif depth == 0:
                    self.t.forward(length)

                # Break the curve into 4 smaller ones with turns between.
                # Pushed backwards since the stack is last in first out,
                # so they pop as: curve, right 60, curve, left 120,
                # curve, right 60, curve
                else:
                    new_length = length / 3
                    commands.append(("add_curve", new_length, depth - 1))
                    commands.append(("right", 60))
                    commands.append(("add_curve", new_length, depth - 1))
                    commands.append(("left", 120))
                    commands.append(("add_curve", new_length, depth - 1))
                    commands.append(("right", 60))
                    commands.append(("add_curve", new_length, depth - 1))

            # Turn commands: just turn the turtle by the saved angle
            elif command[0] == "left":
                self.t.left(command[1])

            elif command[0] == "right":
                self.t.right(command[1])


    ##########################
    # Draw snowflake methods #
    ##########################

    def draw_snowflake_recursive(self):
        """ Draw the three edges of the Koch snowflake using the 
            recursive curve method """

        self.init_turtle()

        for _ in range(3):
            self.draw_curve_recursive()
            self.t.left(120)
            
        turtle.clearscreen()


    def draw_snowflake_stack(self):
        """ Draw the three edges of the Koch snowflake using the 
            non-recursive curve method """

        self.init_turtle()

        for _ in range(3):
            self.draw_curve_stack()
            self.t.left(120)

        turtle.clearscreen()


    #########################@#
    # Compare the approaches! #
    ##########################@

    def compare_snowflake(self):
        """ Compare how much time and memory the recursive and non-recursive 
            implementations of drawing the Koch Snowflake used """
        
        rec_time, rec_mem = self.get_time_and_mem(self.draw_snowflake_recursive)
        nonrec_time, nonrec_mem = self.get_time_and_mem(self.draw_snowflake_stack)

        print(f"Recursive memory usage: {rec_mem} MB")
        print(f"Non-recursive memory usage: {nonrec_mem} MB")
        print()
        print(f"Recursive time taken: {rec_time:.5f} s")
        print(f"Non-recursive time taken: {nonrec_time:.5f} s")
        

    def get_time_and_mem(self, func):
        """ Find the time and memory used by the given function """

        # Start the timer
        time_start = time.perf_counter()
        # Run the function and find the memory used
        mem_usage = memory_usage((func, ), include_children=True, multiprocess=True)
        # End the timer
        time_end = time.perf_counter()

        # Find the total time taken
        time_taken = time_end - time_start 
        # Find the total memory used
        mem_used = max(mem_usage) - min(mem_usage)

        return time_taken, mem_used


if __name__ == "__main__":
    s = KochSnowflake(500, 6)
    s.compare_snowflake()

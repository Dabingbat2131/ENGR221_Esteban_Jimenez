# Lab 5

Esteban Jimenez Sierra, ENGR 221

Draws a Koch snowflake with turtle. One way uses recursion and the other uses a stack, then it compares how much time and memory each one uses.

## Files

* snowflake.py: the snowflake code. I wrote draw_curve_recursive_helper and draw_curve_stack
* answers.txt: my answers for Part 1 and Part 4
* pseudocode.txt: my pseudocode for Part 2 and Part 3

## How to run

Need memory_profiler first:

```
pip install memory_profiler
```

Then run:

```
python snowflake.py
```

Right now it runs compare_snowflake() at depth 3. To just draw one, change the last lines in snowflake.py to `s.draw_snowflake_recursive()` or `s.draw_snowflake_stack()`. Change the second number in `KochSnowflake(500, 3)` to change the depth.

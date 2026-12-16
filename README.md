# Advent of Code 2026 solutions
Solutions written for Advent of Code 2026. More information can be found at https://adventofcode.com/2026.

To run, retrieve input from `https://adventofcode.com/2026/day/<day>/input` and save as `input/input<day>.txt` (0-filled).

# Summary
Here is a brief explanation of each problem and the solution I wrote.
## Day 1
### Part 1
Problem: Find the 3 most common numbers in the list.

Solution: Use the `most_common()` method from `collections.Counter`.
### Part 2
Problem: Find the 3 least common numbers in the list.

Solution: Get the list of numbers sorted by frequency using `most_common()` and get the last 3.
## Day 2
### Part 1
Problem: Given the infinite sequence given by repeating the string `roygbv` and an instruction string made from the letters `r,o,y,g,b,v`, start at the first `r` in the infinite string.
For each character in the instruction string, move right until you're at the corresponding letter. Find the total distance that you move.

Solution: Precalculate the distance traveled when transitioning between any two letters. Then, sum the distances for each pair of letters.

### Part 2
Problem: Reorder the instruction string to maximize the distance traveled.

Solution: It's always optimal to repeat letters. So sort the instruction string using `roygbv` as the ordering. You don't actually have to perform this sort, you can just use counting sort.

## Day 3
### Part 1
Problem: Given a grid of trees and empty cells, count the number of grid-aligned squares with trees at all four corners.

Solution: Get the set of all tree locations. For each pair of trees in each row, find the points that would define a square where the row points are the bottom side of the square. See if there are trees at those points.

### Part 2
Problem: The squares no longer have to be grid aligned.

Solution: For each pair of points, calculate the other two points by rotating the vector between the points. This will overcount by 4x, so divide by 4.

## Day 4
### Part 1
Problem: Given a list of strings with wildcards, find the length of the shortest repeated substring that the string could represent.

Solution: Try each substring length, `k`, starting with 1. Initialize the substring as `k` wildcards. If the `i`th character of the string is not a wildcard, the substring must have that character at position `i%k`.
If such a substring is possible, then return `k`.

### Part 2
Problem: Given a long string with wildcards, solve the same problem.

Solution: Same solution. Binary search doesn't work, since the solution space is non-monotonic.

## Day 5
### Part 1
Problem: Given a set of operations over integer values, count the how many numbers you can reach using at most 3 operations, starting with initial value `0`.

Solution: Depth-first search, adding each number to a set. Return the length of the set.

### Part 2
Problem: Count how many numbers you can reach with unlimited operations but never exceeding value `9999`.

Solution: Initialize a stack with just `0`. While the stack is non-empty, pop a number off and try applying each operation.
Each time an unseen number is reached, add it to the stack and mark it seen. Return the length of the set.

## Day 6
### Part 1
Problem: Given a set of `n` points as an adjacency list of a square grid, find the point at the center of the grid.

Solution: Find the corners, then find the point that is `sqrt(n)-1` distance away from 3 corners. That must be the center.

### Part 2
Problem: Given 3 known points and that the grid is evenly spaced, find the location of the point labeled `2026`.

Solution: Walk from a corner to find an edge. BFS from the edge to build a grid orientation. Try every rotation/reflection combination until the known points have correct relative distances from each other.
Now we can determine the position of `2026`.

## Day 7
### Part 1
Problem: Given a set of linear relations of 2D positions of named points, find the location named `SHOVEL`. Relations are one of three forms: A is at x,y, A is +/-x,+/-y from B, or B is between A and C.

Solution: It is enough to determine `SHOVEL` by topologically sorting.

### Part 2
Problem: Find location `X`.

Solution: Write a linear equation for each relation. Use linear algebra to solve for `X`.

## Day 8
### Part 1
Problem: Given a seed, produce a string through the following infinite, iterative process: On step `n`, copy the `n` letters starting from position `n`, reverse it, and append to the end of the string.
Find the `k`-length substring starting at position `m`.

Solution: It's small enough to perform the string building process and get the substring directly.

### Part 2
Problem: Increase the starting index by 100 trillion.

Solution: For each index, find the character it refers to recursively. Use math to find where the character was copied from. Repeat until inside the seed.

## Day 9
### Part 1
Problem: Given a grid of obstructions, empty cells, straight pipes, and 90 degree elbow pipes, use the fact that every empty cell must contain a pipe and that all pipes connect with each other correctly to
deduce as many missing pipes as possible.

Solution: There are 2 types of deductions. 1. Only 2 adjacent cells could point into the cell. 2. 2 adjacent cells must point into the cell. Either case forces a specific shape into the cell.
Repeated search for deductions until no more deductions can be made.

### Part 2
Problem: The pipes must form a single continuous loop. Deduce every pipe.

Solution: Use recursive backtracking to try to place pipes, maintaining an undo stack. Track the endpoints of each contiguous series of pipes, merging as necessary.

## Day 10
### Part 1
Problem: Given a set of mazes each with a robot and an endpoint, find the minimum number of moves to move each robot to their respective endpoints.

Solution: BFS from each robot to the end.

### Part 2
Problem: The robots all follow the same instructions simultaneously, doing nothing if they hit a wall. Find the minimum number of moves.

Solution: A* using the max minimal distance to the end of all robots as the heuristic function.

# Day 11
### Part 1
Problem: Given a list of instructions for changing an integer register value with conditionals, find the output when the input is `2026`.

Solution: Simulate the instructions.

### Part 2
Problem: Count the number of inputs that map to the output value `2026`.

Solution: Maintain a list of intervals that will produce `2026` starting from the last instruction. Sum up the total sizes of the intervals.

## Day 12
Problem: Given a set of maps as grids of IDs, recursively expand each grid by replacing each ID with its corresponding map. Repeat 8 times then expand each ID to its corresponding binary maze.
Find the shortest path from the left side of the grid to the right.

Solution: Recognize that the input are specially designed such that each map can only connect at the midpoint. This lets you determine the cost to cross each map by using the costs of the previous maps.

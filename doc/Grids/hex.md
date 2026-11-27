# Regular hexagonal grid

## Contents

1. Grid specifications
2. Creating a maze
3. Graphics

## 1. Grid specifications

### 1.1 Cell structure

```
         _4                 1 - down            4 - up
       5╱  ╲3               2 - foward-down     5 - backward-up
       6╲__╱2               3 - foward-up       6 - backward-down
          1
```
The cell has six edges: 1-down (south), 2-forward down (30 degrees south of east), 3-forward up (30 degrees north of east) , 4-up (north), 5-backward up (30 degrees north of west), and 6-backward down (30 degrees south of west).  The directional labels are:

1. DN
2. FD
3. FU
4. UP
5. BU
6. BD

These hexagonal cells are defined in module *mazes.Grids.hex* as class *HexCell*.

### 1.2 Grid structure

```
         __    __    __                           Cells (y, x)
        /  \__/  \__/  \     _____ 3     bottom: (1,2),  (1,8),  (1,14)...
        \__/  \__/  \__/                 middle:     (2,5),  (2,11), ...
        /  \__/  \__/  \     _____ 1        top: (3,2),  (3,8),  (3,15)...
        \__/  \__/  \__/
          2     8    14                  y-3x ≡ 5 (mod 6)
```

The cell coordinates are given as the cells center.  Each edge has length 2 so the vertical distance from a horizontal edge (1 or 4) to the center is √3.  The rows align along the horizontal edges and along the centers of the hexagonal cells.  Cells centered in the odd-numbered rows are centered in grid columns 2, 8, 14, and so on, *i.e.* column `j ≡ 2 (mod 6)`.  In the even-numbered rows, the centers are in columns 5, 11, 17, and so on: `j ≡ 2 (mod 6)`.

Although the results aren't very pretty, note that the grid can be displayed using the ASCII slash, backslash, and underscore characters.  We can improve results if we use the unicode box drawing characters '╱' and '╲' in place of the slash and backslash:

```
         __    __    __                           Cells (y, x)
        ╱  ╲__╱  ╲__╱  ╲     _____ 3     bottom: (1,2),  (1,8),  (1,14)...
        ╲__╱  ╲__╱  ╲__╱                 middle:     (2,5),  (2,11), ...
        ╱  ╲__╱  ╲__╱  ╲     _____ 1        top: (3,2),  (3,8),  (3,15)...
        ╲__╱  ╲__╱  ╲__╱
          2     8    14                  y-3x ≡ 5 (mod 6)
```

Hexagonal grids of this sort are defined in module *mazes.Grids.hex* as class *HexGrid*.

### 1.3 An Example

First we create a grid, nominally 5 rows by 8 columns.  But instead of 40 cells, we get 80 cells.  In effect, we get two interlocking 5x8 lattices:
```
    maze4c$ python
    Python 3.10.12
    >>> from mazes.Grids.hex import HexGrid
    >>> grid = HexGrid(5, 8)
    >>> print(grid)
        __    __    __    __    __    __    __    __
     __╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
```
There is a definite column structure, but the rows in one lattice are vertically shifted relative to the other lattice.  The result is a somewhat rectangular honeycomb. The cells are indexed using the Cartesian coordinates of the centers of the cells.  But to insure that the indices are integers, the axes are scaled differently -- the y scale is in multiples of √3.

To help with navigating the grid, there are two special methods, *HexGrid.rowstat* and *HexGrid.colstat*:
```
    >>> grid.rowstat(0,0)
    (2, 44, 1, 8, 6)
```
Method *rowstat* returns values x1, x2, y, m, dx, where x1 and x2 are the x-coordinates of the first and last cells in the row, y is the y-coordinate for the row, m is the number of cells, and dx is the horizontal separation.  The inputs are a row number and a parity.  The row number runs from 0 through m-1 and the parity is 0 for rows of hexagons in the even columns -- the columns that extend a bit lower -- and 1 for rows covering the odd columns.

Let's label the corner cells in the even lattice:

```
    >>> grid[2,1].label="SW"
    >>> grid[44,1].label="SE"
    >>> grid.rowstat(4,0)
    (2, 44, 9, 8, 6)
    >>> grid[2,9].label="NW"
    >>> grid[44,9].label="NE"
    >>> print(grid)
        __    __    __    __    __    __    __    __
     __╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱NW╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱NE╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱SW╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱SE╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
```
Now the corner cells in the odd lattice:
```
    >>> grid.rowstat(0,1)
    (5, 47, 2, 8, 6)
    >>> grid[5,2].label = "C1"
    >>> grid[47,2].label = "C2"
    >>> grid.rowstat(4,1)
    (5, 47, 10, 8, 6)
    >>> grid[47,10].label = "C3"
    >>> grid[5,10].label = "C4"
    >>> print(grid)
        __    __    __    __    __    __    __    __
     __╱C4╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱C3╲
    ╱NW╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱NE╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
    ╲__╱C1╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱C2╲
    ╱SW╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱SE╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
```
The column statistics methods is similar:
```
    >>> grid.colstat(0,0)
    (2, 1, 9, 5, 2)
    >>> grid.colstat(0,1)
    (5, 2, 10, 5, 2)
```
The first argument is the column number, and the second is the column parity.  The results are the x-coordinate of the column; y1 and y2, the bottom and top cells; n, the number of cells; and dy, the vertical separation.  Note, for example, that C1 is centered at (5,2), while NW is centered at (2,9).

Now let's wrap this grid in a maze object:
```
>>> from mazes.maze import Maze
>>> maze = Maze(grid)
```

The separation values are dx=6 and dy=2.  Let's pick a cell that's in the middle of the even lattice.  Starting in the cell SW at (2,1), we move two cells to the right and two up in the even lattice, *i.e.* ignoring the intervening odd cells:

*  x = 2 + 2dx = 2 + 24 = 26
*  y = 1 + 2dy = 1 + 4 = 5

We'll give the cell at (26,5) the label A:
```
    >>> grid[26,5].label = "A"
    >>> print(grid)
        __    __    __    __    __    __    __    __
     __╱C4╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱C3╲
    ╱NW╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱NE╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱A ╲__╱  ╲__╱  ╲__╱  ╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
    ╲__╱C1╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱C2╲
    ╱SW╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱SE╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
```

Now let's look at its neighborhood working counterclockwise:
```
    >>> A = grid[26,5]
    >>> B = A.down
    >>> A == B.up
    True
    >>> B.label == "B"
    False
    >>> B.label = "B"
    >>> C = A.forward_down
    >>> A == C.backward_up
    True
    >>> C.label = "C"
    >>> D = A.forward_up
    >>> A == D.backward_down
    True
    >>> D.label = "D"
    >>> E = A.up
    >>> A == E.down
    True
    >>> E.label = "E"
    >>> F = A.backward_up
    >>> A == F.forward_down
    True
    >>> F.label = "F"
    >>> G = A.backward_down
    >>> A == G.forward_up
    True
    >>> G.label = "G"
    >>> print(grid)
        __    __    __    __    __    __    __    __
     __╱C4╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱C3╲
    ╱NW╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱NE╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱E ╲__╱  ╲__╱  ╲__╱  ╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱F ╲__╱D ╲__╱  ╲__╱  ╲__╱  ╲
    ╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱A ╲__╱  ╲__╱  ╲__╱  ╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱G ╲__╱C ╲__╱  ╲__╱  ╲__╱  ╲
    ╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱B ╲__╱  ╲__╱  ╲__╱  ╲__╱
    ╲__╱C1╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱C2╲
    ╱SW╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱SE╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
```
And let's look at their coordinates:
```
    >>> print(f"A{A.index}, B{B.index}, C{C.index}, D{D.index},",
    ...       f"E{E.index}, F{F.index}, G{G.index}")
    A(26, 5), B(26, 3), C(29, 4), D(29, 6), E(26, 7), F(23, 6), G(23, 4)
```
To go from A to B, we go down a distance of 2: B=(26,5-2)=(26,3).

To go from A to C, we go forward 3 units (half the separation between columns of the same type and down 1 unit (half the vertical separation in a single column): C=(26+3,5-1)=(29,4).

### 1.4 Directional labels

Module *HexCell* defines the following directional labels:

```python
    DN, FD, FU, UP, BU, BD = ("down", "fwd-down", "fwd-up",
                              "up", "bkwd-up", "bkwd-dn")
```

In addition, there are the six properties (*HexCell.down*, *HexCell.forward\_down*, *etc.)* that were used in the example above.  There are also directional setter methods which are intended for use in configuration by the *HexCell* class and by classes that use *HexCell* as a base.

## 2. Maze creation

Any of the general algorithms can be used to create a hexagonal maze.  Algorithms that are specific to other grid types (like class *OblongGrid*) will, in general, fail to work.

For our first example, we will use Wilson's algorithm.
```
    maze4c$ python
    Python 3.10.12
    >>> from mazes.Grids.hex import HexGrid
    >>> from mazes.maze import Maze
    >>> from mazes.Algorithms.wilson import Wilson
    >>> maze = Maze(HexGrid(8,10))
    >>> print(Wilson.on(maze))
              Circuit-Eliminated Random Walk (Wilson) (statistics)
                                visits       80
                                 cells      160
                              passages      159
                     paths constructed       80
                         cells visited      578
                              circuits      120
                        markers placed      378
                       markers removed      219
                         starting cell  (38, 5)
    >>> print(maze)
        __    __    __    __    __    __    __    __    __    __
     __╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱   __╱  ╲  ╱  ╲     ╲  ╱   __╱   __   ╲  ╱  ╲  ╱  ╲__      ╱
    ╲  ╱  ╲  ╱     ╱  ╲__    __╱   __   ╲__╱     ╱   __   ╲  ╱  ╲
    ╱  ╲  ╱  ╲__╱   __   ╲__╱  ╲__╱  ╲     ╲__╱  ╲  ╱  ╲  ╱  ╲__╱
    ╲__    __╱   __╱  ╲__╱   __╱  ╲__   ╲__╱   __   ╲  ╱   __╱  ╲
    ╱  ╲__    __    __╱   __   ╲  ╱   __   ╲  ╱  ╲  ╱  ╲__╱   __╱
    ╲__    __   ╲__   ╲  ╱  ╲__    __╱  ╲      __╱  ╲__   ╲     ╲
    ╱        ╲__   ╲      __   ╲__╱   __╱  ╲__╱  ╲__    __   ╲__╱
    ╲__╱  ╲__╱  ╲  ╱  ╲__╱  ╲__╱     ╱  ╲__   ╲      __╱   __   ╲
    ╱  ╲__      ╱  ╲  ╱   __   ╲__╱         __╱  ╲     ╲__╱  ╲__╱
    ╲  ╱  ╲  ╱  ╲__╱  ╲__╱  ╲__   ╲__╱  ╲__╱  ╲__╱  ╲__   ╲  ╱  ╲
    ╱  ╲__   ╲  ╱  ╲  ╱     ╱   __   ╲__╱   __   ╲  ╱     ╱     ╱
    ╲     ╲__╱  ╲__   ╲__╱  ╲__   ╲__╱  ╲     ╲  ╱  ╲__╱   __╱  ╲
    ╱  ╲__    __   ╲__    __╱   __      ╱  ╲__╱   __╱  ╲  ╱  ╲__╱
    ╲     ╲     ╲  ╱  ╲      __   ╲__╱  ╲     ╲__╱  ╲__         ╲
    ╱  ╲__╱  ╲__╱   __╱  ╲__   ╲__   ╲__╱  ╲__╱   __    __╱  ╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
```
We can of course use a number of other algorithms, including the growing tree algorithms, Kruskal, and Aldous/Broder.  The simple binary tree algorithm won't work -- I don't know whether it is easily adapted.  Inwinder can probably be adapted to this grid.  Here is depth-first search:
```
    >>> from mazes.Algorithms.dfs_better import DFS
    >>> maze = Maze(HexGrid(8,10))
    >>> print(DFS.on(maze))
              Depth-first Search (DFS) (statistics)
                                visits      319
                            start cell  (20, 1)
                   maximum stack depth      103
                                 cells      160
                              passages      159
    >>> print(maze)
        __    __    __    __    __    __    __    __    __    __
     __╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱   __    __    __      ╱  ╲     ╲__    __╱   __    __   ╲  ╱
    ╲  ╱  ╲__╱  ╲__╱  ╲__╱  ╲     ╲__   ╲__   ╲__   ╲__   ╲__   ╲
    ╱  ╲     ╲__    __╱  ╲  ╱  ╲__╱   __╱  ╲__   ╲  ╱   __╱   __╱
    ╲     ╲__   ╲__    __   ╲  ╱  ╲__    __   ╲__   ╲  ╱   __╱  ╲
    ╱  ╲__╱  ╲__   ╲__   ╲__╱  ╲  ╱  ╲__╱  ╲__   ╲  ╱  ╲__╱     ╱
    ╲__   ╲     ╲__   ╲__    __╱   __      ╱   __╱  ╲__    __╱  ╲
    ╱  ╲  ╱  ╲  ╱  ╲__   ╲__╱   __╱  ╲__╱  ╲__   ╲  ╱  ╲__╱  ╲  ╱
    ╲  ╱   __╱   __╱   __╱  ╲__╱  ╲     ╲__    __╱  ╲  ╱   __   ╲
    ╱   __╱  ╲__╱   __╱   __      ╱  ╲__   ╲__   ╲__   ╲  ╱  ╲  ╱
    ╲  ╱  ╲      __╱  ╲  ╱  ╲__╱   __╱   __╱   __╱  ╲__╱  ╲  ╱  ╲
    ╱  ╲     ╲__╱   __   ╲     ╲__╱  ╲  ╱  ╲__   ╲      __╱   __╱
    ╲__╱  ╲__╱   __╱  ╲__╱  ╲__    __╱  ╲__    __╱  ╲__╱  ╲  ╱  ╲
    ╱   __╱  ╲__      ╱   __╱  ╲__╱  ╲__   ╲__    __╱   __╱  ╲  ╱
    ╲      __   ╲__╱   __╱   __      ╱   __╱  ╲__╱   __╱   __╱  ╲
    ╱  ╲__   ╲__    __╱   __╱   __╱   __╱   __    __    __    __╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
```
Reasonable mazes can be produced in a command-line shell, as illustrated above.  In the next section, we look at producing an image of a hexagonal maze using the spider graphics module based on *matplotlib*.

## 3. Graphics

We will take this in steps.  The first step is to create the maze.

### 3.1 Create the grid

First we create the grid and embed it in a *Maze* object.  The Python code is straightforward:

```
    maze4c$ python
    Python 3.10.12
    >>> from mazes.Grids.hex import HexGrid
    >>> from mazes.maze import Maze
    >>> maze = Maze(HexGrid(8, 10))
```

In our graphic, we will color one of the cells.  The cell in the lower left has index (2, 1).  In review, since it is in a column which drops to the lowest point in the figure, it is an "even" cell.  Cells in the columns which reach the highest points are odd cells.  To work out the index, use the *rowstat* or the *colstat* method.

```
    >>> maze.grid.colstat(0, 0)
    (2, 1, 15, 8, 2)
```
Column zero of even cells has x coordinate 2 and y coordinates ranging from 1 to 15 in steps of 2.  There are 8 cells in the column.

Alternatively, using *rowstat*:
```
>>> maze.grid.rowstat(0, 0)
(2, 56, 1, 10, 6)
```
Row zero of even cells has y coordinate 1 and x coordinates ranging from 2 to 56 in steps of 6.  There are 10 cells in this even row.

Let's label our chosen cell:
```
>>> cell1 = maze.grid[2, 1]
>>> cell1.label = "X"
```

### 3.2 Carve the maze

We have an empty grid embedded in a maze oject.  So we need to carve some passages.  For this, we'll use the Simplified Prim algorithm starting on the selected cell.  We display the maze on the console for comparison.

```
    >>> from mazes.Algorithms.simplified_Prim import NotPrim
    >>> print(NotPrim.on(maze, start_cell=cell1))
              Simplified "Prim" (statistics)
                                visits      319
                            start cell  (2, 1)
                   maximum list length       37
                                 cells      160
                              passages      159
    >>> print(maze)
        __    __    __    __    __    __    __    __    __    __
     __╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲
    ╱   __╱  ╲  ╱  ╲  ╱  ╲__    __    __    __    __    __   ╲  ╱
    ╲  ╱   __╱   __╱  ╲  ╱   __╱  ╲__╱  ╲__╱  ╲__   ╲__   ╲__╱  ╲
    ╱   __╱  ╲  ╱   __╱  ╲  ╱  ╲  ╱   __╱   __   ╲__   ╲__╱   __╱
    ╲  ╱   __╱  ╲  ╱  ╲  ╱  ╲  ╱   __╱   __   ╲__╱  ╲__    __╱  ╲
    ╱   __╱  ╲  ╱   __╱  ╲  ╱  ╲           ╲__    __╱  ╲__    __╱
    ╲      __╱   __    __╱  ╲  ╱  ╲__╱  ╲__╱  ╲__    __   ╲__   ╲
    ╱  ╲__╱  ╲     ╲__╱   __    __   ╲__    __   ╲__   ╲__╱  ╲__╱
    ╲  ╱  ╲__   ╲__╱     ╱  ╲__╱  ╲     ╲__   ╲__   ╲__   ╲  ╱  ╲
    ╱  ╲  ╱  ╲  ╱  ╲  ╱         __╱  ╲__╱  ╲__╱  ╲__╱  ╲__   ╲  ╱
    ╲      __╱   __   ╲__╱  ╲     ╲      __    __    __   ╲__   ╲
    ╱  ╲__╱   __╱  ╲__╱  ╲  ╱  ╲  ╱  ╲__╱  ╲__╱  ╲__╱  ╲__   ╲  ╱
    ╲  ╱  ╲  ╱   __╱   __╱  ╲__╱  ╲__╱   __            ╱  ╲__╱  ╲
    ╱  ╲      __   ╲  ╱  ╲__╱         __   ╲__╱  ╲__╱   __╱  ╲  ╱
    ╲  ╱  ╲  ╱  ╲__╱   __   ╲__╱  ╲__   ╲__╱  ╲  ╱  ╲__╱   __╱  ╲
    ╱X  __╱   __    __╱   __╱   __   ╲__    __╱   __    __   ╲__╱
    ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱  ╲__╱
```

### 3.3 Draw the maze

We need to import the drawing class:

```
    >>> from mazes.Graphics.hex import Apis
```
This takes a second or two to initialize the underlying *matplotlib* package.

We need to create an instance, and we should give the drawing a title.
```
    >>> honeybee = Apis(maze)
    >>> honeybee.title("Simplified Prim on a honeycomb")
```

Since we are coloring a cell, we need to supply a fill color array -- a dictionary which maps cells to colors. The *fillcolors* array is optional.  The default for the *setup* method is no fills.

```
>>> fills = {cell1:"lightblue"}
>>> honeybee.setup(fillcolors=fills)
```

Next we draw the maze:
```
>>> honeybee.draw_maze()
```

### 3.4 Render the maze

At this point, the dawing is just bits in computer memory -- zeros and ones.  We need to put it in a more human form.  If we want to save it to a file, we can either do it using the save tool, or we can save it programmatically.  To save it programmatically, we use the *save_image* method before(!) we render the image using the *show* method:

```
>>> honeybee.save_image("gallery/hex/ex1_sprim.png")
>>> honeybee.show()
```

Here is the result:

![Simplified Prim on a hexagonal grid](ex1_sprim.jpg)


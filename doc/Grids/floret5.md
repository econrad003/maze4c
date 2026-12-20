# The Floret Pentagonal Grid

## Contents

1. The floret pentagonal tiling
2. Floret pentagonal mazes

* References

## 1. The floret pentagonal tiling

The floret pentagonal tiling (or the 6-fold pentille tiling) is a tiling of the plane by semiregular pentagonal petals arranged in florets consisting of six petals.  The petals consist of two long sides forming a 60° angle opposite three short sides forming three 120° angles.  Each of the short sides is one half the length of a long side.  A typical arrangement of florets is illustrated in Figure 1.1. A typical floret, with one petal outlined in black, is illustrated in Figure 1.2.

<div align="center">
  <img src="floret5_tiles.png" alt="a partial 6-fold pentille tiling"><p>
  <b>Figure 1.1.</b> a floret pentagonal tiling.
</div>

<div align="center">
  <img src="floret5_florets.jpg" alt="a single floret with petals" width="300"><p>
  <b>Figure 1.2.</b> a single floret, with one petal outlined in black.
</div>

The petals in a floret are labelled here, clockwise from the top, as "U" (for up), "FL" for forward left, "FR" for forward right, "D" for down, "BL" for backward left and "BR" for backward right.  (The positive *x*-axis is forward; the positive *y*-axis is up; and left is counterclockwise.)

<div align="center">
  <img src="floret5_petal.jpg" alt="a single petal (up configuration)" width="300"><p>
  <b>Figure 1.3.</b> a single "up" petal, with vertices labelled.<p>
Regardless of the petal's orientation, vertices are labelled <i>counterclockwise</i> from <i>the center of the floret</i>.
</div>

Starting from the center of a floret and working counterclockwise, the five vertices in a single petal are labelled *A* through *E* and numbered accordingly.  The edges are labelled counterclockwise: *AB*, *BC*, *CD*, *DE* and *EA* and also numbered accordingly.  Vertex and edge numbers are modulo 5 starting with 0, so vertex *A* is vertex number 0, 5, -5, 10, 10, and so on; similarly edge *AB* is edge number 0, 5, -5, 10, 10, *ad nauseam*.  The labelling is summarized by the illustration in Figure 1.3.

Note that petals *U* and *FR* are neighbors, with edge *AB* of petal *U* coinciding with edge *EA* of petal *FR*.  The long edges of each petal in a floret coincide with long edges of the two neighboring petals in the floret.  Short edges of a petal can only coincide with short edges of petals in some other floret.

## 2. Floret pentagonal mazes

As implemented here, the floret pentagonal grid is designed to work with the starfish graphics driver.  The grids are parallelogram array of florets, arranged in rows and columns, much like an ordinary rectangular grid of square cells.  But the similarity ends there.  The cells are petals in the florets.

Maze algorithms that depend only on grid connectivity are permissible for carving the mazes.  For the time being, there are no algorithms that are special to these grids.  We give one example using Wilson's algorithm to carve the maze.

### 2.1 Grid creation

To create the grid, we import the appropriate grid object, along with class Maze:
```
    $ python
    Python 3.10.12
    >>> from mazes.Grids.floret5 import Floret5Grid
    >>> from mazes.maze import Maze
    >>> maze = Maze(Floret5Grid(5, 8))
```
Our grid is a carpets consisting of forty florets arranaged in five rows and eight columns. There are 240 cells in the grid, six cells per floret.  The  florets have horizontal and vertical symmetry, but when placed one to one, the symmetry breaks -- the rows of florets in the carpet have a slight upward incline and the columns are oriented upward and to the left.  (Review Figure 1.1 for details.)

### 2.2 Maze creation

We cannot use an algorithm like the simple binary tree algorithm or sidewinder or Eller's algorithm.  But we can use general algorithms like Wilson, Aldous/Broder, Kruskal, or a growing tree algorithm.  Our choice here is Wilson:

```
    >>> from mazes.Algorithms.wilson import Wilson
    >>> print(Wilson.on(maze))
          Circuit-Eliminated Random Walk (Wilson) (statistics)
                            visits       95
                             cells      240
                          passages      239
                 paths constructed       95
                     cells visited     1809
                          circuits      554
                    markers placed     1160
                   markers removed      921
                     starting cell  ((4, 2), 'BL')
```
Note the index of the starting cell: (4,2),'BL').  This is the backward left petal in the floret positioned in row 4, column 2.

### 2.3 Displaying the maze

As noted above, the implementation of class Floret5Grid (and specifically of class Petal5 for the cells) was designed with the Starfish driver in mind.  (The starfish driver was specifically designed for the Kepler5 grid class.)
```
    >>> from mazes.Graphics.starfish import Starfish
    >>> starfish = Starfish(maze)
```

Before drawing the maze, we need to run setup.  All the arguments for *Starfish.setup()* are optional, but we will color the starting cell.
```
    >>> start = maze.grid[((4, 2), 'BL')]
    >>> type(start)
    <class 'mazes.Grids.floret5.Petal5'>
    >>> fills = {start : 'skyblue'}
```

Here is the usage help for *Starfish.setup()*:
```
    >>> help(starfish.setup)
    Help on method setup in module mazes.Graphics.starfish:
        setup(color='black', aspect='equal', display_axes=False,
              fillcolors=None, **kwargs)
        method of mazes.Graphics.starfish.Starfish instance
            setup for the plot
```

We can set up the graphics, add a title, and sketch the maze:
```
    >>> starfish.setup(fillcolors=fills)
    >>> starfish.title('5x8x6 Floret Pentagonal Grid/Wilson')
    >>> starfish.draw_maze()
```

We need to render the the graphics:
```
>>> starfish.fig.tight_layout()
>>> starfish.show()
```
We can resize the graphic window and save it to an image file.  The final result is displayed in Figure 2.1.

<div align="center">
  <img src="floret5_maze.png" alt="a floret pentagonal maze"><p>
  <b>Figure 2.1.</b> A 5×8 floret pentagonal maze (6 petals per floret).<p>
The maze was carved using Wilson's algorithm. Carving started in the sky blue petal.
</div>

## References

[1] "6-fold pentille tiling", in the article "Snub trihexagonal tiling", in *Wikipedia*. 27 November 2026. Web. Accessed 20 December 2026.

*  [https://en.wikipedia.org/wiki/Snub_trihexagonal_tiling](https://en.wikipedia.org/wiki/Snub_trihexagonal_tiling)

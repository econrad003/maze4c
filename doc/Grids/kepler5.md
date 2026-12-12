# The "Kepler5" Grid

## Contents

1. Introduction
2. Schematic
3. Test mazes
4. How to make the mazes

*  References

## 1. Introduction

Although tilings of the plane are known from antiquity, the first recorded systematic treatment of the subject is apparently from Johannes Kepler in
his 1619 book *Harmonices Mundi*.[^Tilings].  (Kepler is best known for working out the fact that the orbit of a planet about the sun is an ellipse.  Kepler's work on planetary orbits leads directly to Isaac Newton's theory of gravitation.)

A basic fact about plane tilings is that the only tilings of the plane by copies of a single regular convex polygon are by an equilateral triangle, a square, or a regular hexagon.  Weakening that constraint gives rise to more general tilings.  For example, if we remove the requirement of regularity, we can use a rectangle or a parallelogram, or even (with some restrictions on angles) a trapezoid as the basic tile type.

Another way to expand the list of tilings is to allow more than one tile type.  For example, with two tile types, we can tile the plane with a regular octagon by filling the gaps with with a square.  This particular tiling is the basis for an upsilon grid.

Tilings may be periodic -- the tiling is unchanged under a particular translation.  For example, consider the tiling of the grid by squares that underlies the basic rectangular grid:

```
        +---+---+---+---+
        |   |   |   |   |
        +---+---+---+---+
        |   |   |   |   |     Figure 1.1. A 4x4 rectangular grid
        +---+---+---+---+
        |   |   |   |   |     To turn this into a tiling, add squares
        +---+---+---+---+     horizontally and vertically (edge to edge)
        |   |   |   |   |     to fill the plane.
        +---+---+---+---+
```
If we shift this basic tiling by 1 unit horizontally or 1 unit vertically, we end up with the same tiling.  Any integer-linear combination of these two basic translations preserves the tiling.  So the tiling has two fundamental periods: T₁=(1,0) and T₂=(0,1) are fundamental periods.  (If m and n are integers, an integer-linear combination is mT₁+nT₂=(m,n) -- a shift of (m,n) -- m units horizontally and n units vertically also preserves the tiling.)

Other symmetries also preserve the tiling.  For example, reflecting the tiling through any of the lines that extends an edge or a diagonal for a tile will preserve the tiling.

(There are also tilings which are not periodic.  But I digress...)

One of the tilings that Kepler investigated involved a regular pentagon, a corresponding pentagram, and a corresponding decagon.  What he found was that it doesn't quite work.  But, he found that by allowing some of the decagons to slightly overlap, he could make it work.[^Stewart2026]

## 2. A schematic

**Disclaimer:** *This is a work in process.* The Python code is complicated and needs to be parameterized and reorganized.

In the schematic that follows, the basic tiles are found in three of the four corners.  (The square tile in the lower right is just a test tile and is not used in the grid.)  The orange triangle marks in each tile edge 0 -- the edges are numbered counterclockwise.  For example in the square on the lower left, the edges are 0: northeast, 1: northwest, 2: southwest and 3: southeast.

<div align="center">
<img src="kepler5_schematic.png" alt="Kepler Grid Schematic">
<p>
<b>Figure 2.1</b> A schematic for the grid.
<br>(Turtle Graphics)
</div>

The actual tiles are the regular pentagon (upper right) with 5 edges, the regular decagon (upper left, first tile) with 10 edges, the truncated decagon (upper left, second tile) also with 10 edges, and the regular pentagram or five-point star (lower left) with 10 edges.  For the truncated decagon, we never use both edge 9 and edge 0.  For the pentagram, we only use even-numbered edges 0, 2, 4, 6 and 8.

The grid (center) radiates from a central star. Each of the six stars (yellow) in the grid has five neighboring pentagons.

The five regular decagons that orbit the central star are each surrounded by ten pentagons.  We could also extending the grid by surrounding each of the five outer regular decagons by ten pentagons -- currently only 3 each are in place.

Also on the outer boundary are 10 truncated decagons.  These come in facing pairs -- edge 9 of the clockwise element joins with edge 0 of the counterclockwise element to lock the pair in place.  We could surround each pair by 14 pentagons -- 7 each are currently in place; note that just one of these 7 pentagons shares an edge with each element of the paired truncated decagons.  (In the *Harmonices Mundae*, Kepler envisioned the pair as two regular decagons that overlap.)

Note that the overall result suggests a regular pentagon with sides joining the centers of the outer regular decagons and passing through the centers of the joined truncated decagons. If we reflect the image through one of these virtual sides, we get a some sense of how we might extend this to obtain an actual tiling of the plane.  (There are some details and a few additional kinks to work out.  *Caveat emptor!*)

If we ignore the difficulties, we can simply treat this as a variation on a polar grid.  (Topologically it's *not* a polar grid -- there's a difference between *mathematics* and *metaphor*.)

The schematic can be created using the *tests.kepler5\_1* module  This module can be run in a command-line console using *python -m*, but it is really intended for use in Python IDLE.  A lot of diagnostic output is displayed; the primary purpose is for debugging the grid.

## 3. Test mazes

### 3.1 Simple check with turtle graphics

Module *tests.kepler5_2* produces sample mazes using turtle graphics and Wilson's algorithm.  As with the schematic module *tests.kepler5_1*, its primary purpose is diagnostic.  It can also be run in a command-line console (using *python -m*) or in IDLE -- it is designed for the latter.

<div align="center">
<img src="kepler5_quicktest.png" alt="Kepler Maze with blue carpet">
<p>
<b>Figure 3.1</b> Kepler5 maze using Wilson's Algorithm.
<br>(Turtle Graphics, blue carpet)
</div>

The stars are highlighted in yellow. All cells are outlined in black.  Passages are drawn in red and in blue.  Red indicates a one-way passage, while blue indicates a round trip or two-way passage.  If any red passages remain, then the grid is defective as Wilson's algorithm produces undirected passages.

Here is some typical console output from an IDLE run --but not the run which created the maze above:
```
    Created a system about star=S0
    91 cells
          Circuit-Eliminated Random Walk (Wilson) (statistics)
                            visits       41
                             cells       91
                          passages       90
                 paths constructed       41
                     cells visited      317
                          circuits       68
                    markers placed      208
                   markers removed      118
                     starting cell  P40
    90 passages

    Check:
       1. all edges should be blue, no red edges
       2. there should be 90 passages
    Running in IDLE...
```

Cells are indexed using a string which consists of an alphabetic prefix which indicates the class of cell and a number which indicates the order in which it was created.  The prefixes are:

| Cell Class       | Prefix | Notes                           |
| :--------------: | :----- | :------------------------------ |
| Pentagram        | S      | a regular five-pointed star     |
| Pentagon         | P      | a regular pentagon (five sides) |
| Decagon          | D      | a regular decagon (ten sides)   |
| TruncatedDecagon | TD     | an enneagon (nine sides)        |

Enneagons are more commonly known as nonagons.  ("Ennea-" is from Greek while "nona-" is from Latin.  The stem "-gon-" is from Greek.  Language purists and other pedants prefer "enneagon", but normal folk are happy with "nonagon".) The truncated decagon is regular decagon with the first vertex removed.  The regularity is broken by a long side where the last and second vertex have been joined by a line segment.

In the sample display, we see that the grid was created around the first star, indexed as "*S0*".  Wilson's algorithm for the run started in the forty-first pentagon in the grid, indexed as "*P40*".

### 3.2 Deeper check with matplotlib graphics

The check above insures that the grid is topologically correct, but does not insure that the geometry is completely correct.  In particular, the labelling of the grid edges might not coincide with the geometric placement of nodes.  In addition to sketching the maze using a driver based on *matplotlib*, the tst module *tests.kepler5_3* checks that indexing of grid edges is actually consistent with the geometry.  If an error is made, diagnostic messages abound.

Here is an actual run:
```
    $ python -m tests.kepler5_3
    Created a system about star=S0
    91 cells
    checking grid...
    checking complete. errors=0
          Circuit-Eliminated Random Walk (Wilson) (statistics)
                            visits       46
                             cells       91
                          passages       90
                 paths constructed       46
                     cells visited      368
                          circuits       91
                    markers placed      231
                   markers removed      141
                     starting cell  P29
```
Here is the graphic -- the "red carpet" was added to highlight the edges:

<div align="center">
<img src="kepler5_deepcheck.png" alt="Kepler Maze with red carpet">
<p>
<b>Figure 3.2</b> Kepler5 maze using Wilson's Algorithm.
<br>(MatPlotLib Graphics, red carpet)
</div>

The graphics driver produced the maze, without the added red carpet.  Command were added to put down the red carpet.  Note that the placement of carpet is consistent with the doorways that mark the passages.  The carpet provides visual confirmation that the grid edges are labelled in a manner that is consistent with both the geometry and the topology.

## 4. How to make the mazes

Here is a step-by-step guide to producing the a maze on the grid, as well as some hints for creating your own variations.

We start as usual in a Python session:
```
    $ python
    Python 3.10.12
```

### 4.1 Create the grid

To create the grid, we import the classes, create an empty grid (of the appropriate type), and then we populate the grid:
```
    1a) >>> from mazes.Grids.kepler5 import *
    1b) >>> grid = Kepler5Grid()
        >>> len(grid)
        0
    1c) >>> sun = grid.build_grid(0, 0, 0)
        >>> len(grid)
        91
```

Let's take a moment to see what has happened here.

Although Step (1b) creates the grid, it does not place any cells in the grid. (We displayed the number of cells after both steps (1b) and (1c).)  Step (1c) populates the grid with 91 cells, including a cell which we have named "sun".  It is a pentagram -- class Pentagram is one of several classes included in the import step (1a).

```
        >> help(grid.build_grid)
        Help on method build_grid in module mazes.Grids.kepler5:

        build_grid(h, k, theta0) -> mazes.Grids.kepler5.Pentagram
            method of mazes.Grids.kepler5.Kepler5Grid instance
        build a system with all ten orbits

        Returns the central star.
```
The arguments *h* and *k* give the location (h,k) of "sun" in Cartesian 2-space.  The argument *theta0* gives the initial rotation θ₀ (in radians) about location (h,k).  We've set the center of our "miniverse" at (0,0) with rotation θ₀=0.

And before continuing, let's look at the "sun" more closely.  (But don't look directly at the sun!  It's hard on the eyes.)

```
        >>> sun.__class__.__name__
        'Pentagram'
        >>> sun.index
        'S0'
```
Its index is "S0" -- "S" for star and 0 tells us that it was the first star that was created.  Let's briefly investigate the geometry:
```
        >>> sun.O                       # center
        (0, 0)
        >>> sun.n                       # number of nodes (inner pentagon)
        5
        >>> sun.r, sun.a, sun.H         # radius, apothem, triangle height
        (10.514622242382671, 8.506508083520398, 19.02113032590307)
        >>> sun.node(0)                 # a vertex on the inner pentagob
        (10.514622242382671, 0.0)
        >>> sun.P(0)                    # a star point vertex
        (22.270327288232135, 16.180339887498945)
        >>> from math import sqrt       # to compute a square root
        >>> sqrt(22.27**2 + 16.18**2)   # Euclidean distance from center
        27.527173846946223
        >>> 8.51 + 19.02                # d=a+H from center to point
        27.53
```
The vertices of the inner pentagon are node(0) through node(4).  The points of the star form triangles on the star's inner pentagon.  *H* is the is the distance from a side forming the base to the corresponding point of the star.  The apothem *a* is the distance from center to side (*i.e.* center to midpoint), while the radius *r* is the distance from center to a vertex of the inner pentagon.  The distance from center to point is *a+h* or, in this case about 27.53 units. The star has 5 inner vertices and 5 points for a total of 10 vertices.

There are five more stars in the grid, for example:
```
        >>> grid["S1"].__class__.__name__
        'Pentagram'
```
The "sun" has five neighboring pentagons:
```
        >>> print(tuple(way for way in sun.ways)) 
        (9, 1, 3, 5, 7)
        >>> sun[9].__class__.__name__
        'Pentagon'
        >>> sun[9].index
        'P0'
```
There are two additional cell types: class *Decagon* and class *TruncatedDecagon* -- these were also included in the import from module *mazes.Grids.kepler5*.  But enough of this!  Let's proceed to the next steps.

### 4.2 Create the maze

To create the maze, we need to wrap the grid in a maze object, and we need to run a suitable maze algorithm.  We will of course need to import the *Maze* class and the appropriate *Algorithm* subclass:
```
    2a) >>> from mazes.maze import Maze
    2b) >>> maze = Maze(grid)
    2c) >>> from mazes.Algorithms.hunt_kill import HuntKill
    2d) >>> print(HuntKill.on(maze))
          Hunt and Kill (statistics)
                            visits       90
                             cells       91
                          passages       90
                              hunt       12
                              kill       78
                     starting cell  P32
```
Steps (2a) and (2c) are the imports.  Step (2b) is the wrapper.  For the algorithm, we chose hunt and kill; step (2d) carves the maze and displays the carving statistics.

### 4.3 Render the graphics

This is not a maze that we can easily display in a command line console, so we need a graphics driver:
```
    3a) >>> from mazes.Graphics.starfish import Starfish
    3b) >>> starfish = Starfish(maze)
```
There are a few parameters that we can play with.  For example, we might override the default star color ("yellow") or we might color cells individually, for example, to create a distance coloring.  If the defaults are acceptable, we run *setup* with no options:
```
    3c) >>> starfish.setup()
```
It's good practice to give your maze a title:
```
    3d) >>> starfish.title("Kepler5 Grid - Hunt and Kill")
```
And we need to draw the maze:
```
    3e) >>> starfish.draw_maze()
```
The matplotlib variables *plt*, *fig*, and *ax* can be accessed in the driver.  We can clean up the layout using the fig variable:
```
    3f) >>> starfish.fig.tight_layout()
```
We are now ready to display the graphic:
```
    3g) >>> starfish.show()
```
Here is our saved result:

<div align="center">
<img src="kepler5_starfish.png" alt="Kepler Maze / Hunt and Kill">
<p>
<b>Figure 4.3</b>Kepler5 maze using the Hunt and Kill Algorithm.
<br>(MatPlotLib Graphics)
</div>

### 4.4 Creating a distance coloring map

Assuming that we have at least done all the numbered steps up through and including (3a) above, and assuming that we haven't polluted or corrupted our maze, we can create a distance coloring.  We need to import some additional tools:

```
    4a) >>> from mazes.tools.distance_map import DistanceColoring
    4b) >>> from matplotlib.colors import to_rgb
```

We set up a zero color for the starting cell, a hot color for cells that are close to start and a cold color for cells that are far away:
```
    4c1) >>> hot = to_rgb("crimson")
    4c2) >>> cold = to_rgb("skyblue")
    4c3) >>> zero = to_rgb("goldenrod")
```

We use the distance coloring tool (which uses Dijkstra's algorithm) to set up the color gradients:
```
    4d) >>> coloring = DistanceColoring(maze, hot, cold, zero)
        Dijkstra: starting at P44
        diameter: pass 1 skipped
        diameter: pass 2
        diameter: start at P51, farthest at G8
        The results may mislead if the maze is not a tree.
        diameter=44
```

Since hunt and kill produces a spanning tree, we're fine so far.  We can extract the RGB gradients:
```
    4e) >>> fill = coloring.gradients
```

Now we draw the maze using steps (3b) through (3g) above with one key difference -- we need to pass the gradients into setup.  (We should also supply a reasonable title.)
```
    4f) >>> starfish = Starfish(maze)
 *  4g) >>> starfish.setup(fillcolors=fill)
 *  4h) >>> starfish.title("Kepler5 Grid - Hunt and Kill - Distance")
    4i) >>> starfish.draw_maze()
    4j) >>> starfish.fig.tight_layout()
    4k) >>> starfish.show()
```

<div align="center">
<img src="kepler5_distance.png" alt="Kepler Maze / Hunt and Kill / Distance">
<p>
<b>Figure 4.3</b> Kepler5 distance maze using the Hunt and Kill Algorithm. <br>(MatPlotLib Graphics)
</div>


## References

[^Tilings]: "Euclidean tilings by convex regular polygons" in *Wikipedia*. 6 June 2026. Web. Accessed 10 December 2026.

[^Stewart2026]: Ian Stewart.  Reaching for the Extreme.  Princeton (2026). Book, page 39.
# Delta (or Triangular) Cells and Grids

## Contents

1. Specifications
2. Maze creation
3. Demo module (script)

## 1. Specifications

## 1.1 Delta Cells

Class: *DeltaCell*<br>
Module: *mazes.Grids.delta*

The delta cell is an equilateral triangle with vertices A, B and C.  In the usual northward orientation, side AB is parallel to the x axis and vertex C is √3 units above (in the y direction) the midpoint of side AB.  Each side has length 2.  To avoid irrationalities, the y-axis is rescaled √3:2.

If the cell is oriented in some other compass direction (south, east, or west), side AB directed accordingly and vertex C is place in the given direction,  units distant from the midpoint of AB.  In all four orientations, the labels A, B and C are assigned in a counterclockwise direction. 

In this implementation, the index (x, y) is the midpoint of the altitude from AB to C.  For a northward cell, if A is (0,0), then B is (2,0), C is (1,2) and the cell index is (1,1).  The following diagram illustrates this configuration:

                C
                +           + 2     ↑ 
               ╱|╲          |       |
              ╱ + ╲         + 1     | √3
             ╱  |  ╲        |       |
          A +---+---+ B     + 0     ↓
            0   1   2

The neighbors of any cell are oppositely oriented.  For example, the northward cell above can have up to three southward neighbors.  The counterclockwise orientation of vertices and the location of the C vertex makes the edge pairing quite simple: AB to BA, BC to CB, and AC to CA.  Thus the direction labels are simply "AB", "BC", and "AC".  The following diagram illustrates a fit along the side BC:

               C b      a
                +---+---+       Legend:
               ╱ ╲     /            N, S - cell orientation
              ╱ N ╲ S /             A, B, C - vertices (northward cell)
             ╱     ╲ /              a, b, c - vertices (southward cell)
            +---+---+
            A      B c      Note: BC pairs with cb to form a grid edge.

## 1.2 Delta Grids

Class: *DeltaGrid*<br>
Module: *mazes.Grids.delta*

In our implementation we support the following shapes (or arrangements of cells):

    triangle            - an equilateral triangle
    trapezoid           - a trapezoid with 60° interior angles at the base
    parallelogram       - a parallelogram with 60° and 120° interior angles
    hexagon             - a regular hexagon

The regular hexagon is basically two trapezoids glued together along the longer base.

A hook has been included for creation of additional shapes.

The grids can be displayed on the console with certain limitations.  First, the console display only supports northward and southward oriented cells.  East and west orientation can only be handled using the graphics driver.  Second, some configurations other than the above four configurations will not display properly on the console.

## 1.3 Examples

The module *mazes.Grids.delta* contains a built-in demonstration to show examples of the various shapes:

```
    maze4c$ python -m mazes.Grids.delta
    Grid types
```

The first two examples returned are equilateral triangles with side 6 -- three cells have edges along the base. The first points northward and the second southward.
```
    configure: shape='triangle':
        	9 cells, 9.0 edges
           +
          ╱ ╲
         +---+
        ╱ ╲ ╱ ╲
       +---+---+
      ╱ ╲ ╱ ╲ ╱ ╲
     +---+---+---+
        	ok!
    configure: shape='triangle':
        9 cells, 9.0 edges
     +---+---+---+
      ╲ ╱ ╲ ╱ ╲ ╱
       +---+---+
        ╲ ╱ ╲ ╱
         +---+
          ╲ ╱
           +
        	ok!
```
The first was created as *grid=DeltaGrid(1,3)*, 1 indicating a triangle and 3 being half the length of a side (or the number of cells *along* each side.  For the second: *grid=DeltaGrid(1,3,direction="s")*.

The next two examples are trapezoids with a base of 5 cells and height of 3 cells, one northward, and the other southward. They were created using the statements:

*   *grid=DeltaGrid(2,5,3)*
*   *grid=DeltaGrid(2,5,3,direction="s")*

```
    configure: shape='trapezoid':
        	21 cells, 25.0 edges
           +---+---+
          ╱ ╲ ╱ ╲ ╱ ╲
         +---+---+---+
        ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲
       +---+---+---+---+
      ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲
     +---+---+---+---+---+
        	ok!
    configure: shape='trapezoid':
        	21 cells, 25.0 edges
     +---+---+---+---+---+
      ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱
       +---+---+---+---+
        ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱
         +---+---+---+
          ╲ ╱ ╲ ╱ ╲ ╱
           +---+---+
        	ok!
```

Next are two parallelograms with base and height of 3 cells each:

*   *grid=DeltaGrid(3,3,3)*
*   *grid=DeltaGrid(3,3,3, direction="s")*

```
    configure: shape='parallelogram':
        	18 cells, 21.0 edges
       +---+---+---+
        ╲ ╱ ╲ ╱ ╲ ╱ ╲
         +---+---+---+
          ╲ ╱ ╲ ╱ ╲ ╱ ╲
           +---+---+---+
            ╲ ╱ ╲ ╱ ╲ ╱ ╲
             +---+---+---+
        	ok!
    configure: shape='parallelogram':
        	18 cells, 21.0 edges
                 +---+---+---+
                ╱ ╲ ╱ ╲ ╱ ╲ ╱
               +---+---+---+
              ╱ ╲ ╱ ╲ ╱ ╲ ╱
             +---+---+---+
            ╱ ╲ ╱ ╲ ╱ ╲ ╱
           +---+---+---+
        	ok!
```

Last are two regular hexagons.  They have north/south symmetry so there is no reason to create a southward versiom.  The first is small with a base of just 2 cells.  The second has a base of four cells:

*   *grid=DeltaGrid(4,2)*
*   *grid=DeltaGrid(4,4)*

```
    configure: shape='hexagon':
        	24 cells, 30.0 edges
           +---+---+
          ╱ ╲ ╱ ╲ ╱ ╲
         +---+---+---+
        ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲
       +---+---+---+---+
        ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱
         +---+---+---+
          ╲ ╱ ╲ ╱ ╲ ╱
           +---+---+
        	ok!
    configure: shape='hexagon':
        	96 cells, 132.0 edges
               +---+---+---+---+
              ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲
             +---+---+---+---+---+
            ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲
           +---+---+---+---+---+---+
          ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲
         +---+---+---+---+---+---+---+
        ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲
       +---+---+---+---+---+---+---+---+
        ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱
         +---+---+---+---+---+---+---+
          ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱
           +---+---+---+---+---+---+
            ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱
             +---+---+---+---+---+
              ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱ ╲ ╱
               +---+---+---+---+
        	ok!
```

Of course the whole point of making a grid is really to create a maze.  So we use this last grid to carve a random maze using Wilson's algorithm.  Note that as *(a)* this maze is a spanning tree and *(b)* each vertex can have at most three incident vertices, we have a random binary tree maze.
```
              Circuit-Eliminated Random Walk (Wilson) (statistics)
                                visits       44
                                 cells       96
                              passages       95
                     paths constructed       44
                         cells visited      771
                              circuits      260
                        markers placed      467
                       markers removed      372
                         starting cell  (3, 5)
               +---+---+---+---+
              ╱         ╲   ╲   ╲
             +   +---+   +   +   +
            ╱         ╲       ╲   ╲
           +---+   +   +---+   +   +
          ╱       ╱ ╲     ╱       ╱ ╲
         +   +   +   +   +---+   +   +
        ╱   ╱ ╲ ╱         ╲     ╱   ╱ ╲
       +---+   +   +   +   +   +   +   +
        ╲           ╲ ╱     ╲     ╱   ╱
         +   +   +---+   +   +---+   +
          ╲   ╲ ╱   ╱ ╲   ╲         ╱
           +   +   +   +   +   +---+
            ╲     ╱         ╲     ╱
             +   +---+   +   +   +
              ╲   ╲     ╱     ╲ ╱
               +---+---+---+---+
```

## 2. Maze creation

### 2.1 A triangular maze using depth-first search

Here is the result:

![Triangular Delta Maze using DFS](triangle-n.jpg)

And now, here is how it was produced.  First, we imported some stuff:
```
    maze4c$ python
    Python 3.10.12
    >>> from mazes.Grids.delta import DeltaGrid
    >>> from mazes.maze import Maze
    >>> from mazes.Algorithms.dfs_better import DFS
```

Next we create a grid and carve the maze.  For the grid, we need to specify the configuration.  We can use the word "triangle", or specify it by number as 1. We need to know the number of cells along the base -- we'll go with 30.  We can optionally specify a direction (option: *direction*) -- the default is northward.  For the carving algorithm we use DFS. 
```
    >>> maze = Maze(DeltaGrid(1, 30))
    configure: shape='triangle':
    >>> print(DFS.on(maze))
              Depth-first Search (DFS) (statistics)
                                visits     1799
                            start cell  (26, 27)
                   maximum stack depth      541
                                 cells      900
                              passages      899
```
It's just a little bit too large for the console, so we use the graphics driver:
```
    >>> from mazes.Graphics.delta import Albumares
```
Albumares are an extinct animal from the Ediacaran era (ending roughly 540 million years ago.  There are not a lot of animals with three-fold radial symmetry, but there was a whole phylum (Trilobozoa) back in the Ediacaran era.  (And, no they are not related to trilobites -- the trilobites were arthropods which flourished from the early Cambrian era to the late Permian.)

Because very little was known about the Ediacaran era until recently, most Ediacaran animals don't have common names.  For lack of anything better, I went with "threepie" in honor of its three-fold symmetry:

```
    >>> threepie = Albumares(maze)
    >>> threepie.setup()
    >>> threepie.title("Triangular Delta Maze (DFS)")
    >>> threepie.draw_maze()
```

The last part is rendering the graphics:
```
    >>> threepie.save_image("gallery/delta/triangle-n.png")
    >>> threepie.show()
```

### 2.2 A trapezoidal maze using hunt and kill

I haven't used hunt and kill for a while.  Some implementations are intended for rectangular grids, but the implementation here is general.  Here is the result:

![Trapezoidal Delta Maze using Hunt and Kill](trapezoid-n.jpg)

The small TARDIS blue triangle is the starting cell.  We start as above with some imports.  For the grid shape, we need to specify a trapezoid (either the integer 2 or the word "trapezoid"), its base, and its height.  If the height is too high (*i.e.* greater than or equal to the base), we end up with an equilateral triangle.  Let us proceed.  We will use a base of 40 cells and a height of 10 cells.

First, the imports:
```
    maze4c$ python
    >>> from mazes.Grids.delta import DeltaGrid
    >>> from mazes.maze import Maze
    >>> from mazes.Algorithms.hunt_kill import HuntKill
```

Next, the maze:
```
    >>> maze = Maze(DeltaGrid(2, 40, 10))
    configure: shape='trapezoid':
    >>> print(HuntKill.on(maze))
              Hunt and Kill (statistics)
                                visits      699
                                 cells      700
                              passages      699
                                  hunt       92
                                  kill      607
                         starting cell  (22, 15)
```

Now the graphics:
```
    >>> from mazes.Graphics.delta import Albumares
    >>> threepie = Albumares(maze)
    >>> threepie.title("Trapezoidal Delta Maze (Hunt and Kill)")
```

We need to fill the starting cell with TARDIS blue:
```
    >>> fills = {maze.grid[22,15] : "#003B6F"}
    >>> threepie.setup(fillcolors=fills)
```

And finally we draw the maze and render the graphics:
```
    >>> threepie.draw_maze()
    >>> threepie.save_image("gallery/delta/trapezoid-n.png")
    >>> threepie.show()
```

### 2.3 A parallelogran maze using a growing tree algorithm

I had two choices on the left hand side of the previous maze: I could form an interior angle of 60° or one of 120°.  The 60° angle yields a trapezoid which can only go up so far.  The 120° interior angle yields a parallelogram -- its height is arbitrary.  In the previous section, we went with the trapezoid.  Here we proceed with the parallelogram.

A split stack behaves has some characteristics of a stack and some in common with a queue.  The following maze shows some of the characteristics of depth-first search (which uses a stack) and in the lower right, there is also the simplicity of breadth-first search (which uses a queue).

![Parallelogram Delta Maze using Split Stack Growing Tree](parallelogram-n.jpg)

Here are the details...  First the imports:
```
    maze4c$ python
    >>> from mazes.Grids.delta import DeltaGrid
    >>> from mazes.maze import Maze
    >>> from mazes.Queues.split_stack import SplitStack
    >>> from mazes.Algorithms.growing_tree1 import VertexGrowingTree as VGT
```
We are using the vertex growing tree algorithm with a split stack.  We create the grid and carve the maze.  For the grid, 3 represents a parallelogram (or we could use the string "parallelogram" -- but it must be typed correctly); the base is 25 cells and the height 20.  For the split stack used in carving, we set the target length to 5:
```
    >>> maze = Maze(DeltaGrid(3, 25, 20))
    configure: shape='parallelogram':
    >>> init = (tuple(), {"target_length":5})
    >>> print(VGT.on(maze, QueueClass=SplitStack, init=init))
              Vertex Growing Tree (statistics)
                                visits     1999
                            start cell  (32, 35)
                                 cells     1000
                              passages      999
```

Now for the graphics.  We will fill the starting cell with a bluish color known as glaucous:
```
    >>> from mazes.Graphics.delta import Albumares
    >>> threepie = Albumares(maze)
    >>> threepie.title("Parallelogram Delta Maze (Split Queue Growing Tree)")
    >>> fills = {maze.grid[32,35] : "#6082B6"}
    >>> threepie.setup(fillcolors=fills)
```

Here we draw the maze and render the graphics:
```
    >>> threepie.draw_maze()
    >>> threepie.save_image("gallery/delta/parallelogram-n.png")
    >>> threepie.show()
```

### 2.4 A hexagonal maze

We saw a small hexagonal delta maze in the last display in the first chapter of this document.  The techniques are the same as in the previous three sections.  To create the hexagonally shaped grid, the arguments are the shape (4 or "hexagon") and the number of cells along a side.

Here is the result:

![Hexagon Delta Maze using Kruskal's algorithm](hexagon-n.jpg)

The imports:
```python
    from mazes.Grids.delta import DeltaGrid
    from mazes.maze import Maze
    from mazes.Algorithms.kruskal import Kruskal
```

Grid creation and maze carving:
```python
    maze = Maze(DeltaGrid(4, 25))
    print(Kruskal.on(maze))
```

Graphics:
```python
    from mazes.Graphics.delta import Albumares

    threepie = Albumares(maze)
    threepie.title("Hexagonal Delta Maze (Kruskal)")
    threepie.draw_maze()
    threepie.save_image("gallery/delta/hexagon-n.png")
    threepie.show()
```

## 3. Demo module

There is a script which packages much of the above into a small executable Python module.  It is *demos/delta.py*.  The instructions are in the module or can be obtained using the *-h* or *--help* option:

```
    maze4c$ python -m demos.delta -h
    usage: delta.py [-h] [-s SHAPE] [-d DIRECTION] [-a ALGORITHM] [-D]
                [-H HOT HOT HOT] [-C COLD COLD COLD] [--title TITLE]
                [-o OUTPUT] [--dpi DPI]
                SPEC [SPEC ...]

    Delta maze generator

    positional arguments:
      SPEC              the required shape description. (base and sometimes
                        height)

    options:
      -h, --help        show this help message and exit
      -s SHAPE, --shape SHAPE
                        the shape of the grid. The supported shapes are
                        'triangle', 'trapezoid', 'parallelogram' and
                        'hexagon'. These may be abbreviated as 1, 2, 3 or 4,
                        respectively.
      -d DIRECTION, --direction DIRECTION
                        a compass direction. (north/south/east/west)
      -a ALGORITHM, --algorithm ALGORITHM
                        a string which identifies the maze carving algorithm

    graphics:               output options

      -D, --distance    color by distance using Djikstra's algorithm
      -H HOT HOT HOT, --hot HOT HOT HOT
                        the distance map hot RGB color -- default: 0.99 0.4 0.4
      -C COLD COLD COLD, --cold COLD COLD COLD
                        the distance map cold RGB color -- default: 0.65 0.80
                        0.9
  --title TITLE         an optional title
      -o OUTPUT, --output OUTPUT
                        a file (e.g. maze.png) to save the output (optional)
      --dpi DPI         dots per inch for the saved figure (optional)

    description:
      The argument specification for the required arguments is:
        triangle - base
            base = the number of cells along the sides
            (The triangle is equilateral.)
        trapezoid - base, max_height
            base = the number of cells along the larger base
            max_height = the number of cells that form either side
                if this is larger than or equal to the base, then the
                result will be a triangle
        parallelogram - base, height
            base = the number of cells along the base
            height = the number of cells that form either side
        hexagon - base
            base = the number of cells along the sides
            (The hexagon is regular.)

      The following algorithms are supported:
        Aldous/Broder - "a" or "ab"
        breadth-first search - "b" or "bfs"
        depth-first search - "d" or "dfs"
        Kruskal - "k"
        Prim - "p"
        Simplified Prim - "s"
        Vertex Prim - "p"
        Wilson - "w"
      The algorithm strings are case insensitive and only the
      first character is significant. The default is a depth-first
      search.
```

### Example 3.1 -- a hexagon

Suppose we want the grid to take the form of a hexagon with eastward orientation and a side which spans edges of ten cells.  In addition, we want this maze to be a distance-colored maze showing distances from one endpoint of a diameter. Finally, we want to use the vertex-Prim algorithm.  Here we go:

```
    maze4c$ python -m demos.delta 10 --distance -a v -d e -s 4
                        -o doc/Grids/hex-vprim-e.png
    Namespace(specification=[10], shape=4, direction='e', algorithm='v',
              distance=True, hot=(0.99, 0.4, 0.4), cold=(0.65, 0.8, 0.9),
              title='', output='doc/Grids/hex-vprim-e.png', dpi=-1)
    hexagonal maze base=10, direction='e'
          Vertex Growing Tree (statistics)
                            visits     1199
                        start cell  (7, 28)
                             cells      600
                          passages      599
    Dijkstra: start=(1, 11), farthest=(31, 28) distance=96
    Dijkstra: source=(31, 28), sink=(9, 10) diameter=103
        cold color (RGB): (0.65, 0.8, 0.9)
         hot color (RGB): (0.99, 0.4, 0.4)
    Saving to: doc/Grids/hex-vprim-e.png
```

Here is the result:

![Vertex Prim on a hexagonal delta grid](hex-vprim-e.png)

Let's take the command one piece at a time:

*  *python -m demos.delta* -- this is the command itself
*  *10* -- the hexagon shape takes one argument, namely the length in cells of one side
*  *--distance* -- create a distance-colored maze
*  *-a v* -- the algorithm (vertex-Prim)
*  *-d e* -- the orientation -- the hexagons has sides parallel to the y-axis; the leftmost side is the nominal base; the rightmost side marks the direction (east)
*   *-s 4* -- the shape (hexagon)
*   *-o doc/Grids/hex-vprim-e.png* -- saved for this document

### Example 3.2 -- a trapezoid

For the trapezoid, we need a base and a rise, so we'll go with a base of 15 cells and a rise of 7 cells.  The shape is 2, trapezoid.  Apart from that (and the filename, we keep everything else the same:
```
maze4c$ python -m demos.delta 15 7 --distance -a v -d e -s 2 -o doc/Grids/trap-vprim-e.png
Namespace(specification=[15, 7], shape=2, direction='e', algorithm='v', distance=True, hot=(0.99, 0.4, 0.4), cold=(0.65, 0.8, 0.9), title='', output='doc/Grids/trap-vprim-e.png', dpi=-1)
trapezoidal maze base=15, max_height=7, direction='e'
          Vertex Growing Tree (statistics)
                            visits      321
                        start cell  (3, 6)    
                             cells      161
                          passages      160
Dijkstra: start=(1, 1), farthest=(9, 24) distance=41
Dijkstra: source=(9, 24), sink=(13, 10) diameter=42
cold color (RGB): (0.65, 0.8, 0.9)
 hot color (RGB): (0.99, 0.4, 0.4)
Saving to: doc/Grids/trap-vprim-e.png
```

Here is the result:

![Vertex Prim on a trapezoidal delta grid](trap-vprim-e.png)

In both, the reddish cells are close to the vertex displayed in the console output as 'source', while the bluish cells are furthest from the 'source'. (One cell that is farthest away is the 'sink'.)  Distance here is in hops that follow the passages.  Neighboring cells are 1 hop away if there happens to be a passage that joins them, or perhaps many hops away if there isn't.  The diameter of the hexagon was 103, indicating that it takes 103 hop to go from source to sink, and any other path in the graph can be no longer.  Similarly, our longest path (or diameter) in the trapezoid was 42, so no path in this graph needs more than 42 hops.

# Rectangular Weave Mazes

## Contents

1.  Weave mazes (a fairy tale)
2.  Weave mazes by example
3.  A more rational weave

## 1. Weave mazes (a fairy tale)

A weave maze is a maze in which cells can tunnel under other cells.  This gives the maze a limited three-dimensional structure.  With a Von Neumann grid, cells can tunnel under either horizontally or vertically.  In the simplest case, which we have here, the weave covers just two levels, a ground level and a basement level.

Note that even though a weave grid has a three-dimensional geometric structure, perfect mazes on a weave grid are planar since a tree is a planar graph.  It is important here to distinguish between the topology of the maze and its embedding in the weave grid.  If we want a maze to be non-planar, then it will be necessary to have circuits in the maze.  (Planar graphs can have circuits, so the existence of a circuit is a necessary but not a sufficient condition.)  There is a sizable literature on planar graphs. I won't pursue the matter further in this document.

Now let's briefly consider a maze on 3x3 Von Neumann grid.  Take this perfect maze as an example:

```
        +---+---+---+           +---+---+---+
        |           |           | *   *     |
        +   +   +---+           +   +   +---+
        | H | W | G ====>       | * | ? | * ====>
        +---+   +   +           +---+   +   +
        |           |           |     *   * |
        +---+---+---+           +---+---+---+
```
The path from Hansel (H) to Gretel (G) is north, east, south, south, east, and north, following the asterisks (or virtual breadcrumbs.  But this path unfortunately passes through the kitchen where the wicked witch (W) awaits.

But the witch's lair has a secret passage, a tunnel under the kitchen:
```
        +---+---+---+
        |           |
        +   +   +---+
        | * ╣ W ╠ * ====>
        +---+   +   +
        |           |
        +---+---+---+
```
Hansel finds the secret passage east, under the kitchen, and east again up to Gretel.  Of course this maze has a circuit as we have two paths from H to G.  But the witch has a bit of magic.  While she heats the the oven, she seals Hansel's room by closing the passage north.  (But she underestimated Hansel's resourcefulness -- he finds Gretel and the two manage their escape.)
```
        +---+---+---+                       +---------------+
        |           |                       |   Danger!     |
        +---+   +---+                       | Big Bad Wolf! |
        | H ╣ W ╠ G ====> woods             +-------+-------+
        +---+   +   |                               |
        |           |                               |
        +---+---+---+
```
Our story, however, ends unhappily...  In their escape, Hansel and Gretel run into the Big Bad Wolf, who eats them.  (Hansel forgot to close the door to the witch's home, so the wolf eats her too.)

## Weave mazes by example

We have a worked-out example in the test module *tests.oblong_weave*.  We can run this from a console shell using *python -m*, or we can run it inside IDLE.  The eample here used IDLE.)  We will discuss the code and show the results as we proceed.  First, our example uses three imports:

```python
        # imports
    from mazes.Grids.oblong_weave import WeaveMaze, OverCell
    from mazes.Algorithms.wilson import Wilson
    from mazes.Graphics.oblong_weave import Argiope
```

The first of these three modules defines four classes: *WeaveMaze*, *_WeaveGrid*, *OverCell* and *UnderCell*.  We use Cell subclass *OverCell* to highlight certain problems.  Class *WeaveMaze* (a *Maze* subclass) handles the grid creation -- the *Grid* subclass *_WeaveGrid* shouldn't normally be needed as we can access the grid instance using the *WeaveMaze.grid* property. The grid contains two types of cells: *OverCell* and *UnderCell*.  The overcells are just normal *SquareCell* instances with an *OverCell.under* property.  The *UnderCell* instances are the tunnels.

The second import is for Wilson's algorithm -- this is what we'll use to carve the maze.

The third import is the graphics driver.

Now we are ready to create the grid.  Some of the steps are best handled by a maze object, so we create an empty maze at the same time:
```python
        # create the grid
    m, n = 13, 19
    maze = WeaveMaze(m, n, detach_bias=0.2, hv_bias=m/(m+n))
    tunnels = maze.check_tunnels()
    for tunnel in tunnels:
        tunnel.under.label = "T"
    print(maze)                     # display the empty grid
```

The maze is created with 13 rows and 19 columns.  The two keyword arguments decide when and where to place tunnels.  The *detach_bias* value says that about 20% of the cells will be selected for tunneling and the *hv_bias* indicates the proportion that will be horizontal (or east/west).

At this point, excavation is complete, but tunnels have not been carved.  So we have have *UnderCell* instances which we'll mark with the label 'T'.  Here are the results so far:
```
    Weaving statistics:
      prepare for east/west tunnel            23
       prepare for north/south tunnel          24
       survey rejects                          16
    isolated basement cells            47
    complete tunnels         `          0
                                   ------
    total tunnels                      47
┏━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┓
┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃
┣━━━╋━━━╋═══╋━━━╋━━━╋━━━╋━━━╋═══╋━━━╋━━━╋━━━╋━━━╋═══╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━┫
┃   ┃   ┃ T ║ T ║   ┃   ║ T ║ T ┃   ┃   ║ T ║   ┃ T ┃   ┃   ┃   ║ T ║ T ║   ┃
┣━━━╋━━━╋═══╋━━━╋━━━╋━━━╋═══╋═══╋━━━╋━━━╋━━━╋━━━╋═══╋━━━╋═══╋━━━╋━━━╋━━━╋━━━┫
┃   ┃   ┃   ┃   ┃   ║ T ║ T ┃   ┃   ┃   ┃   ║ T ║   ┃   ┃ T ┃   ┃   ┃   ┃   ┃
┣━━━╋━━━╋━━━╋═══╋━━━╋═══╋═══╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋═══╋━━━╋━━━╋━━━╋━━━┫
┃   ┃   ┃   ┃ T ┃   ┃ T ┃   ┃   ┃   ┃   ║ T ║   ┃   ┃   ║ T ║   ║ T ║   ┃   ┃
┣━━━╋━━━╋═══╋═══╋━━━╋═══╋═══╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━┫
┃   ┃   ┃ T ┃ T ┃   ┃   ┃ T ┃   ┃   ┃   ║ T ║   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃
┣━━━╋━━━╋═══╋═══╋━━━╋━━━╋═══╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━┫
┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃
┣━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋═══╋━━━╋═══╋━━━╋━━━╋━━━╋═══╋━━━╋━━━╋━━━╋━━━┫
┃   ┃   ┃   ┃   ┃   ┃   ┃   ║ T ║ T ┃   ┃ T ┃   ┃   ┃   ┃ T ┃   ║ T ║   ┃   ┃
┣━━━╋═══╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋═══╋━━━╋═══╋━━━╋━━━╋━━━╋═══╋━━━╋━━━╋═══╋━━━┫
┃   ┃ T ┃   ║ T ║   ║ T ║   ┃   ┃ T ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃ T ┃   ┃
┣━━━╋═══╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋═══╋━━━╋━━━╋━━━╋━━━╋━━━╋═══╋━━━╋━━━╋═══╋━━━┫
┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃ T ┃   ┃   ║ T ║   ┃
┣━━━╋═══╋━━━╋━━━╋═══╋━━━╋━━━╋═══╋━━━╋━━━╋━━━╋━━━╋═══╋━━━╋═══╋━━━╋━━━╋━━━╋━━━┫
┃   ┃ T ┃   ┃   ┃ T ┃   ┃   ┃ T ┃   ┃   ┃   ┃   ┃ T ┃   ┃   ┃   ┃   ┃   ┃   ┃
┣━━━╋═══╋━━━╋━━━╋═══╋━━━╋━━━╋═══╋━━━╋━━━╋━━━╋━━━╋═══╋━━━╋━━━╋━━━╋━━━╋═══╋━━━┫
┃   ┃   ║ T ║   ║ T ║ T ║ T ║ T ║   ┃   ┃   ┃   ┃   ┃   ║ T ║   ┃   ┃ T ┃   ┃
┣━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋═══╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋═══╋━━━╋═══╋━━━┫
┃   ┃   ┃   ┃   ║ T ║   ┃   ┃ T ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃ T ┃   ┃   ┃   ┃
┣━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋═══╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋═══╋━━━╋━━━╋━━━┫
┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃   ┃
┗━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┛
```
The labelled cells mark the location of *UnderCell* instances (or basements).  There are two flavors:
```
          north/south             east/west
            ╋═══╋                   ╋━━━╋
            ┃ T ┃                   ║ T ║
            ╋═══╋                   ╋━━━╋
```
The north/south *UnderCell* has two neighbors, one to the north and one to the south.  It is under an *OverCell* which has two neighbors, one to the east and the other to the west.

The east/west *UnderCell* has two neighbors, east and west.  It is under an *OverCell* which has two neighbors, north and south.

There are some places where neighboring *OverCell* instances have been excavated.  In some cases, the *UnderCell* instances are parallel:
```
        ╋═══╋═══╋
        ┃ T ┃ T ┃
        ╋═══╋═══╋
```
These present no difficulties.

There are also some perpendicular cases:
```
        ╋━━━╋═══╋
        ║ A ║ B ┃
        ╋━━━╋═══╋
```
In this illustration, B has east and west neighbors.  It's west neighbor is the cell below A.  The cell below A has east and west neighbors (B is the east neighbor of the cell below A.  A itself has north and south neighbors, but no east and west neighbors.  The cell below B has north and south neighbors,

But no passages have been carved, so none of the tunnels is actually complete.  A tunnel (the *UnderCell* instance) is complete if it has two exiting passages.

Note that we didn't tunnel under border cells.

Time to carve a maze...
```python
        # carve the maze
    print(Wilson.on(maze))
    tunnels = maze.check_tunnels()
    for tunnel in tunnels:
        tunnel.under.label = "X"
    print(maze)                     # display the completed maze
```
Some of the tunnels will be complete in the carved maze, others will be dead ends.  We relabel these dead ends as these will be confusing.  (But we will fix the problems in due course.)

Here are the results so far:
```
          Circuit-Eliminated Random Walk (Wilson) (statistics)
                            visits      126
                             cells      294
                          passages      293
                 paths constructed      126
                     cells visited     1119
                          circuits      283
                    markers placed      710
                   markers removed      417
                     starting cell  (33, 'NS')

    dead end basement cells            21
    complete tunnels         `         26
                                   ------
    total tunnels                      47
┏━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┓
┃                   ┃   ┃   ┃               ┃       ┃   ┃                   ┃
┣   ╋   ╋═══╋━━━╋   ╋   ╋   ╋═══╋   ╋━━━╋   ╋━━━╋═╩═╋   ╋━━━╋   ╋━━━╋   ╋━━━┫
┃   ┃   ┃ X ╣ T ╠       ╣ T ╠ X         ╣ T ╠     T ┃           ╣ T ╣ X ║   ┃
┣━━━╋━━━╋═╦═╋   ╋   ╋   ╋═╩═╋═╦═╋━━━╋━━━╋   ╋   ╋═╦═╋   ╋═══╋━━━╋   ╋━━━╋   ┫
┃   ┃   ┃           ╣ T ╠ T     ┃   ┃   ┃   ╣ T ╠         X     ┃       ┃   ┃
┣   ╋   ╋   ╋═╩═╋━━━╋═══╋═╦═╋━━━╋   ╋   ╋   ╋━━━╋━━━╋━━━╋═╦═╋   ╋   ╋━━━╋   ┫
┃             T ┃     X         ┃       ╣ T ╠       ┃   ╣ T ╠   ║ X ╠       ┃
┣   ╋━━━╋═╩═╋═╩═╋   ╋═╦═╋═══╋   ╋   ╋━━━╋━━━╋━━━╋   ╋   ╋   ╋━━━╋   ╋   ╋━━━┫
┃         X   T ┃   ┃     X         ┃   ╣ T ╠   ┃       ┃       ┃       ┃   ┃
┣   ╋━━━╋═══╋═╦═╋━━━╋   ╋═╦═╋   ╋━━━╋   ╋   ╋   ╋━━━╋━━━╋   ╋━━━╋   ╋━━━╋   ┫
┃       ┃   ┃   ┃   ┃   ┃       ┃       ┃                               ┃   ┃
┣   ╋━━━╋   ╋   ╋   ╋   ╋━━━╋   ╋═══╋   ╋═╩═╋━━━╋━━━╋━━━╋═╩═╋━━━╋   ╋   ╋   ┫
┃       ┃   ┃   ┃   ┃   ┃   ╣ X ║ X       X             ┃ X     ╣ X ║       ┃
┣━━━╋═╩═╋   ╋   ╋   ╋   ╋   ╋━━━╋═╩═╋━━━╋═══╋   ╋━━━╋━━━╋═══╋   ╋━━━╋═╩═╋━━━┫
┃     T ┃   ╣ X ║   ╣ X ║         T ┃           ┃   ┃           ┃   ┃ X     ┃
┣   ╋═╦═╋   ╋   ╋   ╋━━━╋━━━╋   ╋═╦═╋━━━╋━━━╋   ╋   ╋   ╋═╩═╋━━━╋   ╋═══╋   ┫
┃           ┃                                           ┃ T         ╣ T ╠   ┃
┣   ╋═╩═╋━━━╋━━━╋═╩═╋━━━╋   ╋═╩═╋   ╋━━━╋   ╋━━━╋═╩═╋━━━╋═╦═╋━━━╋   ╋   ╋   ┫
┃   ┃ T           X     ┃   ┃ X         ┃   ┃   ┃ T             ┃   ┃       ┃
┣━━━╋═╦═╋━━━╋   ╋═══╋━━━╋   ╋═══╋   ╋━━━╋   ╋   ╋═╦═╋━━━╋━━━╋   ╋   ╋═╩═╋   ┫
┃       ║ X ╠   ╣ T ╣ T ╣ T ╣ T ╠   ┃   ┃   ┃       ┃   ║ X ╠       ┃ T     ┃
┣   ╋━━━╋   ╋━━━╋   ╋   ╋   ╋═╩═╋   ╋   ╋   ╋━━━╋━━━╋   ╋   ╋═╩═╋━━━╋═╦═╋━━━┫
┃   ┃           ║ X ╠   ┃   ┃ T     ┃   ┃               ┃     T ┃   ┃       ┃
┣   ╋   ╋   ╋   ╋   ╋   ╋   ╋═╦═╋━━━╋   ╋   ╋   ╋━━━╋   ╋   ╋═╦═╋   ╋   ╋   ┫
┃       ┃   ┃       ┃           ┃           ┃   ┃           ┃   ┃       ┃   ┃
┗━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┛
```
Note that the double bars ("═══" and "║") have sometimes been replace by double corners indicating flow under a tunnel.  For example "╣" means that there is a westward passage leading out of the tunnel (or, equivalently, a passage eastward into the tunnel).  Tunnels under the cells labelled 'T' are complete, while those under cells labelled 'X' are dead ends.  We will remove the dead ends in just a moment, but first let's capture this maze in a PNG graphic:
```python
        # create a colormap
    fills = dict()
    for cell in maze.grid:
        if type(cell) == OverCell:
            continue
        if cell.under.label == "X":
            fills[cell.under] = "plum"

        # sketch the maze
    spider = Argiope(maze)
    spider.setup(fillcolors=fills)
    spider.title("Oblong Weave/Wilson's Algorithm/Tunnel Errors")
    spider.draw_maze()
    spider.fig.tight_layout()
    spider.show()
```
The colormap labels *the cells above* the dead end tunnels using a purplish color called "plum".

<div align="center">
<img  src="weave_Figure_1.png" alt="weave maze with bad tunnels marked in plum"><br>
<b>Figure 2.1</b> A weave maze with several incomplete tunnels
</div>

Notice that the tunnels under the plum-colored cells have one barred exit (in red) and one passage out (in green).  There are other tunnel cells with two exit passages, both marked in green.  It is now time to make those dead end tunnels disappear...

```python
        # remove the problem tunnels
    maze.remove_bad_tunnels()
    print(maze)
```

Here is what the console tells us:
```
    dead end basement cells            21
    complete tunnels         `         26
                                     ------
    total tunnels                      47
    21 tunnels will be removed
    21 passages removed
┏━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┳━━━┓
┃                   ┃   ┃   ┃               ┃       ┃   ┃                   ┃
┣   ╋   ╋━━━╋━━━╋   ╋   ╋   ╋━━━╋   ╋━━━╋   ╋━━━╋═╩═╋   ╋━━━╋   ╋━━━╋   ╋━━━┫
┃   ┃   ┃ X ╣ T ╠       ╣ T ╠ X         ╣ T ╠     T ┃           ╣ T ┃ X ┃   ┃
┣━━━╋━━━╋━━━╋   ╋   ╋   ╋═╩═╋━━━╋━━━╋━━━╋   ╋   ╋═╦═╋   ╋━━━╋━━━╋   ╋━━━╋   ┫
┃   ┃   ┃           ╣ T ╠ T     ┃   ┃   ┃   ╣ T ╠         X     ┃       ┃   ┃
┣   ╋   ╋   ╋═╩═╋━━━╋━━━╋═╦═╋━━━╋   ╋   ╋   ╋━━━╋━━━╋━━━╋━━━╋   ╋   ╋━━━╋   ┫
┃             T ┃     X         ┃       ╣ T ╠       ┃   ╣ T ╠   ┃ X ┃       ┃
┣   ╋━━━╋━━━╋═╩═╋   ╋━━━╋━━━╋   ╋   ╋━━━╋━━━╋━━━╋   ╋   ╋   ╋━━━╋   ╋   ╋━━━┫
┃         X   T ┃   ┃     X         ┃   ╣ T ╠   ┃       ┃       ┃       ┃   ┃
┣   ╋━━━╋━━━╋═╦═╋━━━╋   ╋━━━╋   ╋━━━╋   ╋   ╋   ╋━━━╋━━━╋   ╋━━━╋   ╋━━━╋   ┫
┃       ┃   ┃   ┃   ┃   ┃       ┃       ┃                               ┃   ┃
┣   ╋━━━╋   ╋   ╋   ╋   ╋━━━╋   ╋━━━╋   ╋━━━╋━━━╋━━━╋━━━╋━━━╋━━━╋   ╋   ╋   ┫
┃       ┃   ┃   ┃   ┃   ┃   ┃ X ┃ X       X             ┃ X     ┃ X ┃       ┃
┣━━━╋═╩═╋   ╋   ╋   ╋   ╋   ╋━━━╋═══╋━━━╋━━━╋   ╋━━━╋━━━╋━━━╋   ╋━━━╋━━━╋━━━┫
┃     T ┃   ┃ X ┃   ┃ X ┃         T ┃           ┃   ┃           ┃   ┃ X     ┃
┣   ╋═╦═╋   ╋   ╋   ╋━━━╋━━━╋   ╋═╦═╋━━━╋━━━╋   ╋   ╋   ╋═╩═╋━━━╋   ╋━━━╋   ┫
┃           ┃                                           ┃ T         ╣ T ╠   ┃
┣   ╋═╩═╋━━━╋━━━╋━━━╋━━━╋   ╋━━━╋   ╋━━━╋   ╋━━━╋═╩═╋━━━╋═╦═╋━━━╋   ╋   ╋   ┫
┃   ┃ T           X     ┃   ┃ X         ┃   ┃   ┃ T             ┃   ┃       ┃
┣━━━╋═╦═╋━━━╋   ╋━━━╋━━━╋   ╋━━━╋   ╋━━━╋   ╋   ╋═╦═╋━━━╋━━━╋   ╋   ╋═╩═╋   ┫
┃       ┃ X ┃   ╣ T ╣ T ╣ T ╣ T ╠   ┃   ┃   ┃       ┃   ┃ X ┃       ┃ T     ┃
┣   ╋━━━╋   ╋━━━╋   ╋   ╋   ╋═╩═╋   ╋   ╋   ╋━━━╋━━━╋   ╋   ╋═╩═╋━━━╋═╦═╋━━━┫
┃   ┃           ┃ X ┃   ┃   ┃ T     ┃   ┃               ┃     T ┃   ┃       ┃
┣   ╋   ╋   ╋   ╋   ╋   ╋   ╋═╦═╋━━━╋   ╋   ╋   ╋━━━╋   ╋   ╋═╦═╋   ╋   ╋   ┫
┃       ┃   ┃       ┃           ┃           ┃   ┃           ┃   ┃       ┃   ┃
┗━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┻━━━┛

```
Note that the cells labelled 'X' all have two or three hard edges, and more important, no tunnels.  The cells labelled "T" are *above* cells with two outbound passages. 

(Notice the long tunnel in the third row from the bottom.  The console output doesn't tell the whole story!)

Let's look at the graphic.  Again we will color problems in plum.  With a bit of luck, maybe the plum will disappear...  The code is the same as before:
```python
        # create a new colormap
    fills = dict()
    for cell in maze.grid:
        if type(cell) == OverCell:
            continue
        if len(list(cell.passages)) != 2:
            fills[cell.under] = "plum"

        # sketch the corrected maze
    spider = Argiope(maze)
    spider.setup(fillcolors=fills)
    spider.title("Oblong Weave/Wilson's Algorithm")
    spider.draw_maze()
    spider.fig.tight_layout()
    spider.show()
```
And here is the graphic:

<div align="center">
<img  src="weave_Figure_2.png" alt="weave maze with two bad tunnels"><br>
<b>Figure 2.2</b> After surgery, the weave maze still has some incomplete tunnels
</div>

But note that there are two new dead ends in tunnels. (These are both tunnels which were previously part of a longer tunnel which had a dead end.  See the overcells labelled in plum.  The missing passages are highlighted using the red barriers.)  But note that we have a long subway tunnel in the lower left -- four cells in row 2!  So long tunnels are not in and of themselves problematic.  But long tunnels with dead ends may require additional surgery.

We perform surgery again and see that two dead end tunnels have been removed:
```python
    maze.remove_bad_tunnels()
```
The console tells us:
```
dead end basement cells             2
complete tunnels         `         24
                               ------
total tunnels                      26
2 tunnels will be removed
2 passages removed
```
We will go straight to the graphic... There should be no red barriers!
```python
        # sketch the corrected maze
    spider = Argiope(maze)
    spider.setup(fillcolors=fills)
    spider.title("Oblong Weave/Wilson's Algorithm - no dead end tunnels")
    spider.draw_maze()
    spider.fig.tight_layout()
    spider.show()
```

<div align="center">
<img  src="weave_Figure_3.png" alt="weave maze with no bad tunnels"><br>
<b>Figure 2.3</b> After more surgery, tunnel work is complete
</div>

## 3. A more rational weave

There are not a lot of built-in rules governing the position of weaves.  There are some -- for that you'll need to inspect the source code.  But suppose we want to start with completed tunnels and overpasses.  (The source for this example is in module *tests.oblong_weave2*.)  Completing the tunnels and overpasses will create passages.  We will need a maze carving algorithm which accepts some existing passages -- that suggests Kruskal's algorithm.

Here are the imports:
```python
        # imports
    from mazes.Grids.oblong_weave import WeaveMaze
    from mazes.Algorithms.kruskal import Kruskal
    from mazes.Graphics.oblong_weave import Argiope
```

And now the grid and empty maze:
```python
        # create the grid
    m, n = 13, 19
    maze = WeaveMaze(m, n, detach_bias=0.5, hv_bias=0.75)
```
The *detach_bias* option will create a lot of tunnels, and with the *hv_bias* option, we're favoring horizontal tunneling since
```
            19/(13+19) = 0.59375 < 0.75.
```
When maze creation is complete, the console tells us:  
```
    Weaving statistics:
       prepare for east/west tunnel            28
       prepare for north/south tunnel          71
       survey rejects                          23
```
In short, our maze has 99 tunnels. At this point, we've excavated 99 tunnels, but nothing has been built.  We need to do some construction:
```python
        # pave the tunnels and the overpasses
    tunnels = maze.check_tunnels()
    for tunnel in tunnels:
        for nbr in tunnel.neighbors:
            if not tunnel.is_linked(nbr):
                maze.link(tunnel, nbr)
        overpass = tunnel.under
        for nbr in overpass.neighbors:
            if not overpass.is_linked(nbr):
                maze.link(overpass, nbr)
```
Note that our code allows for both overpasses and tunnels that lead into tunnels, and for long overpasses as well.  Before paving a passage, we make sure that it hasn't already been paved.  Here is the console output from the *check_tunnels* method:
```
    isolated basement cells            99
    complete tunnels         `          0
                                   ------
    total tunnels                      99
```
Now let us carve the maze:
```python
        # carve the maze
    print(Kruskal.on(maze))
```
The console tells us this:
```
          Kruskal (statistics)
                            visits      127
                 components (init)       51
               queue length (init)      161
                             cells      346
                          passages       50
                components (final)        1
              queue length (final)       34
```
In this case, our maze is not perfect.  In the course of creating the tunnels and overpasses, we created a couple of circuits:
```
    print(len(maze))
    347
```
For a perfect maze, Euler's lemma tells us that the number of passages should be one less than the number of cells.  So we have two extra passages.

Let's check for dead ends in the tunnels -- there should not be any.  As in the previous example, we'll label problem cells by coloring the overpass in plum juice.
```python
    fills = dict()
    tunnels = maze.check_tunnels()
    for tunnel in tunnels:
        fills[tunnel.under] = "plum"
```
Note that we did not reference the *OverCell* class.  For most situations, we only need to import the *WeaveMaze* class.  We can infer the grid class and we can usually infer the cell class when it is necessary to do so.  Here is the console output:
```
    complete tunnels         `         99
                                   ------
    total tunnels                      99
```
No problems were detected, so we can expect no plum juice stains and no red barriers.  Let's get the output:
```python
        # sketch the maze
spider = Argiope(maze)
spider.setup(fillcolors=fills)
spider.title("Oblong Weave/Kruskal's Algorithm")
spider.draw_maze()
spider.fig.tight_layout()
spider.show()
```

<div align="center">
<img  src="weave_Figure_4.png" alt="pre-paved weave maze completed using Kruskal's algorithm"><br>
<b>Figure 3.1</b> The tunnel and overpass work was completed before the maze was carved.
</div>

Some noteworthy engineering features are (a) the long horizontal overpass in the upper left which spans over five tunnels, (b) the long vertical tunnel in the lower right which spans five overpasses, and (c) the tunnel in the lower left which leads into a long overpass spanning three tunnels.

**Exercise 1:** Find two (simple) circuits.

**Exercise 2:** Engineer a weave maze with some oddly interesting feature,
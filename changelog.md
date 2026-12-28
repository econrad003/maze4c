# Change Log

## Release 0.12.2.4-1 - December 2026 - Oblong weave grid/insets

1. I can confirm that module *mazes.Graphics.oblong\_weave* does work with ordinary oblong grids (i.e. Von Neumann grids).
2. file *doc/Grids/oblong\_weave.md* documentation: added information on insets and use with ordinary rectangular grids.  Additional graphics (8 new image files) are included in the documentation.

## Release 0.12.2.4 - December 2026 - Oblong weave grid

This has been on my plate for quite a while.

1. module *mazes.Grids.oblong\_weave* defines four classes: *WeaveMaze*, *\_WeaveGrid*, *OverCell* and *UnderCell*
2. module *mazes.Graphics.oblong\_weave* is a graphics driver for oblong weave mazes.  It should also work with ordinary oblong grids (i.e. Von Neumann grids), but that needs to be tested.
3. file *doc/Grids/oblong\_weave.md* documentation, including four graphic images *doc/Grids/weave\_Figure\_\*.png*
4. modules *tests.oblong\_weave* and *tests.oblong\_weave2* for testing and to aid in writing documentation.

## Release 0.12.2.3 - December 2026 - Floret pentagonal grid

A grid type based on a semi-regular pentagonal tile.

1. *doc/Grids/floret5.md* - the documentation, including four image files.
2. *mazes.Grids.floret5* - the grid module with three classes: the grid class *Floret5Grid*, a floret class *Floret5*, and a pentagonal cell class *Petal5*.  The implementation works with the *Starfish* graphics driver (module *mazes.Graphics.starfish*) from Release 0.12.2.2 earlier thus month.
3. *tests.hexagons* and *tests.pentagonal_floret* - proof of concept tests.
4. *demos.floret5* - produce a maze using Wilson's algorithm.

## Release 0.12.2.2 - December 2026 - Kepler's pentagonal grid

This group of enhancements adds a new grid type based on a 1619 tesselation of the plane by Johannes Kepler.  The tesselation uses a regular pentagon, a regular decagon, a regular pentagram, and, always in pairs, a slighty truncated variant of the decagon.  This is experimental and functional implementation, but not a full implementation.  See the documentation for details.

1. *doc/Grids/kepler5.md* - the documentation.  Five image files (*kepler5_\*.png*) in the same folder are used in the documentation.
2. *mazes.Graphics.starfish* - a graphics driver using *matplotlib*
3. *mazes.Grids.kepler5* - grid and cell definitions
4. *tests.kepler5_1*, *tests.kepler5_2* and *tests.kepler5_3* - test modules
5. *tests.polygons* - proof of concept module

## Release 0.12.2.1 - November/December 2026 - sigma and delta grids

1. module *mazes.Grids.hex*, class *HexGrid* (hexagonal cells arranged in a honeycomb grid)
2. module *mazes.Grids.delta*, class *DeltaGrid* (triangular cells arranged in grids in four different shapes)
3. documentation *doc/Grids/hex.md* and *doc/Grids/delta.md*
4. graphics drivers *mazes/Graphics/hex* (class Apis) and *mazes/Graphics/delta* (class Albumares) -- *Apis* is basically a honeybee, while *Albumares* is an animal from the Ediacaran era which exhibited three-fold symmetry.  (With hexagons and and triangles, I felt that naming these driver classes after 8-legged spiders didn't do the mazes any justice.  And I had to reach back to pre-Cambrian fauna for good examples of three-fold symmetry.)
5. galleries *gallery/hex* and *gallery/delta*
6. cosmetic changes (spelling or English grammar corrections in commentary) -- *mazes/Algorithms/dijkstra.py*, *mazes/Graphics/hex.py* and *mazes/Queues/split_stack.py*

## Release 0.12.2 - September/Ocober 2026 - mazes from tilings

1. **Tetris tiles** - using tetris tiles (and similar tiles built from square cells) to create mazes.  A set of "Quintris" tiles has been included as a demonstration of some of the possibilities.  Each tile forms a small connected grid of several cells (four cells for Tetris, or five cells for "Quintris").
2. **Wang tiles** - instead of combining square cells into a small grid, a Wang tile colors the outgoing edges of a single square cell.  The tiles are placed in a manner so that each edge of the grid has a single color.
3. **Square triangular grids** - just a square grid where cells have three neighbors.  Up cells have no south neighbor and down cells have no north neighbor.  Up and down cells alternate in the grid.  These grids can be used to create connected binary mazes using algorithms like Kruskal or Wilson.

## Release 0.12.1 - 7 Apr 2026 - Cretan algorithm

1. **Documentation:** Add information about creating complete Eulerian mazes on toroidal, Klein bottle, and projective grids.  See *doc/Algorithms/hierholzer.md* for more details.  No programs were added or modified for this particular change.
2. **Programming:** A variation of depth-first forest (which I am calling the Cretan algorithm) was added.  This produces mazes that are *vaguely* reminiscent of Cretan labyrinths.  Module: *mazes.Algorithms.crete*.  Documentation: *doc/Algorithms/crete.md*.  See the documentation for more information.
3. **Correction:** Depth-first forest - there was a bug in the Kruskal algorithm code used to connect the snakes.  Module: *mazes.Algorithms.dff*.

## Release 0.12.0 - 4 Apr 2026 - Eulerian tools
There are a number of hard problems associated with Eulerian graphs.  This toolbox is just a start. Items 1 and 5 represent the easy part.  Item 2 is a simple introduction into one of the hard problems.

1. *eulerian* - new module - (1) test whether a maze is Eulerian; (2) test whether an Eulerian maze in a grid is maximally Eulerian.
2. *Grids.eulerian_oblong* - new module - produces non-random maximally Eulerian mazes on rectangular grids.
3. *Algorithms.hierholzer* - new module - Hierholzer's algorithm to produce Eulerian tours and Eulerian trails.
4. *demos.hierholzer* - a demo of Hierholzer's algorithm.
5. *demos.maximally_eulerian* - demo of the *eulerian_oblong* module.
6. *doc.eulerian_oblong* and *doc.Algorithms.hierholzer* - documentation with background and examples.

## Release 0.11.9 - 14 January 2026
<ol type="A">
<li>Hunt and kill algorithm:
    <ol type="1">
    <li>(cosmetic) module <em>mazes/Algorithms/hunt_kill</em>: corrected the program docstring; in this implementation, the algorithm keeps track of the frontier with each kill; the hunt simply selects a random frontier element</li>
    <li>(new module) module <em>mazes/Algorithms/hunt_kill2</em> class <em>HuntKill</em>: in this implementation, the algorithm, the algorithm does not maintain the frontier set; the hunt instead involves a "left-to-right" search of the unvisited nodes for a node which has a visited neighbor.  The result is a less random hunt.</li>
    </ol>
<li>Jupyter notebooks: The <em>mazes</em> package is compatible with Jupyter notebooks.  I saved a sample notebook in the <em>notebooks</em> folder along with a markdown export.  The first executable line shows one way of loading the <em>mazes</em> package without polluting the <em>PYTHONPATH</em> environment variable.</li>
<li>Inform 7 code: (<em>EXPERIMENTAL</em>) Inform 7 is a declarative programming language, developed by Graham Nelson, which is used primarily for writing text adventure games.  See the file <em>Inform-README.md</em> for some information and links to some references.
    <ol type="1">
    <li>module <em>mazes.Inform.room</em> classes <em>RoomPlan</em> and <em>Room</em> - the room plan is a wrapper for a maze -- the rooms are the individual cells in the maze.  The <em>Room</em> class admits renaming the rooms and giving them descriptions.</li>
    <li>module <em>mazes.Inform.treasure</em> class <em>Treasures</em> - the treasures class maintains a list of things (such as treasure, weapons, containers, supporters, vehicles) -- the objects can be placed in rooms and given descriptions.</li>
    <li>module <em>tests.inform</em>: a few simple tests of the room plan and treasures.</li>
    <li>module <em>demos.inform</em>: a simple demonstration of what the two <em>mazes.Inform</em> modules can do -- basically the just generate code.  Turning a generated maze into a text adventure requires some artistic creativity and programming ability.  Look at the Python code for the module and the generated output for some programming tips.  (As for the artistic creativity, I'm afraid I cannot help you with that.)</li>
    <li>file <em>Inform-README.md</em>: contains a sample Inform 7 program. sample output, and some links for further information.  (I haven't actually compiled or run the sample program...
    </ol>
The Inform 7 interfaces are all experimental at this point in time!</li>
</ol>

## Release 0.11.8 - 23-30 December 2025
1. **v 0.11.8-1**: Metrics on the rectangular grid. Module: *mazes.Metrics.oblong*.  Several metrics have been defined: classes *Metric* (Pythagorean), *TaxicabMetric* (Manhattan), *MaximumMetric* (Chebyshev or king's move), *KnightMetric* (knight's move).  Examples of the knight's move metric used with vertex Prim are found in the document *doc/Algorithms/vertex\_prim.md*.  A large gallery example is saved as *gallery/vprim-knight.svg*.
2. **v 0.11.8-2**: (a) *added reveal_all()* method to class *Grid*; (b) Floyd/Warshall transitive closure; (c) "hop tree" algorithm (uses Floyd's algorithm to initialize distances if there are existing passages; a growing tree algorithm that uses distances than are changing as the maze grows).
3.  **v 0.11.8-3**:  A room-wall-pillar partitioning tool was introduced for maze design work.  This is working, but it's still in a preliminary stage.  See the modules *demos.tulleken* and *tests.tulleken* and the documentation in *doc/tulleken.md* for more information.

## Release 0.11.7 - 21 December 2025 (The Königsberg bridges maze)
* Every graph theory package needs an Easter egg dedicated to Leonhard Euler (1707-1783; the surname sounds like oiler and rhymes with boiler).  The Königsberg bridges maze is an attempt at one.  It's a 24 row by 80 column rectangular maze with hidden cells to represent the River Pregel running though Königsberg in Prussia - and over the river are seven bridges...  The maze is a spanning tree created using Wilson's algorithm, so it is planar, but it has some odd-degree cell (so there is no Eulerian tour; and there are more than two odd-degree cells, so there is also no Eulerian path).
* The saved maze is *gallery/Konigsberg_bridges.svg* (capital K; sorry! no umlaut)...  It was created using module *demos.Konigsberg_bridges* and the text was added using Inkscape.
* The spider graphics module *mazes.Graphics.oblong1* had a bug when displaying rectangular mazes with hidden cells -- soft south and west walls leading to hidden cells weren't drawn.  That bug has been squashed and fed to the spider's offspring.  (Technically a rectangular maze with hidden cells is no longer necessarily rectangular, so perhaps that bug was a feature; but in my opinion it was a bug.  Arachnologists, both amateur and professional, may offer differing opinions.)
* Have a safe and pleasant Christmas season.

## Release 0.11.6-2 - 19 December 2025 (added tests)
* added a couple of additional checks in the test module *tests.minweight1* (see item 4 in v0.11.6-1).

## Release 0.11.6-1 - 18 December 2025 (small bug fixes)
1. Borůvka's algorithm: the implementation had the key inequality reversed.  The result: maximum cost instead of minimum cost.  FIXED!
2. Maze and Cell class: unlinking had a few bugs.  FIXED!
3. Kruskal: the wrong queue entry call was used -- as a result, edge weights were ignored.  FIXED!
4. new test module: *tests.minweight1* verifies that Kruskal and Boruvka class now work as intended.  Also, this module uses *maze.unlink\_all()* method, verifying that *Maze.unlink()* and *Cell.\_unlink()* work.

## Release 0.11.6 - December 2025 (Borůvka's algorithm; grids)
1. Borůvka's algorithm - another minimum cost spanning tree algorithm.  Unlike Kruskal and Prim, this algorithm requires the edge costs to be distinct, or, in the presence of equal cost edges, edge traversal must be stable.  If both conditions are violated, the resulting maze may contain circuits. (*Algorithm* class *Boruvka* in module *mazes.Algorithms.boruvka*.)
2. Complete grids K(*n*).  (*Grid* class *Complete* in module *mazes.Grids.complete*.)
3. Complete *k*-partite grids K(*n*₀,*n*₁,...,*nₖ*), with *k*≥2.  (*Grid* class *Partite* in module *mazes.Grids.complete*.)
4. Added property *graphviz_dot* to class *Grid* in module *mazes.Grid*.  It produces a very crude *graphviz* representation.  The output (a string) can be used to produce images with the command-line *graphviz* engines such as *dot*, *fdp*, *neato*, *twopi*, or *circo*.  Quality will vary considerably.  The output can also be used as a representation as a graph (or matroid) of a maze on a grid.  Isolated cells (cells with no incident passages) are normally omitted in this representation.  The output can also be edited to produce fancier image representions.
5. Multilevel grids in module *mazes.Grids.multilevel* (class *Multilevel* and subclass *Multistory*).  Class *Multistory* builds multilevel grids with one basic floorplan while class *Multilevel* admits multiple floorplans.  See the test module *tests.multilevel* for a simple example.

The grids in items (2) and (3) are based on *Kuratowski* graphs and are included mainly for a mix of completeness and a few demonstrations.

## Release 0.11.5 - 8 December 2025 (GraphViz drivers)
Two graphViz drivers and a lot of documentation.

## Release 0.11.4 - 6 December 2025 (binary trees)
1. A quasi-Kruskal binary tree carving algorithm. See module *mazes/Algorithms/binary_kruskal*, class *BinaryKruskal*.  As with the binary growing tree algorithms in release 0.11.3, trees  of other "airities" can be specified.  And as in the binary growing trees, the algorithm sometimes fails, ending with a forest instead of a tree.
2. Documentation is in section 4 of *doc/Algorithms.binary\_growing\_tree.py*.
3. A small amount of refactoring was done to make the module in (1) do almost all of its work inside the *Kruskal* class.

## Release 0.11.3 - 3-4 December 2025 (binary growing trees)
1. Binary growing tree (two new modules in *mazes/Algorithms* + documentation + README updates).
2. Statistics for some binary growing tree runs.
3. Some cosmetic fixes (typos, documentation fixes).

An addendum to the documentation mentioned in point 1 (Appendices B and C) was checked in on 4 December 2025 as v0.10.3.  It is really a late addition to v0.11.3.

## Release 0.11.2 - 1 December 2025 (loops & parallel passages)

For theoretical purposes and a cleaner basic interface:

Pseudomazes (mazes with loops), multimazes (mazes with parallel edges) and pseudomultimazes (mazes with loops and parallel edges) are now supported.  For pseudomazes, use class Pseudomaze in module *mazes.Mazes.pseudomaze*.  For multimazes and pseudomultimazes, use class Multimaze in module *mazes.Mazes.multimaze*.  Loops are disabled by default, but can be enabled at any time in either class.  Method *make\_loop()* can be used instead of *link()* to create a loop even if loops are disabled.

The methods *make\_Pseudomaze* and *make\_Multimaze* in these same two modules can be used to turn a class derived from *Maze* into a pseudomaze or multimaze class.

A loop is a circuit which encompasses a single cell.  Loops are potentially annoying, but probably harmless.  A parallel passage is a passage encompassing the same pair of cells as another passage,  (If both passages are directed, they are in the same direction -- oppositely directed passages are "anti-parallel".)  Parallel passages are generally worse than annoying, but they may be useful in some contexts, especially in testing.  Undirected parallel edges form circuits.  (Anti-parallel arcs form directed circuits.)

## Release 0.11.1-1 - 27 November 2025
* Fix handling of corner squares in the projective grid.
* Documentation: projective grid.
* Documentation: (pruning tree) using *BinaryTree* and *PruningTree* to create simple binary trees on the projective grid.

## Release 0.11.1 - 27 November 2025
1. (New module) Pruning tree algorithms (wall building counterparts of growing tree algorithms) - class *PruningTree* in module *mazes.WallBuilders.pruning\_tree*
2. (New modules) A few "new" queuing methods in the *mazes/Queues* folder - median queues, split stacks, split queues.
3. (Documentation) Notices about time inefficiency for the "basic wallbuilder" algorithms.

## Release 0.11.0 - 20 November 2025
<ol>
<li>Circuit location</li>
    <ol type="a">
    <li>module *qs\_circuit\_locator* based on class *GeneralizedQueue* -- defaults to depth-first search for circuit location</li>
    <li>module *dfs_circuit_locator*, rewritten as a wrapper (not a decorator!) for module *qs\_circuit\_locator*, with *circuit* and *label\_circuit* methods</li>
    <li>*bfs_circuit_locator*, a breadth-first search circuit locator.  It is a wrapper module (not a decorator) for module *qs\_circuit\_locator*.  Note that it locates an edge in a circuit, but not the entire circuit.</li>
    <li>*pq_circuit_locator*, a priority queue-based circuit locator.  It is also a wrapper module (not a decorator) for module *qs\_circuit\_locator*.  It likewise locates an edge in a circuit, but not the entire circuit.</li>
    </ol>
<li>basic wall building modules for the above.</li>
<li>some statistics to help evaluate the wall building modules.</li>
</ol>

## Release 0.10.15 - 18 November 2025
1. Circuit location -- finding a circuit in a maze...
2. Basic wall building by breaking circuits...

## Release 0.10.14-2 - 17 November 2025
1. do some statistical analysis of a few mazes generated by cellular automata.

## Release 0.10.14-1 - 14 November 2025
1. animate the cellular automata (*mazes.Graphics.animation2* + two videos).
2. improvements to the animation module (*mazes.Graphics.animation*), also some refactoring for item (1).
3. test modules (*tests.animation*, *tests.animation2*)

## Release 0.10.14 - 11 November 2025
1. dead end tools: *mazes.tools.dead\_ends*
2. *OblongGrid* *str()* method: tag hidden cells
3. First maze-generating cellular automata

## Release 0.10.13 - 9 November 2025
1. New algorithm - wallbuilding recursive division
2. Cosmetic correction to *mazes/WallBuilders/simple_binary_tree.py*

## Release 0.10.12 - 8 November 2025
1. New algorithm - wallbuilding simple binary tree
2. New class - *AlgorithmWB* for wallbuilding algorithms
3. Corrections to animation modules needed for wallbuilding animation

## Release 0.10.11-2 - 8 November 2025
1. Animations for outward Eller and recursive division.

## Release 0.10.11 - 7 November 2025
1. More video capture animations (in the *movies* folder: binary tree, sidewinder, Eller, simplified Prim, and DFS with no shuffling).  These are documented in *doc/animation.md*.
2. *mazes.Algorithms.sidewinder* - correct a docstring
3. *mazes.Algorithms.simple\_binary\_tree* - add a *randomize* option to shuffle the grid: this makes a better animation to illustrate the cell-independence of the algorithm.

## Release 0.10.10 - 3 November 2025
1. Update README.
2. Cosmetic changes and minor corrections. (*demos.watershed\_partial*)
3. New demos.  (*demos.basin\_maze* - carve mazes in the basins)
4. Animations. (documentation: *doc/animation.md; modules: *mazes.Graphics.animate*, *mazes.animated\_maze*; new folder: *movies*)
5. Some updates needed for animations (modules: *mazes.maze*)

For (4), passage carving has been tested.  Wall building needs to be tested.  Some additional updates are needed to allow other kinds of visits to figure into the animations,

## Release 0.10.9 part 5 - 3 November 2025 - updates to watershed division documentation
* This is the last part of v0.10.9

## Release 0.10.9 part 4 - 2 November 2025 - updates to watershed documentation

## Release 0.10.9 part 3 - 2 November 2025 - updates to *maze\_group* module
* more algorithms in *mazes/misc/maze\_group* module.
* changelog and README.

## Release 0.10.9 part 2 - 1 November 2025 - add miscellaneous directory
* one module builds almost everything (*mazes/misc/maze\_group*).
* some statistics for twistiness and directness.

## Release 0.10.9 part 1 - 25 October 2025 - cosmetic correction
* changed class Phocidae (unintentionally named after a family of seals) to class Pholcidae (named after the arachnid family which includes the daddy long legs spider, as intended).

## Release 0.10.8 part 2 - masked mazes
1. corrections (cell module, Moore grid module)
2. new tool (image to mask - for creating masks from images)
3. demos and documentation

The infrastructure for masking was built into the cell and grid modules back in 2024.  Text and image masks are new.

## Release 0.10.8 part 1 - 9-10 October 2025 - statistics, rotation group
1. More statistical analyses
2. Rotation group module (for fractal tessellation)

## Release 0.10.7 - 9 October 2025 - more statistics
* minor additions to the stats folder and a new csv.

## Release 0.10.6 - 8 October 2025 - minor fixes / statistics

1. New folders: *stats* and *csv* - statistical experiments
2. New algorithm: multiple seed random walk, a generalization of the Aldous/Broder first entrance random walk (no the mazes are not uniform).  Module *mazes.Algorithms.mt\_random\_walk*.  Colormap demo module: *demos.dcm\_mt\_random\_walk*  Gallery image: *gallery/mt\_random\_walk.png*
3. Minor module fixes: *mazes.tournament*, *mazes.round\_robin*
4. Cosmetic module fix: *mazes.Algorithms.outward\_eller*
5. Statistical experiments: 7 October 2025.  See the *stats* and *csv* folders.  22 algorithms run 100 times each, extracting some summary statistics.

## Release 0.10.5 - 5 October 2025 - Moore grid graphics / save / load

1. Spider graphics for the Moore grid (neighbors in the corners as well as the sides of the square cell) - see the *Graphics.moore* module's *Huntsman* class.
2. Save maze passages to a CSV file - see the *save\_maze* module.
3. Load maze passages from a CSV file - see the *load\_maze* module.
4. Documentation for the above, along with a demo for #1 and a test module for #2 and #3.
5. Gallery images to go with the documentation of #1.

## Release 0.10.4 - 1 October 2025 - Growing forest algorithms

1. New module *mazes.tournament* for task management.
2. New module *mazes.round_robin* for task management.
3. New module *mazes.Algorithms.dff* for depth-first forest maze carving (*aka* recursive backtracking with parallel seeds).

## Release 0.10.3 - 26 September 2026 - Tessellation

1. New module *Algorithms.dihedral* for generating certain dihedral group orbits.
2.  New module *Algorithms.fractal\_tess* for generating fractal mazes (and other mazes) by tessellation of tiles which are themselves mazes.  It works with classes *OblongGrid* and (with a small tweak *MooreGrid*.

## Release 0.10.2 - 24 August 2025

1. New module *console\_tools* - display rectangular mazes with Unicode block characters using method *unicode\_str*.
2. See *doc/console\_tools.md* for details.
3. Corrections and enhancements to the watershed recursive division algorithm.
4. New grids: torus, cylinder, Moebius strip, projective plane, Klein bottle.  (These *might* require some graphical enhancements)
5. New grids: Moore grid, upsilon grid, 6-connected, 8-connected.  (These *will* need some graphical support.)

## Release 0.10.1 - 17 August 2025

1. New data structure - *Watershed* in *mazes.watershed*
2. New algorithm - watershed recursive division in module *watershed\_division* in the *mazes.Algorithms* folder, a passage carver
3. Corrections and additions to the recursive division
4. Documentation for the above

## Release 0.10.0 - 12 August 2025

1. New algorithm - recursive division (as a passage carver)

## Release 0.9.5 - 25 July 2025

1. Added polar versions of Eller's algorithm.

## Release 0.9.4 - 2 January 2025 - corrections

1. theta maze binary tree and winder algorithms corrections - handling of bias arguments

## Release 0.9.3 - 1 January 2025

1. theta maze winder algorithms (inwinder and outwinder)

## Release 0.9.2 - 31 December 2024

1. simple binary tree for theta mazes

## Release 0.9.1 - 30 December 2024

1. demonstration modules for theta mazes
2. update change log and README

## Release 0.9 - 30 December 2024

1. theta (or polar or circular) mazes

## Release 0.8.2 - 25 December 2024 - quick update

1. add distance color mapping demo *demos.colormap2* and documentation *doc/distance\_colormaps.md*

## Release 0.8.1 - 24 December 2024 - quick update

1. add distance colormap for hunt and kill

## Release 0.8 - 23 December 2024

### Corrections

1. Outward Eller - two lines were added to fix an error which affects grids whose smaller dimension is odd.  Grids whose smaller dimension is even are not affected by the error or the fix.

### Graphics

1. Added fill coloring to Graphics.oblong1
2. Added distance colormaps - see *gallery/dcm_\*.png* for many colormaps... demo modules in *demos/dcm\*.py*

## Release 0.7 - 22 December 2024

### New algorithms

1.  Unbiased algorithms (Aldous/Broder, reverse Aldous/Broder, Wilson)
2.  Houston's algorithm (a hybrid that starts as in Aldous/Broder and finishes as in Wilson)
3.  Hunt and kill

### Documentation

1.  *unbiased.md* - documents the three unbiased maze carvers (Aldous/Broder, reverse Aldous/Broder. Wilson) and the hybrid (Houston) which might be biased.
2.  *dijkstra.md* - add longest path examples for outward Eller and th e four algorithms documented in point 1.
3.   *hunt\_kill.md* - documentation for hunt and kill.

## Release 0.6 - 19 December 2024

### New algorithms

1.  Dijkstra's shortest path algorithm
2.  Eller's algorithm
3.  Outward Eller's - working in rings from the center out using Eller's algorithm.


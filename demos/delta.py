"""
demos.delta - demonstration module/script for delta grids
Eric Conrad
Copyright ©2026 by Eric Conrad.  Licensed under GPL.v3.

DESCRIPTION

    This demonstation module produces delta mazes in grids of various
    shapes using a small collection of maze carving algorithms.

USAGE

    delta.py [-h] [-s SHAPE] [-d DIRECTION] [-a ALGORITHM] [-D]
                [-H HOT HOT HOT] [-C COLD COLD COLD] [--title TITLE]
                [-o OUTPUT] [--dpi DPI]
                SPEC [SPEC ...]

    Delta maze generator

    positional arguments:
      SPEC          the required shape description. (base and sometimes
                    height)

    options:
      -h, --help    show this help message and exit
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
      -D, --distance
                    color by distance using Djikstra's algorithm
      -H HOT HOT HOT, --hot HOT HOT HOT
                    the distance map hot RGB color (default: 0.99 0.4 0.4)
      -C COLD COLD COLD, --cold COLD COLD COLD
                    the distance map cold RGB color (default: 0.65 0.80 0.9)
      --title TITLE         an optional title
      -o OUTPUT, --output OUTPUT
                     a file (e.g. maze.png) to save the output (optional)
      --dpi DPI      dots per inch for the saved figure (optional)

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

LICENSE

    This program is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""
from mazes import rng
from mazes.Grids.delta import DeltaGrid         # grid
from mazes.maze import Maze                     # maze

def TriangularMaze(base:int, direction="n") -> Maze:
    """for delta mazes with grid shape (equilateral) triangle

    ARGUMENTS

        base - the number of cells along the sides.

        direction - the direction of tilt or pointing.  Any of the
            four compass directions (N/S/E/W) is permitted.

    RETURNS

        An empty maze object in the shape of a triangle with
        triangular cells.
    """
    print("triangular maze", f"{base=}, {direction=}")
    grid = DeltaGrid("triangle", base, direction=direction)
    return Maze(grid)

def TrapezoidalMaze(base:int, max_height:int, direction="n") -> Maze:
    """for delta mazes with grid shape trapezoid

    ARGUMENTS

        base - the number of cells along the sides.

        max_height - the maximum length (in cells) for the sidewalls

        direction - the direction of tilt or pointing.  Any of the
            four compass directions (N/S/E/W) is permitted.

    RETURNS

        An empty maze object in the shape of a trapezoid with
        triangular cells.
    """
    print("trapezoidal maze", f"{base=}, {max_height=}, {direction=}")
    grid = DeltaGrid("trapezoid", base, max_height, direction=direction)
    return Maze(grid)

def ParallelogramMaze(base:int, height:int, direction="n") -> Maze:
    """for delta mazes with grid shape parallelogram

    ARGUMENTS

        base - the number of cells along the sides.

        height - the length (in cells) for the sidewalls

        direction - the direction of tilt or pointing.  Any of the
            four compass directions (N/S/E/W) is permitted.

    RETURNS

        An empty maze object in the shape of a trapezoid with
        triangular cells.
    """
    print("parallelogram maze", f"{base=}, {height=}, {direction=}")
    grid = DeltaGrid("parallelogram", base, height, direction=direction)
    return Maze(grid)

def HexagonalMaze(base:int, direction="n") -> Maze:
    """for delta mazes with grid shape (regular) hexagon

    ARGUMENTS

        base - the number of cells along the sides.

        direction - the direction of tilt or pointing.  Any of the
            four compass directions (N/S/E/W) is permitted.

    RETURNS

        An empty maze object in the shape of a regular hexagon with
        triangular cells.
    """
    print("hexagonal maze", f"{base=}, {direction=}")
    grid = DeltaGrid("hexagon", base, direction=direction)
    return Maze(grid)

def create_maze(args:"Namespace") -> Maze:
    """creates the maze object"""
    shapes = {1:"Triangle", 2:"Trapezoid", 3:"Parallelogram",
              4:"Hexagon"}
    shape = args.shape
    specs = args.specification
    way = args.direction
    if args.shape in {1, 4}:
        if len(specs) != 1:
            raise ValueError(f"{shapes[shape]} takes just",
                             "one positional argument.")
        base = specs[0]
        if shape == 1:
            return TriangularMaze(base, direction=way)
        if shape == 4:
            return HexagonalMaze(base, direction=way)
        raise RuntimeError("programming error 1")
    if args.shape in {2, 3}:
        if len(specs) != 2:
            raise ValueError(f"{shapes[shape]} takes two",
                             "positional arguments.")
        base, height = specs
        if shape == 2:
            return TrapezoidalMaze(base, height, direction=way)
        if shape == 3:
            return ParallelogramMaze(base, height, direction=way)
        raise RuntimeError("programming error 2")
    raise ValueError("An unspecified shape entered the scene.")

def carve_maze(maze:Maze, args:"Namespace") -> Maze:
    """carve the maze"""
    alg = args.algorithm
    if alg == "a":
        args.algorithm = "Aldous/Broder"
        from mazes.Algorithms.aldous_broder import AldousBroder
        print(AldousBroder.on(maze))
        return
    if alg == "b":
        args.algorithm = "BFS"
        from mazes.Algorithms.bfs import BFS
        print(BFS.on(maze))
        return
    if alg == "d":
        args.algorithm = "DFS"
        from mazes.Algorithms.dfs_better import DFS
        print(DFS.on(maze))
        return
    if alg == "k":
        args.algorithm = "Kruskal"
        from mazes.Algorithms.kruskal import Kruskal
        print(Kruskal.on(maze))
        return
    if alg == "p":
        args.algorithm = "Prim"
        pr = dict()
        for cell in maze.grid:
            for nbr in cell.neighbors:
                arc = (cell, nbr)
                edge = frozenset(arc)
                if edge in pr:
                    continue
                z = rng.random()
                pr[edge] = z
        from mazes.AGT.primic import primic
        print(primic(maze, pr_map=pr))
        return
    if alg == "s":
        args.algorithm = "simplified Prim"
        from mazes.VGT.sprim import sprim
        print(sprim(maze))
        return
    if alg == "v":
        args.algorithm = "vertex Prim"
        from mazes.VGT.vprim import vprim
        print(vprim(maze))
        return
    if alg == "w":
        args.algorithm = "Wilson"
        from mazes.Algorithms.wilson import Wilson
        print(Wilson.on(maze))
        return
    raise ValueError(f"Unimplemented algorithm: '{alg}'")

def shape(name:str) -> int:
    """returns the integer associated with the given shape"""
    from argparse import ArgumentTypeError
    name = name.lower()
    if name[:1] == "h" or name == "4":
            # must be a hexagon
        return 4
    if name[:1] == "p" or name == "3":
            # must be a parallelogram
        return 3
    if name[:3] == "tra" or name == "2":
            # must be a trapeazoid
        return 2
    if name[:3] == "tri" or name == "1":
            # must be a triangle
        return 1
    msg = f"Unknown shape: '{name}\n"
    msg += "  accepted values: 'triangle', 'trapezoid', 'parallelogram'."
    msg += " 'hexagon'\n"
    msg += "  abbreviations: 1, 2, 3, 4 (respectively)"
    raise ArgumentTypeError(msg)

def direction(name:str) -> str:
    """returns a compass direction"""
    if len(name) == 0:
        raise ValueError
    d = name[0].lower()
    if d in {'n', 's', 'e', 'w'}:
        return d
    raise ValueError

def algorithm(name:str) -> str:
    """returns the algorithm code"""
    if len(name) == 0:
        raise ValueError
    return name[0].lower()

def colormap(maze:Maze, args:"Namespace") -> dict:
    """Djikstra distance coloring

    light blue = far away
    light red = nearby
    """
    from mazes.Algorithms.dijkstra import Dijkstra

    start = list(maze.grid)[0]
    dijkstra = Dijkstra(maze, start)
    farthest = dijkstra.farthest
    d = dijkstra.distance(farthest)
    print(f"Dijkstra: start={start.index}, farthest={farthest.index}",
          f"distance={d}")
    dijkstra = Dijkstra(maze, farthest)
    source, sink = dijkstra.source, dijkstra.farthest
    diameter = dijkstra.distance(sink)
    print(f"Dijkstra: source={source.index}, sink={sink.index}",
          f"{diameter=}")
    #source.label = "S"
    #sink.label = "T"
    #print(maze)
    fills = dict()
    # cold = (0.65, 0.80, 0.9)           # a light blue
    cold = args.cold
    print(f"cold color (RGB): {cold}")
    # hot = (0.99, 0.4, 0.4)             # a light red
    hot = args.hot
    print(f" hot color (RGB): {hot}")
    for cell in maze.grid:
        d = dijkstra.distance(cell)
        t = d / diameter
        rgb = list()
        for i in range(3):
            rgb.append((1-t)*cold[i] + t * hot[i])
        rgb = tuple(rgb)
        fills[cell] = rgb
    return fills

def render(maze:Maze, args:"Namespace"):
    """graphics"""
    from mazes.Graphics.delta import Albumares

    slimy = Albumares(maze)
    fills = dict()
    if args.distance:
        fills = colormap(maze, args)
    slimy.setup(fillcolors=fills)
    if args.title:
        slimy.title(args.title)
    else:
        names = {1:"Triangular", 2:"Trapezoidal", 3:"Parallelogram",
                 4:"Hexagonal",
                 "n":"North", "s":"South", "e":"East", "w":"West"}
        specs = f"b={args.specification[0]}"
        if len(args.specification) > 1:
            specs += f", s={args.specification[1]}"
        way = names[args.direction[0].lower()]
        specs += f", {way}, {args.algorithm}"
        title = f"{names[args.shape]} Delta Maze: {specs}"
        slimy.title(title)
    slimy.draw_maze()
    if args.output:
        print("Saving to:", args.output)
        if args.dpi > 30:
            slimy.plt.savefig(args.output, bbox_inches='tight', dpi=args.dpi)
        else:
            slimy.plt.savefig(args.output, bbox_inches='tight')
    slimy.show()

def parse(argv):
    """parses the command line arguments using argparse"""
    import argparse

    DESC = "Delta maze generator"
    EPI = """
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
    """
    parser = argparse.ArgumentParser(description=DESC, epilog=EPI,
                 formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("specification", nargs='+', type=int, \
        metavar="SPEC",
        help="the required shape description. (base and sometimes height)")
    parser.add_argument("-s", "--shape", type=shape, \
        help="the shape of the grid. The supported shapes are 'triangle'," + \
             " 'trapezoid', 'parallelogram' and 'hexagon'.  These may be" + \
             " abbreviated as 1, 2, 3 or 4, respectively.")
    parser.add_argument("-d", "--direction", type=direction, default="n", \
        help="a compass direction. (north/south/east/west)")
    parser.add_argument("-a", "--algorithm", type=algorithm, \
        default="d",
        help="a string which identifies the maze carving algorithm")
    graphics = parser.add_argument_group("graphics", "output options")
    graphics.add_argument("-D", "--distance", action="store_true", \
        help="color by distance using Djikstra's algorithm")
    graphics.add_argument("-H", "--hot", type=float, nargs=3, \
        default=(0.99, 0.4, 0.4), \
        help="the distance map hot RGB color -- default: 0.99 0.4 0.4")
    graphics.add_argument("-C", "--cold", type=float, nargs=3, \
        default=(0.65, 0.80, 0.9), \
        help="the distance map cold RGB color -- default: 0.65 0.80 0.9")
    graphics.add_argument("--title", type=str, default="", \
        help="an optional title")
    graphics.add_argument("-o", "--output", type=str, default="", \
        help="a file (e.g. maze.png) to save the output (optional)")
    graphics.add_argument("--dpi", type=int, default=-1, \
        help="dots per inch for the saved figure (optional)")
    args = parser.parse_args(argv)
    print(args)
    maze = create_maze(args)
    carve_maze(maze, args)
    render(maze, args)
    return maze

def main():
    """main routine"""
    import sys
    parse(sys.argv[1:])

if __name__ == "__main__":
    main()

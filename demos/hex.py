"""
demos.hex - a demonstatration module/script for sigma (honeycomb) grids
Eric Conrad
Copyright ©2026 by Eric Conrad.  Licensed under GPL.v3.

DESCRIPTION

    This demonstation module produces signa mazes using a small
    collection of maze carving algorithms.

USAGE

    hex.py [-h] [-a ALGORITHM] [-D] [-H HOT HOT HOT] [-C COLD COLD COLD]
              [--title TITLE] [-o OUTPUT] [--dpi DPI]
              rows cols

    Sigma maze generator

    positional arguments:
      rows          the number of 'even' cells in the base
      cols          the number of cells in any column

    options:
      -h, --help    show this help message and exit
      -a ALGORITHM, --algorithm ALGORITHM
                    a string which identifies the maze carving algorithm

    graphics:               output options
      -D, --distance
                    color by distance using Djikstra's algorithm
      -H HOT HOT HOT, --hot HOT HOT HOT
                    the distace map hot RGB color -- default: 0.99 0.4 0.4
      -C COLD COLD COLD, --cold COLD COLD COLD
                    the distace map cold RGB color -- default: 0.65 0.80 0.9
      --title TITLE         an optional title
      -o OUTPUT, --output OUTPUT
                     a file (e.g. maze.png) to save the output (optional)
      --dpi DPI      dots per inch for the saved figure (optional)

    description:

        Sigma mazes are honeycomb mazes -- mazes whose cells are hexagons.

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
from mazes.Grids.hex import HexGrid             # grid
from mazes.maze import Maze                     # maze

def create_maze(args:"Namespace") -> Maze:
    """creates the maze object"""
    rows, cols = args.rows, args.cols
    print(f"honeycomb maze: {rows=}, {cols=}")
    grid = HexGrid(rows, cols)
    print(f"honeycomb maze: #cells = {len(grid)}")
    return Maze(grid)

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
    from mazes.Graphics.hex import Apis

    bee = Apis(maze)
    fills = dict()
    if args.distance:
        fills = colormap(maze, args)
    bee.setup(fillcolors=fills)
    if args.title:
        bee.title(args.title)
    else:
        specs = f"{(args.rows,args.cols)} {args.algorithm}"
        title = f"Sigma Maze: {specs}"
        bee.title(title)
    bee.draw_maze()
    if args.output:
        print("Saving to:", args.output)
        if args.dpi > 30:
            bee.plt.savefig(args.output, bbox_inches='tight', dpi=args.dpi)
        else:
            bee.plt.savefig(args.output, bbox_inches='tight')
    bee.show()

def parse(argv):
    """parses the command line arguments using argparse"""
    import argparse

    DESC = "Sigma maze generator"
    EPI = """
description:

    Sigma mazes are honeycomb mazes -- mazes whose cells are hexagons.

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
    parser.add_argument("rows", type=int, \
        help="the number of 'even' cells in the base")
    parser.add_argument("cols", type=int, \
        help="the number of cells in any column")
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
    # print(maze)
    render(maze, args)
    return maze

def main():
    """main routine"""
    import sys
    parse(sys.argv[1:])

if __name__ == "__main__":
    main()

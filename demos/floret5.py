"""
demos.floret5 - create a floret pentagonal maze using Wilson's algorithm
Eric Conrad
Copyright ©2024 by Eric Conrad.  Licensed under GPL.v3.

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
import mazes
from mazes.Grids.floret5 import Floret5Grid
from mazes.maze import Maze
from mazes.Algorithms.wilson import Wilson
from mazes.Graphics.starfish import Starfish

def make_grid(rows, columns) -> Maze:
    """returns a maze object that is ready for passage carving"""
    print(f"{rows=}, {columns=}, 6 cells per floret | {rows*columns*6} cells")
    return Maze(Floret5Grid(rows, columns))

def carve(maze) -> Wilson.Status:
    """carve the maze"""
    return Wilson.on(maze)

def main(rows:int, cols:int, color='black', output=None):
    """the main entry point"""
    maze = make_grid(rows, cols)
    print(carve(maze))

    starfish = Starfish(maze)
    starfish.setup(color=color)
    title = "Floret Pentagonal Grid/Wilson's Algorithm"
    starfish.title(title)
    starfish.draw_maze()
    starfish.fig.tight_layout()
    if output:
        print(f"Saving to {output}")
        starfish.save_image(output)
    starfish.show()

def parse_args(argv):
    """parse the command line arguments"""
    import argparse

    DESC = "Floret pentagonal maze demonstration"
    EPI = ""
    default_dim = (5, 8)
    parser = argparse.ArgumentParser(description=DESC, epilog=EPI)

    parser.add_argument('-d', '--dim', type=int, nargs=2, \
        default=default_dim, metavar=('ROWS', 'COLS'), \
        help='the numbers of rows and columns in the maze.' \
        + ' Each entry is a floret with six cells' \
        + f'  (Default: {default_dim}.)')

    graphics = parser.add_argument_group('graphics options')
    graphics.add_argument('-p', '--pen', type=str, default='black', \
        help='The pen color.  (Default: black.)')
    graphics.add_argument('-o', '--output', type=str, default=None, \
        help='An image file for the output, e.g. foo.png.' \
        + '  (Default: None.)')

    args = parser.parse_args(argv)
    print("command line input:")
    print(f"    {argv=}")
    print("argparse output:")
    print(f"    {args=}")
    rows, cols = args.dim
    main(rows, cols, args.pen, args.output)

if __name__ == "__main__":
    import sys
    parse_args(sys.argv[1:])

# end module demos.dfs

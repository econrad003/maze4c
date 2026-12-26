"""
mazes.tests.oblong_weave - a simple test of the oblong weave grid driver
Eric Conrad
Copyright ©2026 by Eric Conrad.  Licensed under GPL.v3.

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

        # imports
from mazes.Grids.oblong_weave import WeaveMaze, OverCell
from mazes.Algorithms.wilson import Wilson
from mazes.Graphics.oblong_weave import Argiope

        # create the grid
m, n = 13, 19
maze = WeaveMaze(m, n, detach_bias=0.2, hv_bias=m/(m+n))
tunnels = maze.check_tunnels()
for tunnel in tunnels:
    tunnel.under.label = "T"
print(maze)                     # display the empty grid

        # carve the maze
print(Wilson.on(maze))
tunnels = maze.check_tunnels()
for tunnel in tunnels:
    tunnel.under.label = "X"
print(maze)                     # display the completed maze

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

        # remove the problem tunnels
maze.remove_bad_tunnels()
print(maze)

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

print("If there are long tunnels with dead ends, remove_bad_tunnels might")
print("need to be run several times.")

        

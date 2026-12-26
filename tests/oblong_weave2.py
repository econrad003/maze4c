"""
mazes.tests.oblong_weave2 - another simple test of the oblong weave grid driver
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
from mazes.Grids.oblong_weave import WeaveMaze
from mazes.Algorithms.kruskal import Kruskal
from mazes.Graphics.oblong_weave import Argiope

        # create the grid
m, n = 13, 19
maze = WeaveMaze(m, n, detach_bias=0.5, hv_bias=0.75)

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

        # carve the maze
print(Kruskal.on(maze))

fills = dict()
tunnels = maze.check_tunnels()
for tunnel in tunnels:
    fills[tunnel.under] = "plum"

        # sketch the maze
spider = Argiope(maze)
spider.setup(fillcolors=fills)
spider.title("Oblong Weave/Kruskal's Algorithm")
spider.draw_maze()
spider.fig.tight_layout()
spider.show()


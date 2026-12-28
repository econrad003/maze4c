"""
tests.inset1 - a simple test of the oblong weave grid driver for insets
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
from matplotlib.colors import to_rgb
from mazes.Grids.oblong import OblongGrid
from mazes.maze import Maze
from mazes.Algorithms.wilson import Wilson
from mazes.tools.distance_map import DistanceColoring
from mazes.Graphics.oblong_weave import Argiope

        # create the grid
m, n = 13, 19
maze = Maze(OblongGrid(m, n))

        # carve the maze
print(Wilson.on(maze))

        # create a colormap
crimson = to_rgb("crimson")
skyblue = to_rgb("skyblue")
goldenrod = to_rgb("goldenrod")
colormap = DistanceColoring(maze, crimson, skyblue, goldenrod)

        # sketch the maze
spider = Argiope(maze)
spider.setup(fillcolors=colormap.gradients)
spider.title("Wilson's Algorithm/Inset=0.2")
spider.draw_maze()
spider.fig.tight_layout()
spider.show()

        # sketch the maze
spider = Argiope(maze)
spider.setup(fillcolors=colormap.gradients, inset=0.1)
spider.title("Wilson's Algorithm/Inset=0.1")
spider.draw_maze()
spider.fig.tight_layout()
spider.show()

        # sketch the maze
spider = Argiope(maze)
spider.setup(fillcolors=colormap.gradients, inset=0.3)
spider.title("Wilson's Algorithm/Inset=0.3")
spider.draw_maze()
spider.fig.tight_layout()
spider.show()

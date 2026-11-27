"""
mazes.Graphics.hex - a simple graphics driver for the hexagonal grid
Eric Conrad
Copyright ©2026 by Eric Conrad.  Licensed under GPL.v3.

DESCRIPTION

    This module mimics the string form for a hexagonal grid using
    matplotlib and the spider graphics driver.  It does not support
    one-way connections or insets. One class is defined:

        Apis -- named after the family of insects which includes
            the honeybee.

    Much of the code was lifted verbatim from module
    mazes.Graphics.oblong1. The main changes are in the fill and
    draw_maze methods.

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
from math import sqrt
SQRT_3 = sqrt(3)

from mazes.Grids.hex import DN, FD, FU, UP, BU, BD
WAYS = (DN, FD, FU, UP, BU, BD)

from mazes.maze import Maze
from mazes.Graphics.matplot_driver import Spider as Insect

class Apis(Insect):
    """the honeybee driver for honeycomb mazes"""

    __slots__ = ("__maze", "__grid", "__fill")

    def __init__(self, maze:Maze):
        """constructor"""
        super().__init__()
        self.__maze = maze
        self.__grid = maze.grid
        self.__fill = {}

    def setup(self, color='black', aspect='equal', display_axes=False,
              fillcolors=None):
        """setup for the plot"""
        self.color(color)
        if aspect:
            self.ax.set_aspect(aspect)
        if not display_axes:
            self.plt.axis('off')
        if fillcolors:
            if not isinstance(fillcolors, dict):
                raise TypeError("'fillcolors' must be a dictionary {cell:fill}")
            self.__fill = fillcolors

    @property
    def maze(self):
        """returns the maze"""
        return self.__maze

    @maze.setter
    def maze(self, new_maze):
        """changes the maze"""
        self.__maze = new_maze
        self.__grid = new_maze.grid
        return self.__maze

    @property
    def grid(self):
        """returns the maze"""
        return self.__grid

            #
            #   GEOMETRY NOTES
            #
            #   Class HexGrid uses the Cartesian coordinates of the
            #   center of the cell as an index -- with one small
            #   modification -- the y coordinate needs to be multiplied
            #   by the square root of 3.
            #
            #              edge = 2                1   1
            #              --------               ---+---
            #               \    /                   |  apothem = √3
            #                \  / radius = 2         |
            #                 \/                     |
            #
            #   The hexagon can be divided into 6 equilateral triangles
            #   with the center and two consecutive vertices of the
            #   regular hexagon as their vertices.
            #
            #   Let the center be (x, y√3).  Then we have the follow
            #   edges (counterclockwise):
            #
            #           EDGE            A               B
            #       down            (x-1, (y-1)√3)  (x+1, (y-1)√3)
            #       forward down    (x+1, (y-1)√3)  (x+2, y√3)
            #       forward up      (x+2, y√3)      (x+1, (y+1)√3)
            #       up              (x+1, (y+1)√3)  (x-1, (y-1)√3)
            #       backward up     (x-1, (y-1)√3)  (x-2, y√3)
            #       backward down   (x-2, y√3)      (x-1, (y-1)√3)

    def vertices(self, x, y):
        """return the hexagon as a lists of its coordinates"""
        xs = [x-1, x+1, x+2, x+1, x-1, x-2, x-1]
        y1, y2, y3 = (y-1)*SQRT_3, y*SQRT_3, (y+1)*SQRT_3
        ys = [y1, y1, y2, y3, y3, y2, y1]
        return xs, ys

    def fill(self, cell, x, y, color):
        """fill cell with color"""
        xs, ys = self.vertices(x, y)
        self.fill_polygon(xs, ys, color=color)

    def draw_maze(self, origin=(0,0)):
        """draws the maze"""
        h, k = origin
        k = k / SQRT_3
        for cell in self.__fill:
            if cell not in self.__grid:
                continue
            x, y = cell.index
            self.fill(cell, x+h, y+k, self.__fill[cell])

        drawn = set()
        for cell in self.__grid:
            x, y = cell.index
            x, y = x+h, y+k
            xs, ys = self.vertices(x, y)
            for i in range(6):
                nbr = cell[WAYS[i]]
                if nbr == None:             # hard boundary
                    x1, x2 = xs[i], xs[i+1]
                    y1, y2 = ys[i], ys[i+1]
                    self.goto(x1, y1)
                    self.draw_segment(x2, y2)
                    continue
                edge = frozenset((cell, nbr))
                if edge in drawn:
                    continue                # already drawn
                drawn.add(edge)
                x1, x2 = xs[i], xs[i+1]
                y1, y2 = ys[i], ys[i+1]
                if cell.is_linked(nbr):
                    self.inset(x1, x2, y1, y2)
                else:
                    self.goto(x1, y1)
                    self.draw_segment(x2, y2)

    def inset(self, x1, x2, y1, y2):
        """inset edge"""
        pass                # ignored for now

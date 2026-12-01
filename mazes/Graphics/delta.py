"""
mazes.Graphics.delta - a simple graphics driver for delta grids
Eric Conrad
Copyright ©2026 by Eric Conrad.  Licensed under GPL.v3.

DESCRIPTION

    This module mimics the string form for delta grids using
    matplotlib and the spider graphics driver.  It does not support
    one-way connections or insets. One class is defined:

        Albumares -- named after a genus in the extinct phylum
            Trilobozoa.  The trilobozoans exhibited three-fold
            radial symmetry and flourished in the latter part of
            the Ediacaran era (635 - 539 million years ago).
            The Albumares exhibited three radiating ridges which
            separated body into three parts.   Albumares brunsae
            was about 13 mm (or 1/2 inch) in diameter. [1]

    Much of the code was lifted verbatim from module mazes.Graphics.hex
    (derived in turn from mazes.Graphics.oblong1. The main changes are
    in the fill and draw_maze methods.

REFERENCES

    [1] "Trilobozoa", in Wikipedia. 21 July 2026. Web.
        Accessed 29 November 2026.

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
HSQRT_3 = sqrt(3) / 2

from mazes.maze import Maze
from mazes.Graphics.matplot_driver import Spider as Trilobozoan

WAYS = ("AB", "BC", "AC")

class Albumares(Trilobozoan):
    """the trilateral driver for delta mazes"""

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
            #   Class DeltaGrid uses the Cartesian coordinates of the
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

    def scale(self, xy) -> tuple:
        """rescale the coordinates"""
        x, y = xy
        if self.grid._direction in {'e', 'w'}:
            return x * HSQRT_3, y
        return x, y * HSQRT_3

    def vertices(self, cell, h, k):
        """return the cell as lists of its coordinates"""
        A = self.scale(cell.A)
        B = self.scale(cell.B)
        C = self.scale(cell.C)
        xs = [A[0]+h, B[0]+h, C[0]+h, A[0]+h]
        ys = [A[1]+k, B[1]+k, C[1]+k, A[1]+k]
        return xs, ys

    def fill(self, cell, h, k, color):
        """fill cell with color"""
        xs, ys = self.vertices(cell, h, k)
        self.fill_polygon(xs, ys, color=color)

    def draw_maze(self, origin=(0,0)):
        """draws the maze"""
        h, k = origin
        for cell in self.__fill:
            if cell not in self.__grid:
                continue
            self.fill(cell, h, k, self.__fill[cell])

        drawn = set()
        for cell in self.__grid:
            xs, ys = self.vertices(cell, h, k)
            for i in range(3):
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

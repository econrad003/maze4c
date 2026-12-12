"""
mazes.Graphics.starfish - a graphics driver for polygon/polygram grids
Eric Conrad
Copyright ©2026 by Eric Conrad.  Licensed under GPL.v3.

DESCRIPTION

    This module supports grids that are built from convex polygons and
    stars using grid syntax similar to that used in module
    mazes.grids.kepler5.

    The driver uses matplotlib and is derived from the spider graphics
    driver.  One class is defined:

        Starfish -- named after the five-pointed echinoderm.

    The code makes use of geometry that is built into the cells.  In
    particular, it makes use of the following features:

        property "is_a_star" - returns a boolean
            returns True if the cell has support for star methods

        property "n" - the number of nodes for polygons or half
            of the number for stars.

        property "node" - returns coordinates
            for polygons, these are the vertices starting with an
                an arbitrarily chosen vertex 0
            for stars, these are the even vertices,

        property "P" - returns coordinates  (stars only)
            returns the odd vertices (or points) for a star.

        property "O" - returns coordinates
            returns the nominal center of a polygon or a star

        property "__getitem__" - returns a grid connection
            the inputs are integers
            for a polygon with n vertices, the input values are
                reduced modulo n.  Grid edge k is the edge between
                nodes k and k+1.
            for a star with 2n vertices, the even vertices are
                vertices in the central polygon and the odd vertices
                are the points.  Input values are reduced modulo
                2n.  Even inputs are arcs with even-odd counterclockwise
                vertex (or node -> P pairs) while odd inputs are
                P -> node counterclockwise pairs.
            passages must be defined on grid edges.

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
from mazes import Cell, Grid
from mazes.maze import Maze
from mazes.Graphics.matplot_driver import Spider as Echinoderm

class Starfish(Echinoderm):
    """the starfish driver for Kepler5 and similarly defined mazes"""

    __slots__ = ("__maze", "__grid", "__fill", "__star_color", "__inset")

    def __init__(self, maze:Maze):
        """constructor"""
        super().__init__()
        self.__maze = maze
        self.__grid = maze.grid
        self.star_color = "yellow"
        self.__inset = 0.15 
        self.__fill = {}

    @property
    def star_color(self) -> (str, None):
        """returns the current star color (normally yellow)"""
        return self.__star_color

    @star_color.setter
    def star_color(self, color:(str, None)):
        """returns the current star color (normally yellow)"""
        self.__star_color = color

    def setup(self, color='black', aspect='equal', display_axes=False,
              fillcolors=None, **kwargs):
        """setup for the plot"""
        self.color(color)
        if "star_color" in kwargs:
            self.star_color = kwargs["star_color"]
        if "inset" in kwargs:
            inset = kwargs["inset"]
            if inset >= 0 and inset < 0.4:
                self.__inset = inset
            else:
                raise ValueError("inset value must be in [0, 0.4)")
        if aspect:
            self.ax.set_aspect(aspect)
        if not display_axes:
            self.plt.axis('off')
        if fillcolors:
            if not isinstance(fillcolors, dict):
                raise TypeError("'fillcolors' must be a dictionary {cell:fill}")
            self.__fill = fillcolors

    @property
    def maze(self) -> Maze:
        """returns the maze"""
        return self.__maze

    @maze.setter
    def maze(self, new_maze):
        """changes the maze"""
        self.__maze = new_maze
        self.__grid = new_maze.grid
        return self.__maze

    @property
    def grid(self) -> Grid:
        """returns the maze"""
        return self.__grid

    @staticmethod
    def nodes(cell:Cell, h, k) -> "(xs, ys)":
        """returns the nodes in a cell

        Uses: cell.node() and, for stars, cell.P()
        """
        xs = list()
        ys = list()
        if cell.is_a_star:
            x, y = cell.node(0)
            xs.append(x+h)
            ys.append(y+k)
            for i in range(cell.n):
                x, y = cell.P(i)
                xs.append(x+h)
                ys.append(y+k)
                x, y = cell.node(i+1)
                xs.append(x+h)
                ys.append(y+k)
        else:
            x, y = cell.node(0)
            xs.append(x+h)
            ys.append(y+k)
            for i in range(cell.n):
                x, y = cell.node(i+1)
                xs.append(x+h)
                ys.append(y+k)
        return tuple(xs), tuple(ys)

    def fill_cells(self, h, k):
        """fill cells with color"""
        if self.__fill or self.__star_color:
            pass
        else:
            return                      # no fills
        for cell in self.grid:
            color = self.__fill.get(cell)
            if not color and cell.is_a_star:
                color = self.star_color
            if color:
                xs, ys = self.nodes(cell, h, k)
                self.fill_polygon(xs, ys, color=color)

    def inset(self, x0, x1, y0, y1):
        """draw a passage

        Precondition:
            the current location is (x0, y0)
        """
        if self.__inset == 0:
            return
        p = self.__inset                    # lighter weight
        q = 1 - self.__inset                # heavier weight
        x2, y2 = q*x0 + p*x1, q*y0 + p*y1
        self.draw_segment(x2, y2)
        x2, y2 = p*x0 + q*x1, p*y0 + q*y1
        self.goto(x2, y2)
        self.draw_segment(x1, y1)

    def draw_cell(self, cell:Cell, h, k):
        """display a polygonal cell"""
        xs, ys = self.nodes(cell, h, k)
        n = len(xs) - 1
        for i in range(n):
            x0, y0 = xs[i], ys[i]
            x1, y1 = xs[i+1], ys[i+1]
            nbr = cell[i]
            self.goto(x0, y0)
            if nbr == None:                 # hard boundary
                self.draw_segment(x1, y1)
            elif cell.is_linked(nbr):
                self.inset(x0, x1, y0, y1)
            else:
                self.draw_segment(x1, y1)

    def draw_maze(self, origin=(0,0)):
        """draws the maze"""
        h, k = origin
        self.fill_cells(h, k)

        for cell in self.grid:
            self.draw_cell(cell, h, k)

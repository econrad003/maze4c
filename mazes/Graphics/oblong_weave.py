"""
mazes.Graphics.oblong_weave - a graphics driver for the oblong weave grid
Eric Conrad
Copyright ©2026 by Eric Conrad.  Licensed under GPL.v3.

DESCRIPTION

    This module produces an inset grid suitable for 4-connected oblong and
    oblong weave mazes.  It does not support one-way connections.
    One class is defined:

        Argiope -- named after the genus which contains the yellow garden
    spider (Argiope aurantia), known in part for its durable web.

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

MODIFICATIONS

    24 December 2026 - initial version; largely copied from the Pholcidae
        driver in module maze.Graphics.oblong1.
"""

from mazes.maze import Maze
from mazes.Graphics.matplot_driver import Spider

    # The driver handles three types of cells:
    #       OverCell (subclass of SquareCell)
    #       UnderCell (subclass of SquareCell)
    #       SquareCell - assumed if the cell is not an instance of either
    #           OverCell or UnderCell
    # The following cell methods are used:
    #       OverCell.over - to access a cell's UnderCell instance
    #       UnderCell.under - to access the OverCell instance in the fill
    #           method
    #       SquareCell.south/east/north/west
    #       Cell.index - cell coordinates
    # UnderCell instances are ignored when iterating through the grid. They
    # are accessed directly through the parent OverCell instance (using the
    # over method) and sketched at the same time.

from mazes.Grids.oblong_weave import OverCell, UnderCell

class Argiope(Spider):
    """The black and yellow garden spider of drivers

    The yellow garden spider is marked by black and yellow bands.  It weaves a
    sturdy web. They do bite when harassed, but the venom is generally harmless.
    They are found throughout much of North America, from southern Canada south
    into Central America.
    """

    __slots__ = ("__maze", "__grid", "__fill", "__inset",
                 "__blocked", "__open")

    def __init__(self, maze:Maze):
        """constructor"""
        super().__init__()
        self.__maze = maze
        self.__grid = maze.grid
        self.__fill = {}
        self.__inset = 0.15
        self.__blocked = 'red'
        self.__open = 'green'
        self.color('black')

    def setup(self, color='black', aspect='equal', display_axes=False,
              fillcolors=None, inset:float=0.20, barriers='red',
              open_tunnel='green'):
        """setup for the plot"""
        self.color(color)
        self.__blocked = barriers
        self.__open = open_tunnel
        if aspect:
            self.ax.set_aspect(aspect)
        if not display_axes:
            self.plt.axis('off')
        if fillcolors:
            if not isinstance(fillcolors, dict):
                raise TypeError("'fillcolors' must be a dictionary {cell:fill}")
            self.__fill = fillcolors
        if 0.05 < inset < 0.45:
            self.__inset = inset
        else:
            raise ValueError("The inset must be between 0.05 and 0.45")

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

    def draw_maze(self, origin=(0,0)):
        """draws the maze"""
        h, k = origin
        for cell in self.__fill:
            if cell not in self.__grid:
                continue
            if isinstance(cell, UnderCell):
                y, x = cell.under.index
                x, y = 10*x+h, 10*y+k
                self.fill_tunnel(cell, x, y, self.__fill[cell])
            else:
                y, x = cell.index
                x, y = 10*x+h, 10*y+k
                self.fill(cell, x, y, self.__fill[cell])

        for cell in self.__grid:
            if isinstance(cell, UnderCell):
                continue
            y, x = cell.index
            x, y = 10*x+h, 10*y+k
            self.draw(cell, x, y)

    def draw(self, cell, x, y):
        """determine the type of drawing"""
        if isinstance(cell, OverCell) and cell.over:
            under = cell.over
            _, way = under.index
            if way == "EW":
                self.draw_EW_weave(cell, under, x, y)
            elif way == "NS":
                self.draw_NS_weave(cell, under, x, y)
            else:
                raise RuntimeError("undefined weave")
        else:
            self.draw_weaveless(cell, x, y)

    def draw_weaveless(self, cell, x, y):
        """there is no undercell"""
        inset = self.__inset
        a = inset*10
        b = 10 - a
        c = 10
            # south edge
        x0, y0 = x+a, y+a                   # SW corner
        x1, y1 = x+a, y                     # passage
        x2, y2 = x+b, y                     # passage
        x3, y3 = x+b, y+a                   # SE corner
        self.weaveless_edge(cell,cell.south,
                            (x0, y0), (x1, y1), (x2, y2), (x3, y3))
            # east edge
        x0, y0 = x+b, y+a                   # SE corner
        x1, y1 = x+c, y+a                   # passage
        x2, y2 = x+c, y+b                   # passage
        x3, y3 = x+b, y+b                   # NE corner
        self.weaveless_edge(cell, cell.east,
                            (x0, y0), (x1, y1), (x2, y2), (x3, y3))
            # north edge
        x0, y0 = x+b, y+b                   # NE corner
        x1, y1 = x+b, y+c                   # passage
        x2, y2 = x+a, y+c                   # passage
        x3, y3 = x+a, y+b                   # NW corner
        self.weaveless_edge(cell, cell.north,
                            (x0, y0), (x1, y1), (x2, y2), (x3, y3))
            # west edge
        x0, y0 = x+a, y+b                   # NW corner
        x1, y1 = x, y+b                     # passage
        x2, y2 = x, y+a                     # passage
        x3, y3 = x+a, y+a                   # SE corner
        self.weaveless_edge(cell, cell.west,
                            (x0, y0), (x1, y1), (x2, y2), (x3, y3))

    def weaveless_edge(self, cell, nbr, P0, P1, P2, P3):
        """draw the edge"""
        if nbr and not nbr.hidden and cell.is_linked(nbr):
                # passage
            x, y = P0
            self.goto(x, y)
            x, y = P1
            self.draw_segment(x, y)
            x, y = P2
            self.goto(x, y)
            x, y = P3
            self.draw_segment(x, y)
        else:
                # not a passage
            x, y = P0
            self.goto(x, y)
            x, y = P3
            self.draw_segment(x, y)

    def draw_EW_weave(self, cell, under, x, y):
        """there is an undercell proceeding east and west"""
        inset = self.__inset
        a = inset*10
        b = 10 - a
        c = 10
        d = 5
            # south edge
        x0, y0 = x+a, y+a                   # SW corner
        x1, y1 = x+a, y                     # passage
        x2, y2 = x+b, y                     # passage
        x3, y3 = x+b, y+a                   # SE corner
        self.weaveless_edge(cell, cell.south,
                            (x0, y0), (x1, y1), (x2, y2), (x3, y3))
            # east edge
        x0, y0 = x+b, y+a                   # SE corner
        x1, y1 = x+c, y+a                   # passage
        x2, y2 = x+c, y+b                   # passage
        x3, y3 = x+b, y+b                   # NE corner
        x4, y4 = x+b, y+d                   # middle mark
        x5, y5 = x+c, y+d                   # middle mark
        self.woven_edge(under, under.east,
                        (x0, y0), (x1, y1), (x2, y2), (x3, y3),
                        (x4, y4), (x5, y5))
            # north edge
        x0, y0 = x+b, y+b                   # NE corner
        x1, y1 = x+b, y+c                   # passage
        x2, y2 = x+a, y+c                   # passage
        x3, y3 = x+a, y+b                   # NW corner
        self.weaveless_edge(cell, cell.north,
                            (x0, y0), (x1, y1), (x2, y2), (x3, y3))
            # west edge
        x0, y0 = x+a, y+b                   # NW corner
        x1, y1 = x, y+b                     # passage
        x2, y2 = x, y+a                     # passage
        x3, y3 = x+a, y+a                   # SE corner
        x4, y4 = x+a, y+d                   # middle mark
        x5, y5 = x, y+d                     # middle mark
        self.woven_edge(under, under.west,
                        (x0, y0), (x1, y1), (x2, y2), (x3, y3),
                        (x4, y4), (x5, y5))

    def draw_NS_weave(self, cell, under, x, y):
        """there is an undercell proceeding north and south"""
        inset = self.__inset
        a = inset*10
        b = 10 - a
        c = 10
        d = 5
            # south edge
        x0, y0 = x+a, y+a                   # SW corner
        x1, y1 = x+a, y                     # passage
        x2, y2 = x+b, y                     # passage
        x3, y3 = x+b, y+a                   # SE corner
        x4, y4 = x+d, y+a                   # middle mark
        x5, y5 = x+d, y                     # middle mark
        self.woven_edge(under, under.south,
                        (x0, y0), (x1, y1), (x2, y2), (x3, y3),
                        (x4, y4), (x5, y5))
            # east edge
        x0, y0 = x+b, y+a                   # SE corner
        x1, y1 = x+c, y+a                   # passage
        x2, y2 = x+c, y+b                   # passage
        x3, y3 = x+b, y+b                   # NE corner
        self.weaveless_edge(cell, cell.east,
                            (x0, y0), (x1, y1), (x2, y2), (x3, y3))
            # north edge
        x0, y0 = x+b, y+b                   # NE corner
        x1, y1 = x+b, y+c                   # passage
        x2, y2 = x+a, y+c                   # passage
        x3, y3 = x+a, y+b                   # NW corner
        x4, y4 = x+d, y+b                   # middle mark
        x5, y5 = x+d, y+c                   # middle mark
        self.woven_edge(under, under.north,
                        (x0, y0), (x1, y1), (x2, y2), (x3, y3),
                        (x4, y4), (x5, y5))
            # west edge
        x0, y0 = x+a, y+b                   # NW corner
        x1, y1 = x, y+b                     # passage
        x2, y2 = x, y+a                     # passage
        x3, y3 = x+a, y+a                   # SE corner
        self.weaveless_edge(cell, cell.west,
                            (x0, y0), (x1, y1), (x2, y2), (x3, y3))

    def woven_edge(self, cell, nbr, P0, P1, P2, P3, P4, P5):
        """draw the edge"""
        if nbr and not nbr.hidden and cell.is_linked(nbr):
                # passage
            x, y = P0
            self.goto(x, y)
            x, y = P1
            self.draw_segment(x, y, color=self.__open)  # open door
            x, y = P2
            self.goto(x, y)
            x, y = P3
            self.draw_segment(x, y, color=self.__open)  # open door
            x, y = P4
            self.goto(x, y)
            x, y = P5
            self.draw_segment(x, y, color=self.__open)  # open door
            x, y = P0
            self.goto(x, y)
            x, y = P3
            self.draw_segment(x, y, color=self.__open)  # bridge
        else:
                # barrier
            x, y = P0
            self.goto(x, y)
            x, y = P1
            self.draw_segment(x, y, color=self.__blocked)
            x, y = P2
            self.draw_segment(x, y, color=self.__blocked)
            x, y = P3
            self.draw_segment(x, y, color=self.__blocked)
            x, y = P0
            self.draw_segment(x, y)

                # fill a cell
    def fill(self, cell, x, y, color):
        """fill cell with color"""
        inset = self.__inset
        a = inset*10
        b = 10 - a
        xs = [x+a, x+b, x+b, x+a]
        ys = [y+a, y+a, y+b, y+b]
        self.fill_polygon(xs, ys, color=color)


                # fill a tunnel
    def fill_tunnel(self, cell, x, y, color):
        """fill cell with color"""
        inset = self.__inset
        a = inset*10
        b = 10 - a
        c = 10
        _, way = cell.index
        if way == 'EW':
            xs = [x, x+a, x+a, x]
            ys = [y+a, y+a, y+b, y+b]
            self.fill_polygon(xs, ys, color=color)
            xs = [x+b, x+c, x+c, x+b]
            ys = [y+a, y+a, y+b, y+b]
            self.fill_polygon(xs, ys, color=color)
        elif way == 'NS':
            xs = [x+a, x+b, x+b, x+a]
            ys = [y, y, y+a, y+a]
            self.fill_polygon(xs, ys, color=color)
            xs = [x+a, x+b, x+b, x+a]
            ys = [y+b, y+b, y+c, y+c]
            self.fill_polygon(xs, ys, color=color)
        else:
            pass

# end module mazes.Graphics.oblong_weave

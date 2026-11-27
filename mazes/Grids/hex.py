"""
mazes.Grids.hex - base class implementation for regular hexagonal grids
Eric Conrad
Copyright ©2024 by Eric Conrad.  Licensed under GPL.v3.

DESCRIPTION

    An regular hexagonal (or sigma) grid is a maze in whose cells are
    arranged in a regular honeycomb lattice.  Each interior cell has six
    neigbors.

WHY SIGMA?

    I'm not sure why they're known as sigma grids.  I think the name
    is based on the lower case Greek letter sigma (σ) whose flat top,
    with a little imagination, suggests a regular hexagon.  But it might
    simply be that sigma is the Greek letter s and, in English, the
    number six starts with the letter s. The same holds in Latin where
    the number six is "sex".

    Note that the classical Greek word for hexagon is "ἑξαγωνικόν"
    and starts with the Greek letter epsilon (ε) - a short e.  The
    accent atop the epsilon is a breath mark which we render in Latin
    characters as "h" -- so "ἑξαγωνικόν" is "hexagōnikon".

    In modern Greek, the word is "εξάγωνο" or "exagōno".

    If the reason is that "six" or "sex" starts with the sigma sound,
    then I will be disappointed.  After all, sigma is a Greek letter.

REFERENCES

    [1] Jamis Buck.  Mazes for Programmers.  2015 (Pragmatic Bookshelf).
        Book (978-1-68050-055-4).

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

DN, FD, FU, UP, BU, BD = ("down", "fwd-down", "fwd-up",
                          "up", "bkwd-up", "bkwd-dn")

class HexCell(Cell):
    """regular hexagonal cell"""

    @property
    def down(self):
        """down getter"""
        return self[DN]

    @down.setter
    def down(self, cell:Cell):
        """down setter"""
        self[DN] = cell

    @property
    def forward_down(self):
        """forward down getter"""
        return self[FD]

    @forward_down.setter
    def forward_down(self, cell:Cell):
        """forward down setter"""
        self[FD] = cell

    @property
    def forward_up(self):
        """forward up getter"""
        return self[FU]

    @forward_up.setter
    def forward_up(self, cell:Cell):
        """forward up setter"""
        self[FU] = cell

    @property
    def up(self):
        """up getter"""
        return self[UP]

    @up.setter
    def up(self, cell:Cell):
        """up setter"""
        self[UP] = cell

    @property
    def backward_up(self):
        """backward up getter"""
        return self[BU]

    @backward_up.setter
    def backward_up(self, cell:Cell):
        """backward up setter"""
        self[BU] = cell

    @property
    def backward_down(self):
        """backward down getter"""
        return self[BD]

    @backward_down.setter
    def backward_down(self, cell:Cell):
        """backward down setter"""
        self[BD] = cell

class HexGrid(Grid):
    """regular hexagonal grid"""

    __slots__ = ("__rows", "__cols", "__rowstats", "__colstats",
                 "__debug")

    CELL = HexCell

        # CONSTRUCTION AND INITIALIZATION

    def _parse_args(self, rows:int, cols:int, *args, debug:bool=False,
                    **kwargs):
        """argument parser for OblongGrid class

        POSITIONAL ARGUMENTS

            rows - the number of rows

            cols - the number of cells in the bottom row.

        The rows are not connected in chains.  The actual number
        of cells will generally be larger than the product of the
        given numbers of rows and columns.

        The additional arguments are discarded, at least for now.
        """
        self.__rows = rows
        self.__cols = cols
        self.__rowstats = dict()
        self.__colstats = dict()
        self.__debug = debug

    def rowstat(self, row:int, parity:int=0) -> (tuple, None):
        """returns the specifications for the specified row

        The default parity is even.  For odd parity, use parity=1.
        If the (row, parity) pair does not determine a row, then
        the value None is returned.

        A valid (row, parity) pair yields a tuple consisting of
        the following statistics:

            x1 - the x coordinate of the center of the leftmost cell
            x2 - the x coordinate of the center of the rightmost cell
            y - the y coordinate of the cell centers
            n - the number of cells in the row
            dx - the horizontal separation (6)

        The index of the row's leftmost cell is (x1,y).  The second
        cell from the left has index (x1+dx,y).

        The index of the row's rightmost cell is (x2,y).  The second
        cell from the right has index (x1-dx,y).

        The odd parity stats can be inferred from the even parity stats,
        and vice versa:

                Even -> Odd
                --------------------------------------------------------
                x1=2    x1+3=5   horizontal center of the leftmost cell
                x2      x2-3     horizontal center of the rightmost cell
                y       y+1      vertical center of all the cells
                n       n        the number of cells (columns)
                dx=6    dx=6     the horizontal separation

        Each cell is indexed using integers which represent the Cartesan
        coordinate of its geometric center.  The cell with index (x,y)
        has center (x, y√3).  The geometric sides (i.e. the edges have
        width 2.  Geometrically speaking, each cell is a regular hexagon.

        The rows are numbered from 0 through m-1 for the even rows;
        likewise for the odd rows.
        """
        packet = (row, parity)
        return self.__rowstats.get(packet, None)

    def _set_row(self, row:int, parity:int, *args):
        """set the row information

        In the base class (HexGrid), the arguments are as follows:
            x1 - the x coordinate of the center of the leftmost cell
            x2 - the x coordinate of the center of the rightmost cell
            y - the y coordinate of the cell centers
            n - the number of cells in the row
            dx - the horizontal separation (6)
        """
        self.__rowstats[row, parity] = args

    def colstat(self, column:int, parity:int=0) -> (tuple, None):
        """returns the specifications for the specified column

        The default parity is even.  For odd parity, use parity=1.
        If the (column, parity) pair does not determine a column,
        then the value None is returned.

        A valid (column, parity) pair yields a tuple consisting of
        the following statistics:

            x - the x coordinate of the cell centers
            y1 - the y coordinate of the center of the bottom cell
            y2 - the y coordinate of the center of the top cell
            m - the number of cells in the column
            dy - the vertical separation (2)

        The index of the row's bottom cell is (x,y1).  The second
        cell from the bottom has index (x,y1+dy).

        The index of the row's top cell is (x,y2).  The second cell
        from the top has index (x,y2-dy).

        The odd parity stats can be inferred from the even parity stats,
        and vice versa:

                Even -> Odd
                ---------------------------------------------------
                x       x+1      horizontal center of all the cells
                y1=1    y1+1=2   verical center of the bottom cell
                y2      y2-1     vertical center of the top cell
                m       m        the number of cells (rows)
                dy=2    dy=2     the vertical separation

        Each cell is indexed using integers which represent the Cartesan
        coordinate of its geometric center.  The cell with index (x,y)
        has center (x, y√3).  The geometric sides (i.e. the edges have
        width 2.  Geometrically speaking, each cell is a regular hexagon.

        The columns are numbered from 0 through n-1 for the even columns;
        likewise for the odd columns.
        """
        packet = (column, parity)
        return self.__colstats.get(packet, None)

    def _set_column(self, column:int, parity:int, *args):
        """set the column information

        In the base class (HexGrid), the arguments are as follows:
            x - the x coordinate of the cell centers
            y1 - the y coordinate of the center of the bottom cell
            y2 - the y coordinate of the center of the top cell
            m - the number of cells in the column
            dy - the vertical separation (2)
        """
        self.__colstats[column, parity] = args

    def _initialize(self):
        """initialization"""
                # initialize the even rows
        evens = 0
        m = self.__rows
        n = self.__cols
        sep = 6
        x1 = 2
        for i in range(m):
            x2 = x1 - sep
            y = 2*i + 1
            for j in range(n):
                x2 += 6
                index = (x2, y)
                self[index] = self.newcell(index)
                self[index].label = ""
            self._set_row(i, 0, x1, x2, y, n, sep)
        if self.__debug:
            print(f"{m*n} even parity cells")
        x = 2
        y1, y2 = 1, 2*m - 1
        for j in range(n):
            self._set_column(j, 0, x, y1, y2, m, 2)
            x += sep
                # initialize the odd rows
        m = self.__rows
        n = self.__cols
        x1 = 5
        for i in range(m):
            x2 = x1 - sep
            y = 2*i + 2
            for j in range(n):
                x2 += sep
                index = (x2, y)
                self[index] = self.newcell(index)
                self[index].label = ""
            self._set_row(i, 1, x1, x2, y, n, sep)
        if self.__debug:
            print(f"{m*n} odd parity cells")
        x = 5
        y1, y2 = 2, 2*m
        for j in range(n):
            self._set_column(j, 1, x, y1, y2, m, 2)
            x += sep

    def _configure(self):
        """confgure"""
        arcs = 0

        def set_if(cell, way, h, k):
            """if the neighbor exists, create a grid edge"""
            x, y = cell.index
            nbr = self[x+h, y+k]
            if nbr:
                cell[way] = nbr
                return 1
            return 0

        for cell in self:
            arcs += set_if(cell, DN,  0, -2)
            arcs += set_if(cell, FD,  3, -1)
            arcs += set_if(cell, FU,  3,  1)
            arcs += set_if(cell, UP,  0,  2)
            arcs += set_if(cell, BU, -3,  1)
            arcs += set_if(cell, BD, -3, -1)

        if self.__debug:
            print(f"{arcs} grid arcs")

    @property
    def m(self) -> int:
        """returns the number of even rows

        There are also m odd rows in the lattice.
        """
        return self.__rows

    @property
    def n(self) -> int:
        """returns the number of even columns

        There are also n odd columns in the lattice.
        """
        return self.__cols

    def _s_DN(self, cell, nbr) -> str:
        """decide how to display the side"""
        if nbr and cell.is_linked(nbr):
            if type(nbr.index) == tuple and len(nbr.index) == 2:
                x0, y0 = cell.index
                x1, y1 = nbr.index
                if x0 == x1 and y0-y1 == 2:
                    return "  "
            return "↓↓"
        return "__"

    def _s_FD(self, cell, nbr) -> str:
        """decide how to display the side"""
        if nbr and cell.is_linked(nbr):
            if type(nbr.index) == tuple and len(nbr.index) == 2:
                x0, y0 = cell.index
                x1, y1 = nbr.index
                if x1-x0 == 3 and y0-y1 == 1:
                    return " "
            return "↘"
        return "╱"

    def _s_FU(self, cell, nbr) -> str:
        """decide how to display the side"""
        if nbr and cell.is_linked(nbr):
            if type(nbr.index) == tuple and len(nbr.index) == 2:
                x0, y0 = cell.index
                x1, y1 = nbr.index
                if x1-x0 == 3 and y1-y0 == 1:
                    return " "
            return "↗"
        return "╲"

    def _s_UP(self, cell, nbr) -> str:
        """decide how to display the side"""
        if nbr and cell.is_linked(nbr):
            if type(nbr.index) == tuple and len(nbr.index) == 2:
                x0, y0 = cell.index
                x1, y1 = nbr.index
                if x0 == x1 and y1-y0 == 2:
                    return "  "
            return "↑↑"
        return "__"

    def _s_BU(self, cell, nbr) -> str:
        """decide how to display the side"""
        if nbr and cell.is_linked(nbr):
            if type(nbr.index) == tuple and len(nbr.index) == 2:
                x0, y0 = cell.index
                x1, y1 = nbr.index
                if x0-x1 == 3 and y1-y0 == 1:
                    return " "
            return "↖"
        return "╱"

    def _s_BD(self, cell, nbr) -> str:
        """decide how to display the side"""
        if nbr and cell.is_linked(nbr):
            if type(nbr.index) == tuple and len(nbr.index) == 2:
                x0, y0 = cell.index
                x1, y1 = nbr.index
                if x0-x1 == 3 and y0-y1 == 1:
                    return " "
            return "↙"
        return "╲"

    def _s_first(self) -> str:
        """return the first line"""
        x1, x2, y, n, dx = self.rowstat(self.m - 1, 1)      # odd cells
        s = str()
        while x1 <= x2:
                    # no even cells
            s += "    "
                    # odd cell
            cell = self[x1, y]
            s += self._s_UP(cell, cell.up)
            x1 += dx
        return s.rstrip()

    def _s_second(self) -> str:
        """return the second line"""
        x1, x2, y1, n, dx = self.rowstat(self.m - 1, 0)      # even cells
        x3, x4, y2, n, dx = self.rowstat(self.m - 1, 1)      # odd cells
        s = str()
        s += " "
        while x1 <= x2:
                    # even cell
            cell = self[x1, y1]
            s += self._s_UP(cell, cell.up)
            x1 += dx
                    # odd cell
            cell = self[x3, y2]
            s += self._s_BU(cell, cell.backward_up)
            s += f"{str(cell.label[:2]):2}"
            s += self._s_FU(cell, cell.forward_up)
            x3 += dx
        return s.rstrip()

    def _s_third(self, i):
        """third format"""
        x1, x2, y1, n, dx = self.rowstat(i, 0)      # even cells
        x3, x4, y2, n, dx = self.rowstat(i, 1)      # odd cells
        s = str()
        while x1 <= x2:
                    # even cell
            cell = self[x1, y1]
            s += self._s_BU(cell, cell.backward_up)
            s += f"{str(cell.label[:2]):2}"
            s += self._s_FU(cell, cell.forward_up)
            x1 += dx
                    # odd cell
            cell = self[x3, y2]
            s += self._s_DN(cell, cell.down)
            x3 += dx
        s += self._s_FD(cell, cell.forward_down)    # last piece
        return s.rstrip()
        
    def _s_fourth(self, i):
        """fourth format"""
        x1, x2, y1, n, dx = self.rowstat(i, 0)      # even cells
        x3, x4, y2, n, dx = self.rowstat(i-1, 1)    # odd cells
        s = str()
        while x1 <= x2:
                    # even cell
            cell = self[x1, y1]
            s += self._s_BD(cell, cell.backward_down)
            s += self._s_DN(cell, cell.down)
            s += self._s_FD(cell, cell.forward_down)
            x1 += dx
                    # odd cell
            cell = self[x3, y2]
            s += f"{str(cell.label[:2]):2}"
            x3 += dx
        s += self._s_FU(cell, cell.forward_up)      # last piece
        return s.rstrip()

    def _s_fifth(self):
        """penultimate line"""
        x1, x2, y1, n, dx = self.rowstat(0, 0)      # even cells
        x3, x4, y2, n, dx = self.rowstat(0, 1)      # odd cells
        s = str()
        while x1 <= x2:
                    # even cell
            cell = self[x1, y1]
            s += self._s_BU(cell, cell.backward_up)
            s += f"{str(cell.label[:2]):2}"
            s += self._s_FU(cell, cell.forward_up)
            x1 += dx
                    # odd cell
            cell = self[x3, y2]
            s += self._s_DN(cell, cell.down)
            x3 += dx
        s += self._s_FD(cell, cell.forward_down)    # last piece
        return s.rstrip()

    def _s_sixth(self):
        """ultimate line"""
        x1, x2, y, n, dx = self.rowstat(0, 0)       # even cells
        s = str()
        while x1 <= x2:
                    # even cell
            cell = self[x1, y]
            s += self._s_BD(cell, cell.backward_down)
            s += self._s_DN(cell, cell.down)
            s += self._s_FD(cell, cell.forward_down)
            x1 += dx
                    # no odd cells
            s += "  "
        return s.rstrip()
 
    def __str__(self):
        lines = list()
        lines.append(self._s_first())
        lines.append(self._s_second())
        for i in range(self.m - 1, 0, -1):
            lines.append(self._s_third(i))
            lines.append(self._s_fourth(i))
        lines.append(self._s_fifth())
        lines.append(self._s_sixth())
        return "\n".join(lines)

"""
mazes.Grids.delta - base class implementation for delta (trangular) grids
Eric Conrad
Copyright ©2026 by Eric Conrad.  Licensed under GPL.v3.

DESCRIPTION

    An delta (or triangular) grid is a maze in whose cells are equilateral
    triangles.  They may be arranged in a number of different configurations.
    Each interior cell has three neigbors.  Note that every perfect maze
    (or equivalently: every spanning tree) on a delta grid is necessarily
    a binary tree.

    A common configuration is an equilateral triangle with a single cell
    at the top.

WHY DELTA?

    The capital Greek delta is written as a triangle (Δ).  Delta is also
    used as a name for a place where a river forms a rough triangle of
    mud, silt, and sand as it drains into a lake, a sea, or an ocean.

GLOSSARY

        Greek letter      Cells                 Maze
        ------------  --------------------  ------------------------
        Delta   Δ|δ   equilateral triangle  various arrangements
        Theta   Θ|θϑ  annular sector        polar (circular) maze
        Sigma   Σ|σς  regular hexagon       various honeycomb shapes
        Upsilon Υ|υ   octagons and squares  typically a rough oblong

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
from collections import defaultdict

from mazes import Cell, Grid

OPPOSITE = {"n":"s", "s":"n", "e":"w", "w":"e"}

CONFIGURATIONS = {1:"triangle", 2:"trapezoid", 3:"parallelogram",
                  4:"hexagon", 0:"user-defined"}

def _check(n, name):
    """validation"""
    n = int(n)                          # must be an integer
    if n < 1:
        raise ValueError("'{name}' must be positive")
    return n

def trapezoid(base:int, max_height:int, direction:str="n", **kwargs):
    """returns a dictionary giving the rows of the trapezoid

    The base is perpendicular to the direction. Row direction is the
    same as the base direction.

    This trapezoid is "regular" in the sense that the angles at the
    base are both 60 degrees.
    """
    base = _check(base, "base")
    max_height = _check(max_height, "max_height")
    result = defaultdict(list)
    direction = direction[:1].lower()
    b = 2*base - 1
    if direction == 'n':
        x, y = 1, 1                         # index
        xc, yc = 1, 2                       # C
        xe, ye = 1, 0                       # cell to cell
    elif direction == 's':
        x, y = 1, b                         # index
        xc, yc = 1, -2                      # C
        xe, ye = 1, 0                       # cell to cell
    elif direction == 'e':
        x, y = 1, 1                         # index
        xc, yc = 2, 1                       # C
        xe, ye = 0, 1                       # cell to cell
    elif direction == 'w':
        x, y = b, 1                         # index
        xc, yc = -2, 1                      # C
        xe, ye = 0, 1                       # cell to cell
    else:
        raise ValueError("direction must be n/s/e/w")

    row = 0
    while b > 0 and row < max_height:
        orient = direction
        x1, y1 = x, y
        for _ in range(b):
            packet = x1, y1, orient
            result[row].append(packet)
            x1 += xe
            y1 += ye
            orient = OPPOSITE[orient]
        row += 1
        b -= 2
        x += xc
        y += yc
    if direction in {'s'}:
        reorder = dict()
        r = 0
        for x in result:
            reorder[r] = result[row - x - 1]
            r += 1
        result = reorder
    return row, result

def triangle(base:int, direction:str="n", **kwargs):
    """returns a a dictionary giving the rows of the triangle

    The base is perpendicular to the direction. Row direction is the
    same as the base direction.
    """
    return trapezoid(base, base, direction=direction)

def parallelogram(base:int, height:int, direction:str="n", **kwargs):
    """returns a dictionary giving the rows of a parallelogram

    The base is perpendicular to the direction. Row direction is the
    same as the base direction.
    """
    base = _check(base, "base")
    height = _check(height, "height")
    result = defaultdict(list)
    direction = direction[:1].lower()
    b = 2*base
    if direction == 'n':
        x, y = height+1, 1                  # index
        xc, yc = -1, 2                      # C
        xe, ye = 1, 0                       # cell to cell
    elif direction == 's':
        x, y = b//2 + 1, b                  # index
        xc, yc = -1, -2                     # C
        xe, ye = 1, 0                       # cell to cell
    elif direction == 'e':
        x, y = 1, height+1                  # index
        xc, yc = 2, -1                      # C
        xe, ye = 0, 1                       # cell to cell
    elif direction == 'w':
        x, y = b, 1                         # index
        xc, yc = 2, 1                       # C
        xe, ye = 0, 1                       # cell to cell
    else:
        raise ValueError("direction must be n/s/e/w")

    row = 0
    while row < height:
        orient = OPPOSITE[direction]
        x1, y1 = x, y
        for _ in range(b):
            packet = x1, y1, orient
            result[row].append(packet)
            x1 += xe
            y1 += ye
            orient = OPPOSITE[orient]
        row += 1
        x += xc
        y += yc
    if direction in {'s'}:
        reorder = dict()
        r = 0
        for x in result:
            reorder[r] = result[row - x - 1]
            r += 1
        result = reorder
    return row, result

def hexagon(base:int, direction:str="n", **kwargs):
    """returns a dictionary giving the rows of a regular hexagon

    The base is perpendicular to the direction. Row direction is the
    same as the base direction.
    """
    base = _check(base, "base")
    result = defaultdict(list)
    direction = direction[:1].lower()
    b = 2*base+1
    if direction in {'n', 's'}:
        direction = 'n'
        x, y = base+1, 1                    # index
        xc, yc = -1, 2                      # growth
        xd, yd = 1, 2                       # decline
        xe, ye = 1, 0                       # cell to cell
        xf, yf = 0, 2                       # change direction
    elif direction in {'e', 'w'}:
        direction = 'e'
        x, y = 1, base+1                    # index
        xc, yc = 2, -1                      # growth
        xd, yd = 2, 1                       # decline
        xe, ye = 0, 1                       # cell to cell
        xf, yf = 2, 0                       # change direction
    else:
        raise ValueError("direction must be n/s/e/w")

    row = 0
    while row < base:
        orient = OPPOSITE[direction]
        x1, y1 = x, y
        for _ in range(b):
            packet = x1, y1, orient
            result[row].append(packet)
            x1 += xe
            y1 += ye
            orient = OPPOSITE[orient]
        row += 1
        x += xc
        y += yc
        b += 2
    x = x - xc + xf
    y = y - yc + yf
    b -= 2
    while row < 2*base:
        orient = direction
        x1, y1 = x, y
        for _ in range(b):
            packet = x1, y1, orient
            result[row].append(packet)
            x1 += xe
            y1 += ye
            orient = OPPOSITE[orient]
        row += 1
        x += xd
        y += yd
        b -= 2
    return row, result

        #
        # CELL GEOMETRY
        #
        #        + C                AB = BC = CA = 2 (equilateral)
        #       /|\                 DC = √3 (altitude)
        #      / | \                Coordinates:
        #     /  +  \                   units x:1, y:½√3
        #    /   |   \                  A (0,0)  B (2,0)  C(1,2)
        #   +----+----+                 D (1,0)
        #   A    D     B                midpoint of DC: (1,1)
        #
        #   The midpoint of the altitude DC is used as the index
        #   of the cell.  Note that cells are arranged with adjacent
        #   pairs forming rhombi.
        #
        #           DOWN
        #        +---------+                    +
        #       / \       /                    / \
        #      /   \     /                    /   \      UP
        #     /     \   /                    /     \
        #    /       \ /                    /       \
        #   +---------+                    +---------+
        #        UP                         \       /
        #                                    \     /
        #                                     \   /      DOWN
        #                                      \ /
        #                                       +
        #

class DeltaCell(Cell):
    """a cell in a delta (or triangular) maze"""

    __slots__ = ("__oriented", "__A", "__B", "__C")

    def _parse_args(self, oriented:str, *args, **kwargs):
        """argument parser

        REQUIRED ARGUMENTS

            grid - a grid or other container

            index - for use by the grid

            oriented - the possible values are "n" for northward,
                "s" for southward, "e" for eastward, or "w" for
                westward.  The orientation determine the locations
                of the vertices and how the edges fit together

        OPTIONAL ARGUMENTS

            label - a string or an integer.  This can be changed.

        The grid, index and label arguments are handled by
        Cell.__init__.
        """
        super()._parse_args(*args, **kwargs)
        oriented = oriented[:1].lower()
        self.__oriented = oriented

    def _valid_orientation(self):
        if self.__oriented not in {'s', 'e', 'n', 'w'}:
            raise ValueError("Undefined orientation, expected n/s/e/w")

    def _initialize(self):
        """initialization"""
        x, y = self.index
                # BASE:  AB
                # DIRECTION VERTEX C
                # VERTICES ARE LABELLED COUNTERCLOCKWISE!
                #
                # Note that edges fit nicely with oppositely
                # oriented cells:
                #   AB with BA, AC with CA and BC with CB
        if self.__oriented == 'n':
            self.__A = (x-1, y-1)               #       + C
            self.__B = (x+1, y-1)               #      / \
            self.__C = (x, y+1)                 #   A +---+ B
        elif self.__oriented == 's':
            self.__A = (x+1, y+1)               #   B  +---+ A
            self.__B = (x-1, y+1)               #       \ /
            self.__C = (x, y-1)                 #      C +
        elif self.__oriented == 'e':            #   A +
            self.__A = (x-1, y+1)               #     | \  C
            self.__B = (x-1, y-1)               #     | /
            self.__C = (x+1, y)                 #   B +
        elif self.__oriented == 'w':            #        + B
            self.__A = (x+1, y-1)               #   C  / |
            self.__B = (x+1, y+1)               #      \ |
            self.__C = (x-1, y)                 #        + A

    @property
    def AB(self) -> Cell:
        """AB getter"""
        return self["AB"]

    @AB.setter
    def AB(self, cell:Cell):
        """AB setter"""
        self["AB"] = cell

    @property
    def BC(self) -> Cell:
        """BC getter"""
        return self["BC"]

    @BC.setter
    def BC(self, cell:Cell):
        """BC setter"""
        self["BC"] = cell

    @property
    def AC(self) -> Cell:
        """AC getter"""
        return self["AC"]

    @AC.setter
    def AC(self, cell:Cell):
        """AC setter"""
        self["AC"] = cell

    @property
    def A(self) -> tuple:
        """vertex A (counterclockwise from C)"""
        return self.__A

    @property
    def B(self) -> tuple:
        """vertex B (counterclockwise from A)"""
        return self.__B

    @property
    def C(self) -> tuple:
        """vertex C (counterclockwise from B)"""
        return self.__C

    @property
    def oriented(self) -> str:
        """return the cell's orientation"""
        return self.__oriented

class DeltaGrid(Grid):
    """a grid containg delta (or triangular) cells"""

    CELL = DeltaCell

    __slots__ = ("__rows", "__config", "__direction")

    def _parse_args(self, shape, *args, user_defined:callable=None,
                    **kwargs):
        """parse argument

        REQUIRED ARGUMENTS

            shape - the grid's shape (a string or an int)
                int    shape           function & required arguments
                 1 - triangle         triangle(base)
                 2 - trapezoid        trapezoid(base, maxheight)
                 3 - parallelogram    parallelogram(base, height)
                 4 - hexagon          hexagon(base)
                 0 - user_defined     --- ? ---

        The shaping functions define the shape of the grid.  For example,
        the triangle funtion defines a grid which is an equilateral
        triangle.  The shapes are named in the dictionary CONFIGURATIONS.
        The integer key may be used; if the shape name is used, it must
        be spelled correctly, but case does not matter.

        Triangle:
            DeltaGrid(1, base)
            DeltaGrid("triangle", base)
            DeltaGrid(1, base, "n")
            DeltaGrid(1, base, direction="n")
                All of these create an equilateral triangle with side AB
                along the x-axis and vertex C in the first quadrant, above
                side AB.  The base indcates the number of triangular cells
                with vertices along each of the three sides.  (The length
                of a side it twice the value of base.)  The value of base
                must be an odd positive integer.

                The optional parameter "direction" determines the orientation
                of the triangle.  Four orientations are defined:
                    "n" - AB along x axis, C in first quadrant (points up)
                    "s" - C on x axis, AB in first quadrant (points down)
                    "e" - AB along y axis, C in first quadrant (points right)
                    "s" - C on y axis, AB in first quadrant (points left)

            Trapezoid
                DeltaGrid(2, base, max_height, direction="n")
                DeltaGrid("trapezoid", base, max_height, direction="n")

            Parallelogram
                DeltaGrid(3, base, height, direction="n")
                DeltaGrid("parallelogram", base, max_height, direction="n")

            Hexagon
                DeltaGrid(4, base, direction="n")
                DeltaGrid("hexagon", base, direction="n")
        """
        super()._parse_args()
        if "direction" in kwargs:
            self._direction = kwargs["direction"]
        else:
            self._direction = "n"

    def _initialize(self):
        """create the cells"""
        args = self._cons["args"]
        shape = args[0]                     # first argument
        args = args[1:]                     # remaining arguments
        kwargs = self._cons["kwargs"]

        if type(shape) == int:
            shape = CONFIGURATIONS[shape]
        shape = shape.lower()
        if shape == "triangle":
            rows, config = triangle(*args, **kwargs)
        elif shape == "trapezoid":
            rows, config = trapezoid(*args, **kwargs)
        elif shape == "parallelogram":
            rows, config = parallelogram(*args, **kwargs)
        elif shape == "hexagon":
            rows, config = hexagon(*args, **kwargs)
        elif shape == "user_defined" and callable(user_defined):
            rows, config = user_defined(*args, **kwargs)
        else:
            raise NotImplementedError(f"Unknown shape '{shape}'")
        self.__rows = rows
        # print(f"configure: {shape=}:")
        self.__config = config
        # print(config)
        for row in range(rows):
            packets = config[row]
            for packet in packets:
                x, y, o = packet
                index = (x, y)
                cell = self[x,y] = self.newcell(index, o)

    @property
    def _direction(self):
        """the direction - for graphics"""
        return self.__direction

    @_direction.setter
    def _direction(self, way:str):
        """the direction - for graphics - set in _parse_args"""
        self.__direction = way[:1].lower()

    def _configure(self):
        """configure the edges"""
        for cell in self:
            x0, y0 = cell.index
            if cell.oriented == "n":
                x1, y1 = x0, y0 - 2             # AB
                x2, y2 = x0 + 1, y0             # BC
                x3, y3 = x0 - 1, y0             # AC
            elif cell.oriented == "s":
                x1, y1 = x0, y0 + 2             # AB
                x2, y2 = x0 - 1, y0             # BC
                x3, y3 = x0 + 1, y0             # AC
            elif cell.oriented == "e":
                x1, y1 = x0 - 2, y0             # AB
                x2, y2 = x0, y0 - 1             # BC
                x3, y3 = x0, y0 + 1             # AC
            elif cell.oriented == "w":
                x1, y1 = x0 + 2, y0             # AB
                x2, y2 = x0, y0 + 1             # BC
                x3, y3 = x0, y0 - 1             # AC
            else:
                raise RuntimeError
            AB = self[x1, y1]
            if AB:
                cell.AB = AB
            BC = self[x2, y2]
            if BC:
                cell.BC = BC
            AC = self[x3, y3]
            if AC:
                cell.AC = AC

    @property
    def m(self):
        """returns the number of rows

        For E/W cells, the "rows" are actually vertical columns
        """
        return self.__rows

    def rowstat(self, row:int) -> tuple:
        """returns a list of cells in a given row"""
        return tuple(self.__config[row])

    def _s_r1(self, i):
        """top of the row"""
        items = self.rowstat(i)
        s = ""
        for packet in items:
            # print(packet, len(s))
            x, y, oriented = packet
            cell = self[x,y]
            if oriented == "n":
                c0 = cell.C[0]
                if 2*c0 >= len(s):
                    s += " " * (2*c0+1-len(s)) + "+"
                continue
                    # oriented == "s"
            b0 = cell.B[0]
            if 2*b0 >= len(s)-1:
                s += " " * (2*b0+1-len(s)) + "+"
            if cell.AB and cell.is_linked(cell.AB):
                s += "   "
            else:
                s += "---"
            s += "+"
        # print(s)
        return s        

    def _s_r2(self, i):
        """middle of the row"""
        items = self.rowstat(i)
        s = ""
        for packet in items:
            # print(packet, len(s))
            x, y, oriented = packet
            cell = self[x,y]
            a0, b0 = cell.A[0], cell.B[0]
            if oriented == "n":
                a0 = cell.A[0]
                if 2*a0 >= len(s):
                    s += " " * (2*a0+2-len(s))
                    if cell.AC and cell.is_linked(cell.AC):
                        s += " "
                    else:
                        s += "╱"
                s += f"{str(cell.label):1}"[:1] if cell.label else " "
                if cell.BC and cell.is_linked(cell.BC):
                    s += " "
                else:
                    s += "╲"
                continue
                    # oriented == "s"
            b0 = cell.B[0]
            if 2*b0 >= len(s):
                s += " " * (2*b0+2-len(s))
                if cell.BC and cell.is_linked(cell.BC):
                    s += " "
                else:
                    s += "╲"
            s += f"{str(cell.label):1}"[:1] if cell.label else " "
            if cell.AC and cell.is_linked(cell.AC):
                s += " "
            else:
                s += "╱"
        # print(s)
        return s        

    def _s_r3(self, i):
        """top of the row"""
        items = self.rowstat(i)
        s = ""
        for packet in items:
            x, y, oriented = packet
            cell = self[x,y]
            # print(packet, len(s))
            if oriented == "s":
                c0 = cell.C[0]
                if 2*c0 >= len(s):
                    s += " " * (2*c0+1-len(s)) + "+"
                continue
                    # oriented == "n"
            a0 = cell.A[0]
            if 2*a0 >= len(s)-1:
                s += " " * (2*a0+1-len(s)) + "+"
            if cell.AB and cell.is_linked(cell.AB):
                s += "   "
            else:
                s += "---"
            s += "+"
        # print(s)
        return s        

    def __str__(self):
        """string representation"""
        if "direction" in self._cons["kwargs"]:
            if self._cons["kwargs"]["direction"] not in {"n", "s"}:
                return NotImplemented
        s = self._s_r1(self.m-1) + "\n"
        for i in range(self.m-1, -1, -1):
            s += self._s_r2(i) + "\n"
            s += self._s_r3(i) + "\n"
        return s.rstrip()

if __name__ == "__main__":
    def edges(grid):
        euler = 0
        for cell in grid:
            euler += len(list(cell.neighbors))
        return euler/2
    def check(grid):
        for cell in grid:
            if cell.AB:
                assert cell.AB.AB == cell, f"{cell}, {cell.AB}, {cell.AB.AB}"
            if cell.BC:
                assert cell.BC.BC == cell, f"{cell}, {cell.BC}, {cell.BC.BC}"
            if cell.AC:
                assert cell.AC.AC == cell, f"{cell}, {cell.AC}, {cell.AC.AC}"
        print("\tok!")
    def make(*args, display=True, **kwargs):
        grid = DeltaGrid(*args, **kwargs)
        print(f"\t{len(grid)} cells, {edges(grid)} edges")
        if display:
            print(grid)
        check(grid)
        return grid
    print("Grid types")
    grid = make(1, 3)
    grid = make(1, 3, direction='s')
    grid = make(2, 5, 3)
    grid = make(2, 5, 3, direction="s")
    grid = make(3, 3, 3)
    grid = make(3, 3, 3, direction="s")
    grid = make(4, 2)
    grid = make(4, 4)
    from mazes.maze import Maze
    maze = Maze(grid)
    from mazes.Algorithms.wilson import Wilson
    print(Wilson.on(maze))
    print(maze)

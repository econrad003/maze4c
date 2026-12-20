"""
mazes.Grids.floret5 - a grid based on a pentagonal floret tiling
Eric Conrad
Copyright ©2026 by Eric Conrad.  Licensed under GPL.v3.

DESCRIPTION

    This module defines three classes:

        class Petal5 - a subclass of class Cell, mainly for use by this
            module.  (For most purposes apart from grid configuration,
            use the interfaces in class Cell.)

            There are some class constants which are used as helpers
            for the Starfish graphics class.

            Also, the Cell.__getitem__ method has been overridden to
            allow grid edges to be labelled either by endpoints ('AB',
            'BC', 'CD', 'DE' or 'EA') or by an integer modulo 5 (0 is
            'AB', 1 is 'BC', and so on).  The integer indicess are
            consistent with points returned by method calls Petal5.node(i)
            and Petal5.node(i+1) -- they are intended primarily for use
            by the Starfish graphucs class.

        class Floret5 - collects the petals (cells) in small sets of 6
            called "florets".  These are used primarily for grid
            configuration.

        class Floret5Grid - collects the florets to form a parallelogram.
            The florets are arranged in rows and columns.  If there are
            m rows and n columns, then there are mn florets and 6mn
            petals (or cells).

    The module can be run as a standalone main module which produces
    a 4x5 carpet of florets.

CELL DESCRIPTION

    This is the prototype for a pentagonal floret tiling.  The tiles
    (or petals) are constructed from two sizes of equilateral triangles:

                  D   1   C
                   +-----+                       +
                1 / \   / \ 1                    |  ½√3
                 /   \ /   \                     |
              E +-----+-----+ B                  +
                 \    O    /                     |
                  \       /                      |
                 2 \     / 2                     |  √3
                    \   /                        |
                     \ /                         |
                      V                          +
                      A

    Center       O = ( 0, 0)
    Vertices     A = ( 0, -√3)
                 B = ( 1, 0)
                 C = ( ½, ½√3)
                 D = (-½, ½√3)
                 E = (-1, 0)

ARRANGEMENT

    The tiles are arranged in groups of six, joined on the long edged,
    to form a regular "flower" or floret which is roughly hexagonal in
    shape.  The short edges form notches where another floret can be
    attached.

GRAPHICS

    To display a maze on the Floret5Grid, use the starfish driver (class
    Starfish in module mazes.Graphics.starfish).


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
from math import pi, sin, cos, tan, sqrt
from mazes import Cell, Grid

vminus = lambda v: (-v[0], -v[1])
vadd = lambda u, v: (u[0]+v[0], u[1]+v[1])
vmul = lambda s, v: (s*v[0], s*v[1])

class Petal5(Cell):
    """a single cell, forming 1/6 of a floret"""

    is_a_star = False
    n = 5
    NODES = {0:'AB', 1:'BC', 2:'CD', 3:'DE', 4:'EA'}

    __slots__ = ("__floret", "__nodes")

    def _parse_args(self, floret, nodes):
        """parse arguments"""
        self.__floret = floret
        self.__nodes = nodes

    def node(self, n:int):
        """return the coordinates of the node"""
        n = n % 5
        return self.__nodes[n]

    def __getitem__(self, index:(str, int)):
        """map the index to a neighbor"""
        if type(index) == int:
            index = self.NODES[index%5]
        return super().__getitem__(index)

    @property
    def AB(self) -> (Cell, None):
        """the long edge from node(0) to node(1)"""
        return self["AB"]

    @AB.setter
    def AB(self, nbr:(Cell, None)):
        """set or reset edge AB"""
        self["AB"] = nbr

    @property
    def BC(self) -> (Cell, None):
        """the short edge from node(1) to node(2)"""
        return self["BC"]

    @BC.setter
    def BC(self, nbr:(Cell, None)):
        """set or reset edge BC"""
        self["BC"] = nbr

    @property
    def CD(self) -> (Cell, None):
        """the short edge from node(2) to node(3)"""
        return self["CD"]

    @CD.setter
    def CD(self, nbr:(Cell, None)):
        """set or reset edge CD"""
        self["CD"] = nbr

    @property
    def DE(self) -> (Cell, None):
        """the short edge from node(3) to node(4)"""
        return self["DE"]

    @DE.setter
    def DE(self, nbr:(Cell, None)):
        """set or reset edge DE"""
        self["DE"] = nbr

    @property
    def EA(self) -> (Cell, None):
        """the long edge from node(4) to node(0)"""
        return self["EA"]

    @EA.setter
    def EA(self, nbr:(Cell, None)):
        """set or reset edge EA"""
        self["EA"] = nbr

r3 = sqrt(3)

class Floret5(object):
    """a group of six cells, forming a roughly hexagonal shape"""

        # geometric constants clockwise from top
        #   the nodes are counterclockwise within each group
    TOP = ((0,0), (1,r3), (0.5,1.5*r3), (-0.5,1.5*r3), (-1,r3))
    FL = ((0,0), (2,0), (2.5,0.5*r3), (2,r3), (1,r3))
    FR = ((0,0), (1,-r3), (2,-r3), (2.5,-0.5*r3), (2,0))
    BOTTOM = ((0,0), (-1,-r3), (-0.5,-1.5*r3), (0.5,-1.5*r3), (1,-r3))
    BL = ((0,0), (-2,0), (-2.5,-0.5*r3), (-2,-r3), (-1,-r3))
    BR = ((0,0), (-1,r3), (-2,r3), (-2.5,0.5*r3), (-2,0))

    __slots__ = ("__petals", "__grid", "__index", "__args")

    def __init__(self, grid, index, s, T=0):
        """constructor

        ARGUMENTS

            grid - a grid

            index - the index of the floret

            s - the leng of a short side (set by the grid)

            T - translation vector (a tuple or 0)
        """
        self.__grid = grid
        self.__index = index
        self.__petals = dict()
        self.__args = (s, T)
        self.initialize()
        self.configure()

    @property
    def grid(self):
        """returns the grid"""
        return self.__grid

    @property
    def index(self):
        """returns the index of the floret"""
        return self.__index

    def initialize(self):
        """initialize the petal array"""
        def make(direction, nodes):
            """create a petal"""
            index = (self.index, direction)             # pack
            return Petal5(self.grid, index, self, nodes)

        s, T = self.__args
        self.__petals['U'] = make('U', self.nodes(self.TOP, s, T))
        self.__petals['FL'] = make('FL', self.nodes(self.FL, s, T))
        self.__petals['FR'] = make('FR', self.nodes(self.FR, s, T))
        self.__petals['D'] = make('D', self.nodes(self.BOTTOM, s, T))
        self.__petals['BL'] = make('BL', self.nodes(self.BL, s, T))
        self.__petals['BR'] = make('BR', self.nodes(self.BR, s, T))

    def configure(self):
        """define the internal edges in the floret"""
        petals = self.petals
        for i in range(len(self.petals)):
            cell, nbr = petals[i-1], petals[i]
            self.grid[cell.index] = cell
            cell.AB = nbr
            nbr.EA = cell

    @property
    def petals(self) -> tuple:
        """returns the petals as a clockwise tuple, starting with up"""
        return (self.__petals["U"], self.__petals["FL"], self.__petals["FR"],
                self.__petals["D"], self.__petals["BL"], self.__petals["BR"])

    def petal(self, s:str) -> Petal5:
        """return the indexed petal"""
        return self.__petals[s]

    def __getitem__(self, index) -> Petal5:
        """return the indexed petal"""
        return self.__petals[index]

    @classmethod
    def nodes(cls, vs, s, T):
        """rescales and translates the constants"""
        assert s>0
        ws = tuple(vmul(s, v) for v in vs)
        if not T:
            return ws
        return tuple(vadd(w, T) for w in ws)

class Floret5Grid(Grid):
    """a pentagonal floret tiling of a small part of the plane"""

    S = 20                          # default side

    __slots__ = ("__florets", "__rows", "__columns")

    def _parse_args(self, rows, columns):
        """parse arguments

        POSITIONAL ARGUMENTS

            rows - the number of rows of florets

            columns - the number of columns of florets

        DESCRIPTION

            The florets are arranged in a parallelogram which has
            a slightly inclining base.  There are six petals in each
            floret, one cell per petal.
        """
        # print(f"{rows=}, {columns=}")
        self.__rows = max(int(rows), 1)
        self.__columns = max(int(columns), 1)

    def _initialize(self):
        """initialization"""
        self.__florets = dict()

    def _configure(self):
        """configuration"""
        self.create_first_floret()
        self.extend_first_row()
        self.extend_first_column()
        for i in range(1, self.__rows):
            self.extend_row(i)

    def floret(self, r, n):
        """return the nth floret in ring r"""
        return self.__florets[r, n]

    def create_first_floret(self):
        """create the first floret"""
        index = (0, 0)
        if index in self.__florets:
            raise RuntimeError("first floret already exists")
        s = self.S
        self.__florets[index] = Floret5(self, index, s)

    def extend_first_row(self):
        """build the first row of florets (for configuration)"""
        i = 0
        s = self.S
        h, k = 4.5*s, 0.5*s*sqrt(3)
        prev = self.__florets[0,0]
        for j in range(1, self.__columns):
            index = (i, j)
            # print("Creating floret:", index)
            if index in self.__florets:
                raise RuntimeError(f"floret {index} already exists")
            T = (j*h, j*k)
            self.__florets[index] = curr = Floret5(self, index, s, T)
                # 3 additional grid connections to left...
                #       #1
            curr["BL"].CD = prev["FR"]
            prev["FR"].DE = curr["BL"]
                #       #2
            curr["BL"].BC = prev["FL"]
            prev["FL"].BC = curr["BL"]
                #       #3
            curr["BR"].DE = prev["FL"]
            prev["FL"].CD = curr["BR"]
                # prepare for next iterate
            prev = curr

    def extend_first_column(self):
        """build the first column of florets (for configuration)"""
        j = 0
        s = self.S
        h, k = -3*s, 2*s*sqrt(3)
        prev = self.__florets[0,0]
        for i in range(1, self.__rows):
            index = (i, j)
            # print("Creating floret:", index)
            if index in self.__florets:
                raise RuntimeError(f"floret {index} already exists")
            T = (i*h, i*k)
            self.__florets[index] = curr = Floret5(self, index, s, T)
                # 3 additional grid connections below...
                #       #1
            curr["FR"].CD = prev["U"]
            prev["U"].DE = curr["FR"]
                #       #2
            curr["FR"].BC = prev["BR"]
            prev["BR"].BC = curr["FR"]
                #       #3
            curr["D"].DE = prev["BR"]
            prev["BR"].CD = curr["D"]
                # prepare for next iterate
            prev = curr

    def extend_row(self, i):
        """extend the row (for configuration)"""
        s = self.S
        h, k = 4.5*s, 0.5*s*sqrt(3)
        prev = self.__florets[i,0]
        x0, y0 = prev["U"].node(0)
        assert 0 < i < self.__rows
        for j in range(1, self.__columns):
            index = (i, j)
            # print("Creating floret:", index)
            if index in self.__florets:
                raise RuntimeError(f"floret {index} already exists")
            T = (x0+j*h, y0+j*k)
            self.__florets[index] = curr = Floret5(self, index, s, T)
                # 3 additional grid connections to left...
                #       #1
            curr["BL"].CD = prev["FR"]
            prev["FR"].DE = curr["BL"]
                #       #2
            curr["BL"].BC = prev["FL"]
            prev["FL"].BC = curr["BL"]
                #       #3
            curr["BR"].DE = prev["FL"]
            prev["FL"].CD = curr["BR"]
                # 3 additional grid connections below...
            below = self.__florets[i-1, j]
                #       #1
            curr["FR"].CD = below["U"]
            below["U"].DE = curr["FR"]
                #       #2
            curr["FR"].BC = below["BR"]
            below["BR"].BC = curr["FR"]
                #       #3
            curr["D"].DE = below["BR"]
            below["BR"].CD = curr["D"]
                # prepare for next iterate
            prev = curr

if __name__ == "__main__":
    import sys
    from turtle import Screen, Turtle

    screen = Screen()
    t = Turtle()
    t.width(3)

    colors = ("red", "goldenrod", "green", "blue", "indigo",
              "violet", "cyan", "magenta", "brown", "black")
    nc = len(colors)
    settings = dict()
    settings["color"] = -1

    def new_color():
        n = (settings["color"] + 1) % nc
        settings["color"] = n
        t.color(colors[n])

    grid = Floret5Grid(4, 5)
    assert len(grid) == 30*4, len(grid)
    
    for cell in grid:
        t.penup()
        x, y = cell.node(0)
        t.goto(x-100, y-200)
        t.pendown()
        new_color()
        for i in range(5):
            x, y = cell.node(i+1)
            t.goto(x-100, y-200)

    t.hideturtle()

    if "idlelib" in sys.modules:
        print("Running in IDLE")
    else:
        screen.mainloop()

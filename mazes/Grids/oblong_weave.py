"""
mazes.Grids.oblong_weave - implementation of simple rectangular weave mazes
Eric Conrad
Copyright ©2026 by Eric Conrad.  Licensed under GPL.v3.

DESCRIPTION

    A rectangular weave grid is a Von Neumann lattice in two levels where cells
    in the lower level can connect with cells in the ground level with some
    important restrictions.

        (1) A cell in the lowel level cannot connect with the cell immediately
            above.

        (2) Basement cells cannot have right angle turns.

        (3) Basement cells cannot be dead ends.

    These rules have some consequences:

        (1) If a cell in the upper level has a right angle turn, then the cell
            immediately below it must be an isolate.

                +   +           +   +           +   +
                | X             | X               X         Figure 1
                +---+           +   +           +   +
               degree 2        degree 3        degree 4

            See Figure 1.  If a ground level cell is degree 3 or 4, then the
            basement cell is an isolate.  The basement cell of a degree 2 cell
            with a right angle turn is an isolate.

        (2) Basement passages are straight.

                +  _+   +_  +       +  _+   +_  +
                    | X |               | X |                Figure 2
                +  ‾+   +‾  +       +  ‾+___+‾  +

            Basement cells can be isolates (or virtual cells), but ground level
            cells are never virtual and thus (in a connected maze) are not
            isolates.  In Figure 2, we have basement cells that join two walled
            off neigbors of cell X.

        (3) Basement passages may stretch under several cells:

                +  _+   +   +   +_  +
                  A_| X | Y | Z |_B         Figure 3
                +   +   +   +   +   +

            In Figure 3, the basement passage from A to B passes under ground
            level cells X, Y and C.

    The implementation here places more restrictions on tunnels.

IMPLEMENTATION

    Four classes are implemented:

        OverCell - the basic ground level cells.  These are, for the most part,
            just ordinary square cells.

        UnderCell - these are the basement level cells where the tunnels live.

        _WeaveGrid - the grid, largely an ordinary rectangular grid -- until
            we start building tunnels.  The name is scored as it is created
            by the WeaveMaze class

        WeaveMaze - the maze class.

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
from mazes import rng
from mazes.Grids.oblong import SquareCell, OblongGrid
from mazes.maze import Maze

class OverCell(SquareCell):
    """cells in the ground level"""

    __slots__ = ("__over", )

    def _initialize(self):
        """initialization"""
        super()._initialize()
        self.__over = None

    @property
    def over(self) -> ("UnderCell", None):
        """returns the basement cell, if any"""
        return self.__over

    @over.setter
    def over(self, basement:"UnderCell"):
        """assigns a basement cell"""
        self.__over = basement

class UnderCell(SquareCell):
    """cells in the basement level"""

    __slots__ = ("__under", )

    def _parse_args(self, under:"OverCell", *args, **kwargs):
        """parse the arguments"""
        super()._parse_args(*args, **kwargs)
        self.__under = under
        self.__under.over = self

    @property
    def under(self) -> ("OverCell", None):
        """returns the ground floor cell, if any"""
        return self.__under

class _WeaveGrid(OblongGrid):
    """a rectangular weave grid

    Instantiated by class WeaveMaze.
    """

    CELL = OverCell                         # basic cell type

    __slots__ = tuple()

    def __str__(self):
        """string representation"""
        s = ""
        top_row = True
        for i in range(self.m-1, -1, -1):   # north to south
                    # LOOK NORTH
            first = True
            for j in range(self.n):
                if first:
                    s += "┏" if top_row else "┣"
                    first = False
                else:
                    s += "┳" if top_row else "╋"
                cell = self[i, j]
                s += self.border_to_str(cell, 'N')
            s += "┓\n" if top_row else "┫\n"
            top_row = False

                    # LOOK WEST
            for j in range(self.n):
                cell = self[i, j]
                s += self.border_to_str(cell, 'W')
                s += " " + cell.label[0] + " " \
                    if cell.label and isinstance(cell.label, str) \
                        else "   "

                    # LOOK EAST
            s += self.border_to_str(cell, 'E') + "\n"

                # LOOK SOUTH
        first = True
        for j in range(self.n):
            if first:
                s += "┗"
                first = False
            else:
                s += "┻"
            cell = self[0, j]
            s += self.border_to_str(cell, 'S')
        s += "┛"
        return s

    def border_to_str(self, cell:OverCell, way):
        """string representation support"""

        def north_border(cell:OverCell):
            """north border check"""
            nbr = cell.north
            if nbr and cell.is_linked(nbr):
                if isinstance(nbr, UnderCell):
                    return "═╦═"
                return "   "
            if isinstance(nbr, UnderCell):
                return "═══"
            return "━━━"

        def south_border(cell:OverCell):
            """south border check"""
            nbr = cell.south
            if nbr and cell.is_linked(nbr):
                if isinstance(nbr, UnderCell):
                    return "═╩═"
                return "   "
            if isinstance(nbr, UnderCell):
                return "═══"
            return "━━━"

        def west_border(cell:OverCell):
            """west border check"""
            nbr = cell.west
            if nbr and cell.is_linked(nbr):
                if isinstance(nbr, UnderCell):
                    return "╠"
                return " "
            if isinstance(nbr, UnderCell):
                return "║"
            return "┃"

        def east_border(cell:OverCell):
            """east border check"""
            nbr = cell.east
            if nbr and cell.is_linked(nbr):
                if isinstance(nbr, UnderCell):
                    return "╣"
                return " "
            if isinstance(nbr, UnderCell):
                return "║"
            return "┃"

        if cell.over:               # there is an undercell
            under = cell.over
            if under.index[1] == 'EW':
                if way == 'N':
                    return north_border(cell)
                if way == 'W':
                    return "╣" \
                        if under.west and under.is_linked(under.west) \
                            else "║"
                if way == 'E':
                    return "╠" \
                        if under.east and cell.is_linked(under.east) \
                            else "║"
                if way == 'S':
                   return south_border(cell)

                raise NotImplementedError

            if cell.over.index[1] == 'NS':
                if way == 'N':
                    return "═╩═" \
                        if under.north and under.is_linked(under.north) \
                            else "═══"
                if way == 'W':
                    return west_border(cell)
                if way == 'E':
                    return east_border(cell)
                if way == 'S':
                   return "═╦═" \
                        if under.south and under.is_linked(under.south) \
                            else "═══"
                raise NotImplementedError

            raise NotImplementedError

                        # no undercell
        if way == 'N':
            return north_border(cell)
        if way == 'W':
            return west_border(cell)
        if way == 'E':
            return east_border(cell)
        if way == 'S':
            return south_border(cell)
        raise NotImplementedError

class WeaveMaze(Maze):
    """simple weave maze

    In this version of WeaveMaze, we have minimal checks:
                    ╋---╋
                    | C |
                ╋---╋   ╋---╋
                | A ╣ X ╠ B |       X is above a tunnel between A and B
                ╋---╋   ╋---╋       X has passages to C and D
                    | D |
                    ╋---╋           |    vertical wall or passage
                                    ---  horizontal wall or passage
                                    ╣    tunnel entry or exit
    """

    __slots__ = ("__tunnel", "__detach_bias", "__hv_bias", "__verbose")

        # CONSTRUCTION AND INITIALIZATION

    def __init__(self, rows, cols, *args, **kwargs):
        """build the grid and proceed"""
        self.__tunnel = -1
        super().__init__(_WeaveGrid(rows, cols), *args, **kwargs)
        self._configure_weave()         # AFTER: self._configure()

    def _parse_args(self, *args, detach_bias=0.1, hv_bias=0.5,
                    verbose=True, **kwargs):
        """control the weaving

        POSITIONAL ARGUMENTS

            rows, cols - the number of rows and of columns in the
                grid.

        KEYWORD ARGUMENTS

            detach_bias (float, default: 0.1 (10%))
                roughly what percentage of the cells are to be excavated
                to create tunnels
                
            hv_bias (float, default: 0.5 (50%))
                roughly what percentage of the excavated cells are to be
                set up for east/west tunnels

            verbose (boolean, default: True)
                if True, report on the excavation

        NOTES

            In some cases, a selected cell might not be a suitable location
            for a tunnel.  For example, border cells are unsuitable. Cells
            that are unsuitable will not be excavated.

            There is no guarantee that a carving algorithm will produce
            a tunnel.  A perfect maze algorithm may produce tunnels that
            have a dead end.
        """
        self.__detach_bias = detach_bias
        self.__hv_bias = hv_bias
        self.__verbose = verbose
        super()._parse_args(*args, **kwargs)

    def _configure_weave(self):
        """configure the weaving"""
        dbias = self.__detach_bias
        hbias = self.__hv_bias
        verbose = self.__verbose
        cells = list(self.grid)
        rng.shuffle(cells)
        h = 0
        v = 0
        rejects = 0
        for cell in cells:
            if dbias < rng.random():
                continue                    # don't dig here
            try:
                if hbias < rng.random():    # dig horizontally
                    self.detach_east_west(cell)
                    h += 1
                else:                       # dig vertically
                    self.detach_north_south(cell)
                    v += 1
            except ValueError:
                rejects += 1
        if verbose:
            print("Weaving statistics:")
            print(f"   prepare for east/west tunnel         {h:5}")
            print(f"   prepare for north/south tunnel       {v:5}")
            print(f"   survey rejects                       {rejects:5}")

    def check_tunnels(self, verbose=True) -> list:
        """return a list of incomplete tunnels"""
        isolates = 0
        dead_ends = 0
        errors = 0
        ok = 0
        tunnels = 0
        bad_tunnels = list()
        for cell in self.grid:
            if isinstance(cell, OverCell):
                continue
            tunnels += 1
            passages = len(list(cell.passages))
            if passages == 2:
                ok += 1
                continue
            bad_tunnels.append(cell)
            if passages == 1:
                dead_ends += 1
                continue
            if passages == 0:
                isolates += 1
                continue
            errors += 1
        if verbose:
            if isolates:
                print(f"isolated basement cells         {isolates:5}")
            if dead_ends:
                print(f"dead end basement cells         {dead_ends:5}")
            if errors:
                print(f"other basement problems         {errors:5}")
            print(f"complete tunnels         `      {ok:5}")
            print("                               ------")
            print(f"total tunnels                   {tunnels:5}")
        return bad_tunnels

    def remove_tunnel(self, cell:UnderCell) -> int:
        """removes an undercell and relevant passages

        RETURNS

            The number of removed passages.

        BUGS
        
            1) Grid edges removed by the tunnel are not restored to the
               overcell. (see "clean up the neighborhood")

            2) Directed (one-way) passages _from_ other cells are not
               unlinked.  (This method is intended for undirected mazes.)
        """
        if cell not in self.grid:
            raise RuntimeError("The cell is not part of the grid")
        if not isinstance(cell, UnderCell):
            raise ValueError("Not a tunnel cell")
                # unlink incident passages
        removed = 0
        passages = list(cell._joins)
        for join in passages:
            removed += 1
            self.unlink(join)
                # remove the connection to the overcell
        cell.under.over = None
                # clean up the neighborhood
        if cell.south:
            cell.south.north = None
        if cell.east:
            cell.east.west = None
        if cell.north:
            cell.north.south = None
        if cell.west:
            cell.west.east = None
                
                # remove the cell from the grid
        del self.grid[cell.index]
        return removed

    def remove_bad_tunnels(self, verbose=True):
        """remove all incomplete tunnels

        BUGS
        
            1) Grid edges removed by the tunnel are not restored to the
               overcell.

            2) Directed (one-way) passages _from_ other cells are not
               unlinked.  (This method is intended for undirected mazes.)
        """
        tunnels = self.check_tunnels(verbose=verbose)
        if verbose:
            print(f"{len(tunnels)} tunnels will be removed")
        n = 0
        for tunnel in tunnels:
            n += self.remove_tunnel(tunnel)
        if verbose:
            print(f"{n} passages removed")

                #

    @property
    def _tunnel(self) -> int:
        """gets a unique tunnel number"""
        self.__tunnel += 1
        return self.__tunnel

    def detach_east_west(self, cell:OverCell):
        """tunnel under, but don't carve overpass"""
        if not isinstance(cell, OverCell):
            raise TypeError("Cannot detach an undercell")
        if cell.over:
            raise ValueError("A basement is already in operation")
        east, west = cell.east, cell.west
        if east and not cell.is_linked(east):
            pass
        else:
            raise ValueError("Obstruction to east")
        if west and not cell.is_linked(west):
            pass
        else:
            raise ValueError("Obstruction to west")
        if cell.north and cell.south:
                # grid-degree 4 cells only
            pass
        else:
            raise ValueError(f"cell {cell.index} missing vertical neighbors")

                # No obstructions
                #   reinforce walls
        cell.east = None
        cell.west = None
                #   build basement
        i, j = cell.index
        index = (self._tunnel, "EW")
        self.grid[index] = under = UnderCell(self.grid, index, cell)
        under.east = east
        east.west = under
        under.west = west
        west.east = under

    def detach_north_south(self, cell:OverCell):
        """tunnel under, but don't carve overpass"""
        if not isinstance(cell, OverCell):
            raise TypeError("Cannot detach an undercell")
        if cell.over:
            raise ValueError("A basement is already in operation")
        north, south = cell.north, cell.south
        if north and not cell.is_linked(north):
            pass
        else:
            raise ValueError("Obstruction to north")
        if south and not cell.is_linked(south):
            pass
        else:
            raise ValueError("Obstruction to south")
        if cell.west and cell.east:
                # grid-degree 4 cells only
            pass
        else:
            raise ValueError(f"cell {cell.index} missing horizontal neighbors")

                # No obstructions
                #   reinforce walls
        cell.north = None
        cell.south = None
                #   build basement
        i, j = cell.index
        index = (self._tunnel, "NS")
        self.grid[index] = under = UnderCell(self.grid, index, cell)
        under.north = north
        north.south = under
        under.south = south
        south.north = under

# end module mazes.Grids.oblong_weave

"""
mazes.Grids.kepler5 - a grid inspired by Kepler's tilings with 5-fold symmetry
Eric Conrad
Copyright ©2026 by Eric Conrad.  Licensed under GPL.v3.

DESCRIPTION

    This experimental module builds a grid of three kinds of cells, namely
    regular decagons, regular pentagons, and regular pentagrams, all having
    sides of a given fixed length.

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
from math import sqrt, pi, sin, cos, tan

from mazes import Cell, Grid

            # CONSTANTS
_STD_SIDE = 20
_central_angle = lambda n: 2*pi/n
_interior_angle = lambda n: (n-2)*pi/n
_radius = lambda n, s: s / (2 * sin(pi/n))
_apothem = lambda n, s: s / (2 * tan(pi/n))

def _polygon(n, r, theta0, h, k):
    """return the vertices xs, ys of a polygon"""
    xs = list(r * cos(2*pi*i/n + theta0) + h for i in range(n))
    xs.append(xs[0])
    ys = list(r * sin(2*pi*i/n + theta0) + k for i in range(n))
    ys.append(ys[0])
    return tuple(xs), tuple(ys)

__all__ = list()

def make_polygon(n, name, side=_STD_SIDE):
    """create a polygon class"""
    _ca = _central_angle(n)
    _iota = _interior_angle(n)
    _r = _radius(n, side)
    _a = _apothem(n, side)

    class Polygon(Cell):
        """an n-sided cell"""

        # xs - the x coordinates of the vertices
        # ys - the y coordinates of the vertices
        # center - the center (h, k)
        # rot - the angle of rotation in radians

        __slots__ = ("__xs", "__ys", "__center", "__rot")

        @property
        def is_a_star(self) -> bool:
            """returns False (base class)

            If True is returned, then the class should support P nodes
            (points) as well as ordinary nodes.  If False, only ordinary
            nodes are supported.
            """
            return False

        @property
        def n(self) -> int:
            """returns the number of sides"""
            return n

        @property
        def s(self) -> (float, int):
            """returns the length of a side"""
            return side

        @property
        def theta(self) -> float:
            """returns the central angle for any given sector"""
            return _ca

        @property
        def iota(self) -> float:
            """returns the measure of an interior angle"""
            return _iota

        @property
        def r(self) -> float:
            """returns the radius

            The radius is the distance from the center to any of the
            vertices.
            """
            return _r

        @property
        def a(self) -> float:
            """returns the apothem"""
            return _a

        @property
        def O(self) -> tuple:
            """returns the center (h, k)"""
            return self.__center

        @property
        def h(self) -> tuple:
            """returns the x-coordinate h of the center (h, k)"""
            return self.__center[0]

        @property
        def k(self) -> tuple:
            """returns the y-coordinate k of the center (h, k)"""
            return self.__center[1]

        @property
        def theta0(self) -> float:
            """returns the angle of rotation"""
            return self.__rot

        def _parse_args(self, h:float, k:float, theta0:float):
            """parse polygon arguments

            The center is (h,k).
            The angle of rotation is theta0. 
            """
            super()._parse_args()
            self.__center = (h, k)
            self.__rot = theta0

        def _initialize(self):
            """initialization (get vertex coordinates)"""
            self.__xs, self.__ys = _polygon(self.n, self.r, self.theta0,
                                            self.h, self.k)

        def _move_node(self, i:int, x:float, y:float):
            """subclass helper

            This is intended for use in method _initialize by
            subclasses of a polygon, for producing degenerate
            or otherwise slightly iregular polygons.
            """
            xs = list(self.__xs)
            xs[i] = x
            self.__xs = tuple(xs)
            ys = list(self.__ys)
            ys[i] = y
            self.__ys = tuple(ys)

        def node(self, i:int) -> "(x,y)":
            """returns the coordinates of the given vertex of the polygon

            The index is reduced modulo n, so (for example) the first vertex
            can be indexed as node(0), node(n), node(-n), node(2n), node(-2n),
            and so on.
            """
            i = i % self.n
            return self.__xs[i], self.__ys[i]

        def arc(self, k:int) -> "((x1,y1),(x2,y2))":
            """returns the cordinates of the given edge.

            The index must be an integer from 0 through n-1, inclusive.
            """
            return self.node(k), self.node(k+1)

    Polygon.__name__ = name
    Polygon.__doc__ = f"a polygonal cell with {n} edges, one per side"""
    return Polygon

__all__.append("make_polygon")

    # Create the basic polygon classes for Kepler5
    
Pentagon = make_polygon(5, "Pentagon")
__all__.append("Pentagon")

Decagon = make_polygon(10, "Decagon")
__all__.append("Decagon")

class TruncatedDecagon(Decagon):
    """an irregular enneagon

    This nine-sided polygon (or enneagon or, more commonly, nonagon
    is formed from a regular decagon by moving the initial vertex to
    the midpoint of its predecessor and its successor.
    """

    def _initialize(self):
        """initialization"""
        super()._initialize()               # regular decagon
        x0, y0 = self.node(-1)
        x1, y1 = self.node(1)
            # cut node 0
        self._move_node(0, (x0+x1)/2, (y0+y1)/2)

__all__.append("TruncatedDecagon")

    # Create the star class for Kepler5
    #
    # Two sides of a cell in class Pentagon fit snugly between two
    # points in the star.
    #
    # We start with the central pentagon... The side of the central
    # pentagon is 1/φ times the side of a point, where φ is the
    # golden ratio.

phi = 0.5 + sqrt(5)/2               # golden ratio
SmallPentagon = make_polygon(5, "SmallPentagon", side=_STD_SIDE/phi)

    # Now we create the star class...

_ALTITUDE = _STD_SIDE * sin(2*pi/5)         # h = MP (altitude of a point)

class Pentagram(SmallPentagon):
    """A regular 5-point star

    Point geometry:
                     P                                 P
                     +                                 +
                    /|\                               /|\
                   / | \                             / | \
                1 /  |  \ 1             Pentagon  φ /  |  \ φ   Pentagon
                 /   |   \                cell     /   |   \       cell
                /    |    \                       /    |    \
             A +-----M-----+ B                 A +-----M-----+ B
                    φ-1                            1/2  1/2
                small central                    +---- 1 ----+
                  pentagon

            Angles:
                <APB = 36° = π/5
                <A = <B = 72° = 2π/5

    The idea here is that we create these in conjunction with pentagonal
    cells so that we never actually need to display the borders of the
    stars.  But we need geometric information in order to fill them.

    The dimensions are given as follows:

            side of the small central pentagon
                AB = cell.s                defined in base
            side (edge) of a point
                AP = BP = cell.e
            altitude of a point
                MP = h = cell.h

    The key points are found as follows:

            center
                cell.O or (cell.h, cell.k)
            vertices of the small central pentagon
                cell.node(i), where i is reduced modulo 5
            vertices of the points
                cell.P(i), where
                    cell.P(i) is between cell.node(i) and cell.node(i+1)
    """

    __slots__ = ("__Pxs", "__Pys")

    @property
    def is_a_star(self) -> bool:
        """returns False (star class)

        If True is returned, then the class should support P nodes
        (points) as well as ordinary nodes.  If False, only ordinary
        nodes are supported.
        """
        return True

    @property
    def e(self) -> (float, int):
        """edge of a point of the star (AP or BP)"""
        return _STD_SIDE

    @property
    def H(self) -> float:
        """altitude of a point (MP)"""
        return _ALTITUDE

    def P(self, i) -> "(x,y)":
        """coordinates of the requested point"""
        i = i % 5
        return self.__Pxs[i], self.__Pys[i]

    def _initialize(self):
        """initialization"""
        super()._initialize()               # SmallPentagon
        h, k = self.O                       # center
        M = (self.a + self.H) / self.a      # multiplier (1+H/a)
        Pxs = list()
        Pys = list()
        for i in range(5):
            x0, y0 = self.node(i)
            x1, y1 = self.node(i+1)
            xm, ym = (x0+x1)/2, (y0+y1)/2   # midpoint
            dx, dy = xm - h, ym - k
            x, y = h + M*dx, k+M*dy
            Pxs.append(x)
            Pys.append(y)
        self.__Pxs = tuple(Pxs)
        self.__Pys = tuple(Pys)

__all__.append("Pentagram")

        ### THE GRID

class Kepler5Grid(Grid):
    """a grid based on one of Kepler's attempts at a pentagonal tesselation"""

    __slots_ = ("__orbits", "__systems",
                "__pentagrams", "__pentagons", "__decagons", "__nonagons",
                "__lengths")   

    def _initialize(self):
        """initialize the database"""
        super()._initialize()
        self.__pentagrams = 0
        self.__pentagons = 0
        self.__decagons = 0
        self.__nonagons = 0
        self.__systems = dict()
        self.__orbits = dict()
        self.__lengths = dict()
        self.__lengths["a5"] = _apothem(5, _STD_SIDE)
        self.__lengths["r5"] = _radius(5, _STD_SIDE)
        self.__lengths["a10"] = _apothem(10, _STD_SIDE)
        self.__lengths["r10"] = _radius(10, _STD_SIDE)

    def new_pentagram(self, h, k, theta0) -> str:
        """create a new pentagram cell

        The return value is the index of the cell.
        """
        index = f"S{self.__pentagrams}"
        self[index] = Pentagram(self, index, h, k, theta0)
        self.__pentagrams += 1
        return index

    @property
    def pentagrams(self) -> int:
        """returns the number of pentagram cells"""
        return self.__pentagrams

    def new_pentagon(self, h, k, theta0) -> str:
        """create a new pentagonal cell

        The return value is the index of the cell.
        """
        index = f"P{self.__pentagons}"
        self[index] = Pentagon(self, index, h, k, theta0)
        self.__pentagons += 1
        return index

    @property
    def pentagons(self) -> int:
        """returns the number of pentagonal cells"""
        return self.__pentagons

    @property
    def pentagrams(self) -> int:
        """returns the number of pentagram cells"""
        return self.__pentagrams

    def new_decagon(self, h, k, theta0) -> str:
        """create a new decagonal cell

        The return value is the index of the cell.
        """
        index = f"G{self.__decagons}"
        self[index] = Decagon(self, index, h, k, theta0)
        self.__decagons += 1
        return index

    @property
    def nonagons(self) -> int:
        """returns the number of truncated decagonal cells"""
        return self.__decagons

    def new_nonagon(self, h, k, theta0) -> str:
        """create a new truncated decagonal cell

        The return value is the index of the cell.
        """
        index = f"TD{self.__nonagons}"
        self[index] = TruncatedDecagon(self, index, h, k, theta0)
        self.__nonagons += 1
        return index

    @property
    def decagons(self) -> int:
        """returns the number of decagonal cells"""
        return self.__decagons

    def new_solar_system(self, h, k, theta0, debug=False):
        """we start with a star

        The return value is the star's index
        """
        star = self.new_pentagram(h, k, theta0)
        cell = self[star]
        packet = (cell, )                   # cells
        self.__orbits[cell] = [packet]      # one packet per orbit
        self.__systems[cell] = (cell, 0, 0) # star, orbit 0 position 0
        if debug:
            x, orbit, position = self.systems(cell)
            center = x.index
            print(f"main {star=}: {center=}, {orbit=}, {position=}")
        return cell

    def orbits(self, star:Cell, orbit:int="all") -> tuple:
        """returns the orbit data"""
        if orbit == "all":
            return tuple(self.__orbits[star])
        return self.__orbits[star][orbit]

    def systems(self, planet:Cell) -> tuple:
        """returns index of the main star, the orbit, and the position"""
        return self.__systems[planet]

    def fill_orbit1(self, star:Cell, debug=False):
        """place planets between the points of the main star"""
        assert len(self.__orbits[star]) >= 1, "orbit 1 has already been filled"
        packet = list()
        r = star.r
        R = self.__lengths["r5"]
        m = (r + R)/r
        x0, y0 = star.O
        c = 5
        theta0 = star.theta0
        for i in range(5):
            x1, y1 = star.node(i)
            dx, dy = x1-x0, y1-y0
            x2, y2 = x0+m*dx, y0+m*dy
            theta1 = theta0 - (c/5) * pi
            c -= 2
            planet = self.new_pentagon(x2, y2, theta1)
            if debug:
                print(f"  {planet=}, orbit 1, position {i}")
            planet = self[planet]
            star[(2*i-1)%10] = planet           # grid edge
            planet[0] = star                    # grid edge
            packet.append(planet)
            self.__systems[planet] = (star, 1, i)
        if debug:
            edges = list(f"{star.index}[{way}]={star[way].index}" for way in star.ways)
            print("\t" + ", ".join(edges))
            edges = list(f"{planet.index}[0]={planet[0].index}" for planet in packet)
            print("\t" + ", ".join(edges))
        packet = tuple(packet)
        self.__orbits[star].append(packet)
        return packet

    def fill_orbit2(self, star:Cell, debug=False):
        """place planets at the points of the main star"""
        assert len(self.__orbits[star]) >= 2, "orbit 1 has not been filled"
        assert len(self.__orbits[star]) <= 2, "orbit 2 has already been filled"
        packet = list()
        r = star.a + star.H             # distance to point
        R = self.__lengths["r5"]
        m = (r + R)/r
        x0, y0 = star.O
        c = 4
        theta0 = star.theta0
        for i in range(5):
            x1, y1 = star.P(i)
            dx, dy = x1-x0, y1-y0
            x2, y2 = x0+m*dx, y0+m*dy
            theta1 = theta0 - (c/5) * pi
            c -= 2
            planet = self.new_pentagon(x2, y2, theta1)
            if debug:
                print(f"  {planet=}, orbit 2, position {i}")
            planet = self[planet]
            nbr1 = star[(2*i-1)%10]
            nbr2 = star[(2*i+1)%10]
            planet[0] = nbr1
            nbr1[3] = planet
            planet[4] = nbr2
            nbr2[1] = planet
            if debug:
                edges = [f"{planet.index}[0]={nbr1.index}",
                         f"{nbr1.index}[3]={planet.index}",
                         f"{planet.index}[4]={nbr2.index}",
                         f"{nbr2.index}[1]={planet.index}"]
                print("\t" + ", ".join(edges))
            packet.append(planet)
            self.__systems[planet] = (star, 2, i)
        packet = tuple(packet)
        self.__orbits[star].append(packet)
        return packet

    def fill_orbit3(self, star:Cell, debug=False):
        """place giant planets near the main star"""
        assert len(self.__orbits[star]) >= 3, "orbit 2 has not been filled"
        assert len(self.__orbits[star]) <= 3, "orbit 3 has already been filled"
        inner_planets = self.__orbits[star][1]      # orbit1
        packet = list()
        r = self.__lengths["a5"]            # distance to edge (pentagon)
        R = self.__lengths["a10"]           # distance from edge (decagon)
        m = (r + R)/r
        c = -1
        for i in range(5):
            planet0 = inner_planets[i]
            theta0 = planet0.theta0
            x0, y0 = planet0.O              # center
            x1, y1 = planet0.node(2)
            x2, y2 = planet0.node(3)
            x3, y3 = (x1+x2)/2, (y1+y2)/2   # midpoint of side
            dx, dy = x3-x0, y3-y0           # displacement vector
            x4, y4 = x0+m*dx, y0+m*dy       # decagon center
            theta1 = theta0 + (c/10) * pi
            # c -= 4
            giant = self.new_decagon(x4, y4, theta1)
            if debug:
                print(f"  {giant=}, orbit 3, position {i} (from {planet0.index})")
            L = planet0[3]                  # clockwise
            R = planet0[1]                  # counterclockwise
            giant = self[giant]
                # grid edges (central)
            giant[0] = planet0
            planet0[2] = giant
                # ccw (right)
            giant[1] = R
            R[3] = giant
                # cw (left)
            giant[9] = L
            L[1] = giant
            if debug:
                edges = [f"{giant.index}[0]={planet0.index}",
                         f"{planet0.index}[2]={giant.index}",
                         f"{giant.index}[1]={R.index}",
                         f"{R.index}[3]={giant.index}",
                         f"{giant.index}[9]={L.index}",
                         f"{L.index}[1]={giant.index}"]
                print("\t" + ", ".join(edges))
            packet.append(giant)
            self.__systems[giant] = (star, 3, i)
        packet = tuple(packet)
        self.__orbits[star].append(packet)
        return packet

    def fill_orbit4(self, star:Cell, debug=False):
        """anchor the giant planets"""
        assert len(self.__orbits[star]) >= 4, "orbit 3 has not been filled"
        assert len(self.__orbits[star]) <= 4, "orbit 4 has already been filled"
        middle_planets = self.__orbits[star][2]     # orbit2
        packet = list()
        m = 2                               # twice the distance (easy!)
        c = 1
        for i in range(5):
            planet0 = middle_planets[i]
            theta0 = planet0.theta0
            x0, y0 = planet0.O              # center
            x1, y1 = planet0.node(2)
            x2, y2 = planet0.node(3)
            x3, y3 = (x1+x2)/2, (y1+y2)/2   # midpoint of side
            dx, dy = x3-x0, y3-y0           # displacement vector
            x4, y4 = x0+m*dx, y0+m*dy       # pentagon center
            theta1 = theta0 - (c/5) * pi
            # c -= 2
            planet = self.new_pentagon(x4, y4, theta1)
            if debug:
                print(f"  {planet=}, orbit 4, position {i} (from {planet0.index})")
            R = planet0[1]                  # counterclockwise
            L = planet0[3]                  # clockwise
            planet = self[planet]
                # grid edges (central)
            planet[0] = planet0
            planet0[2] = planet
                # ccw (right)
            planet[1] = R
            R[8] = planet
                # cw (left)
            planet[4] = L
            L[2] = planet
            if debug:
                edges = [f"{planet.index}[0]={planet0.index}",
                         f"{planet0.index}[2]={planet.index}",
                         f"{planet.index}[1]={R.index}",
                         f"{R.index}[8]={planet.index}",
                         f"{planet.index}[4]={L.index}",
                         f"{L.index}[2]={planet.index}"]
                print("\t" + ", ".join(edges))
            packet.append(planet)
            self.__systems[planet] = (star, 4, i)
        packet = tuple(packet)
        self.__orbits[star].append(packet)
        return packet

    def fill_orbit5(self, star:Cell, debug=False):
        """surround the giant planets"""
        assert len(self.__orbits[star]) >= 5, "orbit 4 has not been filled"
        assert len(self.__orbits[star]) <= 5, "orbit 5 has already been filled"
        middle_planets = self.__orbits[star][4]     # orbit4
        packet = list()
        m = 2                               # twice the distance (easy!)
        for i in range(5):
            planet0 = middle_planets[i]
            giant = planet0[1]
            assert giant[8] == planet0
            c = 1
            right = 7
            for j in range(5):
                theta0 = planet0.theta0
                x0, y0 = planet0.O              # center
                x1, y1 = planet0.node(2)
                x2, y2 = planet0.node(3)
                x3, y3 = (x1+x2)/2, (y1+y2)/2   # midpoint of side
                dx, dy = x3-x0, y3-y0           # displacement vector
                x4, y4 = x0+m*dx, y0+m*dy       # pentagon center
                theta1 = theta0 - (c/5) * pi
                # c -= 2
                planet = self.new_pentagon(x4, y4, theta1)
                position = 5*i+j
                if debug:
                    print(f"  {planet=}, orbit 5, position {j} (from {planet0.index})")
                planet = self[planet]
                    # grid edges (previous in ring)
                planet[0] = planet0
                planet0[2] = planet
                    # ccw (right)
                planet[1] = giant
                giant[right] = planet
                    # forward in ring
                if j == 4:
                    last = giant[2]
                    planet[2] = last
                    last[3] = planet
                if debug:
                    edges = [f"{planet.index}[0]={planet0.index}",
                             f"{planet0.index}[2]={planet.index}",
                             f"{planet.index}[1]={giant.index}",
                             f"{giant.index}[{right}]={planet.index}"]
                    if j == 4:
                        edges += [f"{planet.index}[2]={last.index}",
                                  f"{last.index}[3]={planet.index}"]
                    print("\t" + ", ".join(edges))
                right -= 1
                packet.append(planet)
                self.__systems[planet] = (star, 5, position)
                planet0 = planet
        packet = tuple(packet)
        self.__orbits[star].append(packet)
        return packet

    def fill_orbit6(self, star:Cell, debug=False):
        """add some lesser stars"""
        assert len(self.__orbits[star]) >= 6, "orbit 5 has not been filled"
        assert len(self.__orbits[star]) <= 6, "orbit 6 has already been filled"
        middle_planets = self.__orbits[star][4]     # orbit4
        packet = list()
        r = self.__lengths["r5"]            # center to node
        R = star.H + star.a                 # point to center
        m = (r + R) / r
        c = 2
        for i in range(5):
            planet0 = middle_planets[i]
            theta0 = planet0.theta0
            x0, y0 = planet0.O              # center
            x1, y1 = planet0.node(3)
            dx, dy = x1-x0, y1-y0           # displacement vector
            x2, y2 = x0+m*dx, y0+m*dy       # pentagram center
            theta1 = theta0 + (c/5) * pi
            # c -= 2
            dstar = self.new_pentagram(x2, y2, theta1)
            if debug:
                print(f"  {dstar=}, orbit 6, position {i} (from {planet0.index})")
            R = planet0[2]                  # counterclockwise
            L = planet0[3]                  # clockwise
            dstar = self[dstar]
                # ccw (right)
            dstar[9] = R
            R[4] = dstar
                # cw (left)
            dstar[7] = L
            L[4] = dstar
            if debug:
                  edges = [f"{dstar.index}[9]={R.index}",
                           f"{R.index}[4]={dstar.index}",
                           f"{planet0.index}[7]={L.index}",
                           f"{L.index}[4]={dstar.index}"]
                  print("\t" + ", ".join(edges))
            packet.append(dstar)
            self.__systems[dstar] = (star, 6, i)
        packet = tuple(packet)
        self.__orbits[star].append(packet)
        return packet

    def fill_orbit7(self, star:Cell, debug=False):
        """add three more pentagous around each lesser star"""
        assert len(self.__orbits[star]) >= 7, "orbit 6 has not been filled"
        assert len(self.__orbits[star]) <= 7, "orbit 7 has already been filled"
        dstars = self.__orbits[star][6]     # orbit6
        packet = list()
        r = star.r                          # center to node
        R = self.__lengths["r5"]            # node to center
        m = (r + R) / r
        for i in range(5):
            dstar = dstars[i]
            theta0 = dstar.theta0
            x0, y0 = dstar.O                # center
            c = -3
            for j in range(3):
                x1, y1 = dstar.node(3-j)
                dx, dy = x1-x0, y1-y0           # displacement vector
                x2, y2 = x0+m*dx, y0+m*dy       # pentagon center
                theta1 = theta0 + ((c-2*j)/5) * pi
                # c -= 2
                planet = self.new_pentagon(x2, y2, theta1)
                position = 3*i+j
                if debug:
                    print(f"  {planet=}, orbit 7, {position=} (from {dstar.index})")
                planet = self[planet]
                        # link to star
                planet[2] = dstar
                way0 = (5-2*j) % 10
                dstar[way0] = planet
                other = None
                if j == 0:
                        # link to prev
                    other, way1, way2 = dstar[7][0], 0, 3
                    planet[0] = other
                    other[3] = planet
                elif j == 2:
                    other, way1, way2 = dstar[9][2], 3, 4
                    planet[3] = other
                    other[4] = planet
                if debug:
                    edges = [f"{planet.index}[2]={dstar.index}",
                             f"{dstar.index}[{way0}]={dstar.index}"]
                    if other:
                        edges += [f"{planet.index}[{way1}]={other.index}",
                                  f"{other.index}[{way2}]={planet.index}"]
                    print("\t" + ", ".join(edges))
                packet.append(planet)
                self.__systems[planet] = (star, 7, position)
                prev = planet
        packet = tuple(packet)
        self.__orbits[star].append(packet)
        return packet

    def fill_orbit8(self, star:Cell, debug=False):
        """add the truncated decagons"""
        assert len(self.__orbits[star]) >= 8, "orbit 7 has not been filled"
        assert len(self.__orbits[star]) <= 8, "orbit 8 has already been filled"
        giants = self.__orbits[star][3]     # orbit3 (the gas giants)
        packet = list()
        for i in range(5):
            giant = giants[i]
            moon = giant[6]
            r = moon.a                      # center to edge
            R = giant.a                     # edge to center
            m = (r + R) / r
            x0, y0 = moon.O                 # center of moon
            x1, y1 = moon.node(3)
            x2, y2 = moon.node(4)
            x3, y3 = (x1+x2)/2, (y1+y2)/2   # endpoint of apothem
            dx, dy = x3-x0, y3-y0           # displacement vector
            x4, y4 = x0 + m*dx, y0+m*dy     # center oftruncated decagon
            theta0 = giant.theta0
            theta1 = theta0 + (3/5)*pi
            planet0 = self.new_nonagon(x4, y4, theta1)
            position = 2*i
            if debug:
                print(f"  {planet0=}, orbit 8, {position=} (from {moon.index})")
            planet0 = self[planet0]
            packet.append(planet0)
            self.__systems[planet0] = (star, 8, position)
                # link to moon
            planet0[7] = moon
            moon[3] = planet0
                # link to left moon
            planet0[6] = moon[4]
            moon[4][4] = planet0
                # link to right moon
            planet0[8] = moon[2]
            moon[2][4] = planet0
            if debug:
                edges = [f"{planet0.index}[7]={moon.index}",
                         f"{moon.index}[3]={planet0.index}",
                         f"{planet0.index}[6]={moon[4].index}",
                         f"{moon[4].index}[4]={planet0.index}",
                         f"{planet0.index}[8]={moon[2].index}",
                         f"{moon[2].index}[4]={planet0.index}"]
                print("\t" + ", ".join(edges))
                        # Another one of these monsters
            moon = giant[4]
            x0, y0 = moon.O                 # center of moon
            x1, y1 = moon.node(4)
            x2, y2 = moon.node(0)
            x3, y3 = (x1+x2)/2, (y1+y2)/2   # endpoint of apothem
            dx, dy = x3-x0, y3-y0           # displacement vector
            x4, y4 = x0 + m*dx, y0+m*dy     # center of truncated decagon
            theta1 = theta0 - (2/5)*pi
            planet1 = self.new_nonagon(x4, y4, theta1)
            position += 1
            if debug:
                print(f"  {planet1=}, orbit 8, {position=} (from {moon.index})")
            planet1 = self[planet1]
                # link to moon
            planet1[2] = moon
            moon[4] = planet1
                # link to left moon
            planet1[1] = moon[0]
            moon[0][3] = planet1
                # link to right moon
            planet1[3] = moon[3]
            moon[3][4] = planet1
                # link to partner
            planet1[9] = planet0
            planet0[0] = planet1
            if debug:
                edges = [f"{planet1.index}[2]={moon.index}",
                         f"{moon.index}[4]={planet1.index}",
                         f"{planet1.index}[1]={moon[0].index}",
                         f"{moon[0].index}[3]={planet1.index}",
                         f"{planet1.index}[3]={moon[3].index}",
                         f"{moon[3].index}[4]={planet1.index}"]
                print("\t" + ", ".join(edges))
                edges = [f"{planet1.index}[9]={planet0.index}",
                         f"{planet0.index}[4]={planet1.index}"]
                print("\t" + ", ".join(edges))
            packet.append(planet1)
            self.__systems[planet1] = (star, 8, position)

        packet = tuple(packet)
        self.__orbits[star].append(packet)
        return packet

    def fill_orbit9(self, star:Cell, debug=False):
        """surround the truncated decagons"""
        assert len(self.__orbits[star]) >= 9, "orbit 8 has not been filled"
        assert len(self.__orbits[star]) <= 9, "orbit 9 has already been filled"
        giants = self.__orbits[star][8]     # orbit5 (the truncated gas giants)
        packet = list()
        position = 0
        for i in range(5):
            giant = giants[2*i]
            R = giant.a                     # center to edge
            r = self.__lengths["a5"]        # edge to center
            m = (r + R) / R
            x0, y0 = giant.O                # center of giant
            x1, y1 = giant.node(5)
            x2, y2 = giant.node(6)
            x3, y3 = (x1+x2)/2, (y1+y2)/2   # endpoint of apothem
            dx, dy = x3-x0, y3-y0           # displacement vector
            x4, y4 = x0 + m*dx, y0+m*dy     # center of pentagon
            theta0 = giant.theta0
            theta1 = theta0 + (3/10)*pi
            planet = self.new_pentagon(x4, y4, theta1)
            if debug:
                print(f"  {planet=}, orbit 9, {position=} (from {giant.index})")
            planet = self[planet]
            packet.append(planet)
            self.__systems[planet] = (star, 9, position)
            position += 1
                # link to giant
            planet[4] = giant
            giant[5] = planet
                # link to left nbr
            prev = giant[6]
            assert type(prev) == Pentagon
            planet[3] = prev
            prev[0] = planet
                # link to right nbr
            star1 = prev[2]
            assert type(star1) == Pentagram
            prev2 = star1[3]
            assert type(prev2) == Pentagon
            planet[2] = prev2
            prev2[3] = planet
            if debug:
                edges = [f"{planet.index}[4]={giant.index}",
                         f"{giant.index}[5]={planet.index}",
                         f"{planet.index}[3]={prev.index}",
                         f"{prev.index}[0]={planet.index}",
                         f"{planet.index}[2]={prev2.index}",
                         f"{prev2.index}[3]={planet.index}"]
                print("\t" + ", ".join(edges))

            giant = giants[2*i+1]
            x0, y0 = giant.O                # center of giant
            x1, y1 = giant.node(4)
            x2, y2 = giant.node(5)
            x3, y3 = (x1+x2)/2, (y1+y2)/2   # endpoint of apothem
            dx, dy = x3-x0, y3-y0           # displacement vector
            x4, y4 = x0 + m*dx, y0+m*dy     # center of pentagon
            theta0 = giant.theta0
            theta1 = theta0 + pi/10
            planet = self.new_pentagon(x4, y4, theta1)
            if debug:
                print(f"  {planet=}, orbit 9, {position=} (from {giant.index})")
            planet = self[planet]
            packet.append(planet)
            self.__systems[planet] = (star, 9, position)
            position += 1
                # link to giant
            planet[4] = giant
            giant[4] = planet
                # link to left nbr
            prev = giant[3]
            assert type(prev) == Pentagon
            planet[0] = prev
            prev[3] = planet
                # link to right nbr
            star1 = prev[2]
            assert type(star1) == Pentagram
            prev2 = star1[3]
            assert type(prev2) == Pentagon
            planet[1] = prev2
            prev2[0] = planet
            if debug:
                edges = [f"{planet.index}[4]={giant.index}",
                         f"{giant.index}[4]={planet.index}",
                         f"{planet.index}[0]={prev.index}",
                         f"{prev.index}[3]={planet.index}",
                         f"{planet.index}[1]={prev2.index}",
                         f"{prev2.index}[0]={planet.index}"]
                print("\t" + ", ".join(edges))

        packet = tuple(packet)
        self.__orbits[star].append(packet)
        return packet

    def fill_orbit10(self, star:Cell, debug=False):
        """Kuiper belt giant planets"""
        assert len(self.__orbits[star]) >= 10, "orbit 10 has not been filled"
        assert len(self.__orbits[star]) <= 10, "orbit 10 has already been filled"
        cradle = self.__orbits[star][7]     # orbit7 (outer planets)
        packet = list()
        r = self.__lengths["a5"]            # center to edge
        R = self.__lengths["a10"]           # edge to center
        m = (r + R) / r
        for i in range(5):
            planet = cradle[3*i+1]
            x0, y0 = planet.O               # center of cradle planet
            x1, y1 = planet.node(4)
            x2, y2 = planet.node(5)
            x3, y3 = (x1+x2)/2, (y1+y2)/2   # endpoint of apothem
            dx, dy = x3-x0, y3-y0           # displacement vector
            x4, y4 = x0 + m*dx, y0+m*dy     # center of giant
            star1 = planet[2]
            assert type(star1) == Pentagram, star1.__class__.__name__
            theta0 = star1.theta0
            theta1 = theta0 - (3/10)*pi
            giant = self.new_decagon(x4, y4, theta1)
            if debug:
                print(f"  {giant=}, orbit 10, position={i} (from {planet.index})")
            giant = self[giant]
            packet.append(giant)
            self.__systems[giant] = (star, 10, i)
                # link to cradle
            giant[0] = planet
            planet[4] = giant
                # left rocker
            left = planet[0]
            giant[9] = left
            left[2] = giant
                # right rocker
            right = planet[3]
            giant[1] = right
            right[1] = giant
            if debug:
                edges = [f"{giant.index}[0]={planet.index}",
                         f"{planet.index}[4]={giant.index}",
                         f"{giant.index}[9]={left.index}",
                         f"{left.index}[2]={giant.index}",
                         f"{giant.index}[1]={right.index}",
                         f"{right.index}[1]={giant.index}"]
                print("\t" + ", ".join(edges))

        packet = tuple(packet)
        self.__orbits[star].append(packet)
        return packet

    def build_grid(self, h, k, theta0) -> Pentagram:
        """build a system with all ten orbits

        Returns the central star.
        """
        star = self.new_solar_system(h, k, theta0)
        self.fill_orbit1(star)
        self.fill_orbit2(star)
        self.fill_orbit3(star)
        self.fill_orbit4(star)
        self.fill_orbit5(star)
        self.fill_orbit6(star)
        self.fill_orbit7(star)
        self.fill_orbit8(star)
        self.fill_orbit9(star)
        self.fill_orbit10(star)
        return star

__all__.append("Kepler5Grid")


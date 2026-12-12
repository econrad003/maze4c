"""
tests.kepler5_1 - a test of the experimental Kepler5Grid
Eric Conrad
Copyright ©2026 by Eric Conrad.  Licensed under GPL.v3.

DESCRIPTION

    This experimental module builds a grid of three kinds of cells, namely
    regular decagons, regular pentagons, and regular pentagrams, all having
    sides of a given fixed length.

    This test is a diagnostic run.  Some schematics are displayed and
    some integrity checks on the grid are performed.  Lots of detail is
    displayed to the console.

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
from math import pi
from collections import defaultdict

from mazes.grid import Grid
from mazes.Grids.kepler5 import *

if __name__ == "__main__":
        # SHORT SELF-TEST
    import turtle as starfish
    screen = starfish.Screen()

    def move(x, y=None):
        if type(x) == tuple:
            y = x[1]
            x = x[0]
        starfish.penup()
        starfish.goto(x,y)
        starfish.pendown()

    print("Notes:")
    print(f"\t 90 degrees: {pi/2=}")
    print(f"\t 36 degrees: {pi/5=}")
    print(f"\t 72 degrees: {2*pi/5=}")
    print(f"\t108 degrees: {3*pi/5=}")
    print(f"\t144 degrees: {4*pi/5=}")
    print()
    print("\tOrange marks the leading edge.")
    print()

    def display_polygon(cell, color="black"):
        screen.tracer(0)
        if cell.index[-1] == '0':
            starfish.color("skyblue")
            move(cell.node(0))
            starfish.begin_fill()
            for i in range(cell.n):
                starfish.goto(cell.node(i+1))
            starfish.end_fill()
        move(cell.node(0))
        starfish.color("orange")
        starfish.begin_fill()
        starfish.goto(cell.O)
        starfish.goto(cell.node(1))
        starfish.goto(cell.node(0))
        starfish.end_fill()
        starfish.color(color)
        for i in range(cell.n):
            starfish.goto(cell.node(i+1))
        screen.update()

    def test_polygon(cls, label, h, k):
        g = Grid()
        cell = cls(g, label, h, k, 0)
        print(f"{cls.__name__=}")
        print(f"{cell.index=}")
        print(f"{cell.n=}", f"{cell.s=}", f"{cell.theta=}")
        print(f"{cell.iota=}", f"{cell.r=}")
        print(f"{cell.a=}", f"{cell.O=}", f"{cell.theta0=}")
        print()
        display_polygon(cell, "blue")

    print("   1. Lower right: a square in blue")
    test_polygon(make_polygon(4, "Square"), "square", 225, -225)

    print("   2. Upper right: a pentagon in blue")
    test_polygon(Pentagon, "pentagon", 225, 225)

    print("   3. Upper left: a decagon and its truncation in blue")
    test_polygon(Decagon, "decagon", -225, 225)
    test_polygon(TruncatedDecagon, "nonagon", -150, 225)

    def display_star(cell, color="black"):
        screen.tracer(0)
        move(cell.node(0))
        starfish.color("yellow")
        starfish.begin_fill()
        for i in range(cell.n):
            starfish.goto(cell.P(i))
            starfish.goto(cell.node(i+1))
        starfish.end_fill()
        starfish.color("orange")
        starfish.begin_fill()
        starfish.goto(cell.O)
        starfish.goto(cell.P(-1))
        starfish.goto(cell.node(0))
        starfish.end_fill()
        starfish.color(color)
        for i in range(cell.n):
            starfish.goto(cell.P(i))
            starfish.goto(cell.node(i+1))
        screen.update()

    def test_star(cls, label, h, k):
        g = Grid()
        cell = cls(g, label, h, k, 0)
        print(f"{cls.__name__=}")
        print(f"{cell.index=}")
        print(f"{cell.n=}", f"{cell.s=}", f"{cell.theta=}")
        print(f"{cell.iota=}", f"{cell.r=}")
        print(f"{cell.a=}", f"{cell.O=}", f"{cell.theta0=}")
        print(f"{cell.e=}", f"{cell.H=}")
        print()
        display_star(cell, "blue")

    print("   4. Lower left: a yellow pentagram outlined in blue")
    test_star(Pentagram, "pentagram", -225, -225)

    print("   5. Center: a Kepler 5-grid")
    grid = Kepler5Grid()            # an empty grid
    star = grid.new_solar_system(0, 0, 0, debug=True)
    display_star(star)
    assert len(grid) == 1

    planets = grid.fill_orbit1(star, debug=True)
    for planet in planets:
        display_polygon(planet)
    assert len(grid) == 6

    planets = grid.fill_orbit2(star, debug=True)
    for planet in planets:
        display_polygon(planet)
    assert len(grid) == 11

    giants = grid.fill_orbit3(star, debug=True)
    for planet in giants:
        display_polygon(planet)
    assert len(grid) == 16

    planets = grid.fill_orbit4(star, debug=True)
    for planet in planets:
        display_polygon(planet)
    assert len(grid) == 21

    planets = grid.fill_orbit5(star, debug=True)
    for planet in planets:
        display_polygon(planet)
    assert len(grid) == 46

    dstars = grid.fill_orbit6(star, debug=True)
    for dstar in dstars:
        display_star(dstar)
    assert len(grid) == 51

    planets = grid.fill_orbit7(star, debug=True)
    for planet in planets:
        display_polygon(planet)
    assert len(grid) == 66

    planets = grid.fill_orbit8(star, debug=True)
    for planet in planets:
        display_polygon(planet)
    assert len(grid) == 76

    planets = grid.fill_orbit9(star, debug=True)
    for planet in planets:
        display_polygon(planet)
    assert len(grid) == 86

    planets = grid.fill_orbit10(star, debug=True)
    for planet in planets:
        display_polygon(planet)
    assert len(grid) == 91

    orbit_count = 11                # last orbit + 1

    starfish.hideturtle()

    print()
    print("Checking cell degrees:")
    euler_sum = 0
    for i in range(orbit_count):
        degrees = defaultdict(int)
        orbit = grid.orbits(star, i)
        orbit_type = orbit[0].__class__.__name__
        print(f"orbit {i}:  {len(orbit)} cells; type={orbit_type}")
        for cell in orbit:
            ways = len(list(cell.neighbors))
            euler_sum += ways
            degrees[ways] += 1
        for ways in degrees:
            print(f"   {ways}: {degrees[ways]} cells")
    print(f"Sum of degrees: {euler_sum}")
    print(f"    Grid edges: {euler_sum/2}")

    print()
    print("Checking grid edges:")
    errors = 0
    flagged = set()
    for cell in grid:
        nbrs = list(cell.neighbors)
        visited = set()
        for nbr in nbrs:
            if nbr in visited:
                print(f"  cell {cell.index} has more than one arc to {nbr.index}")
                errors += 1
                flagged.add(cell)
            visited.add(nbr)
            if cell not in list(nbr.neighbors):
                print(f"  cell {cell.index} has no return arc from {nbr.index}")
                errors += 1
                flagged.add(cell)
        if cell in flagged:
            s = grid.systems(cell)
            print(f"     cell={cell.index} star={s[0].index}, orbit={s[1]}, position={s[2]}")
    print(f"{errors} errors.")

    print("SUCCESS!")

        # Check whether we need to keep the turtle screen active

    starfish.hideturtle()
    screen.update()
    import sys
    if "idlelib" in sys.modules:
        print("Running in IDLE...")
    else:
        print("Running in a TTY...  Click to exit...")
        starfish.exitonclick()


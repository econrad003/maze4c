"""
tests.kepler5_2 - another test of the experimental Kepler5Grid
Eric Conrad
Copyright ©2026 by Eric Conrad.  Licensed under GPL.v3.

DESCRIPTION

    This experimental module builds a grid of three kinds of cells, namely
    regular decagons, regular pentagons, and regular pentagrams, all having
    sides of a given fixed length.

    This test creates a maze using Wilson's algorithm.  Arcs are drawn as
    line segments: forward arcs in red with width 1, and return arcs in
    blue with width 3.  The test passes if all edges are thick blue.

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

from mazes.Grids.kepler5 import *

from mazes.maze import Maze
from mazes.Algorithms.wilson import Wilson

if __name__ == "__main__":
        # SHORT SELF-TEST
    import turtle as starfish
    screen = starfish.Screen()
    black = "black"
    yellow = "yellow"

    def move(x, y=None):
        if type(x) == tuple:
            y = x[1]
            x = x[0]
        starfish.penup()
        starfish.goto(x,y)
        starfish.pendown()

    def display_polygon(cell):
        screen.tracer(0)
        starfish.color(black)
        move(cell.node(0))
        for i in range(cell.n):
            starfish.goto(cell.node(i+1))
        screen.update()

    def display_star(cell):
        screen.tracer(0)
        move(cell.node(0))
        starfish.color(yellow)
        starfish.begin_fill()
        for i in range(cell.n):
            starfish.goto(cell.P(i))
            starfish.goto(cell.node(i+1))
        starfish.end_fill()
        starfish.color(black)
        for i in range(cell.n):
            starfish.goto(cell.P(i))
            starfish.goto(cell.node(i+1))
        screen.update()

    grid = Kepler5Grid()            # an empty grid
    star = grid.build_grid(0, 0, 0)
    print(f"Created a system about star={star.index}")
    print(f"{len(grid)} cells")

            # display the grid
    for cell in grid:
        if type(cell) == Pentagram:
            display_star(cell)
        else:
            display_polygon(cell)

            # create a maze

    maze = Maze(grid)
    print(Wilson.on(maze))

    visited = set()
    for cell in grid:
        for nbr in cell.neighbors:
            if not cell.is_linked(nbr):
                continue
            edge = frozenset([cell, nbr])
            c1 = cell.O
            c2 = nbr.O
            if edge in visited:
                color = "blue"
                width = 3
            else:
                color = "red"
                width = None
                visited.add(edge)
            screen.tracer(0)
            move(c1)
            starfish.color(color)
            starfish.width(width)
            starfish.goto(c2)
            screen.update()
    print(len(visited), "passages")
    print()
    print("Check:")
    print("   1. all edges should be blue, no red edges")
    print("   2. there should be", len(grid) - 1, "passages")

        # Check whether we need to keep the turtle screen active

    starfish.hideturtle()
    screen.update()
    import sys
    if "idlelib" in sys.modules:
        print("Running in IDLE...")
    else:
        print("Running in a TTY...  Click to exit...")
        starfish.exitonclick()

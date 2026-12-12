"""
tests.kepler5_3 - test of the Starfish graphics driver
Eric Conrad
Copyright ©2026 by Eric Conrad.  Licensed under GPL.v3.

DESCRIPTION

    This module creates a maze using the Kepler5 grid and Wilson's
    algorithm.  The echinoderm graphics class Starfish is used to
    display the maze.

    This is a test of both the Kepler5Grid class and the Starfish
    graphics class.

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

from mazes.Graphics.starfish import Starfish

checked = set()

def way_back_error(nbr):
    """display the neighbor's neighborhood"""
    ways = ", ".join(f"{way}:{nbr[way].index}" for way in nbr.ways)
    print(f"routes from {nbr.index}:", ways)
    return ""

def nodes_other(cell:"ConvexPolygon"):
    """return the nodes for a convex polygon"""
    nodes = list()
    for i in range(cell.n):
        nodes.append(cell.node(i))
    nodes.append(cell.node(0))
    return cell.n, tuple(nodes)

def nodes_star(cell:"Star"):
    """return the nodes for a star"""
    nodes = list()
    for i in range(cell.n):
        nodes.append(cell.node(i))
        nodes.append(cell.P(i))
    nodes.append(cell.node(0))
    return 2*cell.n, tuple(nodes)

def get_nodes(cell:"Cell"):
    """returns the nodes for a cell"""
    if type(cell) == Pentagram:
        return nodes_star(cell)
    else:
        return nodes_other(cell)

def dump(msgs):
    """print the messages"""
    for msg in msgs:
        print(msg)

def check_cell(cell:"Polygon"):
    """compare grid edges"""
    index = cell.index
    nodes = list()
    n1, nodes1 = get_nodes(cell)
    sun, orbit, position = cell.grid.systems(cell)
    assert n1 == 5 if type(cell) == Pentagon else 10
    assert len(nodes1) == n1 + 1
    msgs = [f"Cell {cell.index}: sun={sun.index}, {orbit=}, {position=}"]
    errors = 0
    for way in cell.ways:
        nbr = cell[way]
        sun2, orbit, position = cell.grid.systems(nbr)
        assert sun2 == sun
        try:
            x0, y0 = nodes1[way]
            x1, y1 = nodes1[way+1]
        except IndexError as msg:
            dump(msgs)
            print(f"cell={cell.index}, {way=}")
            raise IndexError(msg)
        msgs.append(" ".join([f"  Neighbor {nbr.index}: {orbit=}, {position=},",
                              f"A=({x0:.1f},{y0:.1f}),",
                              f"B=({x1:.1f},{y1:.1f})"]))
        n2, nodes2 = get_nodes(nbr)
        found = None
        for back in nbr.ways:
            if nbr[back] == cell:
                found = True
                break
        assert found, "return edge not found"
        try:
            x2, y2 = nodes2[back+1]
            x3, y3 = nodes2[back]
        except IndexError as msg:
            dump(msgs)
            print(f"nbr={nbr.index}, {back=}")
            raise IndexError(msg)
        dA = max(abs(x0-x2), abs(y0-y2))
        dB = max(abs(x1-x3), abs(y1-y3))
        err = max(dA, dB)
        if err > 0.1:
            errors += 1
            dump(msgs)
            msgs = list()
            print("   ",
                  f"A'=({x2:.1f},{y2:.1f}),",
                  f"B'=({x3:.1f},{y3:.1f}),",
                  f"dA={dA:0.1f}, dB={dB:0.1f}")
            print("\t\tedge mismatch")
    if errors:
        dump(msgs)
    return errors

def check_grid(grid:Kepler5Grid):
    """check the grid"""
    print("checking grid...")
    errors = 0
    for cell in grid:
        errors += check_cell(cell)
    print("checking complete.", f"{errors=}")

def carpet_star(cell, starfish):
    """place carpet in the star"""
    x0, y0 = cell.O
    for way in cell.ways:
        nbr = cell[way]
        if not cell.is_linked(nbr):
            continue
                # identify the star's point
        x1, y1 = cell.P(way // 2)
                # identify the turn (by trial and error)
        p, q = 0.5, 0.5
        x2, y2 = p*x0 + q*x1, p*y0 + q*y1
                # find the doorway
        x3, y3 = cell.node(way // 2 + 1)
        x4, y4 = (x1+x3)/2, (y1+y3)/2       # midpoint of doorway
                # cut the carpet to specs
        starfish.goto(x0, y0)
        starfish.draw_segment(x2, y2, color="red")
        starfish.draw_segment(x4, y4, color="red")

def carpet_gon(cell, starfish):
    """place carpet in the polygon"""
    x0, y0 = cell.O
    for way in cell.ways:
        nbr = cell[way]
        if not cell.is_linked(nbr):
            continue
                # find the doorway
        x1, y1 = cell.node(way)
        x2, y2 = cell.node(way+1)
        x3, y3 = (x1+x2)/2, (y1+y2)/2       # midpoint of doorway
                # cut the carpet to specs
        starfish.goto(x0, y0)
        starfish.draw_segment(x3, y3, color="red")
        

def red_carpet(grid, starfish):
    """add red carpet"""
    for cell in grid:
        if type(cell) == Pentagram:
            carpet_star(cell, starfish)
        else:
            carpet_gon(cell, starfish)

if __name__ == "__main__":
        # SHORT SELF-TEST
    grid = Kepler5Grid()            # an empty grid
    sun = grid.build_grid(0, 0, 0)
    print(f"Created a system about star={sun.index}")
    print(f"{len(grid)} cells")
    check_grid(grid)

    maze = Maze(grid)
    print(Wilson.on(maze))

    starfish = Starfish(maze)
    fillcolors = {grid["S0"]:"orange", grid["G0"]:"skyblue"}
    starfish.setup(fillcolors=fillcolors)
    starfish.title("Kepler5 (Wilson)")

    starfish.draw_maze()

    red_carpet(grid, starfish)

    starfish.fig.tight_layout()
    starfish.show()

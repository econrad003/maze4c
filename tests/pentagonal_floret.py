"""
tests.pentagonal_floret - prototype of a pentagonal floret tiling
Eric Conrad
Copyright ©2026 by Eric Conrad.  Licensed under GPL.v3.

DESCRIPTION

    This is the prototype for a pentagonal floret tiling.  The tiles
    are constructed from two sizes of equilateral triangles:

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
import sys
from math import pi, sin, cos, tan, sqrt
import numpy as np
from turtle import Screen, Turtle

screen = Screen()
spider = Turtle()

array = lambda x, y: np.array((x, y))

class Tile(object):
    """create a tile"""

    __slots__ = ("__nodes", "__n")

    def __init__(self, *args):
        """describe the tile"""
        self.__nodes = args
        self.__n = len(args)

    @property
    def n(self):
        """the number of nodes"""
        return self.__n

    def __getitem__(self, index:int):
        """return a node"""
        index %= self.__n
        return self.__nodes[index]

    def fill_tile(self, spider, fill="goldenrod"):
        """draw the tile"""
        spider.penup()
        x, y = self[0]
        spider.goto(x, y)
        spider.color(fill)
        spider.pendown()
        spider.begin_fill()
        for i in range(1, self.n+1):
            x, y = self[i]
            spider.goto(x, y)
        spider.end_fill()

    def draw_tile(self, spider, outline="black"):
        """outline the tile"""
        spider.penup()
        x, y = self[0]
        spider.goto(x, y)
        spider.color(outline)
        spider.pendown()
        for i in range(1, self.n+1):
            x, y = self[i]
            spider.goto(x, y)

class Flower(object):
    """6 petals arranged to form a regular hexagon"""

    def __init__(self, side):
        """describe the flower"""
        self.s = side

    @property
    def top(self) -> tuple:
        """returns the relative coordinates for a top tile"""
        s = self.s
        sr3 = s * sqrt(3)
        A = array(0, 0)                     # relative start, heading north
        B = array(s, sr3)                   # 30° right, forward for 2s
        C = array(0.5*s, 1.5*sr3)           # 60° left, forward for s
        D = array(-0.5*s, 1.5*sr3)          # 60° left, forward for s
        E = array(-s, sr3)                  # 60° left, forward for s
            # to completion: 60° left, forward for 2s, returning to A
        return A, B, C, D, E

    @property
    def bottom(self) -> tuple:
        """the relative coordinates for a bottom tile"""
        A, B, C, D, E = self.top
        return A, -B, -C, -D, -E

    @property
    def forward_left(self) -> tuple:
        """the relative coordinates for a forward-left tile"""
        s = self.s
        sr3 = s * sqrt(3)
        A = array(0, 0)                     # relative start, heading east
        B = array(2*s, 0)                   # forward for 2s
        C = array(2.5*s, 0.5*sr3)           # 60° left, forward for s
        D = array(2*s, sr3)                 # 60° left, forward for s
        E = array(s, sr3)                   # 60° left, forward for s
            # to completion: 60° left, forward for 2s, returning to A
        return A, B, C, D, E

    @property
    def forward_right(self) -> tuple:
        """the relative coordinates for a forward-right tile"""
        s = self.s
        sr3 = s * sqrt(3)
        A = array(0, 0)                     # relative start, heading east
        E = array(2*s, 0)                   # forward for 2s
        D = array(2.5*s, -0.5*sr3)          # 60° right, forward for s
        C = array(2*s, -sr3)                # 60° right, forward for s
        B = array(s, -sr3)                  # 60° rightt, forward for s
            # to completion: 60° right, forward for 2s, returning to A
            # read in reverse to proceed counterclockwise
        return A, B, C, D, E

    @property
    def backward_left(self) -> tuple:
        """the relative coordinates for a backward-left tile"""
        A, B, C, D, E = self.forward_left
        return A, -B, -C, -D, -E

    @property
    def backward_right(self) -> tuple:
        """the relative coordinates for a backward-right tile"""
        A, B, C, D, E = self.forward_right
        return A, -B, -C, -D, -E

f = Flower(20)

flowers = dict()

#spider.speed('slowest')

flower = [Tile(*f.top), Tile(*f.forward_left),
          Tile(*f.forward_right), Tile(*f.bottom),
          Tile(*f.backward_left), Tile(*f.backward_right)]

def display(flower, color):
    """paint the flower"""
    flower[0].fill_tile(spider)
    flower[0].draw_tile(spider)
    for floret in flower[1:]:
        if color:
            floret.fill_tile(spider, fill=color)
        floret.draw_tile(spider)
    A = flower[0][0]
    B = flower[0][1]
    spider.penup()
    x, y = A
    spider.goto(x, y)
    spider.pendown()
    spider.color("grey")
    spider.width(3)
    x, y = B
    spider.goto(x, y)
    spider.width(1)

flowers[0,0] = flower
display(flower, "red")

def rotate(theta):
    """returns a rotation matrix"""
    c, s = cos(theta), sin(theta)
    return np.array([(c, -s), (s, c)])

def relocate(theta, B, from_flower):
    """relocate a petal"""
    flower = list()
    M = rotate(theta)
    print(f"{M=}")
    for petal in from_flower:
        args = list()
        for n in range(5):
            v = petal[n]
            args.append(np.matmul(M, v) + B)
        print(f"{args[0]=}")
        flower.append(Tile(*args))
    return flower

theta = 0
B = (90, 10*sqrt(3))
flower = relocate(theta, B, flower)
display(flower, "blue")
flowers[1,0] = flower

for i in range(1, 6):
    theta = (i/3)*pi
    B = 0, 0
    flower = relocate(theta, B, flowers[1,0])
    display(flower, "lightblue")
    flowers[1,i] = flower

if "idlelib" in sys.modules:
    print("Running in IDLE")
else:
    screen.mainloop()


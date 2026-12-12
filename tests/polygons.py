"""
tests.polygons - test the _polygons routine in mazes.Grids.kepler5
Eric Conrad
Copyright ©2026 by Eric Conrad.  Licensed under GPL.v3.

DESCRIPTION

    This test module builds decagon and a pentagon using the turtle module.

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
import turtle as starfish                       # five-fold symmetry
from mazes.Grids.kepler5 import _radius, _polygon

def move(x, y):
    """move the starfish without drawing"""
    starfish.penup()
    starfish.goto(x, y)
    starfish.pendown()

def polygon(n, r, theta0, h, k, color=None):
    """draw a polygon"""
    xs, ys = _polygon(n, r, theta0, h, k)
    move(xs[0], ys[0])
    if color:
        starfish.color(color)
        starfish.begin_fill()
        for i in range(n):
            starfish.goto(xs[i+1], ys[i+1])
        starfish.end_fill()
        starfish.color("black")
    for i in range(n):
        starfish.goto(xs[i+1], ys[i+1])

def one_side(n, r, s, theta0, h, k, color1, color2):
    """draw one side"""
    xs, ys = _polygon(n, r, theta0, h, k)
    move(xs[0], ys[0])
    theta = starfish.towards(xs[1], ys[1])
    starfish.seth(theta)
    starfish.color(color1)
    starfish.forward(s)
    starfish.color(color2)
    starfish.goto(xs[1], ys[1])
    starfish.color("black")

def axes(x0, y0, ell, theta0, color=None):
    """draw axes centered at x0, y0 and rotated through theta0"""
    move(x0, y0)
    if color:
        starfish.color(color)
    starfish.seth(theta0)
    starfish.degrees()
    for i in range(4):
        starfish.forward(ell)
        move(x0, y0)
        starfish.right(90)
    if color:
        starfish.color("black")
    starfish.radians()

s = 30

starfish.radians()
starfish.pensize(3)

# one_side(4, 110, 100, 0, 0, 100, "blue", "orange")

print("""In the four figures, the blue line should start at the rightmost
vertex and follow the first side, rising to the left, to the next vertex,
marked with an orange dot.  The orange should just be a small dot.
""")

axes(0, 0, 50, 0)
r = _radius(5, s)
polygon(5, r, 0, -150, 0, color="red")
one_side(5, r, s, 0, -150, 0, "blue", "orange")

r = _radius(10, s)
polygon(10, r, 0, 150, 0, color="red")
one_side(10, r, s, 0, 150, 0, "blue", "orange")

print("""In the figures above and below, the goldenrod axes are rotated
through an angle of 45 degrees. The positive x-axis (above, right) should
meet the blue line at the first vertex.

The y-axis in both figures will pass through sides in either direction.
In the decagon (below), the y-axis passes through the midpoints of two
sides.

The negative x-axis in the pentagon (above) passes through the midpoint of
the side opposite the first vertex.

The negative x-axis in the decagon (below) meets the vertex opposite the
first vertex.
""")

s *= 2

r = _radius(5, s)
polygon(5, r, pi/4, 0, 150)
axes(0, 150, r, pi/4, color="goldenrod")
one_side(5, r, s, pi/4, 0, 150, "blue", "orange")

r = _radius(10, s)
polygon(10, r, pi/4, 0, -150)
axes(0, -150, r, pi/4, color="goldenrod")
one_side(10, r, s, pi/4, 0, -150, "blue", "orange")

starfish.hideturtle()

print("To dismiss, click inside the window.")
starfish.exitonclick()
print("POOF!  DONE!")
print("   *** Did you check the figures as directed? ***")




"""
tests.hexagons - a hexagonal tiling test pattern
Eric Conrad
Copyright ©2026 by Eric Conrad.  Licensed under GPL.v3.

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
from math import sin, cos, pi, sqrt
import turtle as t

points = list()

Ps = list()

t.dot(280)
t.dot(277, t.bgcolor())
t.dot(240)
t.dot(237, t.bgcolor())
t.dot(200)
t.dot(197, t.bgcolor())
t.dot(160)
t.dot(157, t.bgcolor())
t.dot(120)
t.dot(117, t.bgcolor())
t.dot(80)
t.dot(77, t.bgcolor())
t.dot(40)
t.dot(37, t.bgcolor())
t.penup()
t.goto(-300, 0)
t.pendown()
t.goto(300,0)
t.penup()
t.goto(0, -300)
t.pendown()
t.goto(0, 300)


for i in range(6):
    P = 20*cos(2*pi*i/6), 20*sin(2*pi*i/6)
    Ps.append(P)

t.color("red")
t.penup()
t.hideturtle()
t.goto(Ps[-1])
t.begin_fill()
for i in range(6):
    t.goto(Ps[i])
t.end_fill()
points.append(Ps)

Qs = list(reversed(Ps))
Ps = list()
t.color("blue")
t.goto(Qs[-1])
t.pendown()
for Q in Qs:
    theta = t.towards(Q)
    t.color("blue")
    t.begin_fill()
    t.seth(theta)
    t.forward(20)
    for i in range(6):
        t.left(60)
        t.forward(20)
    t.end_fill()
    t.color("black")
    for i in range(6):
        t.left(60)
        t.forward(20)

for i in range(6):
    theta = 60*i
    P = 40*cos((i/3)*pi), 40*sin((i/3)*pi)
    t.penup()
    t.goto(P)
    t.color("green")
    t.begin_fill()
    t.pendown()
    t.seth(theta-60)
    t.forward(20)
    for i in range(6):
        t.left(60)
        t.forward(20)
    t.end_fill()
    t.color("black")
    for i in range(6):
        t.left(60)
        t.forward(20)
    
for i in range(6):
    theta = 60*i
    P = 30*sqrt(3)*cos(((3*i+1)/9)*pi), 30*sqrt(3)*sin(((3*i+1)/9)*pi)
    t.penup()
    t.goto(P)
    t.color("cyan")
    t.begin_fill()
    t.pendown()
    t.seth(theta)
    t.forward(20)
    for i in range(6):
        t.left(60)
        t.forward(20)
    t.end_fill()
    t.color("black")
    for i in range(6):
        t.left(60)
        t.forward(20)
    

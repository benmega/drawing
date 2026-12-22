import turtle
import math


def connectcircles(x0, y0, r0, x1, y1, r1):
    """Uses turtle to draw the shortest possible line connecting two circles"""
    scale = 20
    dx = x1 - x0
    dy = y1 - y0
    d = math.hypot(dx, dy)
    if d == 0:
        raise ValueError("concentric circles have no unique connecting line")
    xint0 = x0 + r0 * dx / d
    yint0 = y0 + r0 * dy / d
    xint1 = x1 - r1 * dx / d
    yint1 = y1 - r1 * dy / d

    turtle.speed(0)
    turtle.hideturtle()
    turtle.penup()

    turtle.goto(x0 * scale, y0 * scale - r0 * scale)
    turtle.pendown()
    turtle.circle(r0 * scale)  # draw first circle
    turtle.penup()

    turtle.goto(xint0 * scale, yint0 * scale)
    turtle.pendown()
    turtle.goto(xint1 * scale, yint1 * scale)  # draw line
    turtle.penup()

    turtle.goto(x1 * scale, y1 * scale - r1 * scale)
    turtle.pendown()
    turtle.circle(r1 * scale)  # draw second circle
    turtle.done()

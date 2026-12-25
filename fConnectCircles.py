import math


def connector_endpoints(x0, y0, r0, x1, y1, r1):
    """Return the ends of the shortest line connecting two circles.

    The result is ((xa, ya), (xb, yb)): the first point is on the first
    circle and the second is on the second. Raises ValueError unless both
    radii are positive and the circles are fully apart.
    """
    if not (r0 > 0 and r1 > 0):
        raise ValueError("circle radii must be greater than zero")
    dx = x1 - x0
    dy = y1 - y0
    d = math.hypot(dx, dy)  # distance between centres
    if not d > r0 + r1:
        raise ValueError("circles must not touch, overlap or be nested")
    ux = dx / d
    uy = dy / d
    return ((x0 + r0 * ux, y0 + r0 * uy), (x1 - r1 * ux, y1 - r1 * uy))


def connectcircles(x0, y0, r0, x1, y1, r1):
    """Uses turtle to draw the shortest possible line connecting two circles"""
    import turtle  # imported here so the geometry works without tkinter

    scale = 20
    (xa, ya), (xb, yb) = connector_endpoints(x0, y0, r0, x1, y1, r1)

    turtle.speed(0)
    turtle.hideturtle()
    turtle.penup()

    turtle.goto(x0 * scale, y0 * scale - r0 * scale)
    turtle.pendown()
    turtle.circle(r0 * scale)  # draw first circle
    turtle.penup()

    turtle.goto(xa * scale, ya * scale)
    turtle.pendown()
    turtle.goto(xb * scale, yb * scale)  # draw line
    turtle.penup()

    turtle.goto(x1 * scale, y1 * scale - r1 * scale)
    turtle.pendown()
    turtle.circle(r1 * scale)  # draw second circle
    turtle.done()

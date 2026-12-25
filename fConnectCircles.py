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


def connectcircles(x0, y0, r0, x1, y1, r1, scale=20):
    """Uses turtle to draw the shortest possible line connecting two circles

    scale is the number of pixels per unit. The caller owns the event loop:
    call turtle.done() when all drawing is finished.
    """
    import turtle  # imported here so the geometry works without tkinter

    (xa, ya), (xb, yb) = connector_endpoints(x0, y0, r0, x1, y1, r1)

    # Remember the shared turtle's state so it can be put back afterwards
    position = turtle.position()
    heading = turtle.heading()
    speed = turtle.speed()
    visible = turtle.isvisible()
    pen_down = turtle.isdown()

    turtle.speed(0)
    turtle.hideturtle()
    turtle.penup()
    turtle.setheading(0)  # circle() only centres correctly when facing east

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
    turtle.penup()

    turtle.goto(position)
    turtle.setheading(heading)
    turtle.speed(speed)
    if visible:
        turtle.showturtle()
    if pen_down:
        turtle.pendown()


def main():
    """Draw a sample pair of circles and wait for the window to be closed"""
    import turtle

    connectcircles(0, 0, 1, 5, 3, 2)
    turtle.done()


if __name__ == "__main__":
    main()

import math
import sys
import types
import unittest


class _FakeTurtle(types.ModuleType):
    """Records the points passed to goto() instead of opening a window."""

    def __init__(self):
        super().__init__("turtle")
        self.points = []

    def speed(self, *args):
        pass

    def hideturtle(self):
        pass

    def penup(self):
        pass

    def pendown(self):
        pass

    def goto(self, x, y):
        self.points.append((x, y))

    def circle(self, radius):
        pass

    def done(self):
        pass


fake = _FakeTurtle()
real = sys.modules.get("turtle")
sys.modules["turtle"] = fake

import fConnectCircles  # noqa: E402

if real is not None:
    sys.modules["turtle"] = real
else:
    del sys.modules["turtle"]


def line_endpoints(x0, y0, r0, x1, y1, r1):
    """Run connectcircles() and return the drawn line endpoints in input units."""
    fake.points.clear()
    fConnectCircles.connectcircles(x0, y0, r0, x1, y1, r1)
    # goto() calls: circle 1 bottom, line start, line end, circle 2 bottom.
    p0 = fake.points[1]
    p1 = fake.points[2]
    return (p0[0] / 20, p0[1] / 20), (p1[0] / 20, p1[1] / 20)


class ConnectCirclesTests(unittest.TestCase):
    def assertPointAlmostEqual(self, a, b, places=6):
        self.assertAlmostEqual(a[0], b[0], places=places)
        self.assertAlmostEqual(a[1], b[1], places=places)

    def test_vertical_circles(self):
        start, end = line_endpoints(0, 0, 1, 0, 5, 1)
        self.assertPointAlmostEqual(start, (0, 1))
        self.assertPointAlmostEqual(end, (0, 4))

    def test_vertical_circles_first_above_second(self):
        start, end = line_endpoints(3, 0, 1, 3, -4, 1)
        self.assertPointAlmostEqual(start, (3, -1))
        self.assertPointAlmostEqual(end, (3, -3))

    def test_horizontal_circles(self):
        start, end = line_endpoints(0, 0, 1, 5, 0, 1)
        self.assertPointAlmostEqual(start, (1, 0))
        self.assertPointAlmostEqual(end, (4, 0))

    def test_argument_order_does_not_matter(self):
        start, end = line_endpoints(5, 0, 1, 0, 0, 1)
        self.assertPointAlmostEqual(start, (4, 0))
        self.assertPointAlmostEqual(end, (1, 0))

    def test_diagonal_circles_endpoints_are_on_both_circles(self):
        start, end = line_endpoints(0, 0, 1, 5, 3, 2)
        self.assertAlmostEqual(math.hypot(start[0] - 0, start[1] - 0), 1, places=6)
        self.assertAlmostEqual(math.hypot(end[0] - 5, end[1] - 3), 2, places=6)
        # Both endpoints lie on the line through the centres.
        self.assertAlmostEqual(start[1] * 5, start[0] * 3, places=6)
        self.assertAlmostEqual((end[1] - 3) * 5, (end[0] - 5) * 3, places=6)

    def test_concentric_circles_raise_value_error(self):
        with self.assertRaises(ValueError):
            fConnectCircles.connectcircles(1, 1, 2, 1, 1, 3)


if __name__ == "__main__":
    unittest.main()

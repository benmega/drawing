import contextlib
import math
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

import fConnectCircles
from fConnectCircles import connector_endpoints


@contextlib.contextmanager
def fake_turtle():
    pen = mock.MagicMock()
    with mock.patch.dict(sys.modules, {"turtle": pen}):
        yield pen


class ImportTest(unittest.TestCase):
    def test_imports_without_tkinter(self):
        code = ("import sys; sys.modules['tkinter'] = None; "
                "import fConnectCircles")
        subprocess.run([sys.executable, "-c", code], check=True,
                       cwd=Path(__file__).parent)


class FakePen:
    """Stands in for the turtle module and records where circles land"""

    def __init__(self, heading=0, speed=3, visible=True, down=True):
        self.pos, self.angle, self.rate = (7, 8), heading, speed
        self.visible, self.down = visible, down
        self.centres = []

    def state(self):
        return self.pos, self.angle, self.rate, self.visible, self.down

    def position(self):
        return self.pos

    def heading(self):
        return self.angle

    def setheading(self, angle):
        self.angle = angle

    def speed(self, rate=None):
        if rate is None:
            return self.rate
        self.rate = rate

    def isvisible(self):
        return self.visible

    def showturtle(self):
        self.visible = True

    def hideturtle(self):
        self.visible = False

    def isdown(self):
        return self.down

    def pendown(self):
        self.down = True

    def penup(self):
        self.down = False

    def goto(self, x, y=None):
        self.pos = x if y is None else (x, y)

    def circle(self, radius):
        # The centre is radius units to the left of the heading
        left = math.radians(self.angle + 90)
        self.centres.append((round(self.pos[0] + radius * math.cos(left), 6),
                             round(self.pos[1] + radius * math.sin(left), 6)))


class TurtleStateTest(unittest.TestCase):
    def test_rotated_turtle_draws_centred_and_is_restored(self):
        for kwargs in ({"heading": 90}, {"heading": 217, "speed": 0,
                                         "visible": False, "down": False}):
            pen = FakePen(**kwargs)
            before = pen.state()
            with mock.patch.dict(sys.modules, {"turtle": pen}):
                fConnectCircles.connectcircles(0, 0, 1, 5, 3, 2)
            self.assertEqual(pen.centres, [(0, 0), (100, 60)])
            self.assertEqual(pen.state(), before)


class ConnectorEndpointsTest(unittest.TestCase):
    def assertEnds(self, args, expected):
        ends = connector_endpoints(*args)
        for point, want in zip(ends, expected):
            for got, value in zip(point, want):
                self.assertAlmostEqual(got, value, places=6, msg=args)

    def test_horizontal(self):
        self.assertEnds((0, 0, 1, 5, 0, 1), ((1, 0), (4, 0)))

    def test_diagonal(self):
        self.assertEnds((0, 0, 1, 6, 8, 2), ((0.6, 0.8), (4.8, 6.4)))

    def test_swapped_order(self):
        self.assertEnds((6, 8, 2, 0, 0, 1), ((4.8, 6.4), (0.6, 0.8)))

    def test_vertical(self):
        self.assertEnds((0, 0, 1, 0, 5, 1), ((0, 1), (0, 4)))
        self.assertEnds((3, 0, 1, 3, -4, 1), ((3, -1), (3, -3)))

    def test_nearly_vertical(self):
        for x0 in (0.1 + 0.2, 0.3 + 1e-6, 0.3 - 1e-6):
            self.assertAlmostEqual(math.dist(
                connector_endpoints(x0, 5, 1, 0.3, -5, 1)[0], (x0, 4)), 0,
                places=5)
            self.assertAlmostEqual(math.dist(
                connector_endpoints(x0, 5, 1, 0.3, -5, 1)[1], (0.3, -4)), 0,
                places=5)

    def test_invalid_circles(self):
        for args in (
            (0, 0, 3, 2, 0, 3),  # overlapping
            (0, 0, 5, 1, 0, 1),  # nested
            (0, 0, 1, 2, 0, 1),  # touching
            (0, 0, 1, 0, 0, 1),  # concentric
            (0.1, 0.1, 0, 7.3, 4.1, 0),  # zero radius
            (0, 0, -1, 5, 0, 1),  # negative radius
        ):
            with self.subTest(args=args), self.assertRaises(ValueError):
                connector_endpoints(*args)


class ConnectCirclesTest(unittest.TestCase):
    def test_draws_the_computed_line(self):
        with fake_turtle() as pen:
            fConnectCircles.connectcircles(0, 0, 1, 0, 5, 1)
        pen.goto.assert_any_call(0, 20)
        pen.goto.assert_any_call(0, 80)

    def test_invalid_input_draws_nothing(self):
        with fake_turtle() as pen:
            with self.assertRaises(ValueError):
                fConnectCircles.connectcircles(0, 0, 3, 2, 0, 3)
        self.assertEqual(pen.mock_calls, [])

    def test_leaves_the_event_loop_to_the_caller(self):
        with fake_turtle() as pen:
            fConnectCircles.connectcircles(0, 0, 1, 5, 0, 1)
            fConnectCircles.connectcircles(0, 3, 1, 5, 3, 1)
        pen.done.assert_not_called()

    def test_scale(self):
        with fake_turtle() as pen:
            fConnectCircles.connectcircles(0, 0, 1, 5, 0, 1, scale=10)
        pen.goto.assert_any_call(40, 0)

    def test_main_runs_the_event_loop_once(self):
        with fake_turtle() as pen:
            fConnectCircles.main()
        pen.done.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()

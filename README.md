# Drawing

Fun Drawing with Turtle!

A tiny Python graphics toy built on the standard-library `turtle` module. It
currently contains a single function, `connectcircles()`, which opens a turtle
window, draws two circles, and draws the shortest straight line connecting them
(the segment along the line through the two centres, between the nearest points
of the circles).

## Features

- Draws two circles from their centre coordinates and radii.
- Draws the shortest connecting line between the two circles.
- Argument order does not matter: if the second circle is to the left of the
  first, the two are swapped internally.

## Requirements

- Python 3 (checked with Python 3.11.9).
- `tkinter`, which `turtle` needs to open a window. It ships with the
  python.org installers for Windows and macOS. On Debian/Ubuntu, install it
  with `sudo apt install python3-tk`.

There are no third-party packages. The code imports only `turtle` and `math`
from the standard library, so there is no `requirements.txt` or other manifest.
Because `import turtle` is at module level, importing `fConnectCircles` also
fails if `tkinter` is not installed.

## Setup

```sh
git clone https://github.com/benmega/drawing
cd drawing
```

No install step, environment variables or configuration files are needed.

## Usage

`fConnectCircles.py` has no command-line interface and no `__main__` block, so
running `python fConnectCircles.py` does nothing. Import the function and call
it. Run these from the repository root so the import resolves:

```sh
python -c "from fConnectCircles import connectcircles; connectcircles(0, 0, 1, 5, 3, 2)"
```

or from your own script:

```python
from fConnectCircles import connectcircles

connectcircles(0, 0, 1, 5, 3, 2)
```

The call opens a turtle window, draws immediately (the turtle is hidden and
the speed is set to 0, the fastest setting), and then blocks in `turtle.done()`
until you close the window.

### `connectcircles(x0, y0, r0, x1, y1, r1)`

| Argument | Meaning |
| --- | --- |
| `x0`, `y0` | Centre of the first circle |
| `r0` | Radius of the first circle |
| `x1`, `y1` | Centre of the second circle |
| `r1` | Radius of the second circle |

Values are in abstract units. Each unit is drawn as 20 pixels (the `scale`
variable inside `connectcircles()`), and the origin `(0, 0)` is the centre of
the turtle window, with y increasing upwards. Change `scale` in
`fConnectCircles.py` to zoom the drawing in or out.

Example: `connectcircles(0, 0, 1, 5, 0, 1)` draws a circle of radius 20 px at
the origin, a circle of radius 20 px centred at x = 100 px, and a horizontal
line from x = 20 px to x = 80 px between them.

## Project structure

```
drawing/
  fConnectCircles.py   the whole program: connectcircles() and its geometry
  README.md            this file
  .gitignore           standard Python ignore rules
```

## Known limitations

These follow from how the code is written:

- The two circles should be disjoint (not overlapping, touching or nested). For
  overlapping or nested circles the drawn line is not a meaningful connection,
  and for touching circles it has zero length.
- The two centres must have different x values. The code computes the slope
  `(y1 - y0) / (x1 - x0)`, so equal x values (a vertical arrangement) raise
  `ZeroDivisionError`.
- Centres whose x values are almost, but not exactly, equal (for example
  `0.1 + 0.2` and `0.3`) make the slope huge, and floating-point error then
  makes the result unreliable. Depending on the other arguments, the function
  draws a wrong line (for example one that ends at a circle's centre instead of
  its edge), draws a line that runs far off-screen, or raises
  `ValueError: math domain error`.
- The function ends with `turtle.done()`, which blocks until the window is
  closed. Calling `connectcircles()` again after the window has been closed
  raises `turtle.Terminator`; a further call after that opens a new window
  (with the window closed between calls, successive calls alternate between
  failing and working). Running it more than once per Python process is
  therefore awkward.
- It draws with the shared default `turtle` module state, not its own turtle.
  Each circle is started at the point directly below its centre, which only
  yields a correctly centred circle when the turtle is heading east (heading
  0, the default); if you rotate the turtle before calling it, the circles are
  drawn off-centre. The call also leaves the shared turtle hidden and at
  speed 0.
- The scale of 20 pixels per unit is hard-coded and is not a parameter.
- There are no tests.

"""Fixed numbers of DESIGN_V2 (e6cf88e).  Exact rationals and integers only; no formula of the integrand here."""

from fractions import Fraction as F

SIZE = (32, 14, 19)  # nodes in c, s = log(1/y), t = log z
ORDER = (12, 16, 20, 24, 28, 32)  # Gauss orders
MAX_LEAVES = 65535  # per point, unprocessed cells included
QUAD = F(1, 2**16)  # angular remainder of one point
RADIUS = F(1, 2**14)  # largest distance from the dyadic centre
LINE = F(-1, 128)  # a box passes only when its upper end is below this
DEPTH = 30
BOXES = 1048575
EPS = F(24702, 1000) * RADIUS + 3 * F(1, 512)
UNIT = 2**64  # all recorded real numbers are integers divided by UNIT
PI2 = F(98696044011, 10**10)  # > pi^2, checked in entry.py
# points outside the table, in the order of section 3.4: (group, y, z, c)
OFF = tuple(("axis", y, z, c) for y in ("5/16", "1") for z in (1, 6) for c in (-1, 1)) + (
    ("mid", "5/16", 6, 0),
    ("mid", "1/2", 3, 0),
    ("mid", "1", 1, 0),
    ("mid", "1", 6, 0),
)


class Undecided(Exception):
    """A limit was reached.  This is never evidence against the lemma."""


def need(ok, msg):
    if not ok:
        raise ValueError(msg)

"""Frozen numbers of design section 6, and the lock on the two production shapes."""
from fractions import Fraction as Fr

LEFT = Fr(7918096115, 10**12)
RIGHT = Fr(7918096116, 10**12)
TEST_LEFT, TEST_RIGHT = Fr(1, 200), Fr(1, 100)

PANELS, NODES, PREC = 128, 48, 192
TABLE_PREC = 384           # node and weight table only; rounded outward when used
BRACKET_BITS = 300         # nodes are bracketed on the grid 2^-300
ELLIPSE_BOUND = 128        # M of the design
TRUNC = Fr(1, 2**86)       # 8 M 4^-48, whole interval, each endpoint
HALF_WIDTH = Fr(1, 2**78)
SIGN_LINE = Fr(1, 2**70)

# second path
FIX_BITS, TAYLOR, DEPTH = 512, 64, 40
SECOND_HALF_WIDTH = Fr(1, 2**100)

# No shape in this window is evaluated without a Judge approval checked by gate.py.
LOCK = (Fr(78, 10**4), Fr(80, 10**4))
_open = False


def unlock():
    global _open
    _open = True


def guard(lam):
    if not 0 < lam < 1:
        raise ValueError("oblate shape expected")
    if LOCK[0] <= lam <= LOCK[1] and not _open:
        raise PermissionError("production window is locked: Judge approval required")

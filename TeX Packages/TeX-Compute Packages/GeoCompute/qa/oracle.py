"""Independent reference computations for the fastgeo QA cases (Phase 0).

Nothing in this module reads output of fastgeo.  Rational inputs are handled
with fractions.Fraction and square roots with decimal.Decimal (60 digits), so
the references are accurate far beyond the 16 digits of l3fp.  Final values
are returned as Python floats.
"""
from __future__ import annotations
from fractions import Fraction as F
from decimal import Decimal, getcontext
import math

getcontext().prec = 60


def D(x) -> Decimal:
    if isinstance(x, F):
        return Decimal(x.numerator) / Decimal(x.denominator)
    return Decimal(x)


def dsqrt(x) -> Decimal:
    return D(x).sqrt()


def fr(x) -> F:
    """Exact Fraction from an int, str or Fraction (floats are converted via repr)."""
    if isinstance(x, F):
        return x
    if isinstance(x, float):
        return F(repr(x))
    return F(x)


def flt(x) -> float:
    if isinstance(x, F):
        return float(D(x))
    return float(x)


# ---------------------------------------------------------------- triangles
def tri(A, B, C):
    """Return a dict of classical triangle quantities (floats) for A,B,C (exact inputs)."""
    A, B, C = [(fr(p[0]), fr(p[1])) for p in (A, B, C)]
    ax, ay = A; bx, by = B; cx, cy = C
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax**2 + ay**2) * (by - cy) + (bx**2 + by**2) * (cy - ay) + (cx**2 + cy**2) * (ay - by)) / d
    uy = ((ax**2 + ay**2) * (cx - bx) + (bx**2 + by**2) * (ax - cx) + (cx**2 + cy**2) * (bx - ax)) / d
    O = (ux, uy)
    area = abs((bx - ax) * (cy - ay) - (cx - ax) * (by - ay)) / 2
    a2 = (bx - cx) ** 2 + (by - cy) ** 2   # a^2 = |BC|^2
    b2 = (ax - cx) ** 2 + (ay - cy) ** 2
    c2 = (ax - bx) ** 2 + (ay - by) ** 2
    a, b, c = dsqrt(a2), dsqrt(b2), dsqrt(c2)
    s = (a + b + c) / 2
    R = a * b * c / (4 * D(area))
    r = D(area) / s
    H = (ax + bx + cx - 2 * ux, ay + by + cy - 2 * uy)
    G = ((ax + bx + cx) / 3, (ay + by + cy) / 3)

    def bary(w):
        w = [D(t) for t in w]
        S = sum(w)
        return (float((w[0] * D(ax) + w[1] * D(bx) + w[2] * D(cx)) / S),
                float((w[0] * D(ay) + w[1] * D(by) + w[2] * D(cy)) / S))
    out = dict(
        O=(flt(ux), flt(uy)), R=float(R), r=float(r), area=flt(area),
        H=(flt(H[0]), flt(H[1])), G=(flt(G[0]), flt(G[1])),
        I=bary([a, b, c]),
        K=bary([a2, b2, c2]),                       # symmedian point a^2:b^2:c^2
        Ge=bary([1 / (s - a), 1 / (s - b), 1 / (s - c)]),   # Gergonne
        Na=bary([s - a, s - b, s - c]),             # Nagel
        a=float(a), b=float(b), c=float(c), s=float(s),
    )
    # mixtilinear radius at A: rho_A = r / cos^2(A/2);  cos A = (b^2 + c^2 - a^2)/(2bc)
    cosA = (D(b2) + D(c2) - D(a2)) / (2 * b * c)
    cos2_half = (1 + cosA) / 2
    out["rho_A"] = float(r / cos2_half)
    return out


def line_through(P, Q):
    """Return (a,b,c) (Fractions) of the line a x + b y + c = 0 through P and Q."""
    (px, py), (qx, qy) = [(fr(p[0]), fr(p[1])) for p in (P, Q)]
    a = py - qy
    b = qx - px
    c = -(a * px + b * py)
    return a, b, c


def intersect(l1, l2):
    a1, b1, c1 = l1
    a2, b2, c2 = l2
    det = a1 * b2 - a2 * b1
    return ((b1 * c2 - b2 * c1) / det, (c1 * a2 - c2 * a1) / det)


def signed_dist(line, P):
    a, b, c = line
    return float((D(a) * D(fr(P[0])) + D(b) * D(fr(P[1])) + D(c)) / dsqrt(a * a + b * b))


def midpoint(P, Q):
    return ((fr(P[0]) + fr(Q[0])) / 2, (fr(P[1]) + fr(Q[1])) / 2)


def dist(P, Q) -> float:
    return float(dsqrt((fr(P[0]) - fr(Q[0])) ** 2 + (fr(P[1]) - fr(Q[1])) ** 2))


# ---------------------------------------------------------------- ellipse perimeter
PI50 = Decimal("3.14159265358979323846264338327950288419716939937510")


def ellipse_perimeter(a, b) -> float:
    """Exact perimeter of an ellipse (semi-axes a >= b) via the arithmetic-geometric mean."""
    a, b = D(a), D(b)
    if b > a:
        a, b = b, a
    an, bn = Decimal(1), b / a
    c = (1 - (b / a) ** 2).sqrt()
    total = Decimal(0)
    for n in range(60):
        total += Decimal(2) ** (n - 1) * c * c
        an, bn, c = (an + bn) / 2, (an * bn).sqrt(), (an - bn) / 2
    K = PI50 / (2 * an)
    return float(4 * a * K * (1 - total))


def ramanujan2_perimeter(a, b) -> float:
    a, b = D(a), D(b)
    h = ((a - b) / (a + b)) ** 2
    return float(PI50 * (a + b) * (1 + 3 * h / (10 + (4 - 3 * h).sqrt())))

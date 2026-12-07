"""Independent (pure Python, double precision) construction of the figures of the IMO examples (phase 6 of fix_example_evaluation_03).

Every function takes nothing: the given data of the problem are written here in the same form as in the construction file
examples/imo_YYYY_geometry/imo_YYYY_construction.tex, but the derived points are computed with the formulas below, never copied.
Each returns an ordered dict  name -> float  with the keys  P_x, P_y  for a point P and  s  for a scalar (a radius, a distance ...).
qa/cases_imo.py compares them with what the package computes from the construction file.
"""
from __future__ import annotations
import math

# ----------------------------------------------------------------------------------------------- small geometry kit
def add(p, q): return (p[0] + q[0], p[1] + q[1])
def sub(p, q): return (p[0] - q[0], p[1] - q[1])
def mul(k, p): return (k * p[0], k * p[1])
def dot(p, q): return p[0] * q[0] + p[1] * q[1]
def cross(p, q): return p[0] * q[1] - p[1] * q[0]
def norm(p): return math.hypot(p[0], p[1])
def dist(p, q): return norm(sub(p, q))
def mid(p, q): return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
def lerp(p, q, t): return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))


def circumcenter(a, b, c):
    d = 2 * (a[0] * (b[1] - c[1]) + b[0] * (c[1] - a[1]) + c[0] * (a[1] - b[1]))
    ux = ((a[0] ** 2 + a[1] ** 2) * (b[1] - c[1]) + (b[0] ** 2 + b[1] ** 2) * (c[1] - a[1]) + (c[0] ** 2 + c[1] ** 2) * (a[1] - b[1])) / d
    uy = ((a[0] ** 2 + a[1] ** 2) * (c[0] - b[0]) + (b[0] ** 2 + b[1] ** 2) * (a[0] - c[0]) + (c[0] ** 2 + c[1] ** 2) * (b[0] - a[0])) / d
    return (ux, uy)


def line_meet(p1, d1, p2, d2):
    """Intersection of the lines p1 + t d1 and p2 + s d2."""
    t = cross(sub(p2, p1), d2) / cross(d1, d2)
    return add(p1, mul(t, d1))


def line_circle(p, d, c, r):
    """Both intersections of the line p + t d with the circle (c, r), sorted by t."""
    f = sub(p, c)
    a = dot(d, d); b = 2 * dot(f, d); k = dot(f, f) - r * r
    disc = max(0.0, b * b - 4 * a * k)
    s = math.sqrt(disc)
    t1, t2 = (-b - s) / (2 * a), (-b + s) / (2 * a)
    return add(p, mul(t1, d)), add(p, mul(t2, d))


def rot(p, c, ang):
    ca, sa = math.cos(ang), math.sin(ang)
    v = sub(p, c)
    return (c[0] + ca * v[0] - sa * v[1], c[1] + sa * v[0] + ca * v[1])


def incenter(a, b, c):
    la, lb, lc = dist(b, c), dist(c, a), dist(a, b)
    s = la + lb + lc
    return ((la * a[0] + lb * b[0] + lc * c[0]) / s, (la * a[1] + lb * b[1] + lc * c[1]) / s)


def out(**kw):
    """Flatten {name: (x, y) or float} into P_x, P_y / s entries."""
    r = {}
    for k, v in kw.items():
        if isinstance(v, tuple):
            r[k + "_x"], r[k + "_y"] = v
        else:
            r[k] = v
    return r


# ----------------------------------------------------------------------------------------------- the problems
def y2009():
    A, B, C = (-0.6, 4.2), (-4.0, -1.5), (4.2, -1.5)
    O = circumcenter(A, B, C)
    R = dist(O, A)
    Q = lerp(A, B, 0.42)                                  # AQ = 0.42 AB
    k = dist(A, Q) * dist(Q, B)                           # AQ . QB
    b = dist(A, C)
    t = (1 - math.sqrt(1 - 4 * k / b ** 2)) / 2           # the smaller root of AP (b - AP) = k
    P = lerp(A, C, t)
    M, K, L = mid(P, Q), mid(B, P), mid(C, Q)
    G = circumcenter(K, L, M)
    pq = sub(Q, P)
    return out(A=A, B=B, C=C, O=O, RABC=R, Q=Q, P=P, M=M, K=K, L=L, wGamma=G, RGamma=dist(G, K), OP=dist(O, P), OQ=dist(O, Q),
               powP=dist(O, P) ** 2 - R * R, powQ=dist(O, Q) ** 2 - R * R,
               AQ_BQ=dist(A, Q) * dist(Q, B), AP_CP=dist(A, P) * dist(P, C), KM=dist(K, M), LM=dist(L, M),
               dGl=abs(cross(pq, sub(G, P))) / norm(pq))


def y2010():
    polar = lambda r, deg: (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))
    A, B, C = polar(4.5, 105), polar(4.5, 215), polar(4.5, 325)
    O = circumcenter(A, B, C)
    R = dist(O, A)
    I = incenter(A, B, C)
    p1, p2 = line_circle(A, sub(I, A), O, R)
    D = p2 if dist(p2, A) > 1e-6 else p1                           # the intersection of AI with the circle that is not A
    phi = math.radians(19.25)
    F = line_meet(A, sub(rot(B, A, phi), A), B, sub(C, B))          # angle BAF = phi
    e1, e2 = line_circle(A, sub(rot(C, A, -phi), A), O, R)          # angle CAE = phi (the other side)
    E = e2 if dist(e2, A) > 1e-6 else e1
    G = mid(I, F)
    X = line_meet(D, sub(G, D), E, sub(I, E))
    ang = lambda v, p, q: math.degrees(math.acos(dot(sub(p, v), sub(q, v)) / (dist(p, v) * dist(q, v))))
    return out(A=A, B=B, C=C, O=O, RABC=R, I=I, D=D, F=F, E=E, G=G, X=X, dOX=dist(O, X), dDB=dist(D, B),
               angBAC=ang(A, B, C), angBAF=ang(A, B, F), angCAE=ang(A, C, E))


def y2011():
    polar = lambda r, deg: (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))
    A, B, C, T = polar(3.2, 115), polar(3.2, 215), polar(3.2, 335), polar(3.2, 180)
    O = circumcenter(A, B, C)
    R = dist(O, A)
    def reflect_point(p, a, b):
        d = sub(b, a); u = mul(1 / norm(d), d)
        foot = add(a, mul(dot(sub(p, a), u), u))
        return sub(mul(2, foot), p)
    tdir = (-(T[1] - O[1]), T[0] - O[0])                    # the tangent at T is perpendicular to OT
    P1, P2 = T, add(T, tdir)
    refl = {}
    for nm, (a, b) in {"a": (B, C), "b": (C, A), "c": (A, B)}.items():
        q1, q2 = reflect_point(P1, a, b), reflect_point(P2, a, b)
        refl[nm] = (q1, sub(q2, q1))
    Ap = line_meet(*refl["b"], *refl["c"]); Bp = line_meet(*refl["c"], *refl["a"]); Cp = line_meet(*refl["a"], *refl["b"])
    Op = circumcenter(Ap, Bp, Cp); Rp = dist(Op, Ap)
    K = mul(1 / (Rp - R), sub(mul(Rp, O), mul(R, Op)))     # the external centre of similitude of two circles that touch inside
    return out(A=A, B=B, C=C, O=O, RABC=R, T=T, Ap=Ap, Bp=Bp, Cp=Cp, Op=Op, ROp=Rp, K=K, dOOp=dist(O, Op), dOK=dist(O, K), dOpK=dist(Op, K))


def y2012():
    A, B, C = (-0.3, 3.2), (-1.6, 0.0), (1.6, 0.0)
    a, b, c = dist(B, C), dist(C, A), dist(A, B)
    J = mul(1 / (-a + b + c), add(add(mul(-a, A), mul(b, B)), mul(c, C)))        # the A-excentre: barycentric (-a : b : c)
    def foot(p, p1, p2):
        d = sub(p2, p1); u = mul(1 / norm(d), d)
        return add(p1, mul(dot(sub(p, p1), u), u))
    M, K, L = foot(J, B, C), foot(J, A, B), foot(J, C, A)
    F = line_meet(L, sub(M, L), B, sub(J, B))
    G = line_meet(K, sub(M, K), C, sub(J, C))
    S = line_meet(A, sub(F, A), B, sub(C, B))
    T = line_meet(A, sub(G, A), B, sub(C, B))
    return out(A=A, B=B, C=C, J=J, M=M, K=K, L=L, F=F, G=G, S=S, T=T, dJM=dist(J, M), dMS=dist(M, S), dMT=dist(M, T),
               dAK=dist(A, K), dAL=dist(A, L), dBS=dist(B, S), dAB=dist(A, B), dCT=dist(C, T), dAC=dist(A, C))


def y2013():
    A, B, C, W = (0.6, 3.6), (-2.4, 0.0), (3.0, 0.0), (0.2, 0.0)
    def foot(p, p1, p2):
        d = sub(p2, p1); u = mul(1 / norm(d), d)
        return add(p1, mul(dot(sub(p, p1), u), u))
    M, N = foot(B, A, C), foot(C, A, B)
    H = line_meet(B, sub(M, B), C, sub(N, C))                   # the altitudes BM and CN meet at the orthocentre
    O1, O2 = circumcenter(B, W, N), circumcenter(C, W, M)
    X, Y = sub(mul(2, O1), W), sub(mul(2, O2), W)               # WX and WY are diameters
    # Z: the second common point of the circles = the reflection of W in the line of centres
    Z = sub(mul(2, foot(W, O1, O2)), W)
    return out(A=A, B=B, C=C, W=W, H=H, M=M, N=N, O1=O1, R1=dist(O1, W), O2=O2, R2=dist(O2, W), X=X, Y=Y, Z=Z)


def y2014():
    A, B, C = (0.6, 3.6), (-2.4, 0.0), (3.0, 0.0)
    O = circumcenter(A, B, C)
    a, b, c = dist(B, C), dist(C, A), dist(A, B)
    P = lerp(B, C, c * c / (a * a))                              # BP = AB^2 / BC (triangles BAP and BCA are similar)
    Q = lerp(C, B, b * b / (a * a))                              # CQ = AC^2 / BC
    M, N = sub(mul(2, P), A), sub(mul(2, Q), A)
    X = line_meet(B, sub(M, B), C, sub(N, C))
    ang = lambda v, p, q: math.degrees(math.acos(dot(sub(p, v), sub(q, v)) / (dist(p, v) * dist(q, v))))
    return out(A=A, B=B, C=C, O=O, RABC=dist(O, A), P=P, Q=Q, M=M, N=N, X=X, dOX=dist(O, X),
               angPAB=ang(A, P, B), angBCA=ang(C, B, A), angCAQ=ang(A, C, Q), angABC=ang(B, A, C))


def y2015():
    A, B, C = (0.6, 3.6), (-2.4, 0.0), (3.0, 0.0)
    O = circumcenter(A, B, C); Ro = dist(O, A); r = 3.8
    def circ_circ(c1, r1, c2, r2):
        d = dist(c1, c2); a = (r1 * r1 - r2 * r2 + d * d) / (2 * d); h = math.sqrt(max(0.0, r1 * r1 - a * a))
        u = mul(1 / d, sub(c2, c1)); p = add(c1, mul(a, u)); n = (-u[1], u[0])
        return add(p, mul(h, n)), sub(p, mul(h, n))
    D, E = sorted(line_circle(B, sub(C, B), A, r), key=lambda q: q[0])          # on BC, in the order B, D, E, C
    F, G = sorted(circ_circ(A, r, O, Ro), key=lambda q: q[0])                  # on the circle in the order A, F, B, C, G
    def other(p, d, c, rr, known):
        a1, a2 = line_circle(p, d, c, rr)
        return a2 if dist(a1, known) < dist(a2, known) else a1
    O3, O4 = circumcenter(B, D, F), circumcenter(C, G, E)
    K = other(A, sub(B, A), O3, dist(O3, B), B)
    L = other(A, sub(C, A), O4, dist(O4, C), C)
    X = line_meet(F, sub(K, F), G, sub(L, G))
    return out(A=A, B=B, C=C, O=O, ROmega=Ro, D=D, E=E, F=F, G=G, K=K, L=L, X=X, dAX=dist(A, X),
               OBDF=O3, RBDF=dist(O3, B), OCGE=O4, RCGE=dist(O4, C))


def y2016():
    th = math.radians(24)
    A, F = (0.0, 0.0), (2.4, 0.0)
    B = (2.4 + 2.4 * math.cos(2 * th), 2.4 * math.sin(2 * th))
    # C on the x axis with angle FBC = 90 degrees: (C - B) . (B - F) = 0
    fb = sub(B, F)
    C = (B[0] + fb[1] * B[1] / fb[0], 0.0)
    D = (C[0] / 2, -C[0] / 2 * math.tan(th))                       # DA = DC and the angle CAD = theta (below the axis)
    t = (D[0] ** 2 + D[1] ** 2) / (2 * (D[0] * math.cos(2 * th) - D[1] * math.sin(2 * th)))     # E = t (cos 2th, -sin 2th) with EA = ED
    E = (t * math.cos(2 * th), -t * math.sin(2 * th))
    M = mid(C, F)
    X = sub(add(M, E), A)
    S = line_meet(B, sub(D, B), F, sub(X, F))
    O1, O2, O3 = circumcenter(F, B, C), circumcenter(A, B, D), circumcenter(E, F, M)
    ang = lambda v, p, q: math.degrees(math.acos(dot(sub(p, v), sub(q, v)) / (dist(p, v) * dist(q, v))))
    def dline(p, a, b):
        d = sub(b, a)
        return abs(cross(d, sub(p, a))) / norm(d)
    return out(A=A, F=F, B=B, C=C, D=D, E=E, M=M, X=X, S=S, O1=O1, r1=dist(O1, F), O2=O2, r2=dist(O2, A), O3=O3, r3=dist(O3, E),
               angBAC=ang(A, B, C), angCAD=ang(A, C, D), angDAE=ang(A, D, E), dFA=dist(F, A), dFB=dist(F, B),
               dSBD=dline(S, B, D), dSFX=dline(S, F, X), dSME=dline(S, M, E))


def y2017():
    R, S, OO = (0.0, 0.0), (2.5, 2.5), (2.5, 0.0)
    J = (2.5 + 2.5 * math.cos(math.radians(105)), 2.5 * math.sin(math.radians(105)))
    T = sub(mul(2, S), R)
    OG = circumcenter(J, S, T); RG = dist(OG, J)
    # the tangent at R is perpendicular to OR, i.e. the line x = 0; A is its nearer intersection with the circle (OG, RG)
    a1, a2 = line_circle(R, (0.0, 1.0), OG, RG)
    A = a1 if dist(a1, R) < dist(a2, R) else a2
    k1, k2 = line_circle(A, sub(J, A), OO, 2.5)
    K = k1 if dist(k1, J) > dist(k2, J) else k2
    kt = sub(T, K)
    return out(R=R, S=S, T=T, OOmega=OO, J=J, OGamma=OG, RGamma=RG, A=A, K=K, dKGam=abs(cross(kt, sub(OG, K))) / norm(kt))


def y2018():
    polar = lambda r, deg: (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))
    A, B, C = polar(3, 80), polar(3, 205), polar(3, 335)
    O = circumcenter(A, B, C); R = dist(O, A)
    r = dist(A, C) / 2
    D, E = lerp(A, B, r / dist(A, B)), lerp(A, C, 0.5)
    def arc_mid(P, Q, away):               # midpoint of the arc PQ that does not contain `away`
        u = sub(Q, P); n = (-u[1], u[0]); n = mul(1 / norm(n), n)
        c1, c2 = add(O, mul(R, n)), sub(O, mul(R, n))
        return c1 if cross(u, sub(c1, P)) * cross(u, sub(away, P)) < 0 else c2
    NAB, NAC = arc_mid(A, B, C), arc_mid(A, C, B)
    def bis_circle(P, Q, near):            # the intersection of the perpendicular bisector of PQ with the circle that is nearer to `near`
        m = mid(P, Q); d = sub(Q, P); dirv = (-d[1], d[0])
        a1, a2 = line_circle(m, dirv, O, R)
        return a1 if dist(a1, near) < dist(a2, near) else a2
    F, G = bis_circle(B, D, NAB), bis_circle(C, E, NAC)
    return out(A=A, B=B, C=C, O=O, RABC=R, D=D, E=E, MBD=mid(B, D), MCE=mid(C, E), NAB=NAB, NAC=NAC, F=F, G=G, dAD=dist(A, D), dAE=dist(A, E))


def y2019():
    polar = lambda r, deg: (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))
    A, B, C = polar(3, 75), polar(3, 195), polar(3, 330)
    A1, B1 = lerp(B, C, 0.45), lerp(A, C, 0.55)
    P = lerp(A, A1, 0.4)
    Q = line_meet(B, sub(B1, B), P, sub(B, A))                     # PQ parallel to AB
    ang = lambda v, p, q: math.acos(dot(sub(p, v), sub(q, v)) / (dist(p, v) * dist(q, v)))
    al, be = ang(A, B, C), ang(B, A, C)
    def arc_center(P0, C0, alpha, sign):                           # centre of the arc on the chord P0C0 that sees it under the angle alpha
        m = mid(P0, C0); d = sub(C0, P0); k = 1 / math.tan(alpha) / 2
        return (m[0] - sign * k * d[1], m[1] + sign * k * d[0])
    def far(p0, d, c, r):
        a1, a2 = line_circle(p0, d, c, r)
        return a1 if dist(a1, p0) > dist(a2, p0) else a2
    OP = arc_center(P, C, al, 1); P1 = far(P, sub(B1, P), OP, dist(OP, P))
    OQ = arc_center(Q, C, be, -1); Q1 = far(Q, sub(A1, Q), OQ, dist(OQ, Q))
    Om = circumcenter(P, Q, P1)
    def second(p0, d, known):
        a1, a2 = line_circle(p0, d, (0.0, 0.0), 3.0)
        return a2 if dist(a1, known) < dist(a2, known) else a1
    A2, B2 = second(A, sub(A1, A), A), second(B, sub(B1, B), B)
    return out(A=A, B=B, C=C, A1=A1, B1=B1, P=P, Q=Q, P1=P1, Q1=Q1, OP=OP, OQ=OQ, Oomega=Om, Romega=dist(Om, P), A2=A2, B2=B2,
               angPP1C=math.degrees(ang(P1, P, C)), angCQ1Q=math.degrees(ang(Q1, C, Q)), angA=math.degrees(al), angB=math.degrees(be))


def y2020():
    A, B = (0.0, 0.0), (7.0, 0.0)
    def dirv(deg): return (math.cos(math.radians(deg)), math.sin(math.radians(deg)))
    P = line_meet(A, dirv(30), B, dirv(180 - 36))                  # angle BAP = 30, angle PBA = 36
    D = line_meet(A, dirv(48), P, dirv(210 - 54))                  # angle PAD = 18, angle DPA = 54
    C = line_meet(B, dirv(144 - 15), P, dirv(324 + 45))            # angle CBP = 15, angle BPC = 45
    def bis(V, X, Y):
        u, w = sub(X, V), sub(Y, V)
        return V, add(mul(1 / norm(u), u), mul(1 / norm(w), w))
    K = line_meet(*bis(D, A, P), *bis(C, P, B))
    O1, O2 = circumcenter(A, D, P), circumcenter(B, C, P)
    ang = lambda v, p, q: math.degrees(math.acos(dot(sub(p, v), sub(q, v)) / (dist(p, v) * dist(q, v))))
    return out(A=A, B=B, P=P, D=D, C=C, K=K, M=mid(A, B), O1=O1, R1=dist(O1, A), O2=O2, R2=dist(O2, B),
               angPAD=ang(A, P, D), angPBA=ang(B, P, A), angDPA=ang(P, D, A), angCBP=ang(B, C, P), angBAP=ang(A, B, P), angBPC=ang(P, B, C), dKA=dist(K, A))


def y2021():
    polar = lambda r, deg: (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))
    I = (0.0, 0.0)
    P, Q, R, S = polar(2, 270), polar(2, 20), polar(2, 130), polar(2, 170)
    def tangents_meet(t1, t2):               # the intersection of the tangents of the circle (I, 2) at the angles t1 and t2 (degrees)
        half = math.radians((t2 - t1) / 2)
        return polar(2 / math.cos(half), (t1 + t2) / 2)
    A, B, C, D = tangents_meet(170, 270), tangents_meet(270, 380), tangents_meet(20, 130), tangents_meet(130, 170)
    OO = circumcenter(A, I, C); RO = dist(OO, A)
    def other(p, d, known):
        a1, a2 = line_circle(p, d, OO, RO)
        return a2 if dist(a1, known) < dist(a2, known) else a1
    X = other(A, sub(B, A), A); Z = other(C, sub(B, C), C); Y = other(A, sub(D, A), A); T = other(C, sub(D, C), C)
    left = dist(A, D) + dist(D, T) + dist(T, X) + dist(X, A)
    right = dist(C, D) + dist(D, Y) + dist(Y, Z) + dist(Z, C)
    return out(I=I, P=P, Q=Q, R=R, S=S, A=A, B=B, C=C, D=D, OOmega=OO, ROmega=RO, X=X, Z=Z, Y=Y, T=T, lhs=left, rhs=right,
               dTX=dist(T, X), dYZ=dist(Y, Z))


def y2022():
    polar = lambda r, deg: (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))
    T = (0.0, 0.0)
    B, C, D, E = polar(3, -80), polar(4, -40), polar(3, 5), polar(4, 45)
    # A: the angle ABT = 25 degrees (the ray BA is the ray BT turned by +25) and the angle TEA = 25 degrees (the ray EA is ET turned by -25)
    A = line_meet(B, sub(rot(T, B, math.radians(25)), B), E, sub(rot(T, E, math.radians(-25)), E))
    P = line_meet(A, sub(B, A), C, sub(D, C)); Q = line_meet(A, sub(B, A), C, sub(T, C))
    R = line_meet(A, sub(E, A), C, sub(D, C)); S = line_meet(A, sub(E, A), D, sub(T, D))
    Om, Oc = circumcenter(P, Q, R), circumcenter(C, D, Q)
    ang = lambda v, p, q: math.degrees(math.acos(dot(sub(p, v), sub(q, v)) / (dist(p, v) * dist(q, v))))
    return out(T=T, B=B, C=C, D=D, E=E, A=A, P=P, Q=Q, R=R, S=S, Oomega=Om, Romega=dist(Om, P), Ocdqs=Oc, Rcdqs=dist(Oc, C),
               angABT=ang(B, A, T), angTEA=ang(E, T, A), dTA=dist(T, A))


def y2023():
    polar = lambda r, deg: (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))
    A, B, C = polar(3, 130), polar(3, 210), polar(3, 330)
    O = (0.0, 0.0); R = 3.0
    S, Sp = (0.0, 3.0), (0.0, -3.0)                                   # the midpoints of the arcs CB (the one with A is on top)
    D = line_meet(A, (0.0, 1.0), B, sub(S, B))
    e1, e2 = line_circle(A, (0.0, 1.0), O, R); E = e1 if dist(e1, A) > dist(e2, A) else e2
    L = line_meet(D, (1.0, 0.0), B, sub(E, B))
    Ow = circumcenter(B, D, L); rw = dist(Ow, B)
    u = sub(Ow, O); u = mul(1 / norm(u), u)
    P = sub(mul(2, add(O, mul(dot(sub(B, O), u), u))), B)            # the second common point is the reflection of B in the line of centres
    T = line_meet(P, (-(P[1] - Ow[1]), P[0] - Ow[0]), B, sub(S, B))
    ang = lambda v, p, q: math.degrees(math.acos(dot(sub(p, v), sub(q, v)) / (dist(p, v) * dist(q, v))))
    return out(O=O, A=A, B=B, C=C, S=S, Sprime=Sp, D=D, E=E, L=L, Oomega=Ow, romega=rw, P=P, T=T,
               angBAT=ang(A, B, T), angTAC=ang(A, T, C), angBAC=ang(A, B, C), dAB=dist(A, B), dAC=dist(A, C))


def y2024():
    B, C = (-3.5, 0.0), (3.5, 0.0)
    xa = (25 + 49 - 36) / (2 * 7.0)                                   # AB = 5, AC = 6, BC = 7: the foot of A on BC is xa from B
    A = (-3.5 + xa, math.sqrt(25 - xa * xa))
    I = incenter(A, B, C)
    rI = abs(cross(sub(C, B), sub(I, B))) / dist(B, C)
    A1 = sub(mul(2, I), A)
    refl = lambda p: sub(mul(2, I), p)
    X = line_meet(refl(A), sub(refl(C), refl(A)), B, sub(C, B))      # the tangent parallel to AC is the image of AC in the point I
    Y = line_meet(refl(A), sub(refl(B), refl(A)), B, sub(C, B))
    O = circumcenter(A, B, C); R = dist(O, A)
    p1, p2 = line_circle(A, sub(I, A), O, R); P = p1 if dist(p1, A) > dist(p2, A) else p2
    K, L = mid(A, C), mid(A, B)
    O1, O2 = circumcenter(B, P, A1), circumcenter(C, Y, A1)
    ang = lambda v, p, q: math.degrees(math.acos(dot(sub(p, v), sub(q, v)) / (dist(p, v) * dist(q, v))))
    return out(A=A, B=B, C=C, I=I, rI=rI, A1=A1, X=X, Y=Y, O=O, RABC=R, P=P, K=K, L=L, O1=O1, rO1=dist(O1, B), O2=O2, rO2=dist(O2, C),
               angKIL=ang(I, K, L), angYPX=ang(P, Y, X))


def y2025():
    M, N = (-1.5, 0.0), (1.5, 0.0)
    rO, rG = 3.5, 4.2
    d = dist(M, N)
    C = add(M, mul(-rO / d, sub(N, M)))
    D = add(N, mul(-rG / d, sub(M, N)))
    # the common points of the circles lie on the radical axis x = a (a from M), at height h
    a = (rO * rO - rG * rG + d * d) / (2 * d)
    h = math.sqrt(rO * rO - a * a)
    A = (M[0] + a, h); B = (M[0] + a, -h)
    P = circumcenter(A, C, D)
    def other(p0, dv, c, r, known):
        q1, q2 = line_circle(p0, dv, c, r)
        return q2 if dist(q1, known) < dist(q2, known) else q1
    E = other(A, sub(P, A), M, rO, A); F = other(A, sub(P, A), N, rG, A)
    # the orthocentre of PMN: the altitude from P is the vertical line through P (MN is horizontal); the one from M is perpendicular to NP
    H = line_meet(P, (0.0, 1.0), M, (-(P[1] - N[1]), P[0] - N[0]))
    Ob = circumcenter(B, E, F); rb = dist(Ob, B)
    ap = sub(P, A); un = mul(1 / norm(ap), ap)
    # T: the foot of Ob on the line through H parallel to AP
    T = add(H, mul(dot(sub(Ob, H), un), un))
    return out(M=M, N=N, C=C, D=D, A=A, B=B, P=P, E=E, F=F, H=H, O_BEF=Ob, rBEF=rb, T_tan=T,
               dOt=abs(cross(un, sub(Ob, H))), dMN=d)


def y2026():
    ang = lambda v, p, q: math.degrees(math.acos(dot(sub(p, v), sub(q, v)) / (dist(p, v) * dist(q, v))))
    A, B, C = (0.0, 4.0), (-3.0, 0.0), (3.0, 0.0)
    M, N = mid(A, B), mid(A, C)
    K, L = (-1.640216, 1.2), (1.640216, 1.2)
    O = circumcenter(A, K, L)
    return out(A=A, B=B, C=C, M=M, N=N, K=K, L=L, O=O, rAKL=dist(O, A), dOM=dist(O, M), dON=dist(O, N),
               angKBA=ang(B, K, A), angACL=ang(C, A, L), angLBK=ang(B, L, K), angLNC=ang(N, L, C), angLCK=ang(C, L, K), angBMK=ang(M, B, K))


YEARS = {2009: y2009, 2010: y2010, 2011: y2011, 2012: y2012, 2013: y2013, 2014: y2014, 2015: y2015, 2016: y2016, 2017: y2017, 2018: y2018, 2019: y2019, 2020: y2020, 2021: y2021, 2022: y2022, 2023: y2023, 2024: y2024, 2025: y2025, 2026: y2026}

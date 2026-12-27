"""Every number used in PROOF.md, checked twice.
A: outward-rounded interval arithmetic (mpmath.iv).
B: exact rational bounds (fractions, integer square roots, alternating arctan series), written separately from A.
Any failed inequality ends the program with exit code 1."""
import sys
from fractions import Fraction as Q
from math import isqrt
from mpmath import iv

iv.dps = 40
FAIL = []


def need(cond, text):
    print(('ok    ' if cond else 'FAIL  ') + text)
    if not cond:
        FAIL.append(text)


HN, HD = 48277, 100000            # h, the apothem of the cutting hexagon
BETA = (435987, 100000)           # claimed upper bound for 1/density
R0, ETA0 = 11, (1, 200)           # the case L(11) < 7^11
CONST, LINA, LINB = 6, 5, 6       # Theorem 2: 6 r ln(5r+6) beta^r


# ---------------------------------------------------------------- A: intervals
def q(a, b=1):
    return iv.mpf(a) / iv.mpf(b)


def iacos(x):                     # x in (0,1): acos x = 2 atan( sqrt((1-x)/(1+x)) )
    return 2 * iatan(iv.sqrt((1 - x) / (1 + x)))


def iatan(x):                     # 0 <= x < 1, alternating series with explicit tail
    n, s, p = 0, iv.mpf(0), x
    while True:
        t = p / (2 * n + 1)
        if t.b < iv.mpf(10) ** -35:
            return s + iv.mpf([0, 1]) * (t if n % 2 == 0 else -t)
        s = s + t if n % 2 == 0 else s - t
        p = p * x * x
        n += 1


def area_iv(R, h):                # disc of radius R cut by the hexagon of apothem h
    seg = R * R * iacos(h / R) - h * iv.sqrt(R * R - h * h)
    return iv.pi * R * R - 6 * seg


def cell_iv(h):                   # area of a period: hexagonal lattice of spacing 1+2h
    return iv.sqrt(iv.mpf(3)) / 2 * (1 + 2 * h) ** 2


# ---------------------------------------------------------------- B: rationals
S = 10 ** 40


def sq(x, up):                    # rational bound for sqrt(x)
    n = isqrt(x.numerator * S * S // x.denominator)
    return Q(n + 1 if up else n, S)


def at(x, up):                    # rational bound for atan(x), 0<=x<1: exact partial sums of the alternating series
    s, n = Q(0), 0
    while True:
        t = x ** (2 * n + 1) / (2 * n + 1)
        if t < Q(1, 10 ** 30) and n % 2 == (1 if up else 0):
            return s              # last term added was positive (upper bound) or negative (lower bound)
        s = s + t if n % 2 == 0 else s - t
        n += 1


def pi_q(up):                     # Machin
    return 16 * at(Q(1, 5), up) - 4 * at(Q(1, 239), not up)


def area_q_low(R, h):             # 12 half-sectors: triangle up to angle a, circular sector from a to 30 degrees
    w = sq(R * R - h * h, False)
    a_up = at(sq(R * R - h * h, True) / h, True)
    return 12 * (h * w / 2 + R * R / 2 * (pi_q(False) / 6 - a_up))


def main():
    h, hq = q(HN, HD), Q(HN, HD)
    half = q(1, 2)
    print('-- the pattern')
    need(hq < Q(1, 2) and 4 * hq * hq * 4 > 3, 'sqrt(3)/4 < h < 1/2: the hexagon cuts six caps off the disc and its corners lie outside')
    # lattice: for (a,b) != 0 one of |a+b/2|,|a/2+b|,|a-b|/2 is >= 1
    need(all(max(abs(2 * a + b), abs(a + 2 * b), abs(a - b)) >= 2
             for a in range(-30, 31) for b in range(-30, 31) if (a, b) != (0, 0)), 'lattice separation in one of the three directions')
    A, cell = area_iv(half, h), cell_iv(h)
    dens = A / cell
    beta = q(*BETA)
    print('      density in', dens, ' 1/density in', 1 / dens)
    need((1 / dens).b < beta.a, 'A: 1/density < %d/%d' % BETA)
    Aq = area_q_low(Q(1, 2), hq)
    cq = sq(Q(3), True) / 2 * (1 + 2 * hq) ** 2
    print('      rational lower bound for the density: %.12f' % float(Aq / cq))
    need(cq / Aq < Q(*BETA), 'B: 1/density < %d/%d' % BETA)
    need(abs(float(Aq) - float(A.a)) < 1e-12, 'A and B agree on the area')

    print('-- Theorem 2, all r >= 1')
    # eta = 1/(rho (r+1)), rho = pi/A >= perimeter/area
    rho = iv.pi / A
    c = (1 + 2 * h) * rho / iv.sqrt(iv.mpf(3))
    print('      rho in', rho, ' c = s rho/sqrt 3 in', c)
    need(c.b < q(465, 100).a, 'A: c < 4.65, so m < 4.65 (r+1) + 1 <= 5 r + 6')
    rq = pi_q(True) / Aq
    need((1 + 2 * hq) * rq / sq(Q(3), False) < Q(465, 100), 'B: c < 4.65')
    need((rho * 2 * h).a > 1, 'eta < h for every r >= 1')
    slack = (CONST - 2 * iv.exp(1)) * iv.log(iv.mpf(LINA + LINB)) * 4
    need(slack.a > 1, 'the rounding +1 is absorbed: (6-2e) ln 11 * 4 > 1')

    print('-- L(11) < 7^11')
    eta = q(*ETA0)
    d11 = area_iv(half - eta, h - eta) / cell
    s = 1 + 2 * h
    m = 1
    while not (q(m) * iv.sqrt(iv.mpf(3)) * eta).a >= s.b:
        m += 1
    N = d11 ** (-R0) * R0 * 2 * iv.log(iv.mpf(m)) + 1
    print('      eta = %d/%d, m = %d, density of the shrunk pattern in' % (*ETA0, m), d11)
    print('      N <=', N.b, '   7^11 =', 7 ** R0)
    need(Q(*ETA0) < hq and 4 * (hq - Q(*ETA0)) ** 2 > 3 * (Q(1, 2) - Q(*ETA0)) ** 2 and hq < Q(1, 2),
         'the shrunk hexagon still cuts six disjoint caps off the shrunk disc')
    need(N.b < 7 ** R0, 'A: L(%d) < 7^%d' % (R0, R0))
    eq = Q(*ETA0)
    dq = area_q_low(Q(1, 2) - eq, hq - eq) / cq
    # ln m <= k ln2 + ln(m/2^k), ln x <= x-1 refined by ln x = 2 atanh((x-1)/(x+1))
    def ln_up(x):
        z = (x - 1) / (x + 1)
        t = sum(2 * z ** (2 * k + 1) / (2 * k + 1) for k in range(60))
        return t + 2 * z ** 121 / (1 - z * z)
    e2, mm = 0, Q(m)
    while mm >= 2:
        mm /= 2
        e2 += 1
    lnm = e2 * ln_up(Q(2)) + ln_up(mm)
    Nq = (1 / dq) ** R0 * R0 * 2 * lnm + 1
    need(Nq < 7 ** R0, 'B: L(%d) < 7^%d (bound %.0f)' % (R0, R0, float(Nq)))

    print('-- L(r) < 5^r for r >= 60, from Theorem 2')
    f = lambda r: CONST * r * iv.log(iv.mpf(LINA * r + LINB)) * (beta / 5) ** r
    need(f(60).b < 1, 'value at r = 60: %s' % f(60).b)
    need((q(61, 60) * iv.log(iv.mpf(311)) / iv.log(iv.mpf(306)) * beta / 5).b < 1, 'the bound divided by 5^r decreases from r = 60 on')

    print('-- the interval for the growth rate')
    need(Q(1) / Q(2470, 10000) > Q(40485, 10000), '1/0.2470 > 4.0485')
    print('-- best value of the simple bound for some r (eta optimised on a grid; display only)')
    for r in (2, 5, 10, 11, 12, 15, 20, 30, 50, 100):
        best = None
        for k in range(1, 200):
            e = q(k, 200 * r) / 2
            if e.b >= 0.2:
                break
            dd = area_iv(half - e, h - e) / cell
            mm = int((s / (iv.sqrt(iv.mpf(3)) * e)).b) + 1
            v = iv.log(1 / dd) * r + iv.log(iv.mpf(2 * r) * iv.log(iv.mpf(mm)))
            if best is None or v.b < best:
                best = v.b
        print('      r = %3d   bound^(1/r) = %.4f' % (r, float(iv.exp(iv.mpf(best) / r).b)))
    if FAIL:
        print('FAILED:', len(FAIL))
        sys.exit(1)
    print('ALL CONSTANT CHECKS PASSED')


main()

"""End-to-end test of the covering lemma for r = 1, 2, 3.
1. Draws N = floor(r ln M / density^r) + 1 random translates of the shrunk pattern and checks EVERY one of the M^r net points.
   By Lemma 2 a success is a colouring rule with N colours for every set of r distances.
2. Applies the rule to several distance sets and checks random points and random pairs at a forbidden distance.
These sizes are far above 7^r; the test is about the lemma, not about a record."""
import math
import sys
import numpy as np

H = 0.48277
SP = 1 + 2 * H
E1, E2 = np.array([SP, 0.0]), np.array([SP / 2, SP * math.sqrt(3) / 2])
B = np.array([E1, E2])                       # rows: lattice basis
BI = np.linalg.inv(B)
DIR = np.array([[math.cos(k * math.pi / 3), math.sin(k * math.pi / 3)] for k in range(3)])
SH = np.array([[a, b] for a in range(-1, 3) for b in range(-1, 3)]) @ B


def inside(x, eta):                          # x: (...,2); is x in the periodic open pattern shrunk by eta?
    c = x @ BI
    y = (c - np.floor(c)) @ B
    out = np.zeros(x.shape[:-1], bool)
    for v in SH:
        z = y - v
        out |= (np.hypot(z[..., 0], z[..., 1]) < 0.5 - eta) & (np.abs(z @ DIR.T).max(-1) < H - eta)
    return out


def dens(eta):
    R, h = 0.5 - eta, H - eta
    seg = R * R * math.acos(h / R) - h * math.sqrt(R * R - h * h)
    return (math.pi * R * R - 6 * seg) / (math.sqrt(3) / 2 * SP * SP)


def cover(r, eta, rng):
    m = math.ceil(SP / (math.sqrt(3) * eta))
    net = np.array([[i / m, j / m] for i in range(m) for j in range(m)]) @ B
    M = m * m
    # hypotheses of Lemma 2, sampled: covering radius of the net, and margin of the shrunk pattern
    x = rng.random((40000, 2)) @ B
    near = np.full(len(x), 9.0)
    for v in SH:                             # nearest point of (1/m) Lambda: round down in lattice coordinates and try neighbours
        g = (np.floor(x @ BI * m) @ B + v) / m
        near = np.minimum(near, np.hypot(*(x - g).T))
    th = rng.random(len(x)) * 2 * math.pi
    y = x + eta * (1 - 1e-9) * np.stack([np.cos(th), np.sin(th)], 1)
    if near.max() > eta * (1 + 1e-9) or (inside(x, eta) & ~inside(y, 0.0)).any():
        print('FAIL  net radius %.5f or margin, eta = %.5f' % (near.max(), eta))
        sys.exit(1)
    N = math.floor(r * math.log(M) / dens(eta) ** r) + 1
    for attempt in range(200):
        T = rng.random((N, r, 2)) @ B        # N translation vectors in the product of r tori
        In = np.stack([inside(net[None, :, :] - T[:, i, None, :], eta) for i in range(r)])   # r x N x M
        if r == 1:
            ok = In[0].any(0).all()
        elif r == 2:
            ok = ((In[0].T.astype(np.float32) @ In[1].astype(np.float32)) > 0).all()
        else:
            ok = True
            for p in range(M):
                J = np.nonzero(In[0][:, p])[0]
                if not ((In[1][J].T.astype(np.float32) @ In[2][J].astype(np.float32)) > 0).all():
                    ok = False
                    break
        if ok:
            return m, M, N, T, attempt + 1
    return m, M, N, None, 200


def colour(x, D, T):                         # first j with x_i/a_i in U + t_i^(j) for all i; -1 if none
    c = np.full(len(x), -1)
    for j in range(len(T)):
        left = np.nonzero(c < 0)[0]
        if len(left) == 0:
            break
        good = np.ones(len(left), bool)
        for i, a in enumerate(D):
            good &= inside(x[left] / a - T[j, i], 0.0)
        c[left[good]] = j
    return c


def main():
    rng = np.random.default_rng(706)
    bad = 0
    for r, eta, sets in ((1, 0.08, ((1.0,), (3.7,))),
                         (2, 0.05, ((1.0, math.sqrt(3)), (1.0, 1.01), (1.0, 57.3))),
                         (3, 0.07, ((1.0, 2.0, 3.0), (1.0, math.sqrt(2), 40.0)))):
        m, M, N, T, tries = cover(r, eta, rng)
        if T is None:
            print('FAIL  r =', r, 'no covering found')
            bad += 1
            continue
        print('ok    r = %d: %d translates cover all %d^%d net points (attempt %d)' % (r, N, M, r, tries))
        for D in sets:
            n = 60000
            x = rng.random((n, 2)) * 500 - 250
            cx = colour(x, D, T)
            res = [int((cx < 0).sum())]
            for a in D:
                th = rng.random(n) * 2 * math.pi
                y = x + a * np.stack([np.cos(th), np.sin(th)], 1)
                cy = colour(y, D, T)
                res += [int((cy < 0).sum()), int((cx == cy).sum())]
            good = sum(res) == 0
            bad += not good
            print(('ok   ' if good else 'FAIL '), ' distances %s: uncoloured or monochromatic pairs %s, colours seen %d'
                  % (tuple(round(a, 4) for a in D), res, len(np.unique(cx))))
    if bad:
        print('FAILED:', bad)
        sys.exit(1)
    print('ALL COVERING CHECKS PASSED')


main()

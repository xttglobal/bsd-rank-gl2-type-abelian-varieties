#!/usr/bin/env python3
# Copyright (c) 2026 XTT. Released under Apache 2.0 license as described in the file LICENSE.
"""Exact finite checks for convolution and the conjugacy average.

All matrix entries are Gaussian integers with components bounded by 1.
Every operation and accumulated integer is exactly representable in binary64.
"""
from itertools import product

I = (1, 0, 0, 1)
i = (1j, 0, 0, -1j)
j = (0, 1, -1, 0)


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def scale(z, x):
    return tuple(z*a for a in x)


def adj(x):
    a, b, c, d = x
    return a.conjugate(), c.conjugate(), b.conjugate(), d.conjugate()


def tr(x):
    return x[0]+x[3]


def pair(x, y):
    return tr(mul(adj(x), y))


def group(cmplx):
    base = (I, i, j, mul(i, j))
    units = (1, -1, 1j, -1j) if cmplx else (1, -1)
    return tuple(scale(z, x) for x, z in product(base, units))


def check(cmplx):
    G = group(cmplx)
    n = len(G)
    basis = G[::2]
    factor = 4 if cmplx else 2
    table = {(x, y): factor*pair(x, y).real for x, y in product(G, repeat=2)}
    wrong_order = lost_imaginary = 0
    for A, B in product(basis, repeat=2):
        ab = mul(A, B)
        for k in G:
            val = sum(table[x, A]*table[mul(adj(x), k), B] for x in G)
            assert val == n*table[k, ab]
            wrong_order += val != n*table[k, mul(B, A)]
        # Sum over x once, then over the conjugates of the prime.
        corr = {s: sum(table[x, A]*table[mul(x, s), B] for x in G) for s in G}
        for p in G:
            total = sum(corr[mul(mul(l, p), adj(l))] for l in G)
            c = tr(p)
            T = pair(A, B)
            assert total == n*n*(2 if cmplx else 1)*(T*c.conjugate()).real
            lost_imaginary += total != n*n*(2 if cmplx else 1)*T.real*c.real
    assert wrong_order and bool(lost_imaginary) == cmplx
    print(n, "elements,", len(basis)**2*n, "tests of each identity,",
          wrong_order, "fail reversed products,", lost_imaginary, "fail real-only pairing")


if __name__ == "__main__":
    check(False)
    check(True)


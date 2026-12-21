#!/usr/bin/env python3
# Copyright (c) 2026 XTT. Released under Apache 2.0 license as described in the file LICENSE.
"""Exact check of the physical width schedule, including perturbations."""

from fractions import Fraction as F


def run(g, d, scale, sign):
    s = F(1, 100*g*d)
    U, T = 1000*(1+g)*d*d, 40*(1+g)*d
    W = scale*U*100/s
    last = [F(U)]*g
    last_h = [1+F(g, d)]*g
    for i in range(1, g+1):
        drift = sign*(-1)**i*s/10
        small, big = U*(1-4*i*s), W*(1+4*(g-i)*s)
        initial = [big]*(i-1) + [small]*(g-i+1)
        vertical = [x*(1+drift) if i != g else x for x in initial]
        a, G = big*(1+drift if i != g else 1), T*(1-drift)
        count = round((a-G)/(small-G))
        step = (a-G)/count
        vertical[i-1] = G+step
        assert abs(vertical[i-1]/small-1) <= s/10
        assert d*G/step < F(1, 20)
        c = (1+F(g-i, d))*(1+drift if i != g else 1)
        horizontal = [c]*g
        horizontal[i-1] = c*(1+F(1, 4*d))
        assert 1/G-1/a < 1/c-1/horizontal[i-1]
        assert count*vertical[i-1]*horizontal[i-1]/(a*c) <= 1+F(1, 2*d)
        for prior, new in zip(last+last_h, vertical+horizontal):
            assert 1 < prior/new < 1+F(2, d)
        vertical[i-1], horizontal[i-1] = a, c
        last, last_h = vertical, horizontal
    assert last == [W]*g and last_h == [1]*g


if __name__ == "__main__":
    tests = 0
    for degree in (1, 2, 3, 4, 5, 8, 13, 31):
        for pairs in (degree, 10*degree, 10**8):
            for ratio in (1, F(100001, 99991), 10**12):
                for direction in (-1, 1):
                    run(degree, pairs, ratio, direction)
                    tests += 1
    # Failure if the horizontal allowance is used before d is large.
    g, d = 6, 1
    assert (1+F(g-1, d))*(1+F(1, 4*d)) > 1+F(g, d)
    print(tests, "schedules passed, short horizontal allowance detected")

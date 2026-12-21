#!/usr/bin/env python3
# Copyright (c) 2026 XTT. Released under Apache 2.0 license as described in the file LICENSE.
"""Exact two-direction area sums for cyclic degree D and an active raw copy."""
from fractions import Fraction
from itertools import product
from math import gcd


def twice_area(a, b):
    return b*b - max(b-a, 0)**2


def area_sum(degree, step, lag, shared):
    # A common sign models the shared clipped response. On the second end
    # use a scaled copy, so any bias in the angle multiplier is visible.
    t = degree // gcd(degree, step)
    turns = 1 - 2*((lag//t) % 2)
    total = 0
    count = 0
    for raw, x, y, z in product(range(degree), (-1, 1), (-1, 1), (-1, 1)):
        a = 13 - 2*x - 3*z*(raw == 0)
        b = 17 - 4*(x if shared else y) - 5*turns*z*((raw+step*lag) % degree == 0)
        total += twice_area(a, b) + twice_area(b, a)
        count += 1
    return Fraction(degree**2 * total, 2*count)


def check():
    count = shared_bias = fake_return = 0
    for d in range(1, 11):
        for f in range(d):
            t = d // gcd(d, f)
            for lag in range(1, 2*d+1):
                value = area_sum(d, f, lag, False)
                product_term = d**2 * 13*17
                signed = d*15*(-1)**(lag//t)
                assert value == product_term + (signed if lag % t == 0 else 0)
                shared = area_sum(d, f, lag, True)
                assert shared - value == 8*d**2
                shared_bias += shared != value
                fake_return += product_term + signed != value
                count += 1
    print(f"{count} comparisons, {shared_bias} shared-layer errors, "
          f"{fake_return} unrestricted-lag errors")


if __name__ == "__main__":
    check()

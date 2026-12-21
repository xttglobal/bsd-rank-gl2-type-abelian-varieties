#!/usr/bin/env python3
# Copyright (c) 2026 XTT. Released under Apache 2.0 license as described in the file LICENSE.
"""Exact tests for the crossed phase labels in the rank comparison."""
from itertools import product

# A signed integer 1,2,3,4 stands for the signed quaternion basis 1,i,j,k.
TABLE = ((1,2,3,4), (2,-1,4,-3), (3,-4,-1,2), (4,3,-2,-1))
UNITS = (1,-1,2,-2,3,-3,4,-4)

def mul(x, y):
    return TABLE[abs(x)-1][abs(y)-1] * (1 if x*y > 0 else -1)

def normal(q, k, degree):
    wraps, r = divmod(k, degree)
    return (-q if wraps % 2 else q, r)

def times(x, y, degree):
    return normal(mul(x[0], y[0]), x[1]+y[1], degree)

def step(q, low, i, t, degree):
    high = (low-i) % degree
    sign = -1 if high+i >= degree else 1
    return sign * mul(q, t), high

def verify(degree):
    count = no_sign = reversed_order = 0
    for j, i, k, q, t, u in product(range(degree), range(degree),
                                      range(degree), (2,3), UNITS, (2,3)):
        q1, j1 = step(q, j, i, t, degree)
        q2, j2 = step(q1, j1, k, u, degree)
        expected = normal(q2, -j2, degree)
        x = normal(q, -j, degree)
        a, b = (t,i), (u,k)
        assert times(x, a, degree) == normal(q1, -j1, degree)
        assert times(x, times(a, b, degree), degree) == expected
        assert (-j2+j-i-k) % degree == 0
        count += 1
        no_sign += normal(mul(mul(q,t),u), -j2, degree) != expected
        reversed_order += times(x, times(b,a,degree), degree) != expected
    assert no_sign > 0 or degree == 1
    assert reversed_order > 0
    return count, no_sign, reversed_order

if __name__ == "__main__":
    print("paths, missing-sign failures, reversed-order failures")
    print(tuple(map(sum, zip(*(verify(d) for d in range(1,9))))))


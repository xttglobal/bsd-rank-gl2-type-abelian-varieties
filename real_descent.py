#!/usr/bin/env python3
# Copyright (c) 2026 XTT. Released under Apache 2.0 license as described in the file LICENSE.
"""Test the cyclic descent projector in Q[z]/(Phi_{2D})[T]/(T^D+1)."""

from math import gcd
from sympy import Poly, ZZ, cyclotomic_poly, symbols

z = symbols("z")


def check(d):
    phi = Poly(cyclotomic_poly(2 * d, z), z, domain=ZZ)
    # Test all primitive choices at once, by the minimal polynomial.
    c = [Poly(z**j + z**((-j) % (2*d)), z, domain=ZZ) % phi
         for j in range(d)]
    for k in range(d):
        signed = sum((1 if j <= k else -1) * c[j] * c[(k-j) % d]
                     for j in range(d))
        assert ((signed - d*c[k]) % phi).is_zero
    assert c[0].as_expr() == 2   # trace of e = D*c[0]/D
    # T=z^-1 a. Compare with the sum of the two projectors on a.
    for j in range(d):
        assert ((c[j]*Poly(z**((-j) % (2*d)), z, domain=ZZ)
                 - 1 - Poly(z**((-2*j) % (2*d)), z, domain=ZZ)) % phi).is_zero
    if d == 3:
        # Omitting the wrap sign changes the constant coefficient
        # of (D e)^2 - D(D e) from 0 to -4.
        unsigned = sum(c[j] * c[(-j) % d] for j in range(d))
        assert ((unsigned - d*c[0]) % phi).as_expr() == -4
    return sum(gcd(i, 2*d) == 1 for i in range(2*d))


if __name__ == "__main__":
    print(sum(check(d) for d in range(2, 17)), "primitive choices checked")
    print("D=3 unsigned control fails at the constant term by -4")

r"""R1 conventions check.

Fixes the three conventions used in R1_temporal_merging.md with one numeric
test value each, and a negative control for each (the value the *other*
convention would give).

Conventions
-----------
(a) natural logarithm:  D(s||t) = \sum_m s(m) \log( s(m)/t(m) )   [nats]
(b) TV(s,t) = \sup_A |s(A)-t(A)| = (1/2)\sum_m |s(m)-t(m)|
(c) direction: D(s||t) has the *first* argument as the averaging law.

Expected outcome (declared before running):
  D((1/2,1/2)||(1/4,3/4)) = (1/2) ln(4/3) = 0.14384103622589045 nats
  D((1/4,3/4)||(1/2,1/2)) = (3/4) ln 3 - ln 2 = 0.13081203594113694 nats
  TV = 1/4
  Pinsker TV^2 <= D/2 : 0.0625 <= 0.0719...
"""
from __future__ import annotations

import math
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")


def kl(s: list[float], t: list[float]) -> float:
    r"""D(s||t) = \sum_m s_m \log(s_m/t_m), natural log, +inf if s not << t."""
    out = 0.0
    for a, b in zip(s, t):
        if a == 0.0:
            continue
        if b == 0.0:
            return math.inf
        out += a * math.log(a / b)
    return out


def tv(s: list[float], t: list[float]) -> float:
    r"""TV(s,t) = \sup_A |s(A)-t(A)| = (1/2) \sum_m |s_m - t_m|."""
    return 0.5 * sum(abs(a - b) for a, b in zip(s, t))


def main() -> None:
    s = [0.5, 0.5]
    t = [0.25, 0.75]
    d_st = kl(s, t)
    d_ts = kl(t, s)
    v = tv(s, t)
    print("D(s||t) nats      =", repr(d_st), " expected", repr(0.5 * math.log(4 / 3)))
    print("D(t||s) nats      =", repr(d_ts), " expected", repr(0.75 * math.log(3) - math.log(2)))
    print("TV(s,t) sup_A     =", repr(v), " expected 0.25")
    print("Pinsker TV^2<=D/2 :", v * v, "<=", d_st / 2, "->", v * v <= d_st / 2)
    assert abs(d_st - 0.5 * math.log(4 / 3)) < 1e-15
    assert abs(d_ts - (0.75 * math.log(3) - math.log(2))) < 1e-15
    assert v == 0.25
    # negative controls: the other conventions give different numbers
    d_bits = d_st / math.log(2)
    v_l1 = 2 * v
    print("[neg. control] same D in bits   =", d_bits, "(differs from nats value:", abs(d_bits - d_st) > 1e-3, ")")
    print("[neg. control] L1 norm (2*TV)   =", v_l1, "(differs from TV:", v_l1 != v, ")")
    print("[neg. control] reversed KL differs from forward KL:", abs(d_st - d_ts) > 1e-3)
    # the L1 convention would violate the Pinsker constant used here
    print("[neg. control] (L1)^2 <= D/2 ?", v_l1**2 <= d_st / 2, "(expected False: constant 1/2 is for sup_A TV)")
    assert not (v_l1**2 <= d_st / 2)
    print("ALL CONVENTION CHECKS PASSED")


if __name__ == "__main__":
    main()

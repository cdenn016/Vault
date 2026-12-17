r"""R1 exact check of C1, C3, C4 on the Beta-Bernoulli testbed.

Model space M = (0,1) (Bernoulli parameter theta). Model laws
    s  = Beta(a, b),      s~ = Beta(a', b'),      a,b,a',b' positive integers.
Common kernel: records O_1, O_2, ... i.i.d. Bernoulli(theta) given theta.

All histories h_t in {0,1}^t, t <= T, are enumerated. Every quantity is an
element of the Q-vector space  Q + sum_p Q log p  (p prime), represented exactly
by the class LL below (Fraction constant + Fraction coefficient per prime).
An identity is declared verified only if the difference is the zero element,
i.e. the rational part is 0 and every prime coefficient is 0. (This is a
sufficient condition for equality of real numbers; no floating point is used
for the equalities.)

Quantities (k = number of ones in h_t):
  posterior          s_t  = Beta(a+k, b+t-k),  s~_t = Beta(a'+k, b'+t-k)
  predictive         p_{t+1}(1|h_t) = (a+k)/(a+b+t),  q_{t+1}(1|h_t) = (a'+k)/(a'+b'+t)
  D_t(h_t)           = KL( s_t || s~_t )
                     = log B(a'+k,b'+t-k) - log B(a+k,b+t-k)
                       + (a-a') psi(a+k) + (b-b') psi(b+t-k) + (a'-a+b'-b) psi(a+b+t)
                     with psi(n) = H_{n-1} - gamma; the gamma terms cancel.
  d_{t+1}(h_t)       = KL( Ber(p_{t+1}) || Ber(q_{t+1}) )
  R_t^{(T)}(h_t)     = KL( P(O_{t+1:T} | h_t) || Q(O_{t+1:T} | h_t) )

Targets (declared expected outcome: every identity holds exactly, 0 failures):
  [C1]  E_P[D_{t+1} | h_t] = D_t(h_t) - d_{t+1}(h_t)           for every h_t, t < T
  [C3]  sum_{t=1}^T E_P d_t = eps - E_P D_T = D(P_T || Q_T)
  [C4a] D_t(h_t) = R_t^{(T)}(h_t) + E_P[D_T | h_t]               for every h_t
  [C4b] E_P R_t^{(T)} = sum_{u=t+1}^T E_P d_u                    for every t
  [C4c] 0 <= R_t^{(T)} <= D_t                                     (sign via high-precision float)
  [C2]  P(max_{t<=T} D_t >= lam) <= eps/lam                       (grid of lam)
Negative controls (declared expected outcome: the check FAILS):
  [N1] C1 with the reversed one-step divergence KL(q||p)
  [N2] C1 with the expectation taken under Q instead of P
  [N3] C3 with eps replaced by the reversed model divergence D(s~||s)
"""
from __future__ import annotations

import itertools
import math
import os
import sys
import time
from fractions import Fraction

os.environ.setdefault("OMP_NUM_THREADS", "1")


def factorize(n: int) -> dict[int, int]:
    """Prime factorization of a positive integer by trial division."""
    assert n >= 1
    out: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


class LL:
    r"""Exact element c + \sum_p a_p \log p with c, a_p rational."""

    __slots__ = ("c", "logs")

    def __init__(self, c: Fraction | int = 0, logs: dict[int, Fraction] | None = None) -> None:
        self.c = Fraction(c)
        self.logs = {p: Fraction(v) for p, v in (logs or {}).items() if v != 0}

    @staticmethod
    def log(q: Fraction | int) -> "LL":
        q = Fraction(q)
        assert q > 0
        logs: dict[int, Fraction] = {}
        for p, e in factorize(q.numerator).items():
            logs[p] = logs.get(p, Fraction(0)) + e
        for p, e in factorize(q.denominator).items():
            logs[p] = logs.get(p, Fraction(0)) - e
        return LL(0, logs)

    def __add__(self, other: "LL") -> "LL":
        logs = dict(self.logs)
        for p, v in other.logs.items():
            logs[p] = logs.get(p, Fraction(0)) + v
        return LL(self.c + other.c, logs)

    def __neg__(self) -> "LL":
        return LL(-self.c, {p: -v for p, v in self.logs.items()})

    def __sub__(self, other: "LL") -> "LL":
        return self + (-other)

    def scale(self, r: Fraction | int) -> "LL":
        r = Fraction(r)
        return LL(self.c * r, {p: v * r for p, v in self.logs.items()})

    def is_zero(self) -> bool:
        return self.c == 0 and not self.logs

    def __float__(self) -> float:
        return float(self.c) + sum(float(v) * math.log(p) for p, v in self.logs.items())


def harmonic(n: int) -> Fraction:
    """H_n = sum_{j=1}^n 1/j, H_0 = 0."""
    return sum((Fraction(1, j) for j in range(1, n + 1)), Fraction(0))


def log_beta_int(a: int, b: int) -> LL:
    r"""\log B(a,b) = \log (a-1)! (b-1)! / (a+b-1)! for positive integers."""
    return LL.log(Fraction(math.factorial(a - 1) * math.factorial(b - 1), math.factorial(a + b - 1)))


def kl_beta_int(a: int, b: int, a2: int, b2: int) -> LL:
    r"""KL(Beta(a,b) || Beta(a2,b2)) exactly, positive integer parameters.

    = \log B(a2,b2) - \log B(a,b) + (a-a2)\psi(a) + (b-b2)\psi(b) + (a2-a+b2-b)\psi(a+b),
    \psi(n) = H_{n-1} - \gamma; the coefficients of \gamma sum to zero.
    """
    rational = (a - a2) * harmonic(a - 1) + (b - b2) * harmonic(b - 1) + (a2 - a + b2 - b) * harmonic(a + b - 1)
    return log_beta_int(a2, b2) - log_beta_int(a, b) + LL(rational)


def kl_bern(p: Fraction, q: Fraction) -> LL:
    r"""KL(Ber(p)||Ber(q)) = p\log(p/q) + (1-p)\log((1-p)/(1-q)), 0<p,q<1."""
    return LL.log(p / q).scale(p) + LL.log((1 - p) / (1 - q)).scale(1 - p)


def run(a: int, b: int, a2: int, b2: int, T: int) -> bool:
    degenerate = (a, b) == (a2, b2)  # identical laws: planted errors are invisible, controls not required
    print(f"--- s = Beta({a},{b}),  s~ = Beta({a2},{b2}),  horizon T = {T}, histories = {2**T}" + ("  [degenerate: s = s~]" if degenerate else ""))

    def pred(k: int, t: int, aa: int, bb: int) -> Fraction:
        return Fraction(aa + k, aa + bb + t)

    def prob_path(h: tuple[int, ...], aa: int, bb: int) -> Fraction:
        pr = Fraction(1)
        k = 0
        for t, o in enumerate(h):
            p1 = pred(k, t, aa, bb)
            pr *= p1 if o == 1 else 1 - p1
            k += o
        return pr

    def D(h: tuple[int, ...]) -> LL:
        k, t = sum(h), len(h)
        return kl_beta_int(a + k, b + t - k, a2 + k, b2 + t - k)

    def d_next(h: tuple[int, ...], reverse: bool = False) -> LL:
        k, t = sum(h), len(h)
        p1, q1 = pred(k, t, a, b), pred(k, t, a2, b2)
        return kl_bern(q1, p1) if reverse else kl_bern(p1, q1)

    eps = D(())
    eps_rev = kl_beta_int(a2, b2, a, b)
    print(f"eps = D(s||s~) = {float(eps):.15f}    D(s~||s) = {float(eps_rev):.15f}")

    ok = True
    # ---------------- C1 and negative controls N1, N2
    fails_c1 = fails_n1 = fails_n2 = n_c1 = 0
    for t in range(T):
        for h in itertools.product((0, 1), repeat=t):
            k = sum(h)
            p1, q1 = pred(k, t, a, b), pred(k, t, a2, b2)
            lhs = D(h + (1,)).scale(p1) + D(h + (0,)).scale(1 - p1)
            rhs = D(h) - d_next(h)
            n_c1 += 1
            if not (lhs - rhs).is_zero():
                fails_c1 += 1
            if (lhs - (D(h) - d_next(h, reverse=True))).is_zero():
                pass
            else:
                fails_n1 += 1
            lhs_q = D(h + (1,)).scale(q1) + D(h + (0,)).scale(1 - q1)
            if not (lhs_q - rhs).is_zero():
                fails_n2 += 1
    print(f"[C1] one-step identity E_P[D_(t+1)|h_t] = D_t - d_(t+1): {n_c1 - fails_c1}/{n_c1} exact  (expected all)")
    print(f"[N1] same with reversed KL(q||p) (planted error): {fails_n1}/{n_c1} mismatches (expected > 0)")
    print(f"[N2] same with E_Q instead of E_P (planted error): {fails_n2}/{n_c1} mismatches (expected > 0)")
    ok &= fails_c1 == 0 and (degenerate or (fails_n1 > 0 and fails_n2 > 0))

    # ---------------- C3
    Ed = []  # E_P d_t, t = 1..T
    for t in range(1, T + 1):
        acc = LL()
        for h in itertools.product((0, 1), repeat=t - 1):
            acc = acc + d_next(h).scale(prob_path(h, a, b))
        Ed.append(acc)
    EDT = LL()
    KLpath = LL()
    for h in itertools.product((0, 1), repeat=T):
        ph, qh = prob_path(h, a, b), prob_path(h, a2, b2)
        EDT = EDT + D(h).scale(ph)
        KLpath = KLpath + LL.log(ph / qh).scale(ph)
    total = LL()
    for x in Ed:
        total = total + x
    c3a = (total - (eps - EDT)).is_zero()
    c3b = (total - KLpath).is_zero()
    n3 = (total - (eps_rev - EDT)).is_zero()
    print(f"[C3] sum_t E_P d_t = eps - E_P D_T : {c3a}   value {float(total):.15f}  (eps - E_P D_T = {float(eps - EDT):.15f})")
    print(f"[C3] sum_t E_P d_t = D(P_T||Q_T)   : {c3b}   (note Eq. 14/15)")
    print(f"[N3] with eps replaced by D(s~||s) (planted error): identity holds? {n3} (expected False)")
    print("     E_P d_t for t=1..T :", " ".join(f"{float(x):.3e}" for x in Ed))
    ok &= c3a and c3b and (degenerate or not n3)

    # ---------------- C4 at finite horizon T
    fails_c4a = n_c4a = 0
    viol_sign = 0
    c4b_ok = True
    for t in range(T + 1):
        ER = LL()
        for h in itertools.product((0, 1), repeat=t):
            ph, qh = prob_path(h, a, b), prob_path(h, a2, b2)
            R = LL()
            EDT_h = LL()
            for f in itertools.product((0, 1), repeat=T - t):
                pf = prob_path(h + f, a, b) / ph
                qf = prob_path(h + f, a2, b2) / qh
                R = R + LL.log(pf / qf).scale(pf)
                EDT_h = EDT_h + D(h + f).scale(pf)
            n_c4a += 1
            if not (D(h) - R - EDT_h).is_zero():
                fails_c4a += 1
            rf, df = float(R), float(D(h))
            if rf < -1e-13 or rf > df + 1e-13:
                viol_sign += 1
            ER = ER + R.scale(ph)
        tail = LL()
        for x in Ed[t:]:
            tail = tail + x
        if not (ER - tail).is_zero():
            c4b_ok = False
    print(f"[C4a] D_t = R_t^(T) + E_P[D_T | h_t] : {n_c4a - fails_c4a}/{n_c4a} exact (expected all)")
    print(f"[C4b] E_P R_t^(T) = sum_(u>t) E_P d_u for every t : {c4b_ok}")
    print(f"[C4c] 0 <= R_t^(T) <= D_t violated on {viol_sign} histories (expected 0)")
    ok &= fails_c4a == 0 and c4b_ok and viol_sign == 0

    # ---------------- C2 (Ville) on the enumerated tree
    eps_f = float(eps)
    maxD = {}
    for h in itertools.product((0, 1), repeat=T):
        m = max(float(D(h[:t])) for t in range(T + 1))
        maxD[h] = m
    worst = 0.0
    for lam_mult in (1.0001, 1.05, 1.2, 1.5, 2.0, 3.0, 5.0, 10.0):
        lam = lam_mult * eps_f
        pr = sum(float(prob_path(h, a, b)) for h, m in maxD.items() if m >= lam)
        if eps_f == 0.0:
            continue
        worst = max(worst, pr / (eps_f / lam))
        print(f"[C2] lam = {lam_mult:>7.4f} eps : P(max_t D_t >= lam) = {pr:.6f} <= eps/lam = {eps_f/lam:.6f}  ratio {pr/(eps_f/lam):.4f}")
    print(f"[C2] largest ratio P/(eps/lam) on the grid: {worst:.4f} (expected <= 1)")
    ok &= worst <= 1.0 + 1e-12
    return ok


def main() -> None:
    t0 = time.time()
    all_ok = True
    all_ok &= run(1, 1, 2, 3, T=8)
    all_ok &= run(3, 1, 1, 4, T=7)
    all_ok &= run(1, 1, 1, 1, T=4)  # degenerate: identical laws, everything zero
    print(f"elapsed {time.time() - t0:.2f} s")
    print("OVERALL:", "ALL EXACT CHECKS PASSED, ALL NEGATIVE CONTROLS FAILED AS PLANTED" if all_ok else "SOMETHING UNEXPECTED")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()

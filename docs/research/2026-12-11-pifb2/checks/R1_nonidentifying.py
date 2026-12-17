r"""R1 check of C4: persistent posterior disagreement with vanishing predictive disagreement.

Part A. Finite model space with a non-identifying kernel.
  M = (A,B) in {0,1}^2,
  s  = Ber(1/2+a) x Ber(1/2+b),   s~ = Ber(1/2) x Ber(1/2),
  records O_t = A xor N_t, N_t i.i.d. Ber(eta), 0 < eta < 1/2  (B is never read).
  With d(u) = (1/2+u) log(1+2u) + (1/2-u) log(1-2u):
      eps = d(a) + d(b).
  Declared expected outcome:
    (i)   D_t(h) >= d(b) on every history, with D_t - d(b) = KL of the A-posteriors;
    (ii)  E_P D_T decreases to d(b) > 0  (posterior disagreement persists);
    (iii) sum_{t<=T} E_P d_t = eps - E_P D_T increases to d(a) (predictive budget is d(a) only);
    (iv)  E_P d_t -> 0 and the finite-horizon future divergence E_P R_t^{(T)} -> 0;
    (v)   Jensen-gap formula  D_t = E_{s_t}[log f] + log E_{s_t}[1/f],  f = ds/ds~,
          holds on every (t,k).
  Negative control [N1]: the Jensen-gap formula evaluated under s~_t instead of s_t
          (declared to FAIL).

Part B. A three-model example in which the predictive laws coincide exactly.
  M = {1,2,3}, s = (1/2,1/2,0), s~ = (1/3,1/3,1/3);
  m=1: all records 0; m=2: all records 1; m=3: a fair coin decides once between
  "all 0" and "all 1".
  Declared expected outcome: P = Q on histories, d_t = 0 for all t, D_t = log(3/2) for all t,
  and the corrected Jensen-gap formula with the term -log s~_t(f>0) reproduces log(3/2).
"""
from __future__ import annotations

import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")


def dfun(u: float) -> float:
    r"""d(u) = KL(Ber(1/2+u) || Ber(1/2))."""
    return (0.5 + u) * math.log(1 + 2 * u) + (0.5 - u) * math.log(1 - 2 * u)


def kl(s: list[float], t: list[float]) -> float:
    out = 0.0
    for x, y in zip(s, t):
        if x > 0:
            if y <= 0:
                return math.inf
            out += x * math.log(x / y)
    return out


def part_a(a: float = 0.2, b: float = 0.3, eta: float = 0.2, T: int = 400) -> bool:
    print(f"=== Part A: two-bit model, a={a}, b={b}, eta={eta}, horizon T={T}")
    eps = dfun(a) + dfun(b)
    print(f"eps = d(a)+d(b) = {eps:.12f};  d(a) = {dfun(a):.12f};  d(b) = {dfun(b):.12f}")
    states = [(A, B) for A in (0, 1) for B in (0, 1)]
    s = {(A, B): (0.5 + a if A else 0.5 - a) * (0.5 + b if B else 0.5 - b) for A, B in states}
    st = {m: 0.25 for m in states}
    f = {m: s[m] / st[m] for m in states}

    def lik(A: int, k: int, t: int) -> float:
        # likelihood of a specific history with k ones among t records given A
        p1 = 1 - eta if A == 1 else eta
        return p1**k * (1 - p1) ** (t - k)

    def post(k: int, t: int, prior: dict) -> dict:
        w = {m: prior[m] * lik(m[0], k, t) for m in states}
        z = sum(w.values())
        return {m: w[m] / z for m in states}

    def pred1(po: dict) -> float:
        return sum(po[m] * ((1 - eta) if m[0] == 1 else eta) for m in states)

    ok = True
    min_excess = math.inf
    max_jensen_err = 0.0
    max_neg_err = 0.0
    ED, Ed, cum = [], [], []
    # P-probability of (t,k): binom(t,k) * sum_m s(m) lik
    logbin = [[0.0] * (t + 1) for t in range(T + 2)]
    for t in range(T + 2):
        for k in range(t + 1):
            logbin[t][k] = math.lgamma(t + 1) - math.lgamma(k + 1) - math.lgamma(t - k + 1)
    acc = 0.0
    for t in range(T + 1):
        e_D = 0.0
        e_d = 0.0
        for k in range(t + 1):
            pk = math.exp(logbin[t][k]) * sum(s[m] * lik(m[0], k, t) for m in states)
            po, pot = post(k, t, s), post(k, t, st)
            D = kl([po[m] for m in states], [pot[m] for m in states])
            min_excess = min(min_excess, D - dfun(b))
            # (i): D - d(b) equals KL between A-posteriors
            pa = [po[(0, 0)] + po[(0, 1)], po[(1, 0)] + po[(1, 1)]]
            pat = [pot[(0, 0)] + pot[(0, 1)], pot[(1, 0)] + pot[(1, 1)]]
            ok &= abs((D - dfun(b)) - kl(pa, pat)) < 1e-12
            # (v): Jensen-gap formula
            jg = sum(po[m] * math.log(f[m]) for m in states) + math.log(sum(po[m] / f[m] for m in states))
            max_jensen_err = max(max_jensen_err, abs(jg - D))
            jg_wrong = sum(pot[m] * math.log(f[m]) for m in states) + math.log(sum(pot[m] / f[m] for m in states))
            max_neg_err = max(max_neg_err, abs(jg_wrong - D))
            p1, q1 = pred1(po), pred1(pot)
            d = kl([p1, 1 - p1], [q1, 1 - q1])
            e_D += pk * D
            e_d += pk * d
        ED.append(e_D)
        Ed.append(e_d)  # this is E_P d_{t+1}
        acc += e_d
        cum.append(acc)  # sum_{u=1}^{t+1} E_P d_u
    print(f"(i)   min over all (t,k) of D_t - d(b) = {min_excess:.3e} (expected >= 0)")
    ok &= min_excess >= -1e-13
    for t in (0, 1, 5, 20, 100, T):
        print(f"      t={t:4d}: E_P D_t = {ED[t]:.12f}   E_P D_t - d(b) = {ED[t]-dfun(b):.3e}   E_P d_(t+1) = {Ed[t]:.3e}")
    mono = all(ED[t + 1] <= ED[t] + 1e-14 for t in range(T))
    print(f"(ii)  E_P D_t nonincreasing: {mono};  E_P D_T - d(b) = {ED[T]-dfun(b):.3e} (expected -> 0+),  d(b) = {dfun(b):.6f} > 0")
    ok &= mono and 0 <= ED[T] - dfun(b) < 1e-6
    # (iii) sum_{u<=t} E d_u = eps - E D_t
    err3 = max(abs(cum[t - 1] - (eps - ED[t])) for t in range(1, T + 1))
    print(f"(iii) max_t |sum_(u<=t) E_P d_u - (eps - E_P D_t)| = {err3:.3e};  sum_(u<=T) E_P d_u = {cum[T-1]:.12f} -> d(a) = {dfun(a):.12f}")
    ok &= err3 < 1e-11 and abs(cum[T - 1] - dfun(a)) < 1e-6
    # (iv) tail = E_P R_t at horizon T
    for t in (0, 5, 20, 100):
        print(f"(iv)  E_P R_{t}^(T) = sum_(u>{t}) E_P d_u = {cum[T-1] - (cum[t-1] if t else 0.0):.3e}")
    print(f"(v)   Jensen-gap formula max error over all (t,k): {max_jensen_err:.3e} (expected ~1e-15)")
    print(f"[N1]  same formula under s~_t (planted error): max error {max_neg_err:.3e} (expected clearly nonzero)")
    ok &= max_jensen_err < 1e-12 and max_neg_err > 1e-3
    return ok


def part_b() -> bool:
    print("=== Part B: three models with identical predictive laws")
    s = [0.5, 0.5, 0.0]
    st = [1 / 3, 1 / 3, 1 / 3]
    eps = kl(s, st)
    print(f"eps = D(s||s~) = {eps:.12f}, log(3/2) = {math.log(1.5):.12f};  D(s~||s) = {kl(st, s)}")
    ok = abs(eps - math.log(1.5)) < 1e-15
    # histories: at t>=1 only 'all zeros' (z) or 'all ones' (o) have positive probability
    # likelihood of 'all zeros' through time t>=1: m=1 -> 1, m=2 -> 0, m=3 -> 1/2
    for t in (0, 1, 2, 10):
        if t == 0:
            hist = {"empty": [1.0, 1.0, 1.0]}
        else:
            hist = {"all0": [1.0, 0.0, 0.5], "all1": [0.0, 1.0, 0.5]}
        for name, L in hist.items():
            ph = sum(a * l for a, l in zip(s, L))
            qh = sum(a * l for a, l in zip(st, L))
            po = [a * l / ph for a, l in zip(s, L)]
            pot = [a * l / qh for a, l in zip(st, L)]
            D = kl(po, pot)
            # next-record predictive: P(next = 1 | h)
            nxt = {"empty": [0.0, 1.0, 0.5], "all0": [0.0, 0.0, 0.0], "all1": [1.0, 1.0, 1.0]}[name]
            p1 = sum(x * y for x, y in zip(po, nxt))
            q1 = sum(x * y for x, y in zip(pot, nxt))
            # corrected Jensen gap: f = s/s~ = (3/2,3/2,0); E_{s_t} log f + log E_{s_t}[1/f] - log s~_t(f>0)
            f = [1.5, 1.5, 0.0]
            jg = sum(x * math.log(fx) for x, fx in zip(po, f) if x > 0) + math.log(sum(x / fx for x, fx in zip(po, f) if x > 0))
            corr = -math.log(sum(y for y, fx in zip(pot, f) if fx > 0))
            print(f"  t={t:2d} {name:5s}: P(h)={ph:.4f} Q(h)={qh:.4f}  s_t={['%.3f'%x for x in po]} s~_t={['%.3f'%x for x in pot]}"
                  f"  D_t={D:.12f}  p(1)={p1:.3f} q(1)={q1:.3f}  JensenGap={jg:.3e} + corr={corr:.12f}")
            ok &= abs(ph - qh) < 1e-15 and abs(D - math.log(1.5)) < 1e-12 and abs(p1 - q1) < 1e-15 and abs(jg + corr - D) < 1e-12
    print("  -> P = Q on every history, d_t = 0, yet D_t = log(3/2) for every t.")
    return ok


def main() -> None:
    res = [part_a(), part_b()]
    print("PART RESULTS (A,B):", res)
    print("OVERALL:", "ALL CHECKS BEHAVED AS DECLARED" if all(res) else "SOMETHING UNEXPECTED")
    sys.exit(0 if all(res) else 1)


if __name__ == "__main__":
    main()

r"""R1 check of C5 (direction) and C6 (failure without absolute continuity).

Records are i.i.d. Bernoulli(theta) given the model theta. Histories enter only
through (t,k), k = number of ones, so expectations are exact binomial sums.

Part A (C5). s = delta_{th0},  s~ = (1/2) delta_{th0} + (1/2) delta_{th1}.
  D(s||s~) = log 2 < infinity,  D(s~||s) = infinity  (s~ is not << s).
  Declared expected outcome:
   under P: sum_{t<=T} E_P d_t increases to log 2 (budget eps), E_P D_T -> 0;
   under Q: E_Q TV(p_t,q_t)^2 -> (1/2)(th0-th1)^2 > 0, so sum_t E_Q TV^2 grows linearly;
            conditional on m = th1 (Q-prob 1/2) the one-step TV tends to |th0-th1|
            and TV of the conditional laws of the whole future tends to 1;
            E_Q D_t grows linearly (no Q-supermartingale).
Part B (C5). Mutually absolutely continuous variant:
  s = (1-x, x), s~ = (1/2,1/2) on {th0, th1}, x small.
  Declared expected outcome:
   E_P D_t nonincreasing (C1);  E_Q D~_t nonincreasing where D~_t = D(s~_t||s_t) (C1 with roles exchanged);
   E_Q D_t is NOT nonincreasing (forward KL is not a Q-supermartingale): max_t E_Q D_t > D_0.
Part C (C6). s = delta_{1/2+a}, s~ = delta_{1/2-a}: D(s||s~) = infinity.
  Declared expected outcome:
   posteriors stay point masses, D_t = infinity, d_t = 2a log((1/2+a)/(1/2-a)) for every t,
   D(P_T||Q_T) = T * 2a log((1/2+a)/(1/2-a))  (note Eq. 16),
   TV(P_T,Q_T) -> 1 and TV of conditional future laws = 1 for all t.
  Negative control [N1]: the retained-model budget "sum_{t<=T} E_P d_t <= eps_fake"
   with a planted finite eps_fake = 1 nat is violated for T large (declared to FAIL).
"""
from __future__ import annotations

import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")


def kl2(p: float, q: float) -> float:
    r"""KL(Ber(p)||Ber(q)) with the 0 log 0 = 0 convention."""
    out = 0.0
    if p > 0:
        out += math.inf if q <= 0 else p * math.log(p / q)
    if p < 1:
        out += math.inf if q >= 1 else (1 - p) * math.log((1 - p) / (1 - q))
    return out


def binom_pmf(t: int, th: float) -> list[float]:
    return [math.exp(math.lgamma(t + 1) - math.lgamma(k + 1) - math.lgamma(t - k + 1) + k * math.log(th) + (t - k) * math.log(1 - th)) for k in range(t + 1)]


def two_point(th0: float, th1: float, w: list[float], wt: list[float], T: int):
    """Return per-t expectations for model laws w, wt on {th0, th1}."""
    out = []
    for t in range(T + 1):
        b0, b1 = binom_pmf(t, th0), binom_pmf(t, th1)
        EP_d = EQ_tv2 = EP_tv2 = EP_D = EQ_D = EQ_Drev = 0.0
        EQ_tv_given1 = 0.0
        for k in range(t + 1):
            l0 = th0**k * (1 - th0) ** (t - k)
            l1 = th1**k * (1 - th1) ** (t - k)
            pk = w[0] * b0[k] + w[1] * b1[k]
            qk = wt[0] * b0[k] + wt[1] * b1[k]
            zs = w[0] * l0 + w[1] * l1
            zt = wt[0] * l0 + wt[1] * l1
            s0, s1 = w[0] * l0 / zs, w[1] * l1 / zs
            t0, t1 = wt[0] * l0 / zt, wt[1] * l1 / zt
            p1 = s0 * th0 + s1 * th1
            q1 = t0 * th0 + t1 * th1
            tvv = abs(p1 - q1)
            d = kl2(p1, q1)
            D = (s0 * math.log(s0 / t0) if s0 > 0 else 0.0) + (s1 * math.log(s1 / t1) if s1 > 0 else 0.0)
            if s0 > 0 and s1 > 0:
                Drev = t0 * math.log(t0 / s0) + t1 * math.log(t1 / s1)
            else:
                Drev = math.inf
            EP_d += pk * d
            EP_tv2 += pk * tvv**2
            EQ_tv2 += qk * tvv**2
            EP_D += pk * D
            EQ_D += qk * D
            EQ_Drev += qk * Drev if qk > 0 else 0.0
            EQ_tv_given1 += b1[k] * tvv
        out.append(dict(EP_d=EP_d, EP_tv2=EP_tv2, EQ_tv2=EQ_tv2, EP_D=EP_D, EQ_D=EQ_D, EQ_Drev=EQ_Drev, EQ_tv_given1=EQ_tv_given1))
    return out


def part_a(th0: float = 0.5, th1: float = 0.8, T: int = 300) -> bool:
    print(f"=== Part A: s = delta_{th0}, s~ = (1/2)delta_{th0} + (1/2)delta_{th1}, T = {T}")
    res = two_point(th0, th1, [1.0, 0.0], [0.5, 0.5], T)
    eps = math.log(2)
    cumP = cumQ = cumPtv = 0.0
    rows = {}
    for t in range(T):
        cumP += res[t]["EP_d"]        # E_P d_{t+1}
        cumPtv += res[t]["EP_tv2"]
        cumQ += res[t]["EQ_tv2"]
        rows[t + 1] = (cumP, cumPtv, cumQ)
    for t in (1, 10, 50, 100, 300):
        cP, cPtv, cQ = rows[t]
        print(f"  T={t:4d}: sum E_P d_t = {cP:.9f} (eps = log 2 = {eps:.9f});  sum E_P TV^2 = {cPtv:.6f} (<= eps/2 = {eps/2:.6f});"
              f"  sum E_Q TV^2 = {cQ:.4f};  E_P D_T = {res[t]['EP_D']:.3e};  E_Q D_T = {res[t]['EQ_D']:.4f}")
    lim = 0.5 * (th0 - th1) ** 2
    print(f"  E_Q TV(p_T,q_T)^2 at T={T}: {res[T]['EQ_tv2']:.6f}  -> (1/2)(th0-th1)^2 = {lim:.6f}")
    print(f"  E[TV(p_T,q_T) | m = th1] at T={T}: {res[T]['EQ_tv_given1']:.6f} -> |th0-th1| = {abs(th0-th1):.6f}")
    slope_Q = (rows[300][2] - rows[100][2]) / 200
    slope_D = (res[300]["EQ_D"] - res[100]["EQ_D"]) / 200
    print(f"  slope of sum E_Q TV^2 in T (100..300): {slope_Q:.6f} (expected ~ {lim:.6f});  slope of E_Q D_T: {slope_D:.6f}"
          f" (expected ~ (1/2) KL(Ber th1||Ber th0) = {0.5*kl2(th1, th0):.6f})")
    # whole-future TV on {m = th1}: P^{h} = Ber(th0)^inf, Q^{h} = w Ber(th0)^inf + (1-w) Ber(th1)^inf, mutually singular components
    # => TV = 1 - w_t, w_t = s~_t(th0). Report E[1-w_T | m=th1].
    b1 = binom_pmf(T, th1)
    e = 0.0
    for k in range(T + 1):
        l0 = th0**k * (1 - th0) ** (T - k)
        l1 = th1**k * (1 - th1) ** (T - k)
        e += b1[k] * (0.5 * l1) / (0.5 * l0 + 0.5 * l1)
    print(f"  E[TV(future laws) | m = th1] at T={T}: {e:.9f} (expected -> 1)")
    ok = (abs(rows[300][0] - eps) < 1e-6 and rows[300][1] <= eps / 2 and abs(slope_Q - lim) < 1e-3
          and abs(res[T]["EQ_tv_given1"] - abs(th0 - th1)) < 1e-3 and e > 0.999 and res[300]["EP_D"] < 1e-6)
    return ok


def part_b(th0: float = 0.5, th1: float = 0.8, x: float = 1e-6, T: int = 200) -> bool:
    print(f"=== Part B: s = (1-x, x), s~ = (1/2,1/2), x = {x}, T = {T}")
    res = two_point(th0, th1, [1 - x, x], [0.5, 0.5], T)
    EP_D = [r["EP_D"] for r in res]
    EQ_D = [r["EQ_D"] for r in res]
    EQ_Drev = [r["EQ_Drev"] for r in res]
    monoP = all(EP_D[t + 1] <= EP_D[t] + 1e-13 for t in range(T))
    monoQrev = all(EQ_Drev[t + 1] <= EQ_Drev[t] + 1e-12 for t in range(T))
    tmax = max(range(T + 1), key=lambda t: EQ_D[t])
    print(f"  D_0 = D(s||s~) = {EP_D[0]:.6f};  D~_0 = D(s~||s) = {EQ_Drev[0]:.6f}")
    print(f"  E_P D_t nonincreasing: {monoP};   E_Q D~_t nonincreasing: {monoQrev}")
    print(f"  E_Q D_t: t=0 {EQ_D[0]:.4f}, t=10 {EQ_D[10]:.4f}, t=50 {EQ_D[50]:.4f}, max at t={tmax}: {EQ_D[tmax]:.4f}, t={T}: {EQ_D[T]:.4f}")
    print(f"  -> forward KL is not a Q-supermartingale: max_t E_Q D_t / D_0 = {EQ_D[tmax]/EQ_D[0]:.2f} (expected > 1)")
    return monoP and monoQrev and EQ_D[tmax] > 1.5 * EQ_D[0]


def part_c(a: float = 0.1) -> bool:
    print(f"=== Part C: point masses at 1/2+a and 1/2-a, a = {a}")
    th, th2 = 0.5 + a, 0.5 - a
    d1 = kl2(th, th2)
    closed = 2 * a * math.log((0.5 + a) / (0.5 - a))
    print(f"  d_t = KL(Ber(1/2+a)||Ber(1/2-a)) = {d1:.12f};  2a log((1/2+a)/(1/2-a)) = {closed:.12f}")
    ok = abs(d1 - closed) < 1e-14
    print("  posterior of a point-mass prior is the same point mass: s_t = delta_{1/2+a}, s~_t = delta_{1/2-a}; D_t = KL(delta||delta') = inf")
    for T in (1, 10, 100, 1000):
        bp, bq = binom_pmf(T, th), binom_pmf(T, th2)
        klT = sum(p * math.log(p / q) for p, q in zip(bp, bq) if p > 0)
        tvT = 0.5 * sum(abs(p - q) for p, q in zip(bp, bq))
        print(f"  T={T:5d}: D(P_T||Q_T) = {klT:.9f}  T*d = {T*d1:.9f}   TV(P_T,Q_T) = {tvT:.12f}")
        ok &= abs(klT - T * d1) < 1e-8 * max(1, T * d1)
    eps_fake = 1.0
    T_break = math.ceil(eps_fake / d1) + 1
    print(f"  [N1] planted finite budget eps_fake = {eps_fake}: sum_(t<=T) E_P d_t = T*d exceeds it at T = {T_break} ({T_break*d1:.4f} > {eps_fake}) -> budget check FAILS as declared")
    ok &= T_break * d1 > eps_fake
    print("  conditional laws of the future given any h_t are Ber(1/2+a)^inf and Ber(1/2-a)^inf: mutually singular (SLLN), TV = 1 for all t.")
    return ok


def main() -> None:
    res = [part_a(), part_b(), part_c()]
    print("PART RESULTS (A,B,C):", res)
    print("OVERALL:", "ALL CHECKS BEHAVED AS DECLARED" if all(res) else "SOMETHING UNEXPECTED")
    sys.exit(0 if all(res) else 1)


if __name__ == "__main__":
    main()

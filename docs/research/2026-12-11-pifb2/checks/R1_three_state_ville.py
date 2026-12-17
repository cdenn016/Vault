r"""R1 check of C2 (Ville maximal inequality) and its tightness.

Part A (exact, sympy): the note's three-state example
    s = (1-r, r(1-r), r^2),  s~ = (1-r, r^2, r(1-r))  on {a,b,c},  0<r<1/2.
  First record O_1 = 1{m in {b,c}}; second record reveals m.
  Declared expected outcome:
    eps      = D(s||s~) = r(1-2r) log((1-r)/r)
    d_1      = D(p_1||q_1) = 0            (first record is predictively neutral)
    D_1      = lam_r := (1-2r) log((1-r)/r) on {O_1=1} (P-prob r), 0 on {O_1=0}
    D_2      = 0
    P(sup_t D_t >= lam_r) = r = eps/lam_r           (Ville holds with EQUALITY)
    TV(p_2,q_2 | O_1=1) = 1-2r
  Negative controls (declared to fail):
    [N1] the claim eps = r(1-r) log((1-r)/r)        (wrong prefactor)
    [N2] a "Ville" bound with constant 1/2: P(sup D_t >= lam) <= eps/(2 lam)

Part B (exact, sympy): generalized extremal family
    s = (1-rho, rho u, rho(1-u)),  s~ = (1-rho, rho(1-u), rho u),  1/2<u<1.
  Expected: eps = rho*lam(u), lam(u) = (2u-1) log(u/(1-u)), P(D_1 >= lam(u)) = rho = eps/lam(u).
  lam(u) is continuous, increasing from 0 to infinity on (1/2,1), so every pair
  0 < eps <= lam < infinity is attained.

Part C (numerical falsification attempt): random finite models, all histories
  enumerated. Checks the supermartingale identity C1 on every positive-probability
  history and searches for a violation of P(max_t D_t >= lam) <= eps/lam.
  Includes degenerate instances (zeros in s with s << s~; deterministic kernels).
  Declared expected outcome: 0 violations; the largest observed ratio is <= 1.

Part D: TV-level statement P(exists t: TV(p_{t+1},q_{t+1}) >= tau) <= eps/(2 tau^2)
  evaluated on the three-state example; expected slack factor artanh(x)/x, x=1-2r.
"""
from __future__ import annotations

import itertools
import math
import os
import random
import sys
import time

import sympy as sp

os.environ.setdefault("OMP_NUM_THREADS", "1")


def kl_sym(s, t):
    return sum(a * sp.log(a / b) for a, b in zip(s, t) if a != 0)


def part_a() -> bool:
    print("=== Part A: note's three-state example (exact, symbolic in r)")
    r = sp.symbols("r", positive=True)
    s = [1 - r, r * (1 - r), r**2]
    st = [1 - r, r**2, r * (1 - r)]
    eps = kl_sym(s, st)
    eps_claim = r * (1 - 2 * r) * sp.log((1 - r) / r)
    diff = sp.simplify(sp.expand_log(eps - eps_claim, force=True))
    print("eps - r(1-2r)log((1-r)/r) simplifies to:", diff)
    ok = diff == 0
    wrong = r * (1 - r) * sp.log((1 - r) / r)
    diff_wrong = sp.simplify(sp.expand_log(eps - wrong, force=True))
    print("[N1] eps - r(1-r)log((1-r)/r) simplifies to:", diff_wrong, " (expected nonzero)")
    ok &= diff_wrong != 0
    # first record: indicator of {b,c}
    p1 = sp.simplify(s[1] + s[2])
    q1 = sp.simplify(st[1] + st[2])
    print("P(O_1=1) =", p1, "  Q(O_1=1) =", q1, "  -> d_1 = 0:", sp.simplify(p1 - q1) == 0)
    ok &= sp.simplify(p1 - q1) == 0
    post_p = [sp.simplify(s[1] / p1), sp.simplify(s[2] / p1)]
    post_q = [sp.simplify(st[1] / q1), sp.simplify(st[2] / q1)]
    print("posterior on {b,c} given O_1=1: s_1 =", post_p, " s~_1 =", post_q)
    lam = kl_sym(post_p, post_q)
    lam_claim = (1 - 2 * r) * sp.log((1 - r) / r)
    dl = sp.simplify(sp.expand_log(lam - lam_claim, force=True))
    print("D_1 on {O_1=1} minus (1-2r)log((1-r)/r):", dl)
    ok &= dl == 0
    ratio = sp.simplify(eps_claim / lam_claim)
    print("eps/lam_r =", ratio, "  and P(D_1 >= lam_r) = P(O_1=1) =", p1, " -> Ville equality:", sp.simplify(ratio - p1) == 0)
    ok &= sp.simplify(ratio - p1) == 0
    tv2 = sp.simplify(sp.Abs(post_p[0] - post_q[0]))
    print("TV(p_2,q_2 | O_1=1) = |s_1(b) - s~_1(b)| =", tv2, " (= 1-2r for r<1/2)")
    # numeric instance and negative control N2
    for rv in (sp.Rational(1, 10), sp.Rational(1, 100), sp.Rational(49, 100)):
        e = float(eps_claim.subs(r, rv))
        lm = float(lam_claim.subs(r, rv))
        pr = float(rv)
        print(f"  r={float(rv):.2f}: eps={e:.6f} lam_r={lm:.6f} P(sup D>=lam_r)={pr:.6f} eps/lam_r={e/lm:.6f}"
              f" | [N2] eps/(2 lam_r)={e/(2*lm):.6f} -> bound with constant 1/2 violated: {pr > e/(2*lm)}")
        ok &= abs(pr - e / lm) < 1e-12 and pr > e / (2 * lm)
        # below the level lam_r the bound is not attained
        lam2 = 0.5 * lm
        print(f"         at lam = lam_r/2: P = {pr:.6f} < eps/lam = {e/lam2:.6f} (strict)")
    return bool(ok)


def part_b() -> bool:
    print("=== Part B: generalized extremal family (exact, symbolic in rho, u)")
    rho, u = sp.symbols("rho u", positive=True)
    s = [1 - rho, rho * u, rho * (1 - u)]
    st = [1 - rho, rho * (1 - u), rho * u]
    eps = kl_sym(s, st)
    lam = (2 * u - 1) * sp.log(u / (1 - u))
    d = sp.simplify(sp.expand_log(eps - rho * lam, force=True))
    print("eps - rho*(2u-1)log(u/(1-u)) simplifies to:", d)
    ok = d == 0
    post_p = [u, 1 - u]
    post_q = [1 - u, u]
    d1 = sp.simplify(sp.expand_log(kl_sym(post_p, post_q) - lam, force=True))
    print("D_1 on {O_1=1} - lam(u):", d1, " ; P(O_1=1) = rho under both laws")
    ok &= d1 == 0
    dlam = sp.simplify(sp.diff(lam, u))
    print("d lam/du =", dlam, " ; value at u=0.6, 0.9:", float(dlam.subs(u, 0.6)), float(dlam.subs(u, 0.9)), "(positive)")
    print("lam(u) at u -> 1/2:", sp.limit(lam, u, sp.Rational(1, 2)), "; at u -> 1:", sp.limit(lam, u, 1, dir="-"))
    # solve a target (eps, lam) numerically and confirm equality
    for eps_t, lam_t in ((0.01, 0.5), (0.2, 0.2), (0.05, 3.0)):
        lo, hi = 0.5, 1.0 - 1e-15  # bisection: lam(u) is increasing on (1/2,1)
        for _ in range(200):
            mid = 0.5 * (lo + hi)
            if (2 * mid - 1) * math.log(mid / (1 - mid)) < lam_t:
                lo = mid
            else:
                hi = mid
        uu = 0.5 * (lo + hi)
        rr = eps_t / lam_t
        sv = [1 - rr, rr * uu, rr * (1 - uu)]
        tv_ = [1 - rr, rr * (1 - uu), rr * uu]
        e = sum(a * math.log(a / b) for a, b in zip(sv, tv_) if a > 0)
        print(f"  target eps={eps_t}, lam={lam_t}: u={uu:.6f}, rho={rr:.6f}, realized eps={e:.6f}, P(D_1>=lam)=rho={rr:.6f}=eps/lam={eps_t/lam_t:.6f}")
        ok &= abs(e - eps_t) < 1e-9
    return bool(ok)


def kl(s, t):
    out = 0.0
    for a, b in zip(s, t):
        if a > 0:
            if b <= 0:
                return math.inf
            out += a * math.log(a / b)
    return out


def part_c(seed: int = 20261211) -> bool:
    print("=== Part C: random finite models, exhaustive histories (falsification attempt)")
    rng = random.Random(seed)
    n_inst = 0
    worst_ratio = 0.0
    worst_c1 = 0.0
    viol = 0
    t0 = time.time()
    for inst in range(400):
        nm = rng.choice((2, 3, 4, 5))
        no = rng.choice((2, 3))
        T = rng.choice((4, 5, 6)) if no == 2 else rng.choice((3, 4))
        mode = inst % 4
        # model laws
        st = [rng.random() ** rng.choice((1, 3)) + 1e-3 for _ in range(nm)]
        s = [rng.random() ** rng.choice((1, 3)) + 1e-3 for _ in range(nm)]
        if mode == 1:  # zeros in s (s << s~ still holds)
            s[rng.randrange(nm)] = 0.0
        if mode == 2:  # near-degenerate s~: tiny mass somewhere
            st[rng.randrange(nm)] = 1e-6
        zs, zt = sum(s), sum(st)
        s = [x / zs for x in s]
        st = [x / zt for x in st]
        # time-inhomogeneous, history-independent record kernels K_t(o|m)
        K = []
        for t in range(T):
            rows = []
            for m in range(nm):
                if mode == 3 and rng.random() < 0.5:  # deterministic rows
                    row = [0.0] * no
                    row[rng.randrange(no)] = 1.0
                else:
                    row = [rng.random() + 1e-3 for _ in range(no)]
                    z = sum(row)
                    row = [x / z for x in row]
                rows.append(row)
            K.append(rows)
        eps = kl(s, st)
        # enumerate tree
        # state: (unnormalized posteriors w = s(m) * lik, wt = s~(m) * lik)
        def expand(t, w, wt, pathprob, runmax, acc):
            nonlocal worst_c1
            zw, zwt = sum(w), sum(wt)
            post = [x / zw for x in w]
            postt = [x / zwt for x in wt]
            D = kl(post, postt)
            runmax = max(runmax, D)
            if t == T:
                acc.append((pathprob, runmax))
                return D
            p = [sum(post[m] * K[t][m][o] for m in range(nm)) for o in range(no)]
            q = [sum(postt[m] * K[t][m][o] for m in range(nm)) for o in range(no)]
            d = kl(p, q)
            ED = 0.0
            for o in range(no):
                if p[o] <= 0.0:
                    continue
                w2 = [w[m] * K[t][m][o] for m in range(nm)]
                wt2 = [wt[m] * K[t][m][o] for m in range(nm)]
                Dn = expand(t + 1, w2, wt2, pathprob * p[o], runmax, acc)
                ED += p[o] * Dn
            worst_c1 = max(worst_c1, abs(ED - (D - d)))
            return D

        acc: list[tuple[float, float]] = []
        expand(0, list(s), list(st), 1.0, 0.0, acc)
        tot = sum(pp for pp, _ in acc)
        assert abs(tot - 1.0) < 1e-9
        # Ville at the realized running maxima (the worst lam are the atoms of max D)
        for lam in sorted({m for _, m in acc if m > eps * (1 + 1e-9)}):
            pr = sum(pp for pp, m in acc if m >= lam - 1e-15)
            ratio = pr / (eps / lam)
            worst_ratio = max(worst_ratio, ratio)
            if ratio > 1 + 1e-9:
                viol += 1
        n_inst += 1
    print(f"instances: {n_inst}, elapsed {time.time()-t0:.2f} s")
    print(f"[C1] largest |E_P[D_(t+1)|h_t] - (D_t - d_(t+1))| over all histories: {worst_c1:.3e} (expected ~1e-15)")
    print(f"[C2] Ville violations: {viol} (expected 0); largest ratio P(max D >= lam)/(eps/lam): {worst_ratio:.6f} (expected <= 1)")
    return viol == 0 and worst_c1 < 1e-10 and worst_ratio <= 1 + 1e-9


def part_d() -> bool:
    print("=== Part D: TV-level anytime bound on the three-state example")
    ok = True
    for r in (0.01, 0.1, 0.3, 0.45, 0.49):
        eps = r * (1 - 2 * r) * math.log((1 - r) / r)
        tau = 1 - 2 * r
        bound_pinsker = eps / (2 * tau**2)
        bound_bh = eps / (-math.log(1 - tau**2))  # Bretagnolle-Huber: D >= -log(1-TV^2)
        slack = bound_pinsker / r
        print(f"  r={r:.2f}: P(exists t: TV>=1-2r) = {r:.4f}; eps/(2 tau^2) = {bound_pinsker:.4f} (slack {slack:.4f}, artanh(x)/x = {math.atanh(tau)/tau:.4f});"
              f" eps/(-log(1-tau^2)) = {bound_bh:.4f}")
        ok &= r <= bound_pinsker + 1e-12 and r <= bound_bh + 1e-12 and abs(slack - math.atanh(tau) / tau) < 1e-9
    return ok


def main() -> None:
    res = [part_a(), part_b(), part_c(), part_d()]
    print("PART RESULTS (A,B,C,D):", res)
    print("OVERALL:", "ALL CHECKS BEHAVED AS DECLARED" if all(res) else "SOMETHING UNEXPECTED")
    sys.exit(0 if all(res) else 1)


if __name__ == "__main__":
    main()

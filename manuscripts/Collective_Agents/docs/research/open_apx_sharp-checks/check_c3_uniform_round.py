"""
Two-channel verification + planted-error negative controls for Claim C3:
  Closed-form, uniform-in-the-round bound replacing eq:apx-start-round for non-stationary fine filters
  (covering unstable detectable A, singular starts Sigma_0 >= 0, large starts, and singular R >= 0).
  Channel 1: Exact Riccati & time-varying joint covariance propagation across 400 instances.
  Channel 2: Independent direct unrolled Gaussian path conditioning (NO filter recursions!) over t=1..6.
"""
import warnings
warnings.filterwarnings("ignore")
import numpy as np
from scipy.linalg import solve_discrete_lyapunov

def riccati_step(A, HC, Q, R, Sig):
    S_iota = HC @ Sig @ HC.T + R
    K = Sig @ HC.T @ np.linalg.pinv(S_iota)
    Sig_f = Sig - K @ HC @ Sig
    Sig_f = 0.5 * (Sig_f + Sig_f.T)
    Sig_next = A @ Sig_f @ A.T + Q
    return 0.5 * (Sig_next + Sig_next.T), Sig_f, K, S_iota

def fixed_point_riccati(A, HC, Q, R, tol=1e-13, max_iter=5000):
    Sig = Q.copy()
    for _ in range(max_iter):
        Sig_next, Sig_f, K, S_iota = riccati_step(A, HC, Q, R, Sig)
        if np.linalg.norm(Sig_next - Sig, "fro") <= tol * max(1.0, np.linalg.norm(Sig, "fro")):
            return Sig_next, Sig_f, K, S_iota
        Sig = Sig_next
    return Sig, Sig_f, K, S_iota

def phi_conv(a, b, m):
    if m <= 0:
        return 0.0
    if abs(a - b) < 1e-12:
        return m * (a ** (m - 1))
    return (a**m - b**m) / (a - b)

def g_fun(x):
    return x - 1.0 - np.log(x)

def compute_c3_bounds(A, C, Q, H, R, barA, barQ, Sig0, d_s_list, e0_b, T_max):
    """Compute exact closed-form round-t bound B_t and uniform cap B_unif."""
    k = C.shape[0]
    HC = H @ C
    Sig_m, Sig_f, _, _ = fixed_point_riccati(A, HC, Q, R)
    Pb_m, _, L_b, _ = fixed_point_riccati(barA, H, barQ, R)
    Psi_p = barA @ (np.eye(k) - L_b @ H)
    Pe = C @ Sig_m @ C.T

    ev_s, U_s = np.linalg.eigh(Sig_m)
    S_ih = U_s @ np.diag(ev_s**-0.5) @ U_s.T
    nu_e = float(np.min(np.linalg.eigvalsh(S_ih @ Q @ S_ih)))
    rho_e = 1.0 - nu_e
    eigs_0 = np.linalg.eigvalsh(S_ih @ Sig0 @ S_ih)
    lam0 = min(1.0, max(0.0, float(eigs_0[0])))
    mu0 = max(1.0, float(eigs_0[-1]))
    delta0 = max(mu0 - 1.0, 1.0 - lam0)

    ev_b, U_b = np.linalg.eigh(Pb_m)
    Pb_ih = U_b @ np.diag(ev_b**-0.5) @ U_b.T
    Pb_h = U_b @ np.diag(ev_b**0.5) @ U_b.T
    tPsi = Pb_ih @ Psi_p @ Pb_h
    theta_b = np.linalg.norm(tPsi, 2)**2
    tau_b = 1.0 / (1.0 - np.sqrt(theta_b))
    Y_inf = Pb_ih @ (Pe - Pb_m) @ Pb_ih
    y_eigs = np.linalg.eigvalsh(Y_inf)
    norm_Y = np.linalg.norm(Y_inf, "fro")
    norm_IpY = np.linalg.norm(np.eye(k) + Y_inf, "fro")

    j_e = np.linalg.norm(Pb_h @ H.T @ np.linalg.pinv(H @ Pe @ H.T + R) @ H @ Pb_h, 2)
    c_Y = delta0 * norm_IpY + ((1.0 - lam0) / (2.0 * nu_e)) * (norm_Y + delta0 * rho_e * norm_IpY)

    # s=0 innovation cap w_0^2
    tr_bar_noise = np.trace(np.eye(k) - Pb_ih @ barQ @ Pb_ih - tPsi @ tPsi.T)
    w0_joseph = theta_b * mu0 * np.trace(np.eye(k) + Y_inf) + max(0.0, tr_bar_noise)
    R_pd = (np.min(np.linalg.eigvalsh(R)) > 1e-12)
    if lam0 > 0.0 or R_pd:
        j_0 = np.linalg.norm(Pb_h @ H.T @ np.linalg.pinv(lam0 * H @ Pe @ H.T + R) @ H @ Pb_h, 2)
        w0_sq = min(w0_joseph, theta_b * j_0 * (norm_Y + delta0 * norm_IpY)**2)
    else:
        w0_sq = w0_joseph

    d_sup = max(d_s_list) if len(d_s_list) > 0 else 0.0
    B_list = []
    for t in range(1, T_max + 1):
        am = 1.0 - (rho_e**t) * (1.0 - lam0)
        ap = 1.0 + (rho_e**t) * (mu0 - 1.0)
        h_b = 0.5 * sum(max(g_fun(am * (1.0 + yi)), g_fun(ap * (1.0 + yi))) for yi in y_eigs)
        D_t = (1.0 - theta_b**(0.5 * t)) * tau_b * d_sup
        i_stat = np.sqrt(j_e * theta_b * (1.0 - theta_b**(t - 1)) / (1.0 - theta_b)) * norm_Y
        i_trans = c_Y * np.sqrt(j_e * theta_b * (rho_e**2) * phi_conv(theta_b, rho_e**2, t - 1))
        I_t = np.sqrt((theta_b**(t - 1)) * w0_sq + (i_stat + i_trans)**2)
        B_t = h_b + 0.5 * ((theta_b**(0.5 * t)) * e0_b + D_t + I_t)**2
        B_list.append(B_t)

    # Uniform-in-round cap B_unif (for all t >= 1):
    am1 = 1.0 - rho_e * (1.0 - lam0)
    ap1 = 1.0 + rho_e * (mu0 - 1.0)
    h_unif = 0.5 * sum(max(g_fun(am1 * (1.0 + yi)), g_fun(ap1 * (1.0 + yi))) for yi in y_eigs)
    i_stat_inf = np.sqrt(j_e * theta_b / (1.0 - theta_b)) * norm_Y
    i_trans_unif = c_Y * np.sqrt(j_e * theta_b * (rho_e**2) / (1.0 - min(theta_b, rho_e**2)))
    I_unif = np.sqrt(w0_sq + (i_stat_inf + i_trans_unif)**2)
    B_unif = h_unif + 0.5 * (np.sqrt(theta_b) * e0_b + tau_b * d_sup + I_unif)**2

    # Stationary limit of B_t as t -> infinity:
    B_lim = 0.5 * sum(g_fun(1.0 + yi) for yi in y_eigs) + 0.5 * (tau_b * d_sup + i_stat_inf)**2
    return B_list, B_unif, B_lim, Sig_m, Sig_f, Pb_m, L_b, Psi_p, nu_e, rho_e, lam0, mu0

def propagate_exact_excess(A, B, C, Q, H, R, barA, barB, barQ, Sig0, m0, eta0, K_fb, T_max):
    """Exact time-varying Delta F_t via exact augmented second-moment propagation (no sampling!)."""
    n, k = A.shape[0], C.shape[0]
    HC = H @ C
    Pb_m, _, L_b, _ = fixed_point_riccati(barA, H, barQ, R)
    Psi_p = barA @ (np.eye(k) - L_b @ H)
    D = C @ A - barA @ C
    E = C @ B - barB

    # State z_t = (x_t, hat_x^-_t, hat_eta^-_t) of dim 2n+k, policy u_t = K_fb hat_eta^-_t
    # Exact mean and covariance propagated step by step:
    Sig_t = Sig0.copy()
    # Joint covariance of (hat_x^-_t, hat_eta^-_t) + exact mean (note x_t - hat_x^-_t indep of (hat_x^-_t, hat_eta^-_t)!)
    # Let Z_t = (hat_x^-_t, hat_eta^-_t) (dim n + k):
    #   iota_t = HC(x_t - hat_x^-_t) + v_t ~ N(0, S_iota_t), independent of Z_t!
    #   hat_x^-_{t+1} = A hat_x^-_t + B K_fb hat_eta^-_t + A K_t iota_t
    #   s_{t+1} - H hat_eta^-_t = H (C hat_x^-_t - hat_eta^-_t) + iota_t
    #   hat_eta^-_{t+1} = Psi' hat_eta^-_t + barA L_b H C hat_x^-_t + barB K_fb hat_eta^-_t + barA L_b iota_t
    mu_Z = np.concatenate([m0, eta0])
    Cov_Z = np.zeros((n + k, n + k))  # deterministic m0, eta0

    df_list = []
    d_b_list = []
    env_ok = True
    Sig_m_inf, Sig_f_inf, _, _ = fixed_point_riccati(A, HC, Q, R)
    ev_s, U_s = np.linalg.eigh(Sig_m_inf)
    S_ih = U_s @ np.diag(ev_s**-0.5) @ U_s.T
    nu_e = float(np.min(np.linalg.eigvalsh(S_ih @ Q @ S_ih)))
    rho_e = 1.0 - nu_e
    eigs_0 = np.linalg.eigvalsh(S_ih @ Sig0 @ S_ih)
    lam0 = min(1.0, max(0.0, float(eigs_0[0])))
    mu0 = max(1.0, float(eigs_0[-1]))

    for t in range(T_max + 1):
        am = 1.0 - (rho_e**t) * (1.0 - lam0)
        ap = 1.0 + (rho_e**t) * (mu0 - 1.0)
        if np.min(np.linalg.eigvalsh(Sig_t - am * Sig_m_inf)) < -1e-10:
            env_ok = False
        if np.min(np.linalg.eigvalsh(ap * Sig_m_inf - Sig_t)) < -1e-10:
            env_ok = False

        Sig_next, Sig_f_t, K_t, S_iota_t = riccati_step(A, HC, Q, R, Sig_t)
        if np.min(np.linalg.eigvalsh(Sig_f_t - am * Sig_f_inf)) < -1e-10:
            env_ok = False

        if t >= 1:
            Pe_t = C @ Sig_t @ C.T
            ev_b, U_b = np.linalg.eigh(Pb_m)
            Pb_ih = U_b @ np.diag(ev_b**-0.5) @ U_b.T
            ev_t = np.linalg.eigvalsh(Pb_ih @ Pe_t @ Pb_ih)
            h_t = 0.5 * np.sum(ev_t - 1.0 - np.log(ev_t))
            # e_t = C hat_x^-_t - hat_eta^-_t = [C, -I] Z_t
            M_e = np.hstack([C, -np.eye(k)])
            E_eet = M_e @ (Cov_Z + np.outer(mu_Z, mu_Z)) @ M_e.T
            df_t = h_t + 0.5 * np.trace(np.linalg.solve(Pb_m, E_eet))
            df_list.append(df_t)

        if t < T_max:
            # d_t = D hat_x^f_t + E u_t = D hat_x^-_t + E K_fb hat_eta^-_t + D K_t iota_t
            M_d = np.hstack([D, E @ K_fb])
            E_ddt = M_d @ (Cov_Z + np.outer(mu_Z, mu_Z)) @ M_d.T + (D @ K_t) @ S_iota_t @ (D @ K_t).T
            d_b_list.append(np.sqrt(max(0.0, np.trace(np.linalg.solve(Pb_m, E_ddt)))))

            F_Z = np.block([
                [A, B @ K_fb],
                [barA @ L_b @ H @ C, Psi_p + barB @ K_fb]
            ])
            G_Z = np.vstack([A @ K_t, barA @ L_b])
            mu_Z = F_Z @ mu_Z
            Cov_Z = F_Z @ Cov_Z @ F_Z.T + G_Z @ S_iota_t @ G_Z.T
            Sig_t = Sig_next

    return df_list, d_b_list, env_ok

# =============================================================================
# CHANNEL 1: 400 Non-Stationary Instances (4 starts x 100 systems, incl. unstable A)
# =============================================================================
print("=== CHANNEL 1: 400 NON-STATIONARY INSTANCES (STABLE + UNSTABLE A, 4 STARTS) ===")
rng = np.random.default_rng(20261124)
viol_env = viol_bt = viol_unif = nc1_exceed_stat = 0
max_ratio_bt = 0.0
max_ratio_unif = 0.0
n_large_start = 0

for idx in range(100):
    n = int(rng.integers(3, 5))
    k = int(rng.integers(1, 3))
    m = int(rng.integers(1, 3))
    C = np.hstack([np.eye(k), np.zeros((k, n - k))])
    M_q = rng.normal(0, 1, (n, n))
    Q = M_q @ M_q.T + 0.2 * np.eye(n)
    H = rng.normal(0, 1, (m, k))
    if idx < 70:
        # Stable A, zero input
        A = rng.normal(0, 1, (n, n))
        A = A * (rng.uniform(0.4, 0.9) / max(abs(np.linalg.eigvals(A))))
        B = np.zeros((n, 1))
        barB = np.zeros((k, 1))
        K_fb = np.zeros((1, k))
        M_r = rng.normal(0, 1, (m, m))
        R = M_r @ M_r.T + 0.3 * np.eye(m)
        Sig_x = solve_discrete_lyapunov(A, Q)
        barA = C @ A @ Sig_x @ C.T @ np.linalg.inv(C @ Sig_x @ C.T) + rng.normal(0, 0.08, (k, k))
        barQ = C @ Q @ C.T * rng.uniform(0.7, 1.4)
    else:
        # Unstable detectable A (rho(A) in [1.03, 1.20]), stabilized by feedback u_t = K_fb hat_eta^-_t
        k = 1
        m = 1
        C = np.hstack([np.eye(1), np.zeros((1, n - 1))])
        H = np.array([[1.0]])
        R = np.array([[0.5]])
        a_u = rng.uniform(1.03, 1.18)
        A_pp = rng.normal(0, 0.4, (n - 1, n - 1))
        ev_p = max(abs(np.linalg.eigvals(A_pp)))
        if ev_p > 0:
            A_pp = A_pp * (0.6 / ev_p)
        A = np.block([[np.array([[a_u]]), rng.normal(0, 0.1, (1, n - 1))],
                      [rng.normal(0, 0.2, (n - 1, 1)), A_pp]])
        B = np.zeros((n, 1))
        B[0, 0] = 1.0
        barA = np.array([[a_u * rng.uniform(0.95, 1.05)]])
        barB = np.array([[1.0 + rng.uniform(-0.08, 0.08)]])
        barQ = C @ Q @ C.T * rng.uniform(0.8, 1.3)
        K_fb = np.array([[-0.55 * a_u]])

    Sig_m_inf, _, _, _ = fixed_point_riccati(A, H @ C, Q, R)
    # 4 start types: zero, rank-1 singular, stationary, large 50*Sig^-
    u_r1 = rng.normal(0, 1, (n, 1))
    starts = [
        ("zero", np.zeros((n, n))),
        ("rank1", u_r1 @ u_r1.T),
        ("stat", Sig_m_inf.copy()),
        ("large50", 50.0 * Sig_m_inf),
    ]
    for s_name, Sig0 in starts:
        m0 = rng.normal(0, 0.5, n)
        eta0 = C @ m0 + rng.normal(0, 0.5, k)
        T_max = 30
        df_list, d_b_list, env_ok = propagate_exact_excess(A, B, C, Q, H, R, barA, barB, barQ, Sig0, m0, eta0, K_fb, T_max)
        Pb_m, _, _, _ = fixed_point_riccati(barA, H, barQ, R)
        e0 = C @ m0 - eta0
        e0_b = np.sqrt(float(e0 @ np.linalg.solve(Pb_m, e0)))
        B_list, B_unif, B_lim, *_ = compute_c3_bounds(A, C, Q, H, R, barA, barB if False else barQ, Sig0, d_b_list, e0_b, T_max)
        if not env_ok:
            viol_env += 1
        for df_t, B_t in zip(df_list, B_list):
            if df_t > B_t + 1e-10:
                viol_bt += 1
            if df_t > B_unif + 1e-10:
                viol_unif += 1
            if B_t > 1e-12:
                max_ratio_bt = max(max_ratio_bt, df_t / B_t)
            if B_unif > 1e-12:
                max_ratio_unif = max(max_ratio_unif, df_t / B_unif)
        if s_name == "large50":
            n_large_start += 1
            if max(df_list) > B_lim:
                nc1_exceed_stat += 1

print(f"Violations across 400 instances (T=30): env={viol_env}, B_t={viol_bt}, B_unif={viol_unif}")
print(f"Largest observed ratios: max(DF_t / B_t) = {max_ratio_bt:.4f}, max(DF_t / B_unif) = {max_ratio_unif:.4f}")
assert viol_env == 0 and viol_bt == 0 and viol_unif == 0

# =============================================================================
# CHANNEL 2: Independent Direct Unrolled Gaussian Path Conditioning (NO Filter Equations!)
# =============================================================================
print("\n=== CHANNEL 2: DIRECT UNROLLED GAUSSIAN CONDITIONING (t=1..6) ===")
n, k, m = 3, 1, 1
A = np.array([[1.12, 0.15, -0.05], [0.2, 0.5, 0.2], [0.0, 0.1, 0.6]])
B = np.array([[1.0], [0.0], [0.0]])
C = np.array([[1.0, 0.0, 0.0]])
Q = np.array([[1.0, 0.2, 0.0], [0.2, 0.8, 0.1], [0.0, 0.1, 0.6]])
H = np.array([[1.0]])
R = np.array([[0.8]])
barA, barB, barQ = np.array([[1.08]]), np.array([[0.95]]), np.array([[1.1]])
K_fb = np.array([[-0.6]])
Sig0 = 25.0 * np.eye(3)
m0 = np.array([0.4, -0.3, 0.2])
eta0 = np.array([0.0])

T_unroll = 6
# Independent channel: express (x_0..x_T, s_1..s_T, hat_eta^-_0..hat_eta^-_T) as affine image of standard normal Z!
Pb_m, _, L_b, _ = fixed_point_riccati(barA, H, barQ, R)
Psi_p = barA @ (np.eye(k) - L_b @ H)
# Noise stack: xi = (x0_std[n], w_0..w_{T-1}[T*n], v_0..v_{T-1}[T*m])
dim_xi = n + T_unroll * n + T_unroll * m
L_Sig0 = np.linalg.cholesky(Sig0)
L_Q = np.linalg.cholesky(Q)
L_R = np.linalg.cholesky(R)

X_lin = [np.zeros((n, dim_xi)) for _ in range(T_unroll + 1)]
X_mu = [np.zeros(n) for _ in range(T_unroll + 1)]
X_lin[0][:, :n] = L_Sig0
X_mu[0] = m0.copy()

Eta_lin = [np.zeros((k, dim_xi)) for _ in range(T_unroll + 1)]
Eta_mu = [np.zeros(k) for _ in range(T_unroll + 1)]
Eta_mu[0] = eta0.copy()

S_lin = []
S_mu = []
for t in range(T_unroll):
    # s_{t+1} = H C x_t + v_t
    s_l = H @ C @ X_lin[t]
    v_off = n + T_unroll * n + t * m
    s_l[:, v_off:v_off + m] += L_R
    s_m = H @ C @ X_mu[t]
    S_lin.append(s_l)
    S_mu.append(s_m)

    # u_t = K_fb eta_t
    u_l = K_fb @ Eta_lin[t]
    u_m = K_fb @ Eta_mu[t]

    # x_{t+1} = A x_t + B u_t + w_t
    x_next_l = A @ X_lin[t] + B @ u_l
    w_off = n + t * n
    x_next_l[:, w_off:w_off + n] += L_Q
    X_lin[t + 1] = x_next_l
    X_mu[t + 1] = A @ X_mu[t] + B @ u_m

    # eta_{t+1} = Psi' eta_t + barA L_b s_{t+1} + barB u_t
    Eta_lin[t + 1] = Psi_p @ Eta_lin[t] + barA @ L_b @ s_l + barB @ u_l
    Eta_mu[t + 1] = Psi_p @ Eta_mu[t] + barA @ L_b @ s_m + barB @ u_m

df_prop, d_b_prop, _ = propagate_exact_excess(A, B, C, Q, H, R, barA, barB, barQ, Sig0, m0, eta0, K_fb, T_unroll)
e0 = C @ m0 - eta0
e0_b = np.sqrt(float(e0 @ np.linalg.solve(Pb_m, e0)))
B_c3, B_unif_c3, B_lim_c3, *_ = compute_c3_bounds(A, C, Q, H, R, barA, barQ, Sig0, d_b_prop, e0_b, T_unroll)

max_chan_diff = 0.0
for t in range(1, T_unroll + 1):
    # Condition y_t = C x_t on S_{1:t} directly via joint Gaussian covariance!
    S_stack_l = np.vstack(S_lin[:t])
    S_stack_m = np.concatenate(S_mu[:t])
    y_l = C @ X_lin[t]
    y_m = C @ X_mu[t]
    Cov_SS = S_stack_l @ S_stack_l.T
    Cov_yS = y_l @ S_stack_l.T
    Cov_yy = y_l @ y_l.T
    G_reg = Cov_yS @ np.linalg.inv(Cov_SS)
    Pe_cond = Cov_yy - G_reg @ Cov_yS.T
    # Conditional mean hat_y_t = y_m + G_reg (S - S_stack_m); error e_t = hat_y_t - eta_t
    e_l = G_reg @ S_stack_l - Eta_lin[t]
    e_m = y_m - Eta_mu[t]
    E_eet = e_l @ e_l.T + np.outer(e_m, e_m)
    df_direct = 0.5 * (Pe_cond[0, 0] / Pb_m[0, 0] - 1.0 - np.log(Pe_cond[0, 0] / Pb_m[0, 0])) + 0.5 * E_eet[0, 0] / Pb_m[0, 0]
    diff = abs(df_direct - df_prop[t - 1])
    max_chan_diff = max(max_chan_diff, diff)
    print(f"t={t}: direct_unrolled={df_direct:.8f}, prop={df_prop[t-1]:.8f}, diff={diff:.2e}, B_t={B_c3[t-1]:.6f}, B_unif={B_unif_c3:.6f}")
    assert df_direct <= B_c3[t - 1] + 1e-11 and df_direct <= B_unif_c3 + 1e-11
assert max_chan_diff < 1e-12

# =============================================================================
# PLANTED-ERROR NEGATIVE CONTROLS
# =============================================================================
print("\n=== PLANTED-ERROR NEGATIVE CONTROLS ===")
# NC1: Applying stationary eq:apx-unconditional at finite t from large start 50*Sigma^-
print(f"NC1 (stationary bound applied at finite t from 50*Sigma^-): violated on {nc1_exceed_stat}/{n_large_start} instances -> REFUTED as expected!")
assert nc1_exceed_stat > 50

# NC2: Dropping the 1/alpha_s^- factor in J_{e,s} <= (1/alpha_s^-) J_e when Sigma_0 = 0
A_nc = np.array([[0.9, 0.2], [0.0, 0.7]])
C_nc = np.array([[1.0, 0.0]])
Q_nc = np.eye(2)
H_nc = np.array([[1.0]])
R_nc = np.array([[0.1]])
Sig_inf_nc, _, _, _ = fixed_point_riccati(A_nc, H_nc @ C_nc, Q_nc, R_nc)
Sig_1_nc, _, _, _ = riccati_step(A_nc, H_nc @ C_nc, Q_nc, R_nc, np.zeros((2, 2)))
J_inf = 1.0 / (Sig_inf_nc[0, 0] + R_nc[0, 0])
J_1 = 1.0 / (Sig_1_nc[0, 0] + R_nc[0, 0])
print(f"NC2 (dropping 1/alpha_s^- from Sigma_0=0): J_{{e,1}}={J_1:.6f} > J_e={J_inf:.6f} -> REFUTED as expected!")
assert J_1 > J_inf + 0.05

print("\nALL C3 CHECKS AND NEGATIVE CONTROLS PASSED.")

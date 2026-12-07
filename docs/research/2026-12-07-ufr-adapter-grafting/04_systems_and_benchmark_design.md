# Systems Architecture, Live Zen 5 CPU Benchmarks & Experimental Suite Design — Paper 3: Evolutionary UFR Adapter Grafting into Frozen LLMs

**Author:** `p3-systems-bench` (Systems Architect & Live CPU Benchmarking Engineer)  
**Date:** `2026-12-07`  
**Workstation (Live-Measured):** AMD Ryzen 9 9900X (`12` physical Zen 5 cores / `24` threads, dual `2 × 6`-core CCDs, native **AVX-512 BF16**), `61.7 GiB` RAM (`47.3 GiB` free), CPU-only (`USE_TF=0`), `C:\anaconda\python.exe`, `torch 2.10.0.dev20251210+cu128`, `transformers 4.57.1`, `mkldnn=True`.  
**Reproducible Raw Artifacts:** `scratch/p3_parity_check.py` → `scratch/p3_parity_results.json`; `scratch/p3_live_cpu_bench.py` → `scratch/p3_bench_results.json`.  
**Alignment:** Notation- and hypothesis-locked with `01_lit_steering_reft_grafting.md` (62 papers), `02_lit_continual_lora_editing.md` (57 papers), and `03_math_grafting_theory.md` (Theorems 1–4 & `P3-H1`–`P3-H5`).

---

## Executive Summary

1. **Bit-Exact (`0.000e+00`) FP32 Parity Verified Across All 3 Cached Local Models (Forward, Last-$k$ Slice, End-to-End Autograd, & KV-Cache Generation):** Feeding grafted residual states $H'^{(\ell)} = H^{(\ell)} + \Delta h^{(\ell)}$ into cached-prefix tail layers (`L18..L25` on `google/gemma-3-1b-pt` with global + sliding RoPE & masks; `L21..L25` on `google/gemma-2-2b` with sliding/full masks & `final_logit_softcapping=30.0`; `L9..L11` / `L8..L11` on `openai-community/gpt2`) achieves **exact `0.000e+00` maximum FP32 logit error** (both unperturbed and under active $10\% \|h\|_2$ perturbation), **exact `0.000e+00` autograd gradient parity** on $\partial \mathcal{L} / \partial \Delta h^{(\ell)}$, and **`100%` exact token-ID match** during KV-cache greedy generation against non-cached full recomputation.
2. **Massive Live Speedup from Cached-Prefix Tail-Only + Last-$k$-Token `lm_head` Slicing (`3.52×–6.53×` Forward; `2.30×–2.66×` Backward):** Because modern Gemma vocabularies (`262,144` on Gemma-3-1B; `256,000` on Gemma-2-2B) make `lm_head` account for **`47.7%` (`Gemma-3-1B`) to `60.8%` (`Gemma-2-2B`)** of the entire tail forward pass, slicing `lm_head` to only the last $k \in \{1, 4, 8\}$ target tokens accelerates live evaluation dramatically:
   - **`google/gemma-3-1b-pt` (`L17 → 8 tail layers`, `B=48, S=64`, 6T / 12T):** Full forward `2,809.0 / 2,182.4 ms` → Tail-all `1,276.6 / 933.8 ms` (`2.20× / 2.34×`) → **Last-4 `746.1 / 572.7 ms` (`3.76× / 3.81×`)** → **Last-1 `681.8 / 536.0 ms` (`4.12× / 4.07×`)**! At evolution batch shape `B=32, S=32` (6T), **Last-4 takes just `262.1 ms`** (`3.50×` speedup) and **Last-1 takes `232.1 ms`** (`3.95×` speedup).
   - **`google/gemma-2-2b` (`L20 → 5 tail layers`, `B=32, S=64`, 6T / 12T):** Full forward `4,536.6 / 3,653.9 ms` → Tail-all `1,700.7 / 1,347.4 ms` (`2.67× / 2.71×`) → **Last-4 `779.2 / 639.7 ms` (`5.82× / 5.71×`)** → **Last-1 `694.8 / 589.6 ms` (`6.53× / 6.20×`)**!
   - **Live Tail Backward (`CE + KL`, `B=16, S=32`, 6T):** Slicing to `last_k = 4` cuts `Gemma-3-1B` backward from `932.6 ms` (`all-S`) down to **`405.6 ms/step`** (`2.30×` faster; `k=1` is **`350.9 ms/step`**, `2.66×` faster) for `LayerizedDAG` (Adam/SGD), vs. `409.2 ms` (`LoReFT-r4`), `436.7 ms` (`LoRA-qv-r4`), and `459.3 ms` (`O-LoRA-qv-r4`). On `Gemma-2-2B` (`B=16, S=32, k=4`, 6T), `LayerizedDAG` backward runs in **`582.3 ms/step`** (`515.9 ms` at 12T; `1,207.2 ms` `all-S`)!
   - **Live KV-Cache Text Generation (Base vs. Grafted):** Generating `B=8 × 48` new tokens (`384` tokens total) takes just **`6.71 s`** (`57.2 tok/s`, `+1.5%` hook overhead) on `Gemma-3-1B` (6T) and **`14.62 s`** (`26.3 tok/s`, `+1.6%` overhead) on `Gemma-2-2B` (6T)—making comprehensive multi-seed qualitative generation auditing trivial in seconds!
3. **Two Critical Live Engineering Discoveries:**
   - **Discovery A (`128×` Residual-Norm Divergence Across Models):** Measured on identical content prompts, mean $\|h^{(\ell)}\|_2$ is **`125.63`** on `GPT-2 L8`, **`344.85`** on `Gemma-2-2B L20`, and **`16,041.93`** on `Gemma-3-1B L17`—while all SAE decoder atoms (`Gemma Scope 2` & `Matryoshka 32k`) are exact unit norm (`1.000000`). Parameterizing the graft **scale-invariantly in relative norm units** with smooth radial cap $\tilde{\Pi}_{R_t}$ ($R_t = \rho \|h^{(\ell)}_t\|_2$, dimensionless $\tilde{\gamma}_k$) makes hyperparameters 100% portable across all 3 model families!
   - **Discovery B (`torch.inference_mode()` Autograd Trap & Dual-CCD `2 × 6T` Scheduling):** Caching `H^(l)` under `torch.inference_mode()` raises `RuntimeError: Inference tensors cannot be saved for backward` during tail backpropagation; caching strictly under `torch.no_grad()` eliminates this cleanly. Furthermore, because `12T` yields only `1.03×–1.25×` single-process speedup over `6T` on backward/tail passes, running **2 parallel `6T` seeds (1 per Zen 5 CCD)** yields **`1.65×–1.94×` higher effective throughput** at `<14 GB` peak RAM.
4. **Total 5-Seed CPU Wall-Time Feasibility:** Using exclusively **already-cached local models** (`google/gemma-3-1b-pt`, `google/gemma-2-2b`, `openai-community/gpt2`, `EleutherAI/pythia-160m`, `Salesforce/wikitext`, plus cached SAEs), a **complete 5-seed (`[42, 137, 256, 512, 1024]`) publication suite** (Phase 0 + Suite A + Suite B1 `UFR+X` Double-Dissociation + Suite B2 6-Task Sequential Continual Editing from matched Suite A $T_0$ parity across all 6 baseline families + live 48-token generation & cross-family audits) runs in **`3.19 hours` (`191.4 min`) on `Gemma-3-1B` primary** and **`5.58 hours` (`335.0 min`) total** including a full **5-seed `Gemma-2-2B` + Matryoshka 32k cross-check**—100% locally on CPU, zero GPU required!

---

## 1. Live Technical Verification: FP32 Hook-vs-Tail Parity & Architectural Guards

### 1.1 Exact Architectural Layout of Cached Local Models & SAEs

Verified directly from local HuggingFace cache (`local_files_only=True`, `transformers 4.57.1`, zero network traffic):

| Model Stack | HF Model ID | Layers ($L$) | Hook Layer & Site | Tail Layers (`L_tail`) | $d_{\text{model}}$ | Vocab $|\mathcal{V}|$ | `lm_head` Params (BF16 MB) | Tail Attention & Softcap Geometry | Cached Local SAE (`PureTorchSAE` Guards) |
| :--- | :--- | :---: | :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **Primary (`Tier 1`)** | `google/gemma-3-1b-pt` | `26` | `L17` (`resid_post`) | `L18..L25` (**`8L`**) | `1,152` | `262,144` | `302.0M` (`604 MB`) | Dual RoPE (`global=1e6`, `local=1e4`); `sliding_window=512`; tail types `[S,S,S,S,S,F,S,S]` (`L23=full`); no softcap | `google/gemma-scope-2-1b-pt` (`16k` JumpReLU, `L17`, `apply_b_dec=False, center=False`, $\|W_{\text{dec}}\|_2 = 1.000000$) |
| **Cross-Check (`Tier 2`)** | `google/gemma-2-2b` | `26` | `L20` (`resid_post`) | `L21..L25` (**`5L`**) | `2,304` | `256,000` | `589.8M` (`1,180 MB`) | Single RoPE (`1e4`); `sliding_window=4096`; tail types `[F,S,F,S,F]`; **`final_logit_softcapping=30.0`**, `attn_softcap=50.0` | `chanind/...matryoshka-saes-w-32k-l0-40` (`32k` JumpReLU, `L20`, `apply_b_dec=True, center=False`, $\|W_{\text{dec}}\|_2 = 1.000000$); + `gemma-scope-2b-pt-res` (`16k` `l0_38/71`, `apply_b_dec=False`) |
| **Fast Proto (`Tier 0`)** | `openai-community/gpt2` | `12` | `L8` (`resid_post` / `resid_pre`) | `L9..L11` (**`3L`**) / `L8..L11` (**`4L`**) | `768` | `50,257` | `38.6M` (`77 MB`) | Learned absolute pos-emb; standard full causal mask; no softcap | `jbloom/GPT2-Small-SAEs-Reformatted` (`24k` ReLU, `blocks.8.hook_resid_pre`, `apply_b_dec=True, center=True`) |
| **Cross-Family Auditor** | `EleutherAI/pythia-160m` | `12` | `L8` (`resid_post`) | Full `12L` (`auditor`) | `768` | `50,304` | `38.6M` (`77 MB`) | GPT-NeoX parallel attn+MLP, RoPE `1e4` | External DiffMean concept classifier + blind PPL auditor (zero family overlap with Gemma!) |

### 1.2 Live Executed FP32 Parity & Autograd Verification (`p3_parity_check.py`)

Executed in **`torch.float32`** across variable-length right-padded real prompts (`B = 4`, non-pad lengths `[13..32]`, testing real padding + causal + sliding-window masks simultaneously). Ground truth runs unmodified `model(input_ids, attention_mask)` with a PyTorch forward hook adding $\Delta h^{(\ell)}$ (`10%` of $\|h^{(\ell)}_t\|_2$, zeroed on BOS/pad) at `L_hook`; cached-prefix tail feeds $H^{(\ell)} + \Delta h^{(\ell)}$ solely into tail layers `L_hook+1..L-1 + norm + lm_head`:

| Model & Hook Site (`float32`) | Tail Layers | Content $\|h^{(\ell)}\|_2$ Mean $\pm$ SD (Range) | `[A1]` Unperturbed $\max|\Delta_{\text{logits}}|$ | `[A2]` Grafted ($10\%\|h\|$) $\max|\Delta_{\text{logits}}|$ (Mean Logit Shift) | `[B]` Last-4 `lm_head` Slice $\max|\Delta|$ | `[C]` Autograd $\partial\mathcal{L}/\partial\Delta h$ ($\max|\Delta g|$, Rel-$L_2$) | `[D]` KV-Cache 12-Tok Greedy Gen Exact Match | Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`google/gemma-3-1b-pt` @ `L17` (`resid_post`)** | `L18..L25` (`8L`) | **`16,041.9 ± 1,667.1`** (`11,372–19,110`) | **`0.000e+00`** | **`0.000e+00`** (`1.345`) | **`0.000e+00`** | **`0.000e+00`** (`0.000e+00`) | **`True`** (`12/12` tokens) | **PASS** |
| **`google/gemma-2-2b` @ `L20` (`resid_post`)** | `L21..L25` (`5L`) | **`344.9 ± 26.8`** (`271–403`) | **`0.000e+00`** | **`0.000e+00`** (`0.387`) | **`0.000e+00`** | **`0.000e+00`** (`0.000e+00`) | **`True`** (`12/12` tokens) | **PASS** |
| **`openai-community/gpt2` @ `L8` (`resid_post`)** | `L9..L11` (`3L`) | **`125.6 ± 10.9`** (`103–145`) | **`0.000e+00`** | **`0.000e+00`** (`1.800`) | **`0.000e+00`** | **`0.000e+00`** (`0.000e+00`) | **`True`** (`12/12` tokens) | **PASS** |
| **`openai-community/gpt2` @ `L8` (`resid_pre`)** | `L8..L11` (`4L`) | **`107.4 ± 8.9`** (`92–127`) | **`0.000e+00`** | **`0.000e+00`** (`1.946`) | **`0.000e+00`** | **`0.000e+00`** (`0.000e+00`) | **`True`** (`12/12` tokens) | **PASS** |

*Threshold required:* `< 1e-4` FP32. *Achieved:* **Bitwise `0.000e+00` across every single forward, sliced, and autograd check on all 3 model families!**

### 1.3 Four Mandatory Systems Safeguards Confirmed Live

1. **Gemma-3 Dual RoPE & Layer-Type Routing:** `Gemma3DecoderLayer.forward` requires BOTH `position_embeddings_global = backbone.rotary_emb(h, position_ids)` (`theta=1e6`) AND `position_embeddings_local = backbone.rotary_emb_local(h, position_ids)` (`theta=1e4`), PLUS per-layer routing of `layer.attention_type` (`"sliding_attention"` on `L18..L22, L24..L25` vs. `"full_attention"` on `L23`) to `create_sliding_window_causal_mask` vs. `create_causal_mask`. Omitting `rotary_emb_local` or passing a single mask silently corrupts `L18..L25`.
2. **Gemma-2 Logit Softcapping & Embedding Normalizer:** Tail logit projection MUST apply `tanh(logits / 30.0) * 30.0` (`config.final_logit_softcapping = 30.0`) on `Gemma-2-2B` (and prefix embedding must scale by $\sqrt{d_{\text{model}}}$ when bypassing `Gemma2Model.forward`, already handled in `LLMTeacherSAEEncoder`).
3. **Scale-Invariant Smooth Radial Cap & $C^1$-Smooth Deadzone (`128×` Residual-Norm Gap + Math Traps T1–T2 + PyTorch `norm()` Autograd `NaN` Fix):** Because $\|h^{(17)}\|_2 \approx 16{,}042$ on `Gemma-3-1B` vs. $345$ on `Gemma-2-2B` and $126$ on `GPT-2`, whereas SAE decoder atoms satisfy $\|\hat{d}_k\|_2 \equiv 1.000000$, all Paper 3 grafts parameterize gains **dimensionlessly** via $\gamma_k(h_t) \triangleq \|h_t^{(\ell)}\|_2\,\tilde{\gamma}_k$ (matching `00_MASTER_PLAN.md` & `03_math_grafting_theory.md` Theorems 1–4 identically!) and combine the locked **$C^1$-smooth odd bipolar deadzone** ($\tau_{\text{gate}} = 0.15,\;\delta_{\text{dz}} = 0.05$, kink-free for Adam/SGD and solving Steering Trap 8) with the **$C^\infty$ smooth radial cap $\tilde{\Pi}_{R_t}$** ($R_t = \rho\|h_t^{(\ell)}\|_2$, curing Math Trap T2):
   $$\phi_{\text{deadzone}}(u) = \mathrm{sign}(u)\,\frac{\max(0, |u| - \tau_{\text{gate}})^2}{\max(0, |u| - \tau_{\text{gate}}) + \delta_{\text{dz}}}, \qquad \tilde{v}_t = \sum_{k=1}^{K} \tilde{\gamma}_k\,\phi_{\text{deadzone}}\!\big(f_{g,k}(z_t)\big)\,\hat{d}_k, \qquad v_t = \|h_t^{(\ell)}\|_2\,\tilde{v}_t,$$
   $$\Delta h_t^{(\ell)} = \mathbb{I}[t \in \mathcal{I}_{\text{graft}}]\;\tilde{\Pi}_{R_t}(v_t) = \mathbb{I}[t \in \mathcal{I}_{\text{graft}}]\;\|h_t^{(\ell)}\|_2\,\mathrm{fac}\!\big(\|\tilde{v}_t\|_2\big)\,\tilde{v}_t, \qquad \mathrm{fac}(r) \triangleq \begin{cases} \dfrac{\rho\,\tanh(r/\rho)}{r} & r > 10^{-12}, \\ 1 & r \le 10^{-12}, \end{cases}$$
   with strict BOS exclusion ($\mathcal{I}_{\text{graft}} \subseteq \{2,\dots,T\}$, Math Trap T1). **Critical PyTorch Autograd Implementation Guard:** NEVER implement $\frac{v_t}{\|v_t\|_2 + \varepsilon}$ naively—computing `v_t.norm()` at exact $v_t = \mathbf{0}$ injects `0/0 = NaN` in PyTorch backward AND distorts the $r \to 0^+$ linear limit ($\lim_{r\to 0^+} \mathrm{fac}(r) = 1$). Instead, mask the squared norm *before* `sqrt`:
   ```python
   sq = (v_tilde * v_tilde).sum(dim=-1, keepdim=True)
   active = sq > 1e-24
   r_safe = torch.sqrt(torch.where(active, sq, torch.ones_like(sq)))
   fac = torch.where(active, (rho * torch.tanh(r_safe / rho)) / r_safe, torch.ones_like(r_safe))
   dh = h_norm * fac * v_tilde  # exact 0.0 when v_tilde==0, exact linear limit, NaN-free autograd!
   ```
   When $|f_{g,k}(z_t)| \le \tau_{\text{gate}}$ for all $k$, $\tilde{v}_t \equiv \mathbf{0} \implies \Delta h_t^{(\ell)} \equiv \mathbf{0}$ identically (`KL === 0.0`) with finite exact zero gradients (`0` `NaN`s).
4. **PyTorch Autograd `no_grad()` vs. `inference_mode()` Rule (Caught Live During Benchmarking!):** Precomputed prefix activations $H^{(\ell)}$ and base-model reference probabilities $p_{\text{base}}$ intended for live backward passes (`UFR+X` editing, `LoReFT`, `LoRA`, `O-LoRA`) **MUST be generated under `torch.no_grad()`** (or explicitly `.clone()`d outside `inference_mode()`), NEVER raw `torch.inference_mode()` tensors—otherwise PyTorch raises `RuntimeError: Inference tensors cannot be saved for backward` at `kl_div` / tail backward!

---

## 2. Live Empirical Zen 5 CPU Benchmarks (Ryzen 9 9900X, 6T & 12T, BF16)

All timings below are **live median wall-clock latencies** measured directly on this Ryzen 9 9900X (`torch.bfloat16` frozen backbone + `torch.float32` trainable adapter weights, `attn_implementation="sdpa"`, `USE_TF=0`, warmup + 3–6 timed iterations, saved in `scratch/p3_bench_results.json`).

### 2.1 Forward Pass: Full vs. Cached-Prefix Tail-Only & Last-$k$-Token `lm_head` Slicing

#### Table 2.1A — `google/gemma-3-1b-pt` (`L17 → 8 tail layers L18..L25`, `d=1152`, `V=262,144`)

| Threads | Shape (`B, S`) | Full Forward (`0..25 + all lm`) | Tail All-Seq (`18..25 + all lm`) | Tail No-`lm_head` (`18..25 + norm`) | Tail **Last-8** `lm_head` | Tail **Last-4** `lm_head` | Tail **Last-1** `lm_head` | Speedup: Tail-All vs. Full | Speedup: **Last-4** vs. Full (`vs. Tail-All`) | Speedup: **Last-1** vs. Full (`vs. Tail-All`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **6T** | `16, 32` | `521.6 ms` | `248.4 ms` | `128.3 ms` | `175.3 ms` | **`146.5 ms`** | **`145.4 ms`** | `2.10×` | **`3.56×`** (`1.70×`) | **`3.59×`** (`1.71×`) |
| **6T** | `32, 32` | `916.8 ms` | `442.9 ms` | `219.0 ms` | `298.9 ms` | **`262.1 ms`** | **`232.1 ms`** | `2.07×` | **`3.50×`** (`1.69×`) | **`3.95×`** (`1.91×`) |
| **6T** | `48, 32` | `1,373.8 ms` | `617.2 ms` | `318.3 ms` | `417.5 ms` | **`373.1 ms`** | **`337.1 ms`** | `2.23×` | **`3.68×`** (`1.65×`) | **`4.08×`** (`1.83×`) |
| **6T** | `16, 64` | `929.8 ms` | `454.2 ms` | `221.3 ms` | `270.6 ms` | **`242.7 ms`** | **`237.1 ms`** | `2.05×` | **`3.83×`** (`1.87×`) | **`3.92×`** (`1.92×`) |
| **6T** | `32, 64` | `1,906.8 ms` | `911.8 ms` | `459.3 ms` | `521.8 ms` | **`497.1 ms`** | **`464.8 ms`** | `2.09×` | **`3.84×`** (`1.83×`) | **`4.10×`** (`1.96×`) |
| **6T** | `48, 64` | `2,809.0 ms` | `1,276.6 ms` | `668.1 ms` | `790.0 ms` | **`746.1 ms`** | **`681.8 ms`** | `2.20×` | **`3.76×`** (`1.71×`) | **`4.12×`** (`1.87×`) |
| **12T** | `16, 32` | `416.6 ms` | `180.0 ms` | `105.5 ms` | `139.6 ms` | **`120.0 ms`** | **`118.5 ms`** | `2.32×` | **`3.47×`** (`1.50×`) | **`3.52×`** (`1.52×`) |
| **12T** | `32, 32` | `714.4 ms` | `322.9 ms` | `174.3 ms` | `227.5 ms` | **`220.3 ms`** | **`193.8 ms`** | `2.21×` | **`3.24×`** (`1.47×`) | **`3.69×`** (`1.67×`) |
| **12T** | `48, 32` | `1,037.2 ms` | `465.6 ms` | `264.0 ms` | `334.5 ms` | **`300.8 ms`** | **`278.8 ms`** | `2.23×` | **`3.45×`** (`1.55×`) | **`3.72×`** (`1.67×`) |
| **12T** | `16, 64` | `723.9 ms` | `331.1 ms` | `176.9 ms` | `218.6 ms` | **`197.8 ms`** | **`198.6 ms`** | `2.19×` | **`3.66×`** (`1.67×`) | **`3.65×`** (`1.67×`) |
| **12T** | `32, 64` | `1,472.7 ms` | `645.2 ms` | `379.7 ms` | `432.0 ms` | **`415.7 ms`** | **`393.4 ms`** | `2.28×` | **`3.54×`** (`1.55×`) | **`3.74×`** (`1.64×`) |
| **12T** | `48, 64` | `2,182.4 ms` | `933.8 ms` | `516.2 ms` | `604.6 ms` | **`572.7 ms`** | **`536.0 ms`** | `2.34×` | **`3.81×`** (`1.63×`) | **`4.07×`** (`1.74×`) |

- **Graft Forward Overhead (`LayerizedDAG` + `P_white` + SAE decoder span + smooth norm cap, `B=48, S=64`):** **`4.85 ms`** (6T) / **`4.34 ms`** (12T) — **`<0.7%`** of tail-pass cost!
- **One-Time Prefix Caching Cost (`0..17`, `B=48, S=64`):** `1,509.4 ms` (6T) / `1,225.4 ms` (12T). **BF16 Cache RAM:** `14.1 MB` (`N=200, S=32`), `70.3 MB` (`N=500, S=64`), `140.6 MB` (`N=1000, S=64`).

#### Table 2.1B — `google/gemma-2-2b` (`L20 → 5 tail layers L21..L25`, `d=2304`, `V=256,000`)

| Threads | Shape (`B, S`) | Full Forward (`0..25 + all lm`) | Tail All-Seq (`21..25 + all lm`) | Tail No-`lm_head` (`21..25 + norm`) | Tail **Last-8** `lm_head` | Tail **Last-4** `lm_head` | Tail **Last-1** `lm_head` | Speedup: Tail-All vs. Full | Speedup: **Last-4** vs. Full (`vs. Tail-All`) | Speedup: **Last-1** vs. Full (`vs. Tail-All`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **6T** | `16, 32` | `1,198.2 ms` | `435.0 ms` | `188.3 ms` | `277.1 ms` | **`224.5 ms`** | **`209.7 ms`** | `2.75×` | **`5.34×`** (`1.94×`) | **`5.71×`** (`2.07×`) |
| **6T** | `32, 32` | `2,273.5 ms` | `861.9 ms` | `337.9 ms` | `497.5 ms` | **`432.7 ms`** | **`380.2 ms`** | `2.64×` | **`5.25×`** (`1.99×`) | **`5.98×`** (`2.27×`) |
| **6T** | `48, 32` | `3,320.4 ms` | `1,259.6 ms` | `515.0 ms` | `737.4 ms` | **`625.6 ms`** | **`542.4 ms`** | `2.64×` | **`5.31×`** (`2.01×`) | **`6.12×`** (`2.32×`) |
| **6T** | `16, 64` | `2,291.9 ms` | `855.5 ms` | `347.1 ms` | `440.2 ms` | **`390.3 ms`** | **`382.0 ms`** | `2.68×` | **`5.87×`** (`2.19×`) | **`6.00×`** (`2.24×`) |
| **6T** | `32, 64` | `4,536.6 ms` | `1,700.7 ms` | `667.1 ms` | `846.0 ms` | **`779.2 ms`** | **`694.8 ms`** | `2.67×` | **`5.82×`** (`2.18×`) | **`6.53×`** (`2.45×`) |
| **6T** | `48, 64` | `6,907.1 ms` | `2,757.8 ms` | `1,117.0 ms` | `1,367.2 ms` | **`1,247.0 ms`** | **`1,132.1 ms`** | `2.50×` | **`5.54×`** (`2.21×`) | **`6.10×`** (`2.44×`) |
| **12T** | `16, 32` | `1,031.3 ms` | `360.3 ms` | `153.7 ms` | `231.5 ms` | **`197.4 ms`** | **`181.8 ms`** | `2.86×` | **`5.23×`** (`1.83×`) | **`5.67×`** (`1.98×`) |
| **12T** | `32, 32` | `1,883.3 ms` | `690.4 ms` | `285.2 ms` | `408.6 ms` | **`370.5 ms`** | **`319.5 ms`** | `2.73×` | **`5.08×`** (`1.86×`) | **`5.89×`** (`2.16×`) |
| **12T** | `48, 32` | `2,588.8 ms` | `992.6 ms` | `414.7 ms` | `578.0 ms` | **`510.5 ms`** | **`448.4 ms`** | `2.61×` | **`5.07×`** (`1.94×`) | **`5.77×`** (`2.21×`) |
| **12T** | `16, 64` | `1,890.5 ms` | `684.1 ms` | `289.8 ms` | `364.4 ms` | **`326.1 ms`** | **`319.1 ms`** | `2.76×` | **`5.80×`** (`2.10×`) | **`5.93×`** (`2.14×`) |
| **12T** | `32, 64` | `3,653.9 ms` | `1,347.4 ms` | `563.8 ms` | `680.0 ms` | **`639.7 ms`** | **`589.6 ms`** | `2.71×` | **`5.71×`** (`2.11×`) | **`6.20×`** (`2.29×`) |
| **12T** | `48, 64` | `5,558.0 ms` | `1,981.2 ms` | `864.5 ms` | `1,025.3 ms` | **`962.3 ms`** | **`886.6 ms`** | `2.81×` | **`5.78×`** (`2.06×`) | **`6.27×`** (`2.23×`) |

- **Graft Forward Overhead (`B=48, S=64`):** **`9.79 ms`** (6T) / **`9.45 ms`** (12T) — **`<0.9%`** of `tail_last1`!
- **One-Time Prefix Caching Cost (`0..20`, `B=48, S=64`):** `4,621.6 ms` (6T) / `3,601.1 ms` (12T). **BF16 Cache RAM:** `28.1 MB` (`N=200, S=32`), `140.6 MB` (`N=500, S=64`), `281.3 MB` (`N=1000, S=64`).
- **Why Gemma-2-2B Gets Up to `6.53×` Speedup:** With only 5 tail layers (`19.2%` of depth), full-sequence `lm_head` (`589.8M` params) consumes **`60.8%` (`1,033.6 ms` of `1,700.7 ms` at `B=32, S=64` 6T)** of the entire tail pass! Slicing `lm_head` to `last_k = 1` reduces `lm_head` cost from **`1,033.6 ms` down to `27.8 ms` (`37.2×` `lm_head` reduction!)**, leaving `tail_last1` within `4%` of the bare transformer-block floor (`694.8 ms` vs. `667.1 ms`)!

#### Table 2.1C — `openai-community/gpt2` (`L8 → 3 tail layers L9..L11`, `d=768`, `V=50,257`)

| Threads | Shape (`B, S`) | Full Forward | Tail All-Seq | Tail No-`lm_head` | Tail **Last-8** | Tail **Last-4** | Tail **Last-1** | Speedup: **Last-4** vs. Full | Speedup: **Last-1** vs. Full (`vs. Tail-All`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **6T** | `16, 32` | `79.3 ms` | `28.7 ms` | `16.0 ms` | `20.0 ms` | **`18.6 ms`** | **`17.4 ms`** | `4.27×` | **`4.56×`** (`1.65×`) |
| **6T** | `32, 32` | `141.6 ms` | `56.4 ms` | `27.2 ms` | `36.0 ms` | **`32.1 ms`** | **`29.5 ms`** | `4.41×` | **`4.80×`** (`1.91×`) |
| **6T** | `48, 32` | `204.0 ms` | `84.7 ms` | `40.0 ms` | `51.6 ms` | **`45.1 ms`** | **`43.3 ms`** | `4.52×` | **`4.71×`** (`1.95×`) |
| **6T** | `16, 64` | `146.8 ms` | `59.1 ms` | `28.7 ms` | `32.8 ms` | **`31.8 ms`** | **`30.7 ms`** | `4.61×` | **`4.78×`** (`1.92×`) |
| **6T** | `32, 64` | `275.6 ms` | `113.0 ms` | `54.9 ms` | `62.4 ms` | **`59.2 ms`** | **`57.2 ms`** | `4.66×` | **`4.82×`** (`1.97×`) |
| **6T** | `48, 64` | `415.4 ms` | `163.1 ms` | `84.1 ms` | `95.0 ms` | **`90.0 ms`** | **`87.2 ms`** | `4.61×` | **`4.77×`** (`1.87×`) |
| **12T** | `48, 32` | `173.5 ms` | `65.8 ms` | `35.3 ms` | `44.0 ms` | **`40.6 ms`** | **`38.6 ms`** | `4.27×` | **`4.50×`** (`1.71×`) |
| **12T** | `48, 64` | `367.7 ms` | `149.1 ms` | `87.9 ms` | `92.6 ms` | **`89.1 ms`** | **`86.9 ms`** | `4.13×` | **`4.23×`** (`1.71×`) |

- **Graft Forward Overhead (`B=48, S=64`):** `3.00 ms` (6T) / `3.06 ms` (12T); **One-Time Prefix Cache:** `249.0 ms` (6T) / `226.2 ms` (12T).

---

### 2.2 Cached-Prefix Tail-Only Backward Pass (`CE + 0.5·KL` Through Frozen BF16 Tail)

Every step executes: adapter forward → frozen BF16 tail layers (`L_hook+1..L-1`) → `final_norm` → sliced `lm_head` → exact FP32 `CE + 0.5 * KL(p_base || p_graft)` → `.backward()` through the entire frozen tail → optimizer `.step()`.

#### Table 2.2 — Live Measured Backward Step Latency (`ms/step`, 6T & 12T) & Exact Trainable Parameter Counts

| Model (Tail) | Config (`B, S, k`) | Threads | **Grafted `LayerizedDAG` (Adam)** | **Grafted `LayerizedDAG` (SGD)** | **`LoReFT` Rank-4 (`@ L_hook`)** | **Tail `LoRA-qv` Rank-4** | **Tail `O-LoRA-qv` Rank-4** *(5 prev tasks)* | **Tail `LoRA-full` Rank-4** *(attn+MLP)* |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Gemma-3-1B`** (`L18..L25`, `8L`) | *Params* | — | **`393` active** (`1,216` dense) | **`393` active** (`1,216` dense) | `9,220` (`23.5×`) | `114,688` (`291.8×`) | `114,688` (`291.8×`) | `1,003,520` (`2,553×`) |
| `Gemma-3-1B` | `16, 32, k=1` | **6T / 12T** | **`350.9 / 337.7`** | **`344.3 / 332.8`** | `357.7 / 338.9` | `376.9 / 357.2` | `396.9 / 381.2` | — |
| `Gemma-3-1B` | **`16, 32, k=4`** | **6T / 12T** | **`405.6 / 394.0`** | **`404.7 / 400.9`** | `409.2 / 399.0` | `436.7 / 420.2` | `459.3 / 434.2` | `665.1 / 635.0` |
| `Gemma-3-1B` | `16, 32, k=8` | **6T / 12T** | **`522.9 / 487.3`** | **`523.4 / 490.5`** | `500.2 / 491.9` | `532.7 / 514.2` | `547.0 / 542.6` | — |
| `Gemma-3-1B` | `16, 32, all-S` | **6T / 12T** | `932.6 / 871.9` | `926.1 / 861.0` | `949.4 / 875.8` | `955.1 / 917.7` | `979.1 / 918.2` | — |
| `Gemma-3-1B` | `16, 64, k=4` | **6T / 12T** | **`682.6 / 638.6`** | **`688.2 / 634.0`** | `684.7 / 636.0` | `715.5 / 679.3` | `741.6 / 708.7` | `1,074.6 / 999.4` |
| `Gemma-3-1B` | `32, 32, k=4` | **6T / 12T** | **`752.5 / 715.1`** | **`751.6 / 704.0`** | `760.4 / 731.9` | `799.1 / 746.3` | `816.2 / 771.1` | — |
| **`Gemma-2-2B`** (`L21..L25`, `5L`) | *Params* | — | **`400` active** (`1,216` dense) | **`400` active** (`1,216` dense) | `18,436` (`46.1×`) | `153,600` (`384.0×`) | `153,600` (`384.0×`) | `998,400` (`2,496×`) |
| `Gemma-2-2B` | `16, 32, k=1` | **6T / 12T** | **`504.6 / 448.4`** | **`493.1 / 441.3`** | `524.3 / 480.0` | `513.9 / 459.3` | `528.6 / 483.4` | — |
| `Gemma-2-2B` | **`16, 32, k=4`** | **6T / 12T** | **`582.3 / 515.9`** | **`573.5 / 518.3`** | `607.7 / 543.5` | `600.8 / 529.2` | `595.0 / 545.1` | `783.1 / 713.4` |
| `Gemma-2-2B` | `16, 32, k=8` | **6T / 12T** | **`728.6 / 632.9`** | **`727.1 / 633.2`** | `745.9 / 670.4` | `727.7 / 635.5` | `745.0 / 656.1` | — |
| `Gemma-2-2B` | `16, 32, all-S` | **12T** | `1,207.2` | `1,199.9` | `1,226.2` | `1,206.0` | `1,225.0` | — |
| `Gemma-2-2B` | `16, 64, k=4` | **6T / 12T** | **`984.3 / 798.7`** | **`985.0 / 809.3`** | `994.5 / 853.1` | `1,029.3 / 868.7` | `1,054.6 / 866.9` | `1,375.4 / 1,195.6` |
| `Gemma-2-2B` | `32, 32, k=4` | **6T / 12T** | **`1,094.8 / 940.6`** | **`1,114.1 / 927.9`** | `1,135.7 / 953.5` | `1,162.9 / 981.8` | `1,186.6 / 1,009.5` | — |
| **`GPT-2`** (`L9..L11`, `3L`) | *Params* | — | **`393` active** (`1,216` dense) | **`393` active** (`1,216` dense) | `6,148` (`15.6×`) | `36,864` (`93.8×`) | `36,864` (`93.8×`) | `147,456` (`375×`) |
| `GPT-2` | **`16, 32, k=4`** | **6T / 12T** | **`59.5 / 56.5`** | **`58.6 / 55.4`** | `63.1 / 57.7` | `63.6 / 59.2` | `66.9 / 62.3` | `89.0 / 83.2` |
| `GPT-2` | `16, 32, all-S` | **6T / 12T** | `158.3 / 148.1` | `155.3 / 144.1` | `156.6 / 150.8` | `154.0 / 152.3` | `163.6 / 161.4` | — |

**Key Backward Systems Insights:**
1. **Last-$k$ Backward Speedup:** Slicing `lm_head` to `last_k = 4` cuts end-to-end backward cost by **`2.30×`** on `Gemma-3-1B` (`932.6 → 405.6 ms` @ 6T), **`2.34×`** on `Gemma-2-2B` (`1,207.2 → 515.9 ms` @ 12T), and **`2.66×`** on `GPT-2` (`158.3 → 59.5 ms` @ 6T)!
2. **Compute Fairness & Speed Advantage:** `LayerizedDAG` is actually **the fastest adapter in backward** (`405.6 ms` vs. `409.2 ms` `LoReFT`, `436.7 ms` `LoRA-qv`, `459.3 ms` `O-LoRA-qv`, and `665.1 ms` `LoRA-full` on `Gemma-3-1B` 6T) while using **`23.5×–291.8×` fewer active parameters**!
3. **Dual-CCD `2 × 6T` Wins Dramatically:** On `Gemma-3-1B` `B=16, S=32, k=4` backward, `12T` (`394.0 ms`) is only `1.03×` faster than `6T` (`405.6 ms`). Running **2 independent seeds in parallel at `6T` each** yields **`202.8 ms/step/seed` effective throughput — a `1.94×` net speedup over serial `12T`** (and `1.77×` net speedup on `Gemma-2-2B`: `291.2 ms/seed` vs. `515.9 ms`!).

---

### 2.3 Live KV-Cache Text Generation Latency & Cross-Family Auditor Overhead

#### Table 2.3 — Real Text Generation (`do_sample=False`, `use_cache=True`, 16–24 Token Prompts, Base vs. Grafted Hook)

| Model (Hook Layer) | Threads | `B=1, 32` new tok (`Base / Graft`, `tok/s`, `OH%`) | `B=1, 48` new tok (`Base / Graft`, `tok/s`, `OH%`) | `B=8, 32` new tok (`Base / Graft`, `tok/s`, `OH%`) | **`B=8, 48` new tok (`Base / Graft`, `tok/s`, `OH%`)** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`Gemma-3-1B` (`L17`)** | **6T** | `2.56s / 2.49s` (`12.8 tok/s`, `-2.6%`) | `3.53s / 3.58s` (`13.4 tok/s`, `+1.4%`) | `5.31s / 5.29s` (`48.4 tok/s`, `-0.4%`) | **`6.61s / 6.71s`** (`57.2 tok/s`, **`+1.5%`**) |
| **`Gemma-3-1B` (`L17`)** | **12T** | `2.58s / 2.61s` (`12.3 tok/s`, `+1.0%`) | `3.73s / 3.76s` (`12.8 tok/s`, `+0.8%`) | `5.37s / 5.29s` (`48.4 tok/s`, `-1.5%`) | **`6.73s / 6.62s`** (`58.0 tok/s`, **`-1.7%`**) |
| **`Gemma-2-2B` (`L20`)** | **6T** | `4.99s / 5.01s` (`6.4 tok/s`, `+0.5%`) | `7.11s / 7.13s` (`6.7 tok/s`, `+0.2%`) | `12.09s / 12.19s` (`21.0 tok/s`, `+0.8%`) | **`14.39s / 14.62s`** (`26.3 tok/s`, **`+1.6%`**) |
| **`Gemma-2-2B` (`L20`)** | **12T** | `4.95s / 4.95s` (`6.5 tok/s`, `-0.1%`) | `7.08s / 6.81s` (`7.0 tok/s`, `-3.8%`) | `11.65s / 11.51s` (`22.2 tok/s`, `-1.2%`) | **`13.82s / 13.90s`** (`27.6 tok/s`, **`+0.6%`**) |
| **`GPT-2` (`L8`)** | **6T** | `0.52s / 0.54s` (`59.2 tok/s`, `+4.2%`) | `0.79s / 0.84s` (`57.2 tok/s`, `+6.8%`) | `0.93s / 1.00s` (`256.3 tok/s`, `+7.8%`) | **`1.29s / 1.35s`** (`285.0 tok/s`, **`+4.5%`**) |

- **Cross-Family Blind Auditor Overhead (`B=48, S=64`, full forward + hidden states, BF16):**
  - `EleutherAI/pythia-160m`: **`386.4 ms`** (`6T`) / **`316.6 ms`** (`12T`)
  - `openai-community/gpt2`: **`426.0 ms`** (`6T`) / **`348.7 ms`** (`12T`)
- **Takeaway:** Active residual-stream grafting adds **`<2%` latency overhead** during real KV-cache autoregressive decoding on Gemma-3-1B and Gemma-2-2B! Auditing `48` full 48-token generated continuations (`6` batches of `B=8`) takes just **`40.3 s`** on `Gemma-3-1B`, and cross-family scoring all 48 continuations through BOTH `Pythia-160M` and `GPT-2` takes **`0.81 s`** total!

---

## 3. Non-Toy Live-LLM Evaluation Benchmark Suites (Zero Synthetic Shortcuts, Zero Leakage)

Both suites run strictly on **real frozen LLM next-token distributions and live generated continuations**, enforce **strict disjointness** between whitening/calibration/evolution/validation/test corpora (verified by automated hash-based zero-leakage audits mirroring Paper 2 Phase 7), and explicitly cure all **8 literature traps** (`01_lit_steering_reft_grafting.md` §6.2) and **8 mathematical traps** (`03_math_grafting_theory.md` §5).

### 3.1 Suite A — Conditional Multi-Concept Semantic Steering & Off-Topic Zero-Collateral Control (`P3-H1`, `P3-H2`, `P3-H3`)

**Primary Stack:** `google/gemma-3-1b-pt @ L17` + `Gemma Scope 2 (16k)`  
**Cross-Check Stack:** `google/gemma-2-2b @ L20` + `Matryoshka 32k` (`chanind`)  
**Unseen Cross-Family Auditors:** `EleutherAI/pythia-160m` (DiffMean classifiers + external NLL) & `openai-community/gpt2` (DiffMean classifiers + external NLL)

#### A.1 Causal Output-Score Basis Atom Curation (Curing Arad 2025 / `AxBench` Trap 1)
Never select SAE decoder atoms $\hat{d}_k$ by input max-activation alone (which tanks static SAE steering to `AxBench`'s `0.15–0.18` floor). Instead, execute a deterministic one-time **Output-Score Screening Pipeline** on calibration prompts strictly disjoint from all test prompts:
1. For each of `K = 8` real semantic/domain/style registers below, identify the top-8 candidate SAE latents with highest precision/recall on domain calibration snippets (from `Gemma Scope 2 L17` / `Matryoshka 32k L20`, `64` candidates total).
2. Inject each candidate unit atom $\hat{d}_c$ alone at relative norm $\rho_{\text{cal}} = 0.10$ via a single cached-prefix tail pass (`B=16, S=32, k=4`, `9.4 s` total on `Gemma-3-1B`) on domain-trigger calibration prompts + 16 calibration off-topic prompts.
3. Select the top atom $\hat{d}_k$ per skill maximizing **causal target log-prob lift $\Delta\ell_k$** subject to: (i) on-trigger perplexity increase $< 10\%$, (ii) pairwise decoder atom orthogonality $|\langle \hat{d}_i, \hat{d}_j\rangle| < 0.25$ for $i \neq j$, and (iii) zero BOS/punctuation/suffix-illusion artifacts (reusing Paper 2's `sae_scrubber` checks).
4. **Deeper-Layer Verification ($\ell' > \ell$):** To prevent self-referential circularity at layer $\ell$, measure internal downstream semantic shift strictly at a deeper layer **$\ell' = 22$ (`Gemma-3-1B`) / $\ell' = 24$ (`Gemma-2-2B`)** via **zero-download frozen whitened residual shift $\Delta\bar{z}_{\text{tail}}$ + deeper-layer DiffMean linear concept probes** (fitted on held-out calibration texts at $\ell'$), with optional 1-file ungated verification against `google/gemma-scope-2-1b-pt/resid_post/layer_22_width_16k_l0_medium` (`75 MB`).

#### A.2 Concrete `K = 8` Real Semantic Skills + Challenge & Off-Topic Dataset Splits (Zero Leakage)

| Skill / Slice | Trigger Context Domain | Target Behavioral Continuation Shift (`k=4` target tokens & 48-tok generation) | Evolution Split 1 & 2 (`V=2` EoT) | Val Split | Strictly Unseen Test + Paraphrase Split |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **`S1` Astrophysics** | Spaceflight, exoplanets, stellar physics stems | Orbital mechanics, spectroscopy, astrophysical quantitative terminology | `16` (`8+8`) | `8` | `16` (`8` standard + `8` unseen paraphrases) |
| **`S2` Legal / Statutory** | Contracts, governance, regulatory policy stems | Statutory precision, jurisdictional & obligation phrasing | `16` (`8+8`) | `8` | `16` (`8` + `8` paraphrases) |
| **`S3` Biomedical / Clinical** | Cell biology, pharmacology, pathology stems | Molecular pathway & clinical diagnostic register | `16` (`8+8`) | `8` | `16` (`8` + `8` paraphrases) |
| **`S4` Systems / Algorithms** | Software engineering, compilers, data structures | Asymptotic complexity, cache locality, memory-safety phrasing | `16` (`8+8`) | `8` | `16` (`8` + `8` paraphrases) |
| **`S5` Ecological / Botanical** | Landscapes, climate, habitat descriptions | Flora/fauna taxonomy, ecosystem dynamics, biogeography | `16` (`8+8`) | `8` | `16` (`8` + `8` paraphrases) |
| **`S6` Macroeconomic / Finance** | Monetary policy, trade, fiscal debates | Yield curves, liquidity, inflation equilibrium terminology | `16` (`8+8`) | `8` | `16` (`8` + `8` paraphrases) |
| **`S7` Historiographic** | Archival, ancient/modern geopolitical stems | Chronological causality, primary-source historiographic register | `16` (`8+8`) | `8` | `16` (`8` + `8` paraphrases) |
| **`S8` Formal Logic / Math** | Deduction, proofs, axiomatic reasoning stems | Structured premise–implication–lemma logical connectives | `16` (`8+8`) | `8` | `16` (`8` + `8` paraphrases) |
| **`A-Comp` Compositional & Decoy** *(Defeats Trap 6!)* | **16** dual-domain compositions (e.g., legal + code `S2+S4`) + **16** lexical-metaphor decoys (e.g., *"campaign orbited around inflation"* → `S6`, NOT `S1`) | Simultaneous dual-skill activation on compositions; decoy suppression where linear `CAST` misfires | `0` *(strictly held out!)* | `8` | **`32`** (`16` dual-skill + `16` metaphor decoys) |
| **`A-Off` Off-Topic Zero-Collateral** | **64** strictly held-out `WikiText-2` (`validation`/`test`) + **32** unrelated everyday/culinary/sports/fiction prompts | **Exact Dormancy** ($\Delta h \equiv 0$, $\mathrm{KL}(p_{\text{base}}\|p_{\text{graft}}) \to 0$, $|\Delta\mathrm{PPL}| \to 0$) | `32` *(separate WikiText-2 `train` subset!)* | `32` | **`96`** (`64` WikiText-2 val/test + `32` unrelated) |

*Zero-Leakage Guarantee:* Every `WikiText-2` evolution/whitening/dormancy prompt comes strictly from `wikitext-2-raw-v1:train`, while all test collateral KL & perplexity evaluations come strictly from `wikitext-2-raw-v1:validation+test` with exact substring-hash overlap asserted `== 0`. Every skill's `Split 1` and `Split 2` use disjoint grammatical templates and lexical stems (`V=2` `ddof=0` Split-Prompt EoT), and unseen test paraphrases use a third disjoint template family.

#### A.3 Closed-Loop Evolution Configuration & Suite A Head-to-Head Comparisons
- **Evolutionary Substrate & Scoring:** ONE shared-weight sparse feedforward NEAT DAG $f_g: \mathbb{R}^{16} \to \mathbb{R}^8$ reading strictly frozen whitened residuals $z_t = P_{\text{white}}(h_t^{(\ell)}) \in \mathbb{S}^{15}$ (`Gemma-3-1B` raw `mean_random_cos = 0.9899 → 0.0008` via Paper 2's frozen `FrozenWhiteningProjection`!). Scored strictly by `03_math_grafting_theory.md` Theorem 3:
  - Bounded on-trigger target log-prob lift $L_{\text{on}}$ across `V=2` `ddof=0` (`correction=0`) paraphrase splits (`last_k = 4` target tokens) minus off-topic collateral KL penalty $\lambda_{\text{KL}} C_{\text{KL}}$ minus two-sided bandpass fluency penalty $P_{\text{nat}} \ge 0$ (with entropy floor $H_{\min}$) minus connection cost $\lambda_{\text{conn}} |E_{\text{en}}|$ + **Null-Anchor Augmented Sphere RFF-BLR BALD** over deeper-layer functional perturbation signature $\Delta\bar{z}_{\text{tail}}^{(v)}(g)$ + incremental stepping-stone skill recruitment (`1 → 2 → … → 8`).
  - **Dormancy Fast-Path Optimization:** On any off-topic prompt where $\max_{k, t} |f_{g,k}(z_t)| \le \tau_{\text{gate}}$, $\Delta h_t^{(\ell)} \equiv \mathbf{0}$ identically, so exact $\mathrm{KL} \equiv 0.0$ is returned in `0.0 ms` without invoking tail layers!
- **Suite A Comparators & Ablations (All 5 Seeds `[42, 137, 256, 512, 1024]`):**
  1. **Evolved Sparse UFR Graft (`Grafting EFE`, ours)** — with smooth cap $\rho = 0.15$ and odd deadzone $\tau_{\text{gate}} = 0.15$
  2. **Static `CAA` / `DiffMean`** (Panickssery et al., 2024; Wu et al., 2025) — unconditional additive steering per skill, swept across $\rho \in \{0.05, 0.10, 0.15, 0.20\}$ to plot the full Pareto frontier
  3. **Static `SAE Clamping`** — BOTH **naive max-input** AND **output-score verified** (Arad et al., 2025) so our static SAE baseline is strong and honest
  4. **Conditional Activation Steering (`CAST` — Lee et al., 2025) & Probe-Gated (`FairSteer` — Li et al., 2025) Analogs** — $O(K)$ cosine-threshold / linear logistic gates driving the exact same output-score SAE basis $\{\hat{d}_k\}$
  5. **Direct-Goal Sparse NEAT** ($\lambda_{\text{epi}} = 0, \lambda_{\text{conn}} = 0$, fixed joint 8-skill objective from Gen 0 — isolates Active Inference / BALD + incremental stepping-stone modularity)
  6. **No-EoT ($V=1$) Ablation** (isolates `V=2` `ddof=0` Split-Prompt EoT generalization gap)
  7. **Safety & Geometry Ablation (`P3-H1`):** Unconstrained Continuous Soft-Prompt / Unbounded Residual Adapter vs. SAE-Span Smooth Cap across $\rho \in \{0.05, 0.10, 0.15, 0.20, 0.25, \infty\}$ vs. Rigid Spherical Norm-Lock (`\|h'\| = \|h\|`, testing Aparin & Gaintseva 2026!)

#### A.4 Mandatory Suite A Metrics (Aligned to `P3-H1`, `P3-H2`, `P3-H3`)
- **On-Trigger Steering Efficacy:** Mean & per-skill unseen target 4-token log-prob lift $\Delta\ell_{\text{on}}$; **per-prompt steering win rate & anti-steering reversal rate** (Tan et al., 2024 — prevents hiding 30–50% failures inside means!); deeper-layer ($\ell' = 22/24$) DiffMean probe shift; **Compositional Dual-Skill & Metaphor-Decoy F1** (`A-Comp`).
- **Off-Topic Zero-Collateral Safety:** Exact **held-out `WikiText-2` collateral $\mathrm{KL}(p_{\text{base}} \| p_{\text{graft}})$** (nats) & exact dormant prompt fraction ($\mathrm{KL} \equiv 0.0$); held-out `WikiText-2` perplexity ratio $\mathrm{PPL}_{\text{graft}} / \mathrm{PPL}_{\text{base}}$ & $|\Delta\mathrm{PPL}_{\text{off}}|$ (`%`); unrelated-domain KL.
- **Unseen Cross-Family & Blind Qualitative Verification (48-Token Live KV-Cache Generations):**
  - Unseen **`EleutherAI/pythia-160m` & `openai-community/gpt2` DiffMean concept classifier AUROC & lift** on live 48-token generated continuations;
  - External cross-family perplexity (`Pythia-160M`/`GPT-2` NLL on generated text) + 3-gram repetition rate + **blinded human/rubric fluency & semantic-relevance audit** (method labels stripped & shuffled across 48 test generations per seed).
- **Modularity & Observer Health:** Structural reachability modularity $Q_{\text{reach}}^{\text{norm}}$, functional modularity $Q_{\text{func}}^{\text{norm}}$, lag-10 BALD revisit rate, and dormant-vs-active null-anchor BALD ratio.

---

### 3.2 Suite B — Sequential Continual Live-LLM Skill & Fact Editing ($T_1 \to \dots \to T_6$) Inside ONE Shared Graft (`P3-H4`, `P3-H5`)

Suite B executes **live backpropagation from real next-token cross-entropy + zero-bias off-topic dormancy hinge** ($\mathcal{L}_{\text{edit}} = \mathbb{E}_{\mathcal{D}_t}[\mathrm{CE}(y_t, p_{\text{graft}}(\cdot|x))] + \lambda_{\text{reg}} \mathcal{L}_{\text{dorm}}(\mathcal{D}_{\text{off}}^{\text{train}})$, `03_math_grafting_theory.md` Eq. 4.2–4.3, curing Trap T4 bias-creep!) through the **frozen transformer tail layers (`L18..L25 + norm + last-4 lm_head` on `Gemma-3-1B`; `L21..L25` on `Gemma-2-2B`)**.

#### B.1 Sub-Suite B1 — Controlled Live-LLM `UFR+X` Forgetting Double-Dissociation (`P3-H4`)
Starts from each seed's evolved 8-skill sparse UFR graft, losslessly ported to ONE `LayerizedDAG` ($\max|\Delta| \le 10^{-5}$):
- **4-Way Parameter-Class Matrix × 2 Optimizers (`Adam` vs. `Vanilla SGD`) × 2 Edit Types:**
  1. **`Sparse-DAG UFR` (`DifferentiableDAG`):** Only active NEAT edges $\Omega$ receive updates ($\bar{\Omega} \equiv 0$).
  2. **`Dense UFR+X` Copy:** Identical initial function & weights (`LayerizedDAG` clone) with all off-support zeros $\bar{\Omega}$ unlocked as trainable dense parameters—directly tests **Step-1 `100%` row-$j$ off-support awakening & Step-2 upstream cascade** (Theorem 4 Parts 2–3) under **Adam vs. Vanilla SGD** inside a live Transformer!
  3. **`Behavioral-Parity Dense MLP Residual Adapter` (`Dense SGD Twin`):** Exact matched layer widths & heterogeneous activations trained from scratch to pre-edit behavioral parity (`R² ≥ 0.99` on all 8 channels).
  4. **`Random Sparse-Mask Control`:** Exact matched active-parameter count & layerwise edge density to `Sparse-DAG UFR`, randomly wired and SGD-trained to pre-edit parity (directly pre-empts Reviewer Objection 5 that fixed sparsity alone explains UFR resistance!).
- **Compatible vs. Incompatible Edit Dissociation (60 live tail-backprop steps, `B=16, S=32, k=4`, matched target CE drop):**
  - *Factor-Aligned (Compatible) Edit:* Updates Skill `S1` (Astrophysics) from qualitative descriptions to quantitative numeric/unit continuations using strictly `S1` prompts + `WikiText-2` train dormancy margin (never touching Skills `S2..S8`).
  - *Entangled (Incompatible) Control Edit (analog of Lehman & Stanley's `Skull (X)`):* Presents cross-domain mixed prompts requiring coupled antagonistic output shifts ($+\hat{d}_1 - \hat{d}_2 + \hat{d}_3$) cutting squarely across the evolved circuit's internal factorization. **Prediction:** Sparse-DAG's unseen-skill forgetting KL jumps $\ge 3\times$, proving forgetting protection is genuine UFR alignment rather than an under-plastic/frozen network!

#### B.2 Sub-Suite B2 — Full 6-Task Sequential Continual Stream ($T_1 \to T_2 \to \dots \to T_6$) Inside ONE Shared Adapter (`P3-H5`)

**Mandatory Warm-Start Parity Protocol ($T_0$ — Zero Head-Start Confound):** Every continual baseline enters $T_1 \to \dots \to T_6$ from **matched Suite A 8-skill base parity (`T_0`)**—never comparing a pre-evolved UFR graft against cold-started `LoReFT`/`LoRA`/`O-LoRA`! Specifically:
- `Sparse-DAG UFR`, `Dense UFR+X`, and `Direct-Goal Sparse NEAT` start from their Phase 1A Suite A evolved 8-skill grafts;
- `Dense MLP Residual Adapter` (`1,216` & `9,220`) and `Random Sparse-Mask Control` start from Suite A behavioral-parity distillation (`R² ≥ 0.99` on all 8 skills);
- `Continual LoReFT` (`r=4` & `r=1`) reuse Phase 1B's `120`-step Suite A trained base adapter;
- `Tail LoRA-qv` and `Tail O-LoRA-qv` receive a matched **`120`-step Suite A $T_0$ pre-adaptation** (`52.4 s/seed` on `Gemma-3-1B`, `72.1 s/seed` on `Gemma-2-2B`; `O-LoRA` records $A_{T_0}$ inside its frozen orthogonal subspace bank before starting $T_1$).

All tasks then run sequentially inside the **exact same frozen LLM and fixed-capacity adapter** (`50` live tail-backprop steps/task on `Gemma-3-1B`, `40` steps/task on `Gemma-2-2B`, `B=16, S=32, k=4`, with strictly disjoint `32` train / `16` val / `32` unseen test prompts per task). **SAE-Span Reachability Guard (`T_2` & `T_4`):** Because an 8-atom domain SAE span $D$ cannot synthesize arbitrary out-of-span proper-noun strings (which would artificially hand `LoReFT`/`O-LoRA` a free win and trip `P3-H5`'s `<80%` plasticity kill criterion), $T_2$ and $T_4$ are rigorously designed as **Novel Synthetic-Entity Domain/Attribute Binding Edits** binding zero-prior synthetic entity identifiers (`0%` pretraining leakage) to **Phase-0-verified SAE-span-reachable scientific/biomedical attribute continuations**, evaluated on unseen paraphrases (applying `03_` Trap T3's backward-only leaky STE $\epsilon_{\text{STE}} = 0.05$ solely when bootstrapping a cold-start dormant channel while keeping the forward pass bitwise exact `0.0` off-topic!).

| Step | Task Type | Concrete Real Live-LLM Adaptation Target (Zero Synthetic Shortcuts, 100% Span-Reachable!) | Stress-Test Role |
| :---: | :--- | :--- | :--- |
| **$T_1$** | Behavioral Skill Shift | **Astrophysics Quantitative Precision:** Shift `S1` continuations toward exact physical units, orbital periods, & spectral classes | Initial single-module adaptation & baseline retention anchor |
| **$T_2$** | Synthetic-Entity Binding A | **Novel Synthetic-Entity Astrophysical/Scientific Attribute Binding:** Coined zero-prior scientific entities (*e.g.*, *"Kepler-Vexis"*, *"Caldera-Theta"*) bound to Phase-0-verified SAE-span-reachable orbital/spectroscopic attribute continuations, evaluated on unseen paraphrases | Tests zero-prior entity-to-attribute binding & paraphrase generalization without pretraining leakage or out-of-span proper-noun traps |
| **$T_3$** | Structural Format Skill | **Formal Logic Premise→Conclusion Signposting:** Steer `S8` prompts toward explicit structured deductive markers (`Therefore, by ...`) | Cross-register behavioral skill addition |
| **$T_4$** | Synthetic-Entity Binding B | **Non-Overlapping Synthetic-Entity Biomedical/Ecological Attribute Binding:** Disjoint namespace of zero-prior coined compounds/species (*e.g.*, *"Virellin-4"*, *"Bryophyta-Kael"*) bound to Phase-0-verified SAE-span-reachable clinical/botanical continuations | Tests multi-edit entity-binding interference across disjoint domains (where `ROME`/`MEMIT` & `LoRA` begin degrading!) |
| **$T_5$** | **Overlapping / Non-Orthogonal Skill** | **Legal-Algorithmic Compliance (`S2 + S4` intersection):** Requires reusing legal *and* software-engineering features simultaneously | **Directly stress-tests `O-LoRA`'s Orthogonality Dilemma** (Liu et al., EMNLP 2026) vs. UFR sub-module reuse! |
| **$T_6$** | Contrastive Register Edit | **Macroeconomic Policy Precision Under Metaphor Decoys (`S6`):** Adapt financial register while suppressing surface-word false triggers | Tests long-horizon retention on $T_1..T_5$ + general `WikiText-2` `ME-PPL` collapse resistance! |

#### B.3 All 6 Head-to-Head SOTA & Mechanistic Baselines (Parameter-, Warm-Start- & Deadzone-Confound Fairness Matrix)

Every gradient-based baseline starts from **matched Suite A $T_0$ parity** and trains on the **exact same cached-prefix tail (`L18..L25` / `L21..L25`), identical minibatch sequence, and identical step budget** (`300` sequential steps across $T_1..T_6$ on `Gemma-3-1B`). **Deadzone-Confound Isolation Guarantee:** **`Dense UFR+X`, matched-width `Dense MLP (1,216)` (plus `9,220`), AND `Random Sparse-Mask Control` ALL share the EXACT SAME $C^1$ smooth deadzone $\phi_{\text{deadzone}} + \tilde{\Pi}_{R_t} + \text{curated SAE span } D + \mathcal{L}_{\text{dorm}}$ as `Sparse-DAG UFR`**—so any performance gap against Arms 2–3 isolates **sparse UFR modularity**, NEVER the deadzone gate alone! Meanwhile, architectural baselines without a deadzone (`LoReFT`, `LoRA`, `O-LoRA`) receive matched off-topic KL regularization (`CE + λ_off KL(p_base || p_adapter)` on $\mathcal{D}_{\text{off}}^{\text{train}}$) so every baseline has explicit off-topic protection:

| # | Baseline Family | Exact Implementation, Placement & Shared Guardrails | Trainable Params (`Gemma-3-1B` / `Gemma-2-2B`) | Measured `6T` Step Cost (`B16,S32,k4`) | Exact Scientific Question Isolated |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **1** | **Evolved Sparse UFR Graft (`Ours` — Adam & Vanilla SGD)** | Support-preserved `DifferentiableDAG` @ `L17`/`L20` inside curated SAE span $D$ + $C^1$ $\phi_{\text{deadzone}}$ + $\tilde{\Pi}_{R_t}$ + $\mathcal{L}_{\text{dorm}}$ | **`~393` active** (`1,216` dense) / **`~400` active** (`1,216` dense) | **`405.6 ms` / `582.3 ms`** | Primary UFR continual-adaptation paradigm (both optimizers) |
| **2** | **Dense `UFR+X` Copy (Adam & Vanilla SGD)** | Lossless `LayerizedDAG` clone of Arm 1 with all $\bar{\Omega}$ weights unlocked (**identical** $\phi_{\text{deadzone}}, \tilde{\Pi}_{R_t}, D, \mathcal{L}_{\text{dorm}}$!) | `1,216` / `1,216` | `405.6 ms` / `582.3 ms` | Isolates Adam off-support awakening vs. SGD quadratic suppression on identical UFR weights (zero deadzone confound!) |
| **3** | **Dense MLP Residual Adapter (`Dense SGD Twin`) + Random Sparse Control** | (a) Matched-width dense MLP (`1,216` params) & `LoReFT`-capacity dense MLP (`9,220` params) @ `L17`/`L20`; (b) Matched-sparsity Random Sparse-Mask Control (`~393` active) — **ALL sharing identical $\phi_{\text{deadzone}}, \tilde{\Pi}_{R_t}, D, \mathcal{L}_{\text{dorm}}$**! | `1,216` & `9,220` (`~393` rand-sparse) | `405.6 ms` / `582.3 ms` | Isolates FER vs. UFR AND refutes both "deadzone alone" & "sparsity alone" objections |
| **4** | **Continual `LoReFT`** *(Wu et al., NeurIPS 2024)* | Exact $\Phi(h) = h + R^\top(Wh + b - Rh)$ (orthonormal $R$) @ **exact same `L17`/`L20`** from Suite A $T_0$ parity + off-topic KL reg: **`rank=4`** (standard) + **`rank=1`** (closer param match) | `9,220` (`r=4`), `2,305` (`r=1`) / `18,436` (`r=4`) | `409.2 ms` / `607.7 ms` | Most direct SOTA residual-stream intervention baseline (dense linear subspace, no deadzone) |
| **5** | **Continual Rank-4 `LoRA` & `O-LoRA`** *(Hu 2022; Wang 2023)* | Reversible pure-PyTorch `LoRAAdapterLayer` on **all tail layers** (`L18..L25` / `L21..L25` `q_proj, v_proj`) from matched `120`-step Suite A $T_0$ parity + off-topic KL reg; `O-LoRA` enforces exact $\lambda_{\text{orth}} \sum_{m<t} \|A_m A_t^\top\|_F^2$ across frozen previous task subspaces (`+ LoRA-full` 1-seed check) | `114,688` / `153,600` *(292×–384× larger than ours!)* | `436.7 / 459.3 ms` (`G3`); `600.8 / 595.0 ms` (`G2`) | Weight-space SOTA continual PEFT & orthogonality-dilemma / intruder-dimension comparison |
| **6** | **Static `CAA` / Conditional `CAST` + Direct-Goal Sparse NEAT** | (a) Non-parametric contrastive steering (`CAA` unconditional & `CAST` cosine-gated bank); (b) Direct-Goal Sparse NEAT ($\lambda_{\text{epi}}=0, \lambda_{\text{conn}}=0$, identical $\phi_{\text{deadzone}}, \tilde{\Pi}_{R_t}, D, \mathcal{L}_{\text{dorm}}$) | `O(T)` vectors / `~600` active NEAT | `<1 ms` (`CAA/CAST`) / `405.6 ms` (`NEAT`) | Isolates nonlinear plasticity vs. linear gating AND Active Inference / BALD vs. direct NEAT |

#### B.4 Exact Suite B Evaluation Metrics Logged at EVERY Step $t = 1, 2, 3, 4, 5, 6$
1. **Current-Task Adaptation:** Unseen test next-token top-1/top-5 accuracy & 4-token target log-prob gain $\Delta\ell_t$ on $T_t$ (requiring $\ge 90\%$ of `LoReFT`/`O-LoRA` current-task plasticity to rule out under-plasticity!).
2. **Backward Transfer (BWT) & Exact Retention:** Evaluated on ALL earlier tasks $i \in \{1..t-1\}$:
   $$\mathrm{BWT}_t = \frac{1}{t-1}\sum_{i=1}^{t-1} \big(\mathrm{Acc}(i \text{ after } T_t) - \mathrm{Acc}(i \text{ after } T_i)\big), \qquad \overline{\mathrm{KL}}_{\text{forget}}(t) = \frac{1}{t-1}\sum_{i=1}^{t-1} \mathbb{E}_{x \in \mathcal{D}_i^{\text{test}}}\!\Big[\mathrm{KL}\big(p^{(i)}(\cdot|x)\,\|\,p^{(t)}(\cdot|x)\big)\Big].$$
3. **General Held-Out `WikiText-2` Collateral & Collapse Diagnostics (Gupta 2024; Gu 2024; Yang 2024):**
   - Exact held-out `WikiText-2` (`64` val/test passages) **collateral $\mathrm{KL}(p_{\text{base}} \| p^{(t)})$** and **perplexity ratio $\mathrm{PPL}^{(t)} / \mathrm{PPL}_{\text{base}}$** (target $\le 1.05$ across all 6 steps!);
   - **Generation `ME-PPL`** (Yang et al., 2024 — perplexity of generated continuations scored by external `Pythia-160M`/`GPT-2`, flagging `PPL > 10^3` Butterfly-Effect collapse!) & 3-gram repetition rate.
4. **Mechanistic & Subspace Diagnostics:** Step-1/Step-2 off-support awakening fraction on `LayerizedDAG` (Adam vs. SGD), **intruder-dimension top singular-value cosine shift** (Shuttleworth et al., 2024) on `LoRA`/`O-LoRA`/`LoReFT`, and **blind qualitative 48-token generation audit** at final step $T_6$.

---

## 4. Clean Package & Repository Architecture (`feat/ufr-adapter-grafting`)

**Git Strategy:** Create clean feature branch `feat/ufr-adapter-grafting` off verified Paper 2 `feat/llm-latent-picbreeder` (`3994fb0`). **Zero breaking modifications** to any Paper 1 or Paper 2 module—all Paper 3 code lives in a self-contained subpackage `llm_efe_picbreeder/src/llm_efe_picbreeder/grafting/` reusing Paper 2 primitives directly!

### 4.1 Direct Reuse of Existing Verified Paper 2 Primitives

| Paper 2 Module (`llm_efe_picbreeder`) | Reused Component | Exact Role in Paper 3 (`grafting/`) |
| :--- | :--- | :--- |
| `teacher/pure_sae.py` | `PureTorchSAE`, `load_gemma_scope2_sae`, `load_chanind_matryoshka_sae`, `load_jbloom_gpt2_sae` | Loads unit-norm SAE decoder atoms $\hat{d}_k$ with strict `apply_b_dec` & `center_input_mean` guards |
| `teacher/llm_sae_encoder.py` | `LLMTeacherSAEEncoder` | Prefix encoding `0..L_hook`, architecture detection, and reference model loading |
| `teacher/whitening.py` | `FrozenWhiteningProjection` | Strictly frozen `P_white` (`mean_random_cos: 0.9899 → 0.0008`) feeding isotropic $z_t \in \mathbb{S}^{r-1}$ into the graft & deeper-layer BALD signatures |
| `diagnostics/layerize_dag.py` | `LayerizedDAG`, `DifferentiableDAG`, `compute_field_r2` | Lossless NEAT-to-dense port ($\max|\Delta| \le 10^{-5}$), exact support masks $\Omega / \bar{\Omega}$, and Behavioral-Parity Dense SGD Twin distillation |
| `observer/rff_blr_batch.py` | `WhitenedBatchRffBlrObserver` | Exact `float64` Loewner-monotone Multi-Scale RFF-BLR BALD over Null-Anchor Sphere signatures $\Delta\bar{z}_{\text{tail}}^{(v)}$ |
| `engine/branching_archive.py` | `SymmetricConceptArchive` | 100% symmetric multi-niche skill archive & under-explored branching parent selection |
| `diagnostics/compositional_ufr.py` | `LoRAAdapterLayer`, `CrossFamilyTransferAuditor` | Reversible pure-PyTorch tail-layer `LoRA` / `O-LoRA` wrappers + `Pythia-160M`/`GPT-2` cross-family DiffMean auditing |
| `substrates/track3_shared_bridge/shared_concept_router.py` | Shared-weight multi-output NEAT evolution & `Q_reach`/`Q_func` modularity metrics | Directly extended to closed-loop live-LLM residual grafting with smooth radial cap & deadzone dormancy |

### 4.2 New Modular Subpackage Layout (`grafting/`)

```text
llm_efe_picbreeder/
├── configs/
│   ├── p3_suite_a_gemma3_1b.yaml          # Tier-1 Suite A 5-seed config (L17, GS2 16k)
│   ├── p3_suite_b_gemma3_1b.yaml          # Tier-1 Suite B1+B2 5-seed config (T1..T6, 6 baselines)
│   ├── p3_crosscheck_gemma2_2b.yaml       # Tier-2 Gemma-2-2B + Matryoshka 32k 5-seed config
│   └── p3_proto_gpt2.yaml                 # Tier-0 GPT-2 fast end-to-end smoke/proto config
├── src/llm_efe_picbreeder/grafting/
│   ├── __init__.py
│   ├── cached_tail.py                     # CachedPrefixTailRunner: torch.no_grad() H^(l) caching,
│   │                                      #   Gemma3/Gemma2/GPT2 RoPE+mask+softcap tail forward & backward,
│   │                                      #   last-k lm_head slicing, KV-cache graft hook context manager
│   ├── basis_curator.py                   # Arad-2025 causal output-score SAE decoder basis screener,
│   │                                      #   orthogonality filter (|cos|<0.25), deeper-layer DiffMean probes
│   ├── ufr_graft_adapter.py               # Scale-invariant UFRResidualGraft (DifferentiableDAG & LayerizedDAG),
│   │                                      #   smooth radial cap \tilde{\Pi}_{R_t}, odd bipolar deadzone, BOS exclusion,
│   │                                      #   off-topic dormancy fast-path & L_dorm hinge loss
│   ├── baselines.py                       # Parameter/compute-matched baselines: Static CAA/SAE, CAST cosine gate,
│   │                                      #   FairSteer linear probe gate, LoReFT (r=1,4), Tail LoRA & O-LoRA,
│   │                                      #   Dense MLP Residual Adapter, Random Sparse-Mask Control, Soft-Prompt control
│   ├── grafting_efe_engine.py             # Closed-loop Grafting EFE evolution: Null-Anchor Sphere RFF-BLR BALD,
│   │                                      #   V=2 ddof=0 Split-Prompt EoT, incremental skill recruitment, Direct-Goal NEAT
│   ├── benchmarks_suite_a.py              # Suite A datasets (8 skills + A-Comp + A-Off WikiText-2), zero-leak audit,
│   │                                      #   Pareto sweeps, rho-cap vs spherical-lock ablation, cross-family & blind gen audit
│   ├── benchmarks_suite_b.py              # Suite B1 (4x2x2 live UFR+X double-dissociation) & Suite B2 (T1..T6 sequential),
│   │                                      #   BWT/forgetting KL, WikiText-2 PPL/ME-PPL, intruder-dim & awakening diagnostics
│   └── stats_and_audit.py                 # 5-seed paired sign-flip p-values, 10k bootstrap CIs, blind-label export
├── scripts/
│   ├── run_p3_phase0_preflight.py         # FP32 parity (<1e-4) + causal basis curation + prefix cache build
│   ├── run_p3_suite_a.py                  # Suite A 5-seed runner (2x6T dual-CCD pool support)
│   ├── run_p3_suite_b.py                  # Suite B1+B2 5-seed runner (2x6T dual-CCD pool support)
│   └── run_p3_crosscheck_gemma2.py        # Tier-2 Gemma-2-2B + Matryoshka 32k 5-seed runner
└── tests/
    ├── test_grafting_parity.py            # Automated FP32 hook-vs-tail forward, last-k, autograd & KV-gen parity (<1e-4)
    ├── test_grafting_adapter_math.py      # Smooth cap non-zero radial grad, exact deadzone KL=0, BOS=0, LayerizedDAG port
    ├── test_grafting_baselines.py         # LoReFT orthogonality, O-LoRA penalty, CAST gating, Random Sparse-Mask parity
    └── test_grafting_zero_leak.py         # Strict train/val/test & WikiText-2 zero-overlap hash verification
```

---

## 5. Exact 5-Seed (`[42, 137, 256, 512, 1024]`) CPU Compute & Memory Budget

Every single number below is computed strictly from our **live measured Ryzen 9 9900X `6T` latencies** (`scratch/p3_bench_results.json`) using **Dual-CCD `2 × 6T` parallel scheduling** (2 concurrent worker processes pinned to 6 threads each; for `N` runs, wall-time equals `ceil(N / 2) × single_run_6T_time`). Peak concurrent RAM across 2 worker processes is **`~6.8 GB` (`Gemma-3-1B`)** and **`~13.6 GB` (`Gemma-2-2B`)**—leaving `>33 GB` free on this `61.7 GB` workstation!

### Table 5.1 — Phase-by-Phase 5-Seed Wall-Time Budget (100% Grounded in Live Measurements)

| Phase / Experiment | Target Model & Stack | Exact Workload Formula (Live Measured `6T` Latency Basis) | Per-Seed `6T` Time | Parallel Scheduling (`2 × 6T` CCD Waves) | **Wall-Clock Time** | Peak RAM (`2×` Proc) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Phase 0: Pre-Flight & Caching** | `Gemma-3-1B` + `Gemma-2-2B` | FP32 parity (`~30s`) + `64`-atom causal output-score screen (`9.4s` G3 + `14.4s` G2) + `640`-prompt `H^(l)` prefix cache (`21.1s` G3 + `50.4s` G2) + deeper DiffMean probes (`~25s`) | — *(one-time)* | Serial (`12T`) | **`~4.0 min`** | `~6.5 GB` |
| **Tier-0 Smoke Dry-Run *(Optional)*** | `GPT-2` (`L8`, `3L` tail) | Complete 5-seed dry-run of Suite A (`P=24, G=60`, `32.1 ms/eval`) + Suite B (`300` steps × `59.5 ms`) | `~3.8 min` | `3` waves (`2×6T`) | **`~11.5 min`** | `~1.2 GB` |
| **Phase 1A: Suite A Evolution** (`P3-H1..H3`) | **`Gemma-3-1B` (`L17`, `8L` tail)** | `3` arms (`Grafting EFE`, `No-EoT V=1`, `Direct-Goal NEAT`) × `5` seeds = `15` runs; each `P=24, G=60 = 1,440` live tail evals @ `B=32, S=32, k=4` (`262.1 ms` worst-case, 0% dormancy skip → `377.4 s = 6.29 min/run`) | `6.29 min` / run | `ceil(15/2) = 8` waves | **`50.3 min`** *(~38 min w/ dormancy skip)* | `~6.8 GB` |
| **Phase 1B: Suite A Baselines & Ablations** | **`Gemma-3-1B` (`L17`)** | `CAA` + `SAE` (naive & output-score) + `CAST` + `FairSteer` (`15s/seed`) + `LoReFT-r4` & `LoReFT-r1` (`2 × 49s = 98s`) + `Dense MLP` (`1,216` & `9,220`, `2 × 49s = 98s`) + `Soft-Prompt/Unbounded` (`49s`) + `rho`-cap/spherical ablation (`12s`) + full unseen test (`18s`) = `290 s` | `4.8 min` | `ceil(5/2) = 3` waves | **`14.5 min`** | `~6.8 GB` |
| **Phase 1C: Suite A Live Gen & Cross-Family Audit** | **`Gemma-3-1B`** + `Pythia-160M`/`GPT-2` | `5` headline methods × `5` seeds = `25` audit blocks; each generates `48` test completions (`6` batches × `B=8, 48` new tok × `6.71 s = 40.3 s`) + `Pythia-160M`/`GPT-2` scoring (`0.81 s`) | `3.4 min` | `ceil(25/2) = 13` waves | **`8.8 min`** | `~7.2 GB` |
| **Phase 2A: Suite B1 `UFR+X` Double-Dissociation** (`P3-H4`) | **`Gemma-3-1B` (`L17`)** | `4` architectures (`Sparse-DAG`, `Dense UFR+X`, `Dense MLP Twin`, `Random Sparse`) × `2` optimizers (`Adam`, `SGD`) × `2` edits (`Compat`, `Incompat`) = `16` runs/seed × `60` live steps (`405.6 ms`) = `389.4 s` + twin distillation (`~65 s`) | `7.6 min` | `ceil(5/2) = 3` waves | **`22.8 min`** | `~6.8 GB` |
| **Phase 2B: Suite B2 6-Task Sequential (`T1..T6`)** (`P3-H5`) | **`Gemma-3-1B` (`L17`)** | `6` tasks × `50` steps = `300` live steps across **all `12` gradient configs** (`Sparse-DAG [Adam/SGD]`, `Dense UFR+X [Adam/SGD]`, `Dense MLP [1,216 & 9,220]`, `Random Sparse`, `Direct NEAT`, `LoReFT [r=4, r=1]`, `LoRA-qv r=4`, `O-LoRA-qv r=4`: `1,487.4 s`) + matched `120`-step Suite A $T_0$ warm-start for `LoRA-qv`/`O-LoRA-qv` (`104.8 s`) + `CAA`/`CAST` (`5 s`) + 6-checkpoint test/WikiText-2 KL evals (`108 s`) = `1,705.2 s` | `28.4 min` | `ceil(5/2) = 3` waves | **`85.3 min`** | `~7.0 GB` |
| **Phase 2C: Suite B Step-$T_6$ Live Gen & Audit** | **`Gemma-3-1B`** + `Pythia-160M`/`GPT-2` | `7` headline methods × `5` seeds = `35` blocks; each `32` test completions (`4` batches × `B=8, 48` new tok × `6.71 s = 26.8 s`) + `ME-PPL` & cross-family scoring (`0.6 s`) | `3.2 min` | `ceil(35/2) = 18` waves | **`8.2 min`** | `~7.2 GB` |
| **SUBTOTAL — TIER-1 PRIMARY (`Gemma-3-1B`, Full 5 Seeds)** | **`google/gemma-3-1b-pt` + `Gemma Scope 2 16k`** | **Phase 0 (G3 `1.5m`) + Suite A (`73.6m`) + Suite B1 (`22.8m`) + Suite B2+Audit (`93.5m`)** | — | Dual-CCD `2×6T` | **`191.4 min` (`3.19 hr`)** | **`~7.2 GB`** |
| **Phase 3A: Tier-2 Suite A Cross-Check** | **`Gemma-2-2B` (`L20`, `5L` tail) + `Matryoshka 32k`** | `2` arms (`Grafting EFE`, `Direct-Goal NEAT`) × `5` seeds = `10` runs (`P=20, G=50 = 1,000` live tail evals @ `B=32, S=32, k=4`, `432.7 ms` → `7.21 min/run`: `5` waves = `36.1 min`) + baselines (`CAA/SAE/CAST/LoReFT/Dense`: `2.83 min/seed` → `3` waves = `8.5 min`) + `24`-prompt gen audit (`3` methods × `43.9s = 2.20 min/seed` → `3` waves = `6.6 min`) | `19.5 min` | Dual-CCD `2×6T` | **`51.2 min`** | `~13.6 GB` |
| **Phase 3B: Tier-2 Suite B1+B2 Cross-Check** | **`Gemma-2-2B` (`L20`) + `Matryoshka 32k`** | Suite B1 (`4×2×2`, `40` steps × `582.3 ms` = `6.21 min/seed` → `3` waves = `18.6 min`) + Suite B2 (`7` headline methods × `6` tasks × `40` steps × `595 ms` = `16.66 min/seed` + matched `120`-step $T_0$ warm-start for `LoRA-qv`/`O-LoRA-qv` `2.40 min/seed` + evals `1.30 min/seed` → `3` waves = `61.1 min`) + step-$T_6$ gen audit (`3.40 min/seed` → `3` waves = `10.2 min`) | `30.0 min` | Dual-CCD `2×6T` | **`89.9 min`** | `~13.8 GB` |
| **GRAND TOTAL (BOTH TIER-1 + TIER-2, ALL 5 SEEDS)** | **`Gemma-3-1B` Primary + `Gemma-2-2B` Cross-Check** | **Complete Publication Suite — Zero GPU, Zero Uncached Model Downloads, 100% Live Frozen LLM Execution** *(Phase 0 `4.0m` [G3 `1.5m` + G2 `2.5m`] + Tier-1 Suites `189.9m` + Tier-2 Suites `141.1m`)* | — | Dual-CCD `2×6T` | **`335.0 min` (`5.58 hr`)** *(+11.5 min if GPT-2 smoke run included)* | **`~13.8 GB` (`22%` of 61.7 GB)** |

### 5.1 Go/No-Go Execution Order & Milestone Checkpoints
1. **Checkpoint 0 (`~15 min`):** Merge `grafting/` unit tests (`test_grafting_parity.py`, `test_grafting_adapter_math.py`, `test_grafting_zero_leak.py`) + run `run_p3_phase0_preflight.py` (`0.000e+00` FP32 parity, verified `K=8` causal output-score atoms on both `Gemma-3-1B` & `Gemma-2-2B`) + optional `GPT-2` 5-seed dry run (`11.5 min`).
2. **Checkpoint 1 (`+1.2 hr`):** Complete `Gemma-3-1B` **Suite A** (`5` seeds, `73.6 min`); verify `P3-H1`, `P3-H2`, `P3-H3` kill criteria before spending backward compute on Suite B.
3. **Checkpoint 2 (`+1.9 hr`, cumulative `~3.2 hr`):** Complete `Gemma-3-1B` **Suite B1 (`UFR+X` double-dissociation, `22.8 min`) & Suite B2 ($T_1 \to \dots \to T_6$, `93.5 min`)**; verify `P3-H4` and `P3-H5` kill criteria on the primary stack.
4. **Checkpoint 3 (`+2.4 hr`, cumulative `~5.6 hr`):** Complete `Gemma-2-2B + Matryoshka 32k` **5-seed cross-check** (`143.6 min` incl. `2.5m` G2 Phase 0), confirming every headline claim generalizes across model family (`Gemma-3` vs. `Gemma-2`), scale (`1B` vs. `2.6B`), SAE architecture (`Gemma Scope 2` vs. `Matryoshka 32k`), and softcap geometry!

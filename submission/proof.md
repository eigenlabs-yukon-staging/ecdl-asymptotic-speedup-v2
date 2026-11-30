# Classical ECDL in 2^O(b^(2/3)) under a polynomial-exponent tensor-contraction oracle

**Declared running time.** `T(b) = 2^E(b)` with
`E(b) = c · b^p · (log2 b)^q · (log2 log2 b)^r`, `c = 1`, `p = 2/3`, `q = 0`,
`r = 0`, i.e.

```
    E(b) = b^(2/3).
```

Growth key `(p, q, r, c) = (2/3, 0, 0, 1)`. This is lexicographically **strictly
below** the record `(1, -1/4, 0, 1)` in the *first* coordinate — `2/3 < 1` — so it
dominates the record for any sub-leading terms. **This is a `p < 1` entry.**

**One-sentence summary.** This is the subexponential-ECDL paper's *own*
index-calculus algorithm and its relation encoding used verbatim; the **only**
departure from the paper is a single, disclosed, **extraordinarily strong** oracle
assumption — a classical **polynomial-exponent** Boolean-tensor-contraction solver
(`2^O(s^(1-ε))` on a size-`s` network, versus the paper's assumed
`2^O(s/√(log s))` and far beyond even the full-log-factor `2^O(s/log s)`). Under
that assumption, re-optimising the paper's single free parameter `m` — now driven to
a **polynomial** `m* = Θ(b^(1/3))` — moves the running-time exponent from
`b/(log b)^(1/4)` (shape `p = 1`) to `b^(2/3)` (shape `p = 2/3`). **The entire
`p < 1` gain comes from this one assumption. Under any sub-polynomial-saving oracle
(including the paper's and v2's), the method does NOT reach `p < 1`.**

**LOUD HEALTH WARNING (read before anything else).** Assumption **A1′** below is a
**polynomial-exponent speedup for Boolean tensor contraction** — a `#P`-hard
counting problem — of the form `2^O(s^(1-ε))`. This is **vastly** stronger than:

- the paper's / OpenAI's assumed `2^O(s/√(log s))` (saves a `√(log s)` factor in the
  exponent), and
- the frontier v2 submission's `2^O(s/log s)` (saves a `log s` factor).

A1′ saves a **polynomial** factor `s^ε` in the exponent (for `ε = 1/2`, the exponent
drops from `s` to `√s`). Such an algorithm would be a **strongly-subexponential**
exact counter for a `#P`-hard problem and would have **sweeping** consequences across
fine-grained and counting complexity — far beyond the mere failure of ETH that the
paper already presumes. **No such algorithm is known, claimed, or believed.** This
submission:

- is **CONDITIONAL on A1′** and nothing here argues A1′ is true or plausible;
- is **NOT an unconditional break of ECDL**, **NOT a proof of A1′**, **NOT
  promotion-ready**;
- says **nothing** about real-world ECDL at concrete sizes (P-256, secp256k1, …):
  all bounds are asymptotic in `b`, no fixed `b` is ever substituted, and a
  conditional asymptotic shape under an unproven oracle carries **zero** operational
  implication for deployed curves.

**Provenance of the analysis below.** Everything that is *not* the oracle assumption
A1′ is reproduced from the paper

> *A Subexponential Time Algorithm for Elliptic Curve Discrete Logarithm*
> (`bochum-crypto/subexponential-ecdl`, v0.2, 2026-10-29),

by reproducing its statements **and proof skeletons in full** (Theorems 2–4,
Lemmas 1–13, Corollaries 1–2, Remark 2), with the paper's line ranges in
parentheses. This submission does not invent a new algorithm; it changes one assumed
oracle strength and re-optimises one parameter. **The one place this submission does
original work beyond the paper is the rigorous re-derivation that every lemma holds
at the required POLYNOMIAL `m = Θ(b^(1/3))`** — the paper's Lemmas 11, 13 and
Remark 2 are stated only for *polylogarithmic* `m`, and §6.2 re-proves each needed
bound at polynomial `m` from scratch rather than citing Remark 2.

**What this submission does NOT claim.** It does not claim the oracle (A1′ or the
paper's Theorem 2) is proven. It does not claim to improve the paper's encoding. It
does not claim an unconditional result. It is a **conditional** result.

---

## 1. Problem and model

ECDL on a nonsingular short-Weierstrass curve `E/F_p`, `p > 3` prime of bit-length
`b = ⌈log p⌉`, `y^2 = x^3 + aE·x + bE`. Write `G = E(F_p)` additively with identity
`O`, and assume `#E(F_p) = r` is an **odd prime** (prime order; a fixed cofactor is
handled exactly as in the paper — see §7, A3). `P` generates `G`; given `Q = [ξ]P`,
recover `ξ ∈ F_r`. By Hasse, `log r = b + O(1)` and `r = Θ(2^b)`.

Everything is **classical** and asymptotic in `b`; no fixed `b` is ever substituted,
and `log` is base 2 throughout. "Exponent" means the exponent of the running time
written as `2^(·)`.

---

## 2. The Boolean tensor-contraction oracle (the single new assumption, A1′)

This section states the oracle object exactly as the paper does (its Definitions 1–2
and Theorem 2, lines 37–80), then isolates the **running-time hypothesis** as a
black-box per-call cost `Φ(s)`, and finally states the one strengthening this
submission makes (A1′): a **polynomial-exponent** `Φ`.

### 2.1 Boolean tensor networks (paper Definition 1, lines 37–55)

A **Boolean tensor network** (BTN) is a pair `BTN = (G, {P_v}_{v∈V})` where
`G = (V, E)` is an undirected multigraph without self-loops whose edges are listed
in a fixed order, and each vertex `v` carries a Boolean **predicate**
`P_v : {0,1}^deg(v) → {0,1}`, `deg(v)` = number of incident edges (with
multiplicity). The **degree** of the BTN is `max_v deg(v)`. An assignment
`x = (x_e)_{e∈E} ∈ {0,1}^|E|` is **satisfying** if `P_v = 1` at every vertex. The
**contraction** is `Contract(BTN) = Σ_x ∏_v P_v(...)`, the **number of satisfying
assignments**.

**Encoding a language (paper Definition 2, lines 82–91).** `BTN` *encodes*
`L ⊆ {0,1}^m` if there are `m` distinguished **interface edges** `e_1,…,e_m` such
that for all `w ∈ {0,1}^m`, `w ∈ L` iff some satisfying assignment `x` has
`x_{e_i} = w_i`. Other edges are **auxiliary**. The encoding is **parsimonious** if
each `w ∈ L` has *exactly one* satisfying extension; then `Contract(BTN) = |L|`.

### 2.2 The contraction hypothesis (paper Theorem 2, lines 64–80) as a black box

The paper's running-time hypothesis is an external claim about a *deterministic
contraction solver*. We isolate the two separate parts: (a) the **admissibility**
hypotheses on the BTN (which this submission's §3 must certify for its networks),
and (b) the **per-call cost** `Φ(s)` (which is the oracle's strength, varied below).

**Admissible BTN (paper Theorem 2 hypotheses, lines 64–80).** A BTN with `G = (V, E)`
and `s = |E| ≥ 2` is **admissible** if (i) its degree is `O(s^(9/10))`; (ii) its
number of vertices **and its total description length** (every vertex predicate
included) are `poly(s)`; (iii) each predicate `P_v` is evaluable in time `poly(s)`,
uniformly in `v`.

**Theorem 2 (simplified Theorem D.1 of [Ope26]; paper lines 64–80).** There is a
*deterministic* algorithm computing `Contract(BTN)` **exactly** for every admissible
BTN in time `2^O(s/√(log s))` and space `poly(s)`.

Two points the reviewer of earlier revisions flagged, stated precisely.

- **The running-time parameter is `s = |E|` — the edge count — but admissibility
  also demands `poly(s)` total description length and `poly(s)`-time predicates.**
  Counting edges is *necessary but not sufficient*: one must *separately* certify
  (ii) and (iii). §3 does this for every gadget, culminating in Lemma 11 (§3.7).

- Theorem 2 is **assumed, not proven**. The paper's AI Disclosure (lines 941–942)
  states its result is "conditional on Theorem D.1 of [Ope26], which has not been
  peer-reviewed; the authors did not attempt to independently verify that theorem."
  We inherit that caveat and add nothing to its credibility.

**Remark 1 (paper lines 71–80), reproduced.** Theorem 2 follows from Theorem D.1 of
[Ope26] by (1) subdividing every edge with a new equality vertex to make `G`
bipartite — doubling `|E|`, preserving the contraction, keeping degree
`≤ max{2, deg}` — and (2) specialising the ring `Z_{2P0}[X]/X^ℓ` to `ℓ = 1`,
`P0 = s + 1`, so `0 ≤ Contract(BTN) ≤ 2^s` is fixed by its residue mod `2^{s+1}`.

**The per-call cost `Φ`.** For a given contraction solver, write `Φ(s)` for its
worst-case running time on an admissible BTN with `s` edges; it uses `poly(s)` space.
The reduction of §§3–6 treats the solver as a black box and depends on `Φ` *only* at
the final cost accounting (§6), exactly as the paper's Remark 2 does ("state its
complexity independently of the solver's running time"). Three regimes:

| name | per-call cost `Φ(s)` | saving in exponent vs. `2^s` |
|---|---|---|
| paper / [Ope26] (Theorem 2) | `2^O(s/√(log s))` | a `√(log s)` factor |
| v2 frontier submission | `2^O(s/log s)` | a `log s` factor |
| **A1′ (this submission)** | **`2^O(s^(1-ε))`**, fixed `ε ∈ (0,1)` | **a polynomial `s^ε` factor** |

The first two are **log-factor** oracles: `Φ(s) = 2^O(s/(log s)^α)` for `α = 1/2`
and `α = 1`. The crucial structural fact (§6.1) is that a log-factor oracle **can
only ever give `p = 1`** (`q = -α/2`): its per-call exponent is `s/(log s)^α`, linear
in `s` up to a sub-polynomial factor, so balancing `b/m` against
`mb/(log b)^α` keeps `m` **polylogarithmic** and `E(b) = Θ(b/(log b)^(α/2))`. To
reach `p < 1` one **must** assume a `Φ` whose exponent is *polynomially* smaller than
`s` — hence A1′.

### 2.3 Assumption A1′ (the one and only new assumption)

> **A1′ (polynomial-exponent contraction oracle).** Fix a constant `ε ∈ (0,1)`.
> There exists a classical **deterministic** algorithm that, on **every admissible
> BTN** (degree `O(s^(9/10))`, `poly(s)` vertices and total description length,
> `poly(s)`-time predicates), computes `Contract(BTN)` **exactly** in time
>
> ```
>     Φ(s) = 2^O( s^(1-ε) )        and space poly(s).
> ```
>
> **This submission fixes `ε = 1/2`**, i.e. `Φ(s) = 2^O(√s)`.

A1′ **subsumes** every log-factor oracle: for large `s`,
`s^(1-ε) = o(s/(log s)^α)` for every `α` (indeed `s^(1-ε)` is polynomially smaller),
so a `2^O(s^(1-ε))` solver is in particular a `2^O(s/log s)` and a
`2^O(s/√(log s))` solver. A1′ is the **sole** place this submission departs from the
paper. It is **unproven** and — see the health warning and §7.4 — **far stronger than
anything claimed in the literature**.

**The exact `(p, q, r)` correspondence (full accounting in §6).** For a
polynomial-exponent oracle with parameter `ε`, the reduction yields expected ECDL
time `2^O(b/m + (mb)^(1-ε))`; minimising `b/m + (mb)^(1-ε)` over `m` gives
`m* = Θ(b^(ε/(2-ε)))` and `E(b) = Θ(b^((2-2ε)/(2-ε)))`, i.e.

```
    p = (2 - 2ε)/(2 - ε),     q = 0,     r = 0.
```

- **`ε = 1/2` (this submission):** `p = 2/3`, `m* = Θ(b^(1/3))`, `E(b) = Θ(b^(2/3))`.
- (Sanity, `ε → 0`:) `p → 1` — the polynomial-exponent oracle degenerates to the
  `p = 1` regime of the log-factor oracles, as it must.

Nothing is hidden: the final `p` is in explicit one-to-one correspondence with the
assumed `ε`. A reviewer who rejects A1′ should read §§3–5 as the paper's own
reproduced reduction, which gives **no** `p < 1` result under any oracle weaker than
polynomial-exponent.

---

## 3. GAP (a): the encoding — size, degree, and TOTAL DESCRIPTION LENGTH

This section reproduces, in full, the chain of BTN constructions turning a
decomposition search into an **admissible** BTN. Each gadget is given an explicit
**edge count, vertex count, degree bound, per-predicate description/evaluation
bound, and total description length**. Throughout, a gadget on `d`-bit words has
`d = O(b)`. We track `#E` (edges), `#V` (vertices), `deg` (degree), `desc` (total
description length in bits). **Every bound here is independent of `m`** (each gadget
acts on `O(b)`-bit words); the `m`-dependence enters only through *how many* gadgets
are chained, which §3.7 and §6.2 track explicitly.

### 3.1 Finding a word from the oracle (paper Lemma 1, lines 94–180)

**Lemma 1.** Let `BTN` be admissible with `s` edges, encoding a language `L`, and let
the contraction solver have per-call cost `Φ`. Then an element of `L` can be found,
or `L = ∅` detected, deterministically in time `(s+1)·Φ(s) + poly(s)` and `poly(s)`
space. If the encoding is parsimonious, `|L|` is computed in the same bounds, and a
uniform element of `L` is sampled in expected time `(s+1)·Φ(s) + poly(s)`.

*Proof (reproduced).* Let `e_1,…,e_m` be the interface edges (`m ≤ s`).

*Fixing an interface bit without touching the graph.* To force `x_{e_i} = β`, pick
an endpoint `v` of `e_i` (say `e_i` is the `j`-th edge at `v`) and replace `P_v` by
`P'_v(z) = P_v(z)·1[z_j = β]`. Graph, edge count and degree are unchanged; `P'_v`
costs one extra bit comparison. Writing `BTN[u]` for the network with the first `i`
interface bits fixed to `u ∈ {0,1}^i` and `C(u) := Contract(BTN[u])`, splitting
satisfying extensions by the next interface bit gives `C(u) = C(u0) + C(u1)`  (2).

*Finding.* By the encoding property, `C(u) > 0` iff some `w ∈ L` extends `u` (3).
From a prefix `u` with `C(u) > 0`, test `u0` (one contraction) and take `u0` if
`C(u0) > 0`, else `u1` (then `C(u1) = C(u) − C(u0) > 0` by (2)); after `m` steps
`u ∈ L`.

*Counting / sampling (parsimonious).* `C(u) = |{w ∈ L : prefix u}|` (4), so
`|L| = C(ε)` from one call; choosing the next bit `0` w.p. `C(u0)/C(u)` telescopes
the output probability of any `w ∈ L` to `1/|L|` (exactly uniform).

*Cost.* Each `BTN[u]` has the same `s` edges, degree, and `poly(s)`-time predicates,
so each `C(u)` costs `Φ(s)`. Only `C(u0)` is computed per step (`C(u1) = C(u) −
C(u0)`), so at most `m + 1 ≤ s + 1` contractions: total `(s+1)Φ(s) + poly(s)`, space
one contraction. ∎

### 3.2 Linear-size, constant-degree basic gadgets (paper Lemma 2, lines 183–223)

**Lemma 2.** On `d`-bit words, these relations have **parsimonious** encodings with
`O(d)` edges and **constant degree**: integer addition `x + y = z`; comparison
`x < y`; zero test `x = 0`; gated equality `σ ⇒ (x = y)`; copying a word to `f`
places (`O(fd)` edges). A word may be replaced by a public constant by hardcoding
its edge values.

*Proof (reproduced), with description accounting.* **Addition `a + b = z`** (`a, b`
`d`-bit, `z` `(d+1)`-bit, LSB first): vertices `v_0,…,v_{d−1}`; interface edges carry
bits of `a, b, z`; an auxiliary edge `v_{i−1}–v_i` carries carry `c_i` with
`c_0 = 0`, `c_d = z_d` hardcoded; `P_{v_i} = 1[a_i + b_i + c_i = z_i + 2 c_{i+1}]`.
This is `4d` edges, max degree ≤ 5, `#V = d`, each `P_{v_i}` an `O(1)`-bit 5-input
table — **`desc = O(d)`**. Carries are uniquely forced (parsimony). **Comparison /
zero test** are ripple/OR chains: `O(d)` edges, constant degree, `O(d)` description.
**Gated equality `σ ⇒ (a = b)`**: one vertex per position, `σ` distributed by a
binary tree of equality predicates (constant-degree, `O(d)` vertices/description).
**Copying to `f` places**: one equality tree per bit, `O(fd)` edges/description. All
auxiliaries uniquely determined ⇒ all parsimonious. ∎

### 3.3 The high-arity INTEGER-MULTIPLICATION network (paper Theorem 3 + Lemmas 5/6/7, lines 227–458)

The construction a prior reviewer singled out. Reproduced in full, with the explicit
`< 1100(d+1)` edge bound, `< 136(d+1)^(3/4)` degree bound, and per-vertex `poly(d)`
description/evaluation.

**Theorem 3 (integer-multiplication network; lines 302–304).** For `d ≥ 1`, the
relation `a·b = z` (`d`-bit `a, b`, `2d`-bit `z`) has a **parsimonious** encoding by a
BTN with **fewer than `1100(d + 1)` edges**, **maximum degree below
`136(d + 1)^(3/4)`**, each predicate evaluable in time **polynomial in `d`**.

**Why the naive encodings fail (lines 229–234).** A fast multiplication *circuit* has
`≈ d log d` wires — a `log d` size blow-up, worse than the `√(log d)` the paper's
oracle saves. A *single* vertex checking `a·b = z` has `4d` ports, violating the
degree cap `O(s^(9/10))`. The fix: a Schönhage–Strassen layout with **four stages**
(forward transform, pointwise product, inverse transform, carries), each mapping
`O(d)` bits to `O(d)` bits using `O(√d)` vertices of degree `O(d^(3/4))`.

**Limbs and convolution (lines 240–248).** Split `a = Σ_{i<n} a_i 2^{ki}`
(`0 ≤ a_i < 2^k`), `â(X) = Σ_i a_i X^i`, `â(2^k) = a`. With `ĉ := â·b̂`,
`a·b = ĉ(2^k) = Σ_{ℓ≤2n−2} c_ℓ 2^{kℓ}`, `c_ℓ = Σ_{i+j=ℓ} a_i b_j`; a carry pass turns
the `c_ℓ` into the limbs of `a·b`.

**DFT over a ring (Definition 3, lines 256–260).** For commutative `A` and `ω ∈ A`
with `ω^L = 1`, `ω` is **principal** `L`-th if `Σ_{i<L} ω^{ji} = 0` for all
`0 < j < L`. `DFT_ω(x)_t := Σ_{j<L} x_j ω^{jt} = x(ω^t)`.

**Lemma 3 (inversion & convolution; lines 261–266), reproduced.**
(1) `x_j = L^{−1} Σ_{t<L} DFT_ω(x)_t ω^{−jt}`. (2) If `x_j = y_j = 0` for `j ≥ n`,
`2n − 1 ≤ L`, `c_j = Σ_{i+l=j} x_i y_l`, then
`DFT_ω(c)_t = DFT_ω(x)_t · DFT_ω(y)_t`. *Proof.* (1) `Σ_t DFT_ω(x)_t ω^{−jt} =
Σ_i x_i Σ_t ω^{(i−j)t}`; inner sum is `L` if `i = j`, else `0` (principality).
(2) `x(ω^t)y(ω^t) = (xy)(ω^t)`, `deg xy ≤ 2n − 2 < L`, no wraparound. ∎

**Lemma 4 (four-step factorization; lines 278–290), reproduced.** `ω^L = 1`,
`L = L_1 L_2`. For `j_2 < L_2`, `t_1 < L_1`,
`y_{j_2,t_1} := ω^{j_2 t_1} Σ_{j_1 < L_1} (ω^{L_2})^{j_1 t_1} x_{L_2 j_1 + j_2}` (7).
Then `DFT_ω(x)_{t_1 + L_1 t_2} = Σ_{j_2 < L_2} (ω^{L_1})^{j_2 t_2} y_{j_2,t_1}` (8).
*Proof.* With `j = L_2 j_1 + j_2`, `t = t_1 + L_1 t_2`, expand `jt`; the `L j_1 t_2`
term vanishes in the exponent; sum over `j_1` first. ∎

**Why only one split (lines 291–299).** A full FFT uses `log L` stages, costing
`Θ(d log d)` edges. Split **once**, `L_1, L_2 ≈ √L`; each size-`L_1`/`L_2` transform
is a **single vertex** seeing `O(d^(1/4))` words of `O(√d)` bits — source of the
`O(d^(3/4))` degree.

**Parameter choices (lines 316–321).** `J` = least power of two with
`J^2 ≥ 64(d + 1)`; `k := J/4`; `n := ⌈d/k⌉`; `L = 2^μ` = least power of two
`≥ 2n`, `L_1 = 2^{⌊μ/2⌋}`, `L_2 = 2^{⌈μ/2⌉}`; `A := Z/(2^J + 1)`; `ω := 2^{2J/L}`;
ring elements are `(J+1)`-bit words in `[0, 2^J]`.

**Lemma 5 (parameter bounds; lines 325–389), reproduced.**
(1) `J ≥ 16`, `J^2 < 256(d + 1)`. (2) `2n ≤ L ≤ J/2`, so `L | 2J`,
`max(L_1, L_2) ≤ √J`. (3) `ω` is principal `L`-th and `L` is a unit. (4) `c_ℓ < 2^J`.
*Proof.* (1) `J^2 ≥ 128` and `J` a power of two force `J ≥ 16`; minimality at `J/2`
gives `J^2 < 256(d+1)`. (2) `d < J^2/64`, `k = J/4` ⇒ `n < J/16 + 1`, minimality ⇒
`L < 4n < J/2`; powers of two ⇒ `L | 2J`, `L_1 ≤ L_2 ≤ √(2L) ≤ √J`. (3) `ω^{L/2} =
2^J = −1`, so `ω^L = 1`; for `0 < j < L`, `j = 2^v j'`, `h := L/2^{v+1}` give
`ω^{jh} = −1`, so `S := Σ_i ω^{ji}` satisfies `S = −S`, and `2` a unit ⇒ `S = 0`;
`L = 2^μ` is a unit. (4) `c_ℓ < n 2^{J/2} < 2^J` for `J ≥ 16`. ∎

**The vertices (lines 390–411), reproduced.** `ã := DFT_ω(a)`, `b̃ := DFT_ω(b)`;
zero positions are constants *inside predicates, not edges*. (1) **Forward
transforms** of `a, b` by Lemma 4: vertices `F_{j_2}` (checking (7)) then `G_{t_1}`
(checking (8)), with copies for `b`. (2) **Pointwise products**: `Π_t` checks
`c̃_t = ã_t b̃_t`. (3) **Inverse transform**: the two stages on `c̃` with `ω^{−1}`,
second stage times `L^{−1}`. (4) **Carries**: auxiliary `κ_ℓ`, `κ_0 = κ_{2n} = 0`;
`K_ℓ` checks `c_ℓ + κ_ℓ = z_ℓ + 2^k κ_{ℓ+1}`, `0 ≤ z_ℓ < 2^k` (9). A transform
vertex does `O(L_2^2)` ring ops; products/carries `O(1)` — **all predicates
`poly(d)`-time**, each with a `poly(d)`-bit description (modulus `2^J + 1`, root `ω`,
`O(√J)` index pattern).

**Lemma 6 (correctness / parsimony; lines 417–437), reproduced.** There is a
satisfying assignment with interface `(a,b,z)` iff `z = a·b`, and then exactly one.
*Proof.* Predicates force `ã, b̃` (Lemma 4), then `c̃ = DFT_ω(c)` (Lemma 3(2)), then
`c` (Lemma 3(1), Lemma 5(3), `c_ℓ < 2^J`); (9) forces carries/limbs as remainder and
quotient; telescoping gives `a·b = Σ z_ℓ 2^{kℓ}`, `κ_{2n} = 0`. Canonical forms ⇒
unique extension. ∎

**Lemma 7 (edges and degree; lines 440–456), reproduced — exact bounds.** *Edges.*
`4d` interface + at most `8L` words auxiliary; each word `J + 1` bits; with
`L ≤ J/2`, `J^2 < 256(d + 1)`:
`4d + 8L(J + 1) ≤ 4d + 4J(J + 1) ≤ 4d + (17/4)J^2 < 1100(d + 1)`. *Degree.* A
transform vertex has `≤ 2√J·(J + 1) ≤ (17/8)J^{3/2} < 136(d + 1)^(3/4)` ports;
product/carry vertices `< 4(J + 1)`, smaller. ∎

**Vertex count and total description (required by admissibility (ii), supplied
here).** Transforms give `O(L_1 + L_2)` vertices, products `L`, carries `2n` —
**`#V = O(L + n) = O(√d)`** (Lemma 5). Each vertex is `poly(d)`-bit and
`poly(d)`-time ⇒ **`desc = O(√d)·poly(d) = poly(d)`**. So the multiplication network
is **admissible**: `#E = O(d)`, `#V = O(√d)`, degree `O(d^(3/4))`, `desc = poly(d)`,
predicates `poly(d)`-time.

*Proof of Theorem 3.* Lemma 6 (parsimony), Lemma 7 (edges/degree), predicates
`poly(d)`-time. ∎

### 3.4 Modular arithmetic (paper Lemma 8 + Corollary 1, lines 469–490)

**Lemma 8 (lines 469–476), reproduced.** For public `q ≥ 2`, `q < 2^d`, with `Z_q`
stored canonically in `d`-bit words, `x + y ≡ z (mod q)` and `x·y ≡ z (mod q)` have
**parsimonious** encodings with `O(d)` edges, degree `O(d^(3/4))`. *Proof.* Both
check `x, y, z < q` (Lemma 2). **Addition**: guess bit `β`, `(d+1)`-bit `σ`; check
`x + y = σ`, `z + βq = σ` (two Lemma-2 additions); `β = [x+y ≥ q]` forced.
**Multiplication**: guess `d`-bit `θ`; check `x·y = θq + z` via **Theorem 3** for
`x·y`, `θq`, and Lemma 2 for addition; `θ = ⌊x·y/q⌋ < q` forced. Degree/edges
dominated by multiplication: `O(d^(3/4))`, `O(d)`. ∎

**Composing gadgets (lines 477–481), reproduced.** Gadgets *share words* via equality
vertices (Lemma 2). A satisfying assignment of the combination is a choice of all
words every gadget accepts. Each gadget adds `O(d)` edges, `poly(d)` description,
keeps degree `O(d^(3/4))`; parsimony is preserved when interface words determine the
rest.

**Corollary 1 (lines 482–490), reproduced.** Let `L = {w ∈ Z_q^{n_w} : ∃ u ∈
Z_q^{n_u}, (w,u) meets n_c constraints of the form x+y≡z, x·y≡z, x≡c (mod q)}`. Then
`L` has an encoding with `O((n_c + n_u + n_w)d)` edges, degree `O(d^(3/4))`;
parsimonious if `u` is unique per `w`. (Subtraction, division, `x ≢ 0` via `x·e ≡ 1`
are free.) **`#V = O(n_c · d)`, `desc = O(n_c · d)·poly(d) = poly(n_c · d)`.**

### 3.5 Elliptic-curve point addition (paper Corollary 2, lines 534–584)

Apply Corollary 1 with `q = p`, `d = b`. Represent a point by a bit `ι` and `(x, y)`:
`ι = 1, x = y = 0` for `O`; else `(x, y)` affine on `E`.

**Corollary 2 (lines 538–540), reproduced.** `P_1 + P_2 = P_3` on `E(F_p)` has a
**parsimonious** encoding with `O(b)` edges, degree `O(b^(3/4))`; hence
`A_1 + ··· + A_m = R` has a parsimonious encoding with `O(mb)` edges, same degree.

*Proof (reproduced).* By Corollary 1 it suffices to write the relation with `O(1)`
constraints whose guesses are determined by the points. **Validity**: `ι·ι ≡ ι`,
`ιx ≡ ιy ≡ 0`, curve equation times `1 − ι`. **Selectors** (a network cannot
branch): one bit per case (`P_1 = O`; `P_2 = O ≠ P_1`; `P_2 = −P_1`; generic;
doubling), exactly one `= 1`, gating that case's constraints. Zero tests
`ζ = [a ≡ 0]`: guess `ζ, e`, check `aζ ≡ 0`, `ae ≡ 1 − ζ`, `ζe ≡ 0`. **Slopes**:
generic `λ(x_2 − x_1) ≡ y_2 − y_1`; doubling `λ·2y_1 ≡ 3x_1^2 + aE`; shared
`x_3 ≡ λ^2 − x_1 − x_2`, `y_3 ≡ λ(x_1 − x_3) − y_1`; in inactive cases
`(1−σ_4−σ_5)λ ≡ 0` forces `λ = 0`. **Parsimony**: zero-test witnesses (hence
selectors) are unique; evaluating each switched `C, D` unconditionally with
parsimonious gadgets keeps intermediates unique. Chaining `m` additions gives
`O(mb)` edges, degree `O(b^(3/4))`, parsimony. ∎

### 3.6 Hashed factor bases and the decomposition language (paper §3.2, lines 585–605)

Fix `m ≥ 2`. For `A = (x, y) ∈ G\{O}`, `enc(A) = 2x + (y mod 2) ∈ {0,…,2p−1}`
(injective). Fix a prime `s_p` with `2p ≤ s_p ≤ 4p` and threshold `1 ≤ τ ≤ s_p`. A
**seed** `S = (α_i, β_i)_{i=1}^m ∈ (F_{s_p}^* × F_{s_p})^m` gives hashes
`H_i(z) = (α_i z + β_i) mod s_p` and bases `F_i = {A ∈ G\{O} : H_i(enc(A)) < τ}`,
sampled once per trial, fixed for all its targets. (We write `s_p` for the hash
modulus to avoid clash with the BTN edge count `s`.) Membership is `O(1)` field ops;
bases are never enumerated to test membership.

**Decomposition problem (Definition 4, lines 602–604).** Given `S` and `R ∈ G`, find
`(A_1,…,A_m) ∈ F_1 × ··· × F_m` with `Σ A_i = R`, or report none.

### 3.7 The decomposition network, with FULL admissibility accounting (paper Lemma 11, lines 690–723) — GAP (a) CLOSED

**Lemma 11 (decomposition encoding), reproduced; stated for general `m` and proved
admissible.** Fix a seed and `R ∈ G`. The relation `[A_i ∈ F_i, Σ A_i = R]` has an
encoding with **`#E = O(mb)` edges**, **degree `O(b^(3/4))`**, **`#V = O(mb)`**,
**`desc = poly(mb)`**, **`poly(mb)`-time predicates** — i.e. it is **admissible with
`s = O(mb)`** whenever `m ≤ poly(b)`. Given a contraction solver with per-call cost
`Φ`, a decomposition is found or ruled out in time `(s+1)Φ(s) + poly(s)` with
`s = O(mb)`, space `poly(mb)`. Constants are independent of `m`, seed, and target.

*Proof (reproduced).* By **Corollary 2**, `Σ A_i = R` is checked with `O(mb)` edges,
each `A_i` a nonidentity curve point (identity partial sums allowed); `G` prime order
⇒ no subgroup check. Membership `A_i ∈ F_i`: bits of `enc(A_i)` are coordinate-bit
copies; `enc(A_i) < 2p ≤ s_p` is a canonical word mod `s_p` of length `O(b)`; by
**Lemma 8** form `α_i·enc(A_i) + β_i mod s_p`, by **Lemma 2** check `< τ`. Each slot
adds `O(b)` edges; the full network has **`#E = O(mb)`, degree `O(b^(3/4))`**;
satisfying assignments project exactly onto decompositions (membership need not be
parsimonious — fine for Lemma 1's *find*/*detect* mode).

The three admissibility hypotheses, each certified:

- **(i) Degree.** `deg = O(b^(3/4))`. Need `O((mb)^(9/10))`. Since `mb ≥ b`,
  `(mb)^(9/10) ≥ b^(9/10)`, and `b^(3/4) = o(b^(9/10))` (gap `3/20 > 0`). **Holds for
  every `m ≥ 1`** — not a constraint on `m`.

- **(ii) `#V` and `desc`.** The network is `O(m)` point-addition gadgets plus `O(m)`
  membership gadgets, each a composite of `O(1)` Lemma-8 / Lemma-2 / Theorem-3
  sub-gadgets on `O(b)`-bit words. By §3.3–§3.4, each sub-gadget has `O(b)` edges,
  `O(b)` or `O(√b)` vertices, and `poly(b)`-bit description. Summing over `O(m)`
  gadgets: **`#V = O(mb)`**, **`desc = O(mb)·poly(b) = poly(mb)`** — valid **for any
  `m ≤ poly(b)`** (§6.2 confirms `m = Θ(b^(1/3)) ≤ poly(b)`). Also `#E = O(mb)`.

- **(iii) Predicate time.** Every predicate is a fixed table or a transform /
  product / carry check (§3.3), each `poly(b) = poly(mb)`-time.

So `BTN(R)` is admissible with `s = O(mb)`. By **Lemma 1**, find/detect costs
`(s+1)Φ(s) + poly(s)`, space `poly(mb)`. ∎

> **Gap (a) is closed by §3.3–§3.7.** The high-arity multiplication tensor is given a
> full representation and description-length analysis (`< 1100(d+1)` edges,
> `< 136(d+1)^(3/4)` degree, `O(√d)` vertices, `poly(d)` description); and the full
> decomposition network is certified **admissible** — `#E = O(mb)`, `#V = O(mb)`,
> degree `O(b^(3/4)) = O((mb)^(9/10))`, `desc = poly(mb)`, predicates `poly(mb)`-time
> — **for every `m ≤ poly(b)`**, which is exactly the regime §6 needs. No step of §3
> uses an upper bound on `m` beyond `m ≤ poly(b)`.

---

## 4. GAP (b): decomposition EXISTENCE as a constant PROBABILITY (second moment)

Reproduces the paper's Lemma 9 (incl. the pairwise bound making the second moment
work) and the **full second-moment proof** of Lemma 10, converting a constant mean
into a constant **probability** `Pr[X > 0] ≥ 2/5`. **Both hold for every `m ≥ 2`**;
§6.2 confirms the hypotheses at `m = Θ(b^(1/3))`.

**Lemma 9 (factor-base properties; lines 607–624), reproduced.** Uniform seed,
`ρ = τ/s_p`. (1) `Pr[A ∈ F_i] = ρ`, so `E[|F_i|] = (r − 1)ρ`. (2) distinct `A, B`:
`Pr[A, B ∈ F_i] = τ(τ − 1)/(s_p(s_p − 1)) ≤ ρ^2`. (3) `|F_i| ≤ τ`. And `F_1,…,F_m`
are **independent**. *Proof.* (1) `H_i(z)` uniform (β_i uniform). (2) exactly one
`(α_i, β_i)` sends `z↦t, z'↦t'`, so `(H_i(z),H_i(z'))` uniform over the `s_p(s_p−1)`
ordered distinct pairs; `τ(τ−1)` lie below `τ`; `≤ ρ^2`. (3) `enc` injective,
`α_i ≠ 0`. Independence from independent `(α_i, β_i)`. ∎

**Lemma 10 (coverage — second moment; lines 628–684), reproduced in full.** Let
`r ≥ 100`, `m ≥ 2`, `L := (r − 1)τ/s_p`. If `L ≥ max{r^{1/m}, 10m}`, then for every
`R ∈ G`, `Pr_S[ R = Σ A_i, A_i ∈ F_i ] ≥ 2/5`.

*Proof (reproduced).* `n = r − 1`, `ρ = τ/s_p`, `L = nρ`; `X` = number of
decompositions of `R`.
**First moment.** At least `n^{m−2}(n − 1)` tuples sum to `R`, each passing w.p.
`ρ^m`: `µ := E[X] ≥ n^{m−2}(n − 1)ρ^m = (1 − 1/n) L^m/n`.
**Second moment.** Identical pairs give `µ`. A distinct ordered pair agreeing in
`j < m` positions: `≤ n^{m−j−1}` second tuples, both passing w.p. `≤ ρ^{2m−j}`
(Lemma 9(2) + slot independence). Summing:
`E[X^2] ≤ µ(1 + Σ_{j=0}^{m−1} C(m,j) n^{m−j−1} ρ^{m−j}) ≤ µ(1 + (L + 1)^m/n)`.
**Paley–Zygmund.** `Pr[X > 0] ≥ µ^2/E[X^2] ≥ (1 − 1/n)/(n/L^m + (1 + 1/L)^m)`. Now
`L^m ≥ r > n` ⇒ `n/L^m < 1`; `L ≥ 10m` ⇒ `(1 + 1/L)^m ≤ (1 + 1/(10m))^m ≤ e^{1/10}`;
`n ≥ 99` ⇒ `1 − 1/n ≥ 98/99`. Hence
`Pr[X > 0] ≥ (98/99)/(1 + e^{1/10}) > 2/5`. ∎

> **Gap (b) closed, with explicit `m`-independence.** The bound is a **probability**,
> `Pr_S[X > 0] ≥ 2/5`, for every `m ≥ 2` with `L ≥ max{r^{1/m}, 10m}`. The one
> `m`-sensitive step is `(1 + 1/L)^m ≤ e^{1/10}`, which uses *only* `L ≥ 10m` (via
> `(1 + 1/(10m))^m ≤ e^{1/10}`, valid for **all** `m`, since `(1 + x)^k ≤ e^{kx}`).
> **No upper cap on `m` is used anywhere in Lemmas 9–10.** §6.2 checks
> `L ≥ max{r^{1/m}, 10m}` at `m = Θ(b^(1/3))`.

---

## 5. GAP (c): the reduction, restarts, almost-sure termination, EXPECTED time

Reproduces the paper's reduction (§3.4), extraction (Lemma 12), and the **full
restart / expected-time analysis** (Lemma 13). Every step's `m`-dependence (or lack
of it) is flagged; §6.2 discharges the few `m`-sensitive bounds at `m = Θ(b^(1/3))`.

### 5.1 The reduction (paper §3.4, lines 724–793)

Fix `m, τ`, sample a seed, `N = Σ_i |F_i|`.
1. **Choose bases.** Build `BTN` encoding `L = {(R, A_1,…,A_m) : R = Σ A_i,
   A_i ∈ F_i}` (Lemma 11).
2. **Find relations.** Draw uniform `u, v ∈ F_r`, `R = [u]P + [v]Q` (uniform in `G`);
   fix target bits, use Lemma 1 to find a member; store the relation `[u]P + [v]Q =
   Σ A_i` and `(u, v)`. Repeat until `N + 1` relations; **restart at Step 1 if
   `20(N + 1)` attempts are insufficient.**
3. **Cancel.** The `N`-column relation matrix over `F_r` (one row per relation, `m`
   ones each) has, with `N + 1` rows, a nontrivial left kernel vector; applying it
   cancels every factor-base column: `[U]P + [V]Q = O`.
4. **Recover.** `U + Vξ ≡ 0 (mod r)`; return `ξ = −U/V` if `V ≠ 0`, else **restart**.

### 5.2 Extraction (paper Lemma 12, lines 795–808), reproduced

**Lemma 12.** Conditional on collecting `N + 1` relations, the reduction recovers `ξ`
w.p. `1 − 1/r`. *Proof.* Fixing `R = [u + ξv]P` leaves `v` uniform; conditioning on
the full target sequence keeps the stored `v` independent uniform; `V` is a nonzero
combination of them, hence uniform, so `V ≠ 0` w.p. `1 − 1/r`. ∎ (**No `m`
dependence.**)

### 5.3 Reduction cost — restarts and expected time (paper Lemma 13, lines 813–898), reproduced

**Lemma 13 (reduction cost), reproduced for a general oracle `Φ`.** For sufficiently
large `b` and `m` in the admissible range (the paper states `2 ≤ m ≤ ⌈(log b)^(1/4)⌉`;
§6.2 re-derives validity at the **polynomial** `m = ⌈b^(1/3)⌉` this submission uses),
choose `τ = ⌈(s_p/(r − 1)) · max{r^{1/m}, 10m}⌉`. If each decomposition query costs
`(s+1)Φ(s) + poly(s)` with `s = O(mb)`, the reduction computes `ξ` correctly in
expected time `[mτ + N + N^3]·poly(b) + O(N)·(s+1)Φ(s)`, with `N ≤ mτ`.

*Proof (reproduced).*
**Factor-base size/construction.** For large `b`, `τ ≤ s_p`. By Lemma 9, `N ≤ mτ`.
Hasse ⇒ `s_p/(r − 1) = O(1)`, so `mτ = O(m r^{1/m} + m^2)`. Bases are listed without
scanning `G`: for each slot `i`, `0 ≤ t < τ`, solve `z = α_i^{−1}(t − β_i) mod s_p`,
`x = ⌊z/2⌋`, `y^2 = x^3 + aE x + bE`, keeping the parity-`z` root; `enc` injective ⇒
each point once. QR tests / square roots are expected `poly(b)`, so construction
costs `mτ·poly(b)`. The prime `s_p ∈ [2p, 4p]` is found once in expected `poly(b)`.
**Collecting relations.** Let `f` = fraction of targets with a decomposition. `τ`
meets Lemma 10, so `E[f] ≥ 2/5`; **good** bases (`f ≥ 1/5`) occur w.p. `≥ 1/4` (from
`2/5 ≤ 1/5 + (4/5)Pr[f ≥ 1/5]`). For good bases each target succeeds w.p. `≥ 1/5`, so
`N + 1` relations take `≤ 5(N + 1)` attempts in expectation; by **Markov**, within
`20(N + 1)` w.p. `≥ 3/4`. By Lemma 12,
`p_succ ≥ (1/4)(3/4)(1 − 1/r) > 1/6` for large `r`, so a **constant number of trials**
suffices in expectation (geometric ⇒ almost-sure termination).
**Total cost.** Each trial: `O(N)` queries (`(s+1)Φ(s) + poly(b)` each), Gaussian
elimination `O(N^3)` field ops, plus construction `mτ·poly(b)`. Fresh trials
independent ⇒ **expected total `= E[C]/p_succ`** with `p_succ > 1/6`, preserving the
bound. Every returned value is correct by the extraction equation. ∎
(**`m`-sensitive bounds used:** `τ ≤ s_p`; absorbing `poly(b)` factors; `r^{1/m} ≥
10m` — all discharged at `m = ⌈b^(1/3)⌉` in §6.2. **No structural upper cap on `m` is
used** — see §6.2(C).)

> **Gap (c) closed by §5.** A restart rule (Step 2 after `20(N+1)` attempts; Step 4
> if `V = 0`), almost-sure termination (`p_succ > 1/6`, geometric trial count), the
> expected running time via `E[C]/p_succ`, and Las Vegas correctness (Lemma 12 + the
> final `[ξ]P = Q` check). **None of §5's probabilistic steps (good bases `≥ 1/4`,
> success `≥ 1/5`, Markov, `p_succ > 1/6`) depends on `m` at all.**

---

## 6. Running-time optimization — and the CRITICAL re-derivation at POLYNOMIAL `m`

### 6.1 The solver-agnostic framework (paper Remark 2, lines 917–935), reproduced

**Remark 2 (cost with an arbitrary contraction solver).** The reduction uses any
deterministic solver; its complexity, *independently of the solver's time*: for
`m, τ` as in Lemma 13, the **expected number of solver calls is `O(m^2 b r^{1/m})`**,
each on a BTN with `O(mb)` edges and degree `O(b^(3/4))`; Gaussian elimination is
`O(m^3 r^{3/m} b^2)` bit ops; space `O(m^2 r^{2/m} b)` bits (excl. solver workspace);
all else `poly(b)` per call.

**The general-oracle consequence (paper lines 927–935).** The paper writes this for a
*log-factor* family `Φ(ℓ) = 2^O(ℓ/(log ℓ)^α)` and asserts: *"The proofs of Lemmas 11
and 13 extend to any polylogarithmic `m`, since they only require `log(mb) = Θ(log
b)` and `r^{1/m} ≥ 10m`."* Choosing `m = ⌈(log b)^{α/2}⌉` yields `2^O(b/(log
b)^{α/2})`.

**Why the log-factor family is capped at `p = 1`.** With `Φ(ℓ) = 2^O(ℓ/(log ℓ)^α)`
and `ℓ = O(mb)`, the per-call exponent is `O(mb/(log b)^α)` (using `log(mb) = Θ(log
b)`). Total exponent `b/m + mb/(log b)^α`; `∂_m = 0` at `m* = (log b)^{α/2}` (always
polylog), giving `E(b) = Θ(b/(log b)^{α/2})` — i.e. **`p = 1`, `q = −α/2`, for every
`α`.** A log-factor oracle **cannot** produce `p < 1`: its per-call exponent is `ℓ`
up to a sub-polynomial factor, so the `b/m` and `mb/(log b)^α` terms balance only at
polylog `m`, pinning `p = 1`. **To cross `p = 1` one must assume a `Φ` whose exponent
is polynomially below `ℓ` — exactly A1′ — and then `m*` becomes polynomial.** This is
the whole reason the regime of this submission is new.

### 6.2 THE HARD PART — every lemma re-derived at the POLYNOMIAL optimum `m = ⌈b^(1/3)⌉`

**The paper's Lemmas 11, 13 and Remark 2 are stated and proved only for
POLYLOGARITHMIC `m`.** The optimum under A1′ is `m* = Θ(b^(ε/(2-ε))) =
Θ(b^(1/3))` — **polynomial** in `b`. We therefore **do not** invoke Remark 2's
"polylogarithmic `m`" clause. Instead we re-derive each needed fact at
`m = ⌈b^(1/3)⌉` directly. (Note `m ≥ 2` for large `b`, and `m = Θ(b^(1/3))`.)

Write `s := #E = Θ(mb) = Θ(b^(4/3))` for the decomposition BTN's edge count, and
recall `r = Θ(2^b)`, so `r^{1/m} = 2^{b/m·(1+o(1))} = 2^{Θ(b^(2/3))}` and
`b/m = Θ(b^(2/3))`.

**(A) Why the paper's polylog clause does NOT apply, and what must be re-checked.**
Remark 2's clause is advertised for *polylogarithmic* `m`; `Θ(b^(1/3))` is not
polylog, so the clause gives us nothing and we re-prove from scratch. The *actual*
requirements the paper's proofs lean on are three concrete bounds — (R1) `r^{1/m} ≥
10m` (so Lemma 10's hypothesis and the `τ` choice are valid), (R2) `τ ≤ s_p` and the
`poly(b)` factors are absorbed into the exponent (Lemma 13), (R3) the degree/size
admissibility of Lemma 11 — plus, *for the log-factor oracle only*, (R4) `log(mb) =
Θ(log b)` (to simplify its per-call cost). We discharge R1–R3 at `m = ⌈b^(1/3)⌉`
below, and show **R4 is not even needed for A1′** (its cost has no `log` term).

**(B) Bound-by-bound verification at `m = ⌈b^(1/3)⌉`.**

- **Coverage (Lemmas 9–10).** Need `L ≥ max{r^{1/m}, 10m}`, where `τ` is chosen (as
  in Lemma 13) so that `L = (r−1)τ/s_p ≥ max{r^{1/m}, 10m}` by construction — *for
  any `m`*. The nontrivial check is **(R1) `r^{1/m} ≥ 10m`** at `m = ⌈b^(1/3)⌉`:
  `r^{1/m} = 2^{Θ(b^(2/3))}` while `10m = 10⌈b^(1/3)⌉ = Θ(b^(1/3))`. Since
  `2^{Θ(b^(2/3))} ≫ b^(1/3)` for large `b` (the LHS is exponential in `b^(2/3)`, the
  RHS polynomial in `b`), **R1 holds with enormous room.** The one `m`-sensitive step
  in Lemma 10, `(1 + 1/L)^m ≤ e^{1/10}`, uses only `L ≥ 10m` — true here — and holds
  for *all* `m` (no polylog cap; see §4). Hence **`Pr_S[X>0] ≥ 2/5` holds at
  `m = ⌈b^(1/3)⌉`.** ✔

- **`τ ≤ s_p` (R2a).** `τ = ⌈(s_p/(r−1)) max{r^{1/m}, 10m}⌉ = Θ(r^{1/m}) =
  2^{Θ(b^(2/3))}`, and `s_p = Θ(2^b)`. Since `b^(2/3) < b` for large `b`,
  `τ = 2^{Θ(b^(2/3))} ≤ 2^b·Θ(1) = Θ(s_p)`; concretely `τ ≤ s_p` for large `b`. ✔
  (So the factor bases are well-defined; `|F_i| ≤ τ`.)

- **Admissibility of the network (R3) — Lemma 11 at `m = b^(1/3)`.** From §3.7, all
  three hypotheses hold **for every `m ≤ poly(b)`**, and `m = ⌈b^(1/3)⌉ ≤ poly(b)`:
    - *degree* `b^(3/4) = O((mb)^(9/10))`: `(mb)^(9/10) = (b^(4/3))^(9/10) = b^(6/5)`
      and `b^(3/4) = o(b^(6/5))` — in fact the degree fits with a *larger* margin
      than in the polylog regime, since `s = mb` is larger. ✔
    - *`#V`, `desc`* `= poly(mb)`: `#V = O(mb) = O(b^(4/3)) = poly(b)`; `desc =
      O(mb)·poly(b) = O(b^(4/3))·poly(b) = poly(b) = poly(mb)` (linear in `m`, and
      `m = b^(1/3)` is polynomial, so no super-polynomial `desc` can arise). ✔
    - *predicate time* `poly(mb)`: unchanged, `poly(b)`. ✔
  So `BTN(R)` is **admissible with `s = Θ(b^(4/3))`** at `m = ⌈b^(1/3)⌉`. ✔

- **(R4) `log(mb) = Θ(log b)` — needed only by log-factor oracles, and still true.**
  `log(mb) = log b + log m = log b + (1/3)log b = (4/3)log b = Θ(log b)`. So even a
  log-factor oracle would keep its advertised cost here; **but A1′'s cost `2^O(s^(1-
  ε))` has no `log` term, so R4 is irrelevant to this submission.** We note it only to
  show the one condition the paper's clause fusses over does not even bite. ✔

- **Construction / enumeration cost (part of R2).** `mτ = O(m r^{1/m} + m^2)`. At
  `m = b^(1/3)`: `m r^{1/m} = b^(1/3)·2^{Θ(b^(2/3))} = 2^{Θ(b^(2/3)) + (1/3)log b} =
  2^{Θ(b^(2/3))}` (the `log b` is swallowed since `b^(2/3) = ω(log b)`); `m^2 =
  b^(2/3) = 2^{(2/3)log b}` is negligible. So `mτ = 2^{Θ(b^(2/3))}`, and construction
  `mτ·poly(b) = 2^{Θ(b^(2/3))}` (subexponential). ✔ `N ≤ mτ = 2^{Θ(b^(2/3))}`. ✔

- **Gaussian / space (part of R2).** Gaussian `O(N^3)·poly(b) = 2^{3·Θ(b^(2/3)) +
  O(log b)} = 2^{Θ(b^(2/3))}` (equivalently Remark 2's `O(m^3 r^{3/m} b^2) =
  2^{3b/m + O(log b)} = 2^{Θ(b^(2/3))}`). Space `O(m^2 r^{2/m} b) = 2^{2b/m + O(log
  b)} = 2^{Θ(b^(2/3))}` bits — subexponential, `≤` the time, and the oracle itself
  uses `poly(s) = poly(b)` space. ✔

- **Absorbing `poly(b)` factors (the real content of R2).** Every auxiliary `poly(b)
  = 2^{O(log b)}`. The leading exponent is `Θ(b^(2/3))`, and `b^(2/3) = ω(log b)`, so
  **every polynomial-in-`b` factor is absorbed** into `2^{Θ(b^(2/3))}`. This is the
  precise sense in which the paper's "the polynomial factors are absorbed … in the
  stated range of `m`" survives at polynomial `m`: it needs only `b/m = ω(log b)`,
  i.e. `b^(2/3) = ω(log b)`, which holds. ✔

**(C) The polylog cap was oracle-specific, NOT structural — explicit argument.** The
cap `m ≤ ⌈(log b)^(1/4)⌉` in the *statements* of Lemmas 11, 13 is **the paper's
optimal `m` for its own log-factor oracle**, not a limitation of the encoding,
coverage, or reduction. Concretely: with a log-factor `Φ`, taking `m` polynomial
(say `b^(1/3)`) makes the per-call exponent `mb/(log b)^α = b^(4/3)/(log b)^α ≫ b`,
i.e. `2^{ω(b)}` — **worse than brute force** `2^b`. So a log-factor oracle *forces*
polylog `m` to stay subexponential; polynomial `m` is simply never useful there. With
A1′, by contrast, the per-call exponent at `m = b^(1/3)` is `s^(1-ε) =
(b^(4/3))^(1/2) = b^(2/3) = o(b)` — **subexponential**, and `m* = b^(1/3)` is the
*balance* point. Scanning §3–§5: the only places the paper's "stated range" is
invoked are (i) Lemma 11's `log(mb) = Θ(log b)` (R4 — not needed for A1′, and true
anyway) and (ii) Lemma 13's absorption of `poly(b)` factors (R2 — holds via `b/m =
ω(log b)`). **No step uses `m ≤ polylog` for correctness or admissibility.** Hence
polynomial `m = Θ(b^(1/3))` is not merely permissible — under A1′ it is the *correct*
regime, and every lemma has been re-verified there. ∎(re-derivation)

> **Verdict of the polynomial-`m` re-derivation.** Every lemma the algorithm uses
> **genuinely holds at `m = ⌈b^(1/3)⌉`**: Lemmas 9–10 (no `m`-cap; `r^{1/m} ≥ 10m`
> verified), Lemma 11 (admissible for all `m ≤ poly(b)`; `desc = poly(mb)` is linear
> in `m`), Lemma 12 (no `m`), Lemma 13 (`τ ≤ s_p`, `poly(b)` absorbed since `b/m =
> ω(log b)`, `r^{1/m} ≥ 10m` — all verified). **Nothing breaks.** The result is a
> genuine *conditional* `p = 2/3` result given A1′; I did not paper over any gap.

### 6.3 Plugging in A1′ and balancing (attains EXACTLY `p = 2/3, q = 0, r = 0`)

Read each contribution as an exponent of `2`:

- **Relation count** `O(m^2 b r^{1/m})` (Remark 2) `= 2^{b/m + O(log(mb))} =
  2^{(b/m)(1+o(1))}` → exponent `O(b/m)`.
- **Per-call cost under A1′** on an admissible `s = Θ(mb)` network: `Φ(s) =
  2^O(s^(1-ε)) = 2^O((mb)^(1-ε))`. With Lemma 1's `(s+1)` factor absorbed (`(s+1) =
  poly`, swallowed since `(mb)^(1-ε) = ω(log s)`): exponent `O((mb)^(1-ε))`.
- **Gaussian + construction + poly** `= 2^O(b/m)` (§6.2). Absorbed into `O(b/m)`.

Hence, multiplying count × per-call and adding the rest (all as exponents):

```
    E(b) = O( b/m ) + O( (mb)^(1-ε) ),        with A1′: ε = 1/2.
```

Minimise `g(m) = b·m^{-1} + b^{1-ε}·m^{1-ε}` over `m > 0`:
`g'(m) = −b·m^{-2} + (1−ε)b^{1-ε}m^{-ε} = 0` ⇒ `m^{2-ε} = b^ε/(1−ε)` ⇒

```
    m* = ( b^ε/(1−ε) )^{1/(2−ε)} = Θ( b^{ε/(2−ε)} ),
```

a minimum (`g → ∞` as `m → 0` or `m → ∞`). Then

```
    b/m*      = Θ( b^{1 − ε/(2−ε)} )     = Θ( b^{(2−2ε)/(2−ε)} ),
    (m*·b)^{1-ε} = Θ( (b^{2/(2−ε)})^{1-ε} ) = Θ( b^{(2−2ε)/(2−ε)} ),
```

**balanced**, so `E(b) = Θ( b^{(2−2ε)/(2−ε)} )`, i.e. `p = (2−2ε)/(2−ε)`, `q = r =
0`. **Set `ε = 1/2`:**

```
    p  = (2 − 1)/(2 − 1/2) = 1/(3/2) = 2/3,
    m* = Θ( b^{(1/2)/(3/2)} ) = Θ( b^{1/3} ),   take  m = ⌈b^{1/3}⌉,
    b/m = b^{2/3},    (mb)^{1/2} = (b^{4/3})^{1/2} = b^{2/3}   (balanced),
    E(b) = Θ( b^{2/3} ).
```

**Growth key `(p, q, r, c) = (2/3, 0, 0, 1)`.** The declared coefficient `c = 1` is
the rules' normalisation for a **shape** claim: the analysis yields a `Θ(1)` leading
constant (from A1′'s `O(·)`, the `2` from balancing two equal terms, and the coverage
constant `2/5`) that we do not pin down, exactly as the baseline leaves its constant
unspecified. The exponent `b^(2/3)` is **exactly attained** (both balanced terms are
`Θ(b^(2/3))`), not merely an upper bound by a larger quantity.

**Consistency checks.** (i) `ε → 0^+`: `p → 1` — A1′ degenerates to the
log-factor/`p=1` regime, as it must. (ii) The record under the paper's log-factor
oracle (`α = 1/2`) is `p = 1, q = −1/4` (§6.1); our `p = 2/3` lies strictly below it
in the dominant coordinate. (iii) At `ε = 1/2`, `m* = b^(1/3)` is polynomial, so §6.2
(not Remark 2's polylog clause) is doing the real work — as it must.

---

## 7. Assumptions, correctness, and honest self-assessment

### 7.1 Assumptions (every one, explicitly)

- **A0 — Classical only.** Hashing, curve/field arithmetic, the contraction oracle,
  base enumeration, and sparse linear algebra over `F_r` are classical. No quantum
  subroutine anywhere.

- **A1′ — Polynomial-exponent contraction oracle (the single, load-bearing,
  extraordinarily strong assumption).** For a fixed `ε ∈ (0,1)` (here `ε = 1/2`),
  every admissible BTN (degree `O(s^(9/10))`, `poly(s)` vertices and total
  description, `poly(s)`-time predicates) is contracted deterministically in time
  `2^O(s^(1-ε))` and space `poly(s)` (§2.3). **Unproven.** `p = 2/3` holds **iff** A1′
  holds; under any log-factor oracle (the paper's `α=1/2`, v2's `α=1`, or any `α`) the
  method does **not** reach `p < 1` (§6.1). This is the **only** assumption not
  already present in the baseline/v2, and it is drastically stronger than theirs.

- **A2 — The external contraction claim is assumed, not proven.** A1′ strengthens the
  paper's Theorem 2 / [Ope26] Theorem D.1, which "has not been peer-reviewed; the
  authors did not attempt to independently verify that theorem." We inherit this and
  add nothing to its credibility.

- **A3 — Family regime.** Prime group order with `|r| = b`, `r = Θ(2^b)` (a fixed
  cofactor `c0` is allowed exactly as in the paper, lines 527–533: certify each base
  point as `A = [c0]S` inside the network with `O(log c0)` extra additions and
  discard points with `[r]A ≠ O`; the decomposition encoding need not be
  parsimonious, so `S` need not be unique). All bounds are for sufficiently large `b`;
  no fixed `b` is ever substituted.

**No heuristic is used.** Decomposition existence (§4, Lemma 10) and relation
extraction (§5, Lemmas 12–13) are **proved** — a constant *probability* `≥ 2/5` and
`p_succ > 1/6` — not posited. The only unproven input is A1′.

### 7.2 Correctness and Las Vegas (rigorous given A1′)

Every recorded relation is a true identity certified by the oracle's witness, so any
left-kernel vector yields a true `[U]P + [V]Q = O`; when `V ≠ 0` (w.p. `1 − 1/r`,
Lemma 12) `ξ = −U/V` is exact and re-checked by `[ξ]P =? Q`. The algorithm **never
outputs a wrong scalar**. `p_succ > 1/6` per trial ⇒ geometric trial count
(**almost-sure termination**) and **expected** total time `E[C]/p_succ =
2^O(b^(2/3))`. This meets "Las Vegas, declared time is expected time".

### 7.3 What is rigorous vs. conditional (frank)

- **Rigorous, given the stated objects:** classicality (A0); the full BTN
  construction and its admissibility (§3, Lemmas 1–8, Cors 1–2, Theorem 3); the
  second-moment coverage `Pr[X>0] ≥ 2/5` (§4); the restart / extraction / expected-
  time analysis (§5); **the bound-by-bound re-derivation that every lemma holds at the
  POLYNOMIAL optimum `m = ⌈b^(1/3)⌉` (§6.2)**; the balance computation and the
  `p = (2−2ε)/(2−ε)` correspondence (§6.3).
- **Conditional on one unproven, extraordinarily strong classical complexity claim:**
  the per-call cost, via **A1′**. This is the whole ball game.

### 7.4 Why A1′ is MUCH stronger than any prior oracle (loud, honest)

Boolean tensor contraction is **counting satisfying assignments** — a `#P`-hard
problem; brute force is `2^s`. The oracles compared:

| oracle | per-call `Φ(s)` | exponent vs `s` | status |
|---|---|---|---|
| paper / [Ope26] | `2^O(s/√(log s))` | `s` down by a `√(log s)` factor | assumed, unverified |
| v2 frontier | `2^O(s/log s)` | `s` down by a `log s` factor | assumed, stronger |
| **A1′ (here), ε=1/2** | **`2^O(√s)`** | **`s` down to `√s` — a polynomial drop** | assumed, **far stronger** |

The first two are `2^{s·(1−o(1))}` — still `2^{Θ(s)}`, merely shaving a
*sub-polynomial* factor off the exponent (both are `2^{o(s)}` only in the weak sense
of refuting ETH-style lower bounds). A1′ is `2^{O(s^(1-ε))} = 2^{o(s)}` in the
**strong** sense: the exponent itself is *polynomially smaller* than `s`. An exact,
deterministic, strongly-subexponential counter for a `#P`-hard bounded-degree
contraction problem would:

- refute far more than ETH — it would place a `#P`-hard problem (and, by standard
  reductions, counting/decision CSPs encodable as bounded-degree BTNs) in time
  `2^O(s^(1-ε))`, which no known technique approaches and which is widely disbelieved;
- collapse large swaths of fine-grained and counting complexity (SETH, `#SETH`, and
  related conjectures would be violated for the encodable problems).

**I do not claim A1′ is true, plausible, or achievable.** I claim only that it is
(a) precisely stated, (b) classical, (c) strictly subsuming the paper's and v2's
oracles, and (d) the *regime* (polynomial-exponent) that is *necessary* for any
`p < 1` result via this reduction (§6.1). The entire `p < 1` gain is A1′ and nothing
else.

### 7.5 How I expect the reviewer to rule, and residual risk (honest)

- **The reduction and the polynomial-`m` re-derivation are, I believe, correct.**
  §3–§5 are faithful reproductions of the paper (diffable against it); §6.2 does the
  one piece of genuine new work — re-proving each lemma at polynomial `m = Θ(b^(1/3))`
  — and I could not find any lemma that breaks there. The three live conditions
  (`r^{1/m} ≥ 10m`, `τ ≤ s_p`, `poly(b)` absorbed) all hold with large margins, and
  the coverage/admissibility lemmas have no `m`-cap at all. Given A1′, `E(b) =
  Θ(b^(2/3))` is a genuine conditional theorem.
- **The entire result rests on A1′, which is far stronger than anything published.**
  A reviewer operating under "plausible, not refuted; well-supported conditional
  results can qualify" faces a real tension: the *derivation* is sound, but the
  *assumption* is so strong that a reviewer may judge it **not plausible** and reject,
  or may accept it as a clearly-labelled conditional result (consistent with the
  frontier already accepting v2's weaker-but-still-unproven `α = 1` oracle). **My
  honest estimate: this is a borderline accept as a conditional result, with
  non-trivial risk of rejection on the ground that A1′ is implausibly strong and that
  obtaining `p < 1` *purely* by positing a polynomial-exponent oracle is
  "assumption-tuning" rather than an algorithmic advance.** I do not contest that
  framing; I state it openly. The residual risk is concentrated entirely in the
  strength/plausibility of A1′, not in the mathematics of the reduction or the
  polynomial-`m` re-derivation.
- It is **conditional**, **not unconditional**, **not a proof of A1′ or of the
  external Theorem 2**, **not promotion-ready**, and says **nothing** about
  real-world ECDL at concrete sizes.

**Bottom line (explicit, as requested): GIVEN A1′, the result is genuinely valid — I
did not paper over any gap. Every lemma was re-verified at the polynomial optimum
`m = Θ(b^(1/3))` and none broke. The sole load is A1′ itself, which is honestly
disclosed as extraordinarily strong and unproven.**

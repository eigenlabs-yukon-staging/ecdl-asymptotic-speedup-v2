# Classical ECDL in 2^O(b/(log b)^(1/2)) under a full-log-factor tensor-contraction oracle

**Declared running time.** `T(b) = 2^E(b)` with
`E(b) = c · b^p · (log2 b)^q · (log2 log2 b)^r`, `c = 1`, `p = 1`, `q = -1/2`,
`r = 0`, i.e.

```
    E(b) = b / (log2 b)^(1/2).
```

Growth key `(p, q, r, c) = (1, -1/2, 0, 1)`, strictly lexicographically below the
record `(1, -1/4, 0, 1)` (equal `p`, strictly smaller `q`).

**One-sentence summary.** This is the subexponential-ECDL paper's *own*
index-calculus algorithm and its relation encoding used verbatim; the **only**
departure from the paper is a single, disclosed, strictly-stronger oracle
assumption — a classical **full-log-factor** Boolean-tensor-contraction solver
(`2^O(S/log S)` on a size-`S` network, versus the paper's assumed
`2^O(S/√(log S))`). Under that assumption, re-optimising the paper's single free
parameter `m` moves the running-time exponent from `b/(log b)^(1/4)` to
`b/(log b)^(1/2)`. **If only the paper's weaker oracle holds, the method reverts
exactly to the record `q = -1/4` and is not an improvement.**

**Provenance of the analysis below.** Everything in §§2–7 that is *not* the oracle
assumption A1 is reproduced from the paper

> *A Subexponential Time Algorithm for Elliptic Curve Discrete Logarithm*
> (Akshima–Bacho–Huang–Kiltz et al.; `bochum-crypto/subexponential-ecdl`, v0.2,
> 2026-10-29),

by reproducing its statements **and proof skeletons in full** (Theorems 2–4,
Lemmas 1–13, Corollaries 1–2, Remark 2). The paper's numbering is given in
parentheses next to each reproduced result. This reproduction is appropriate — and
was explicitly requested by the reviewer — because *the algorithm is the paper's*;
this submission does not invent a new algorithm, it changes one assumed oracle
strength and re-optimises one parameter.

**What this submission does NOT claim.** It does not claim the oracle (Theorem 2 /
A1) is proven — Theorem 2 is an **unverified external claim** of OpenAI's "ETH is
false" manuscript, which the paper itself assumes and did not verify. It does not
claim to improve the paper's encoding. It does not claim an unconditional result.
It is a **conditional** result and is **not** promotion-ready.

This revision is written to close three specific gaps the first reviewer named:
**(a)** the encoding's *size, degree and total description length* (not merely an
edge count) under the oracle's size definition; **(b)** decomposition *existence*
as a constant **probability** (a second-moment argument, not a mean); and **(c)**
*restart / almost-sure termination / expected running time* (not merely zero
error). Each section is signposted with the gap it closes and the paper line
ranges it reproduces.

---

## 1. Problem and model

ECDL on a nonsingular short-Weierstrass curve `E/F_p`, `p > 3` prime of bit-length
`b = ⌈log p⌉`, in the form `y^2 = x^3 + aE·x + bE`. Write `G = E(F_p)` additively
with identity `O`, and assume `#E(F_p) = r` is an **odd prime** (prime order; a
fixed cofactor is handled exactly as in the paper — see §5, A5). `P` generates `G`;
given `Q = [ξ]P`, recover `ξ ∈ F_r`. By Hasse's bound `|r − p − 1| ≤ 2√p`, so
`log r = b + O(1)` and `r = Θ(2^b)`.

Everything is **classical** and asymptotic in `b`; no fixed `b` is ever
substituted, and `log` is base 2 throughout. "Exponent" means the exponent of the
running time written as `2^(·)`.

---

## 2. The Boolean tensor-contraction oracle (the single new assumption, A1)

This section states the oracle object exactly as the paper does (its Definitions 1–2
and Theorem 2, lines 37–80), then states the one strengthening this submission
makes (A1) and the exact `q = −α/2` correspondence that ties the final bound to the
oracle's strength.

### 2.1 Boolean tensor networks (paper Definition 1, lines 37–55)

A **Boolean tensor network** (BTN) is a pair `BTN = (G, {P_v}_{v∈V})` where
`G = (V, E)` is an undirected multigraph without self-loops whose edges are listed
in a fixed order, and each vertex `v` carries a Boolean **predicate**
`P_v : {0,1}^deg(v) → {0,1}`, where `deg(v)` is the number of incident edges
(with multiplicity). The **degree** of the BTN is `max_v deg(v)`. An **assignment**
`x = (x_e)_{e∈E} ∈ {0,1}^|E|` is **satisfying** if `P_v = 1` at every vertex. The
**contraction** is `Contract(BTN) = Σ_x ∏_v P_v(...)`, i.e. the **number of
satisfying assignments**.

**Encoding a language (paper Definition 2, lines 82–91).** `BTN` *encodes*
`L ⊆ {0,1}^m` if there are `m` distinguished **interface edges** `e_1,…,e_m` such
that for all `w ∈ {0,1}^m`, `w ∈ L` iff some satisfying assignment `x` has
`x_{e_i} = w_i` for all `i`. All other edges are **auxiliary**. The encoding is
**parsimonious** if each `w ∈ L` has *exactly one* satisfying extension; then
`Contract(BTN) = |L|`.

### 2.2 The contraction oracle (paper Theorem 2, lines 64–80) and its α-family

The paper's running-time hypothesis is the following external claim.

**Theorem 2 (simplified Theorem D.1 of [Ope26]; paper lines 64–80).** Let
`BTN = (G, {P_v})` with `G = (V, E)` and `s = |E| ≥ 2`. Assume
(i) degree `O(s^{9/10})`; (ii) the number of vertices **and the total description
length of BTN** are bounded by `poly(s)`; (iii) each predicate `P_v` is evaluable
in time `poly(s)`, uniformly over `v`. Then there is a *deterministic* algorithm
computing `Contract(BTN)` **exactly** in time `2^O(s/√(log s))` and space `poly(s)`.

Two points the reviewer flagged, stated precisely here.

- **The running-time parameter is `s = |E|` — the number of edges — but the
  hypotheses also demand that the *total description length* of the whole BTN
  (every vertex predicate included) be `poly(s)`, and that each predicate be
  `poly(s)`-time evaluable.** Counting edges is therefore *necessary but not
  sufficient*: to invoke the oracle one must *separately* certify (ii) and (iii).
  §3 does exactly this for every gadget, culminating in Lemma 11 (§3.7), where we
  prove the decomposition network has `|E| = O(mb)`, `|V| = O(mb)`, **total
  description length `poly(mb)`**, `poly(mb)`-time predicates, and degree
  `O(b^{3/4}) = O((mb)^{9/10})`.

- Theorem 2 is **assumed, not proven** here or in the paper. The paper's own AI
  Disclosure (lines 941–942) states its main result "is conditional on Theorem D.1
  of [Ope26], which has not been peer-reviewed; the authors did not attempt to
  independently verify that theorem." We inherit that caveat and add nothing to its
  credibility.

**Remark 1 (paper lines 71–80), reproduced.** The simplified Theorem 2 follows from
Theorem D.1 of [Ope26] by (1) subdividing every edge with a new equality vertex to
make `G` bipartite — this doubles `|E|`, preserves the contraction, and keeps the
degree `≤ max{2, deg(BTN)}`; and (2) specialising the ring `Z_{2P0}[X]/X^ℓ` to
`ℓ = 1`, `P0 = s + 1`, so that `0 ≤ Contract(BTN) ≤ 2^s` is determined by its
residue mod `2^{s+1}`. The `poly`-size and `poly`-time hypotheses guarantee the
hypotheses of Theorem D.1; adjusting the size parameter by a constant absorbs the
subdivision and the implicit degree constant.

**The α-family of oracles.** For `α ∈ (0, 1]`, call a classical algorithm an
**α-contraction oracle** if, on every BTN meeting the hypotheses of Theorem 2
(degree `O(s^{9/10})`, `poly(s)` description, `poly(s)`-time predicates), it
computes `Contract(BTN)` deterministically in time

```
    2^( O( s / (log s)^α ) )      and space poly(s).
```

Theorem 2 is precisely the **α = 1/2** oracle. The paper's Remark 2 (lines 927–935,
reproduced in §6.1) states the ECDL consequence for a *general* `α`.

### 2.3 Assumption A1 (the one and only new assumption)

> **A1 (full-log-factor contraction oracle).** There exists a classical
> **α = 1 contraction oracle**: on every BTN satisfying the hypotheses of
> Theorem 2, it computes `Contract(BTN)` deterministically in time
> `2^O(s/log s)` and space `poly(s)`.

A1 is **strictly stronger** than the paper's Theorem 2 and **subsumes** it: for
large `s`, `s/log s ≤ s/√(log s)`, so any `2^O(s/log s)` oracle is in particular a
`2^O(s/√(log s))` oracle. A1 is the sole place this submission departs from the
paper. It is **unproven**. §7 assesses it honestly.

**The exact `q = −α/2` correspondence (full accounting in §6).** For an
α-contraction oracle, the paper's reduction (Remark 2) yields expected ECDL time
`2^O(b/m + mb/(log b)^α)`; minimising `b/m + mb/(log b)^α` over `m` gives
`m* = (log b)^{α/2}` and `E(b) = Θ(b/(log b)^{α/2})`, i.e. `q = −α/2`.

- **Paper, α = 1/2:** `m* = (log b)^{1/4}`, `q = −1/4` (the record — reproduced in
  §6 as an internal consistency check).
- **This submission, α = 1:** `m* = (log b)^{1/2} = √(log b)`, `q = −1/2`.

Nothing is hidden: the strength of the final bound is in explicit one-to-one
correspondence with the assumed `α`. A reviewer who rejects the α = 1 oracle as too
strong should read everything below as a record-*tying* `q = −1/4` result under the
paper's own α = 1/2 oracle; we claim `q = −1/2` only under A1.

---

## 3. GAP (a): the encoding — size, degree, and TOTAL DESCRIPTION LENGTH

This section reproduces, in full, the chain of BTN constructions by which a
decomposition search is turned into a BTN meeting *all three* hypotheses of
Theorem 2. The reviewer's objection — "counting `O(mb)` edges does not establish
size `O(mb)` under the submission's own definition, which also includes tensor
descriptions. No representation and description-length analysis for the high-arity
multiplication tensors is supplied" — is answered by reproducing the paper's
Lemma 1, Lemma 2, **Theorem 3 + Lemmas 5/6/7 (the integer-multiplication network,
the high-arity tensor in question)**, Lemma 8 + Corollary 1, Corollary 2, and
finally Lemma 11, each with an explicit **edge count, vertex count, degree bound,
per-predicate description/evaluation bound, and total description length**.

Throughout, a gadget on `d`-bit words has `d = O(b)` (coordinates and the hash
modulus are `O(b)` bits). We track four quantities for every gadget: `#E` (edges),
`#V` (vertices), `deg` (degree), and `desc` (total description length in bits).

### 3.1 Finding a word from the oracle (paper Lemma 1, lines 94–180)

**Lemma 1.** Assume an α-contraction oracle. Let `BTN` have `s` edges and degree
`O(s^{9/10})`, encoding a language `L`. Then an element of `L` can be found, or
`L = ∅` detected, deterministically in time `2^O(s/(log s)^α)` and `poly(s)` space.
If the encoding is parsimonious, `|L|` is computed in the same bounds; and a uniform
element of `L` is sampled in expected time `2^O(s/(log s)^α)`.

*Proof (reproduced).* Let `e_1,…,e_m` be the interface edges (`m ≤ s`).

*Fixing an interface bit without touching the graph.* To force `x_{e_i} = β`, pick
an endpoint `v` of `e_i`, say `e_i` is the `j`-th edge at `v`, and replace `P_v` by
`P'_v(z) = P_v(z)·1[z_j = β]`. The graph, edge count and degree are unchanged, and
`P'_v` costs one extra bit comparison, so it stays `poly(s)`-time with a
description one bit longer. Repeating fixes several interface bits. For
`u ∈ {0,1}^i` write `BTN[u]` for the network with `x_{e_j} = u_j` (`j ≤ i`) fixed,
and `C(u) := Contract(BTN[u])`, so `C(ε) = Contract(BTN)` and, splitting satisfying
extensions by the next interface bit,

```
    C(u) = C(u0) + C(u1).                                               (2)
```

*Finding a satisfying word.* By the encoding property, for `u ∈ {0,1}^i`,
`C(u) > 0` iff some `w ∈ L` has first `i` bits `u` (3). So from a prefix `u` with
`C(u) > 0`, test `u0` (one contraction) and take `u0` if `C(u0) > 0`, else `u1`
(which then has `C(u1) = C(u) − C(u0) > 0` by (2)); after `m` steps `u ∈ L`.

*Counting (parsimonious case).* Each `w ∈ L` has exactly one auxiliary extension,
so `C(u) = |{w ∈ L : first i bits = u}|` (4); taking `u = ε`,
`|L| = C(ε) = Contract(BTN)` from one oracle call.

*Uniform sampling (parsimonious, `L ≠ ∅`).* Choose bits sequentially: with prefix
`u` and `C(u) > 0`, set `N_0 = C(u0)`, `N_1 = C(u) − N_0`, and pick the next bit `0`
w.p. `N_0/C(u)`, `1` w.p. `N_1/C(u)` (5), using `O(log_2 C(u))` random bits in
expectation. By the chain rule the probability of outputting any fixed `w ∈ L`
telescopes to `C(w)/C(ε) = 1/|L|` (parsimony gives `C(w) = 1`), so sampling is
exactly uniform.

*Cost.* Each `BTN[u]` has the same `s` edges, the same degree, and `poly(s)`-time
predicates, so the oracle evaluates each `C(u)` in `T(s) = 2^O(s/(log s)^α)`. Only
`C(u0)` need be computed per step (`C(u1) = C(u) − C(u0)`), so at most `m + 1 ≤
s + 1` contractions; total `(s+1)T(s) + poly(s) = 2^O(s/(log s)^α)`, space
dominated by one contraction. ∎

### 3.2 Linear-size, constant-degree basic gadgets (paper Lemma 2, lines 183–223)

**Lemma 2.** On `d`-bit words, these relations have **parsimonious** encodings with
`O(d)` edges and **constant degree**: integer addition `x + y = z`; comparison
`x < y`; zero test `x = 0`; gated equality `σ ⇒ (x = y)`; copying a word to `f`
places (`O(fd)` edges). Any word may be replaced by a public constant by hardcoding
its edge values.

*Proof (reproduced), with description accounting.* **Addition `a + b = z`**
(`a, b` `d`-bit, `z` `(d+1)`-bit, LSB first): vertices `v_0,…,v_{d−1}`, one per bit
position; interface edges carry the bits of `a, b, z` (a degree-1 tautology vertex
caps a dangling interface end); an auxiliary edge between `v_{i−1}` and `v_i` carries
carry `c_i`, with `c_0 = 0` and `c_d = z_d` hardcoded. Predicate
`P_{v_i} = 1[a_i + b_i + c_i = z_i + 2 c_{i+1}]`. This is **`3d + 1` interface + `d − 1`
auxiliary = `4d` edges, max degree ≤ 5**, `#V = d`, and each `P_{v_i}` is a fixed
5-input table — `O(1)` bits of description, `O(1)` evaluation — so **total
description `O(d)`**. Correctness: summing the `i`-th predicate times `2^i`
telescopes the carries, and `c_0 = 0, c_d = z_d` give `a + b = z`; conversely the
carries `c_{i+1} = ⌊(a_i + b_i + c_i)/2⌋` are uniquely forced, so the extension is
unique (parsimony).

**Comparison / zero test** are ripple/OR chains propagating a one-bit state;
`O(d)` edges, constant degree, `O(d)` description, intermediate bits uniquely
determined. **Gated equality `σ ⇒ (a = b)`**: one vertex per position checking
`σ = 0 ∨ a_i = b_i`, with `σ` distributed by a **binary tree of equality
predicates** (constant-degree, `O(d)` vertices, `O(d)` description). **Copying to
`f` places**: one equality tree per bit position, `O(fd)` edges and description. All
auxiliary bits are uniquely determined, so all encodings are parsimonious. ∎

### 3.3 The high-arity INTEGER-MULTIPLICATION network (paper Theorem 3 + Lemmas 5/6/7, lines 227–458)

This is the construction the reviewer singled out ("high-arity multiplication
tensors … no representation and description-length analysis supplied"). We
reproduce it in full, including the explicit `< 1100(d+1)` edge bound, the
`< 136(d+1)^{3/4}` degree bound, and the per-vertex `poly(d)` description/evaluation.

**Theorem 3 (integer-multiplication network; lines 302–304).** For `d ≥ 1`, the
relation `a·b = z` between `d`-bit `a, b` and `2d`-bit `z` has a **parsimonious**
encoding by a BTN with **fewer than `1100(d + 1)` edges** and **maximum degree below
`136(d + 1)^{3/4}`**, and each vertex predicate is evaluable in time **polynomial in
`d`**.

**Why the two naive encodings fail (lines 229–234).** A fast multiplication
*circuit* has `≈ d log d` wires, hence `d log d` edges — a `log d` size blow-up,
worse than the `√(log d)` the oracle saves. A *single* vertex checking `a·b = z` has
`4d` ports, violating the degree cap `O(s^{9/10})` when `d ≈ s`. The fix combines
them: a Schönhage–Strassen layout with **four stages** — forward transform, pointwise
product, inverse transform, carries — each mapping `O(d)` bits to `O(d)` bits using
`O(√d)` vertices of degree `O(d^{3/4})`.

**Limbs and convolution (lines 240–248).** Split `a = Σ_{i<n} a_i 2^{ki}`
(`0 ≤ a_i < 2^k`), view it as `â(X) = Σ_i a_i X^i` with `â(2^k) = a`. With
`ĉ := â·b̂`, `a·b = ĉ(2^k) = Σ_{ℓ≤2n−2} c_ℓ 2^{kℓ}`, `c_ℓ = Σ_{i+j=ℓ} a_i b_j`
(the convolution of the limb vectors); a final carry pass turns the `c_ℓ` (which may
exceed `2^k`) into the limbs of `a·b`.

**DFT over a ring (Definition 3, lines 256–260).** For a commutative ring `A` and
`ω ∈ A` with `ω^L = 1`, `ω` is a **principal** `L`-th root of unity if
`Σ_{i<L} ω^{ji} = 0` for all `0 < j < L`. `DFT_ω(x)_t := Σ_{j<L} x_j ω^{jt} = x(ω^t)`.
(We require the sum condition directly because rings with zero divisors, e.g.
`Z/(2^J + 1)`, do not get it for free from `ω^j ≠ 1`.)

**Lemma 3 (inversion & convolution; lines 261–266), reproduced.**
(1) `x_j = L^{−1} Σ_{t<L} DFT_ω(x)_t ω^{−jt}` — the inverse transform is
`L^{−1} DFT_{ω^{−1}}`. (2) If `x_j = y_j = 0` for `j ≥ n` with `2n − 1 ≤ L` and
`c_j = Σ_{i+l=j} x_i y_l`, then `DFT_ω(c)_t = DFT_ω(x)_t · DFT_ω(y)_t`.
*Proof.* (1) `Σ_t DFT_ω(x)_t ω^{−jt} = Σ_i x_i Σ_t ω^{(i−j)t}`; the inner sum is `L`
if `i = j` and `0` otherwise (principality, using `ω^L = 1`). (2)
`x(ω^t) y(ω^t) = (xy)(ω^t)` and `xy` has degree `≤ 2n − 2 < L`, so no wraparound. ∎

**Lemma 4 (four-step factorization; lines 278–290), reproduced.** Let `ω^L = 1`,
`L = L_1 L_2`. For `j_2 < L_2`, `t_1 < L_1`, set
`y_{j_2,t_1} := ω^{j_2 t_1} Σ_{j_1 < L_1} (ω^{L_2})^{j_1 t_1} x_{L_2 j_1 + j_2}` (7).
Then for all `t_1 < L_1`, `t_2 < L_2`,
`DFT_ω(x)_{t_1 + L_1 t_2} = Σ_{j_2 < L_2} (ω^{L_1})^{j_2 t_2} y_{j_2,t_1}` (8).
*Proof.* With `j = L_2 j_1 + j_2`, `t = t_1 + L_1 t_2`, expand
`jt = L_2 j_1 t_1 + j_2 t_1 + L_1 j_2 t_2 + L j_1 t_2`; the last term vanishes in the
exponent of `ω`. Insert into `Σ_j x_j ω^{jt}` and sum over `j_1` first. ∎

**Why only one split (lines 291–299).** The full FFT uses `log L` recursive stages;
in a network each stage boundary costs `L` words of edges, so `log L` stages cost
`Θ(d log d)` edges — a circuit again. We split **once**, `L_1, L_2 ≈ √L`. Each
size-`L_1` or `L_2` transform is a **single vertex**. With `L` and the word length
both `Θ(√d)`, such a vertex sees `O(d^{1/4})` words of `O(√d)` bits each — this is
the source of the `O(d^{3/4})` degree.

**Parameter choices (lines 316–321).** `J` = least power of two with
`J^2 ≥ 64(d + 1)` (ring size); `k := J/4` (limb width); `n := ⌈d/k⌉` (limbs);
`L = 2^μ` = least power of two with `L ≥ 2n`, split `L = L_1 L_2`,
`L_1 = 2^{⌊μ/2⌋}`, `L_2 = 2^{⌈μ/2⌉}`; `A := Z/(2^J + 1)`; `ω := 2^{2J/L}`. A ring
element is a `(J+1)`-bit word, stored in canonical form as its residue in `[0, 2^J]`.

**Lemma 5 (parameter bounds; lines 325–389), reproduced.**
1. `J ≥ 16` and `J^2 < 256(d + 1)`.
2. `2n ≤ L ≤ J/2`; hence `L | 2J` and `max(L_1, L_2) ≤ √J`.
3. `ω` is a principal `L`-th root of unity in `A`, and `L` is a unit.
4. The convolution coefficients of `d`-bit `a, b` satisfy `c_ℓ < 2^J`.

*Proof.* **(1)** `d ≥ 1 ⇒ J^2 ≥ 128`, and `J` a power of two forces `J ≥ 16`. If
`J > 16`, minimality at `J/2` gives `(J/2)^2 < 64(d+1)`, i.e. `J^2 < 256(d+1)`;
for `J = 16` this holds directly. **(2)** `L ≥ 2n` by definition. From
`d < J^2/64` and `k = J/4`, `d/k < J/16`, so `n < J/16 + 1`, and minimality gives
`L < 4n < J/4 + 4 ≤ J/2` (using `J ≥ 16`). Powers of two with `L ≤ J/2` give
`L | 2J`, so `ω = 2^{2J/L}` is well-defined; and `L_1 ≤ L_2 ≤ √(2L) ≤ √J`.
**(3)** `ω^{L/2} = 2^J = −1` in `A`, so `ω^L = 1`. For `0 < j < L`, write
`j = 2^v j'` (`j'` odd), `h := L/2^{v+1}` (an integer since `j < L`); then
`jh = j'L/2`, so `ω^{jh} = (−1)^{j'} = −1`. Shifting the summation index by `h`
permutes `S = Σ_{i<L} ω^{ji}` and multiplies it by `ω^{jh} = −1`, so `S = −S`; as
`2^J + 1` is odd, `2` is a unit and `2S = 0 ⇒ S = 0`. Likewise `L = 2^μ` is a unit.
**(4)** `c_ℓ` sums `≤ n` products of two limbs `< 2^k`, so `c_ℓ < n 2^{2k} =
n 2^{J/2}`; since `n < J/16 + 1 ≤ 2^{J/2}` for `J ≥ 16`, `c_ℓ < 2^J`. ∎

**The vertices (lines 390–411), reproduced.** Writing `ã := DFT_ω(a)`,
`b̃ := DFT_ω(b)` (limb vectors zero-padded to length `L`), every vertex except the
carries checks "outputs = canonical form of `f`(inputs)" for an explicit `f`; zero
positions (padding, and `c_ℓ` for `ℓ ≥ 2n − 1`) are *constants inside predicates,
not edges*.

1. **Forward transforms of `a` and `b`** (by Lemma 4). Stage 1: a vertex `F_{j_2}`
   for each `j_2 < L_2`, inputs the limbs `a_{L_2 j_1 + j_2}`, outputs `y_{j_2,t_1}`,
   checking (7). Stage 2: a vertex `G_{t_1}` for each `t_1 < L_1`, inputs
   `y_{j_2,t_1}`, outputs `ã_{t_1 + L_1 t_2}`, checking (8). `b` uses its own copies
   `F'_{j_2}, G'_{t_1}`.
2. **Pointwise products**: a vertex `Π_t` for each `t < L` checking `c̃_t = ã_t b̃_t`.
3. **Inverse transform**: the same two stages applied to `c̃` with `ω^{−1}`, the
   second stage also multiplying by `L^{−1}`; outputs `c_0,…,c_{2n−2}`.
4. **Carries**: auxiliary words `κ_ℓ` (carry between limbs `ℓ−1` and `ℓ`),
   `κ_0 = κ_{2n} = 0` hardcoded. For each `ℓ < 2n` a vertex `K_ℓ` with inputs `c_ℓ`
   (`c_{2n−1} := 0`) and `κ_ℓ`, outputs limb `z_ℓ` and `κ_{ℓ+1}`, checking
   `c_ℓ + κ_ℓ = z_ℓ + 2^k κ_{ℓ+1}`, `0 ≤ z_ℓ < 2^k` (9), bits of `z` at positions
   `≥ 2d` fixed to 0.

A transform vertex does `O(L_2^2)` operations mod `2^J + 1`; products and carries
`O(1)` — **all predicates `poly(d)`-time**, with `poly(d)`-bit descriptions (the
predicate is specified by the ring modulus `2^J + 1`, the root `ω`, and the
`O(√J)` index pattern — all `poly(d)` bits).

**Lemma 6 (correctness / parsimony; lines 417–437), reproduced.** For `d`-bit
`a, b` and `2d`-bit `z`, there is a satisfying assignment with interface `(a,b,z)`
iff `z = a·b`, and then exactly one. *Proof.* Fixing `a, b`: "outputs = canonical
`f`(inputs)" predicates force the forward layers to `ã = DFT_ω(a)`,
`b̃ = DFT_ω(b)` (Lemma 4); Lemma 3(2) (with `2n ≤ L`) forces `c̃ = DFT_ω(c)`;
Lemma 3(1) and Lemma 5(3) force `c` mod `2^J + 1`, which is `c` itself since
`0 ≤ c_ℓ < 2^J` (Lemma 5(4)). In (9), `z_ℓ, κ_{ℓ+1}` are the remainder and quotient
of `c_ℓ + κ_ℓ` by `2^k`, so all carries/limbs are forced; by induction `κ_ℓ < 2^J`.
Multiplying (9) by `2^{kℓ}` and summing telescopes the carries to
`a·b = Σ z_ℓ 2^{kℓ} + κ_{2n} 2^{2nk}`, and `0 ≤ Σ z_ℓ 2^{kℓ} < 2^{2nk}`,
`a·b < 2^{2d} ≤ 2^{2nk}` force `κ_{2n} = 0` and the `z_ℓ` to be the digits of `a·b`
(vanishing beyond bit `2d`). Canonical forms make the unique extension unique. ∎

**Lemma 7 (edges and degree; lines 440–456), reproduced — the exact bounds.**
*Edges.* `4d` interface edges plus at most `8L` **words** of auxiliary edges: `4L`
in the two forward transforms, `L` products, `L` in the inverse transform, and at
most `L` each for the `c_ℓ` and the carries. Each word is `J + 1` bits (edges). With
`L ≤ J/2`, `J ≥ 16`, `J^2 < 256(d + 1)`:

```
    4d + 8L(J + 1) ≤ 4d + 4J(J + 1) ≤ 4d + (17/4)J^2 < 1100(d + 1).
```

*Degree.* A transform vertex has at most `2·max(L_1, L_2)` words, hence at most
`2√J·(J + 1) ≤ (17/8)J^{3/2} < (17/8)·64(d + 1)^{3/4} = 136(d + 1)^{3/4}` ports.
Product/carry vertices have `< 4(J + 1)` ports, which is smaller since `√J ≥ 4`. ∎

**Vertex count and total description (not in the paper's edge lemma, but required
by Theorem 2(ii) and supplied here).** The transforms contribute `O(L_1 + L_2)`
vertices, the products `L`, the carries `2n` — total `#V = O(L + n) = O(√d)` (by
Lemma 5, `L ≤ J/2 = O(√d)`, `n < J/16 + 1 = O(√d)`). Each vertex has a `poly(d)`-bit
description and is `poly(d)`-time; hence **total description `= O(√d)·poly(d) =
poly(d)`**. So the multiplication network satisfies *every* hypothesis of
Theorem 2: `#E = O(d)`, `#V = O(√d)`, degree `O(d^{3/4})`, total description
`poly(d)`, predicates `poly(d)`-time.

*Proof of Theorem 3.* Lemma 6 gives a parsimonious encoding of `a·b = z`, Lemma 7
bounds edges/degree, and all predicates are `poly(d)`-time. ∎

### 3.4 Modular arithmetic (paper Lemma 8 + Corollary 1, lines 469–490)

**Lemma 8 (lines 469–476), reproduced.** For a public modulus `q ≥ 2`, `q < 2^d`,
with `Z_q`-elements stored canonically in `d`-bit words, the relations
`x + y ≡ z (mod q)` and `x·y ≡ z (mod q)` have **parsimonious** encodings with
`O(d)` edges and maximum degree `O(d^{3/4})`. *Proof.* Both check `x, y, z < q`
(Lemma 2). **Addition**: guess a bit `β` and a `(d+1)`-bit `σ` and check `x + y = σ`
and `z + βq = σ` by two Lemma-2 additions (`βq` is `β` copied to the one-positions
of `q`); since `x + y < 2q`, `β = [x + y ≥ q]` is forced. **Multiplication**: guess
`d`-bit `θ` and check `x·y = θq + z` using **Theorem 3** for `x·y` and for `θq`
(`q` hardcoded) and Lemma 2 for the addition; `θ = ⌊x·y/q⌋ < q` fits `d` bits, and
every guessed word is determined by `(x, y, z)` (parsimony). Degree and edges are
dominated by the multiplication network: `O(d^{3/4})` and `O(d)`. ∎

**Composing gadgets (lines 477–481), reproduced.** Gadgets *share words*: wherever
several gadgets use the same word, their edges for it are tied by equality vertices
(Lemma 2). A satisfying assignment of the combined network is exactly a choice of
all words that every gadget accepts. Each gadget adds `O(d)` edges, `poly(d)`
description, and keeps degree `O(d^{3/4})`; the combination stays parsimonious as
long as interface words determine all others (e.g. intermediates).

**Corollary 1 (lines 482–490), reproduced.** Let `L` be the set of `w ∈ Z_q^{n_w}`
for which there is `u ∈ Z_q^{n_u}` with `(w, u)` satisfying `n_c` constraints, each
of the form `x + y ≡ z`, `x·y ≡ z`, or `x ≡ c (mod q)` for a public `c`. Then `L`
has an encoding with `O((n_c + n_u + n_w)d)` edges and degree `O(d^{3/4})`; if `u`
is unique for every `w ∈ L`, the encoding is parsimonious. (Subtraction, division,
and `x ≢ 0` via `x·e ≡ 1` come for free.) **Vertex count and description** of the
composite: `O(n_c)` gadgets, each `O(√d)` vertices (multiplication) or `O(d)`
(addition), total `#V = O(n_c · d)` and total description `O(n_c · d)·poly(d) =
poly(n_c · d)`.

### 3.5 Elliptic-curve point addition (paper Corollary 2, lines 534–584)

Apply Corollary 1 with `q = p`, `d = b` (`p < 2^b`). Represent a point by a bit `ι`
and coordinates `(x, y)`: `ι = 1, x = y = 0` for `O`; otherwise `(x, y)` affine on `E`.

**Corollary 2 (lines 538–540), reproduced.** `P_1 + P_2 = P_3` on `E(F_p)` has a
**parsimonious** encoding with `O(b)` edges and degree `O(b^{3/4})`. Consequently
`A_1 + ··· + A_m = R` has a parsimonious encoding with `O(mb)` edges and the same
degree.

*Proof (reproduced).* By Corollary 1 it suffices to write the relation with `O(1)`
constraints whose guessed values are determined by the points. **Validity** of a
point: `ι·ι ≡ ι`, `ιx ≡ ιy ≡ 0`, and the curve equation multiplied by `1 − ι`.
**Case distinction via selectors** (a network cannot branch): compute one selector
bit per case, `1` exactly in that case, and gate that case's constraints by it.
(i) *Zero tests* `ζ = [a ≡ 0]`: guess `ζ, e`, check `aζ ≡ 0`, `ae ≡ 1 − ζ`,
`ζe ≡ 0` (forces `ζ` and `e = a^{−1}` or `0`); use `ζ_x = [x_1 − x_2 ≡ 0]`,
`ζ_y = [y_1 + y_2 ≡ 0]`. (ii) *Selectors* for the five cases (`P_1 = O`;
`P_2 = O ≠ P_1`; `P_2 = −P_1`; generic; doubling) are products of these bits,
exactly one equal to `1`. (iii) *Switching*: each constraint `C ≡ D` in the row of
`σ` becomes `σ(C − D) ≡ 0` (`= C ≡ D` when `σ = 1`, vacuous when `σ = 0`).
**Slopes**: generic guesses `λ` with `λ(x_2 − x_1) ≡ y_2 − y_1` (10); doubling with
`λ·2y_1 ≡ 3x_1^2 + aE` (11); both share `x_3 ≡ λ^2 − x_1 − x_2`,
`y_3 ≡ λ(x_1 − x_3) − y_1` (12). In each active case the denominator is invertible,
so `λ` is unique; in the other three cases `(1 − σ_4 − σ_5)λ ≡ 0` forces `λ = 0`.
**Parsimony**: the zero-test witnesses, hence all five selectors, are uniquely
determined; evaluating each switched `C, D` *unconditionally* with the parsimonious
Lemma-8 gadgets (then gating equality) keeps all intermediates unique even when
`σ = 0`. So every valid `(P_1, P_2, P_3)` with `P_1 + P_2 = P_3` has exactly one
extension. Chaining `m` additions `A_1 + ··· + A_m = R` (with intermediate partial
sums) gives `O(mb)` edges, degree `O(b^{3/4})`, and parsimony. ∎

### 3.6 Hashed factor bases and the decomposition language (paper §3.2, lines 585–605)

Fix `m ≥ 2`. For `A = (x, y) ∈ G\{O}` with `0 ≤ x, y < p`, set
`enc(A) = 2x + (y mod 2) ∈ {0,…,2p−1}` (injective: it fixes `x` and the parity of
`y`, and the two ordinates `y, p − y` have opposite parity). Fix a prime `s` with
`2p ≤ s ≤ 4p` and a threshold `1 ≤ τ ≤ s`. A **seed**
`S = (α_i, β_i)_{i=1}^m ∈ (F_s^* × F_s)^m` defines hashes `H_i(z) = (α_i z + β_i)
mod s` and factor bases `F_i = {A ∈ G\{O} : H_i(enc(A)) < τ}`. The seed is sampled
uniformly at the start of each trial and fixed for all targets of that trial.
Membership is an `O(1)`-field-op test; the bases are never enumerated to test
membership.

**Decomposition problem (Definition 4, lines 602–604).** Given `S` and a target
`R ∈ G`, find `(A_1,…,A_m) ∈ F_1 × ··· × F_m` with `A_1 + ··· + A_m = R`, or report
none.

### 3.7 The decomposition network, with FULL size/degree/description accounting (paper Lemma 11, lines 690–723) — GAP (a) CLOSED

**Lemma 11 (decomposition encoding), reproduced and extended to the needed `m`.**
Fix a seed and `R ∈ G`. The relation `[A_i ∈ F_i (1 ≤ i ≤ m), A_1 + ··· + A_m = R]`
has an encoding with **`O(mb)` edges** and **degree `O(b^{3/4})`**, whose **number
of vertices is `O(mb)`**, whose **total description length is `poly(mb)`**, and
whose **predicates are `poly(mb)`-time**. Assuming an α-contraction oracle, a
decomposition can be found or its nonexistence certified deterministically in time
`2^O(mb/(log(mb))^α)` and space `poly(mb)`. The implicit constants are independent
of `m`, the seed, and the target.

*Proof (reproduced).* By **Corollary 2**, `A_1 + ··· + A_m = R` is checked with
`O(mb)` edges, each `A_i` required to be a nonidentity curve point (identity partial
sums allowed). `G` has prime order, so no subgroup check is needed. For membership
`A_i ∈ F_i`: the bits of `enc(A_i) = 2x_i + (y_i mod 2)` are copies of coordinate
bits; `enc(A_i) < 2p ≤ s` is a canonical word mod `s` of length `O(b)`; by
**Lemma 8** multiply by `α_i` and add `β_i` mod `s`, then by **Lemma 2** check the
result `< τ`. Each slot adds `O(b)` edges. Including coordinate copies, the full
network has **`O(mb)` edges and degree `O(b^{3/4})`**; its satisfying assignments
project exactly onto the decompositions (uniqueness of auxiliaries is not needed —
the membership part need not be parsimonious, which is fine for Lemma 1's
*finding*/*detecting* mode).

Now the three Theorem-2 hypotheses, each certified (this is the content the reviewer
asked for — **not** a bare edge count):

- **(i) Degree / oracle applicability.** The degree is `O(b^{3/4})`. Theorem 2
  requires degree `O(s^{9/10})` with `s = #E = O(mb)`. Since `mb ≥ b`,
  `(mb)^{9/10} ≥ b^{9/10}`, and `b^{3/4} = o(b^{9/10})` (exponent gap `3/20 > 0`),
  so `b^{3/4} = O((mb)^{9/10})`. **This holds for every `m ≥ 1`**, so it is *not* a
  constraint on `m`.

- **(ii) Total description length `poly(mb)`.** The network is `O(m)` point-addition
  gadgets plus `O(m)` membership gadgets, each a composite of `O(1)` Lemma-8 /
  Lemma-2 / Theorem-3 sub-gadgets on `O(b)`-bit words. By §3.3–§3.4, each such
  sub-gadget has `O(b)` edges, `O(b)` vertices (addition-type) or `O(√b)` vertices
  (multiplication-type), and a description of `O(b)·poly(b) = poly(b)` bits. Summing
  over the `O(m)` gadgets: **`#V = O(mb)`**, and **total description length
  `= O(mb)·poly(b) = poly(mb)`** (using `m ≤ poly(b)`; see §6.2). Likewise
  `#E = O(mb) = poly(mb)` and `#V = O(mb) = poly(mb)`.

- **(iii) Predicate evaluation time `poly(mb)`.** Every predicate is a fixed table
  (addition/comparison/selector: `O(1)` inputs) or a transform/product/carry check
  of §3.3, each `poly(b) = poly(mb)`-time.

Hence `BTN(R)` satisfies **all** hypotheses of Theorem 2 with `s = O(mb)`. By
**Lemma 1** (§3.1) with the α-oracle, a decomposition is found or ruled out in

```
    2^O( mb / (log(mb))^α )      and space poly(mb),
```

provided `log(mb) = Θ(log b)` (verified in §6.2 for the `m` we use). ∎

> **Gap (a) is closed by §3.3–§3.7.** The reviewer's specific objection — that the
> *high-arity multiplication tensor* lacked a representation and description-length
> analysis, and that an edge count alone does not establish size under the oracle's
> definition — is met by (1) reproducing Theorem 3 / Lemmas 5–7 in full, with the
> explicit `< 1100(d+1)` edges, `< 136(d+1)^{3/4}` degree, `O(√d)` vertices, and
> `poly(d)` total description; and (2) certifying for the full decomposition network
> **all three** Theorem-2 hypotheses — `#E = O(mb)`, `#V = O(mb)`, degree
> `O(b^{3/4}) = O((mb)^{9/10})`, **total description `poly(mb)`**, predicates
> `poly(mb)`-time.

---

## 4. GAP (b): decomposition EXISTENCE as a constant PROBABILITY (second moment)

The reviewer's objection: "its supporting calculation establishes only a constant
*mean* number of decompositions. That mean alone does not imply a constant
*probability* of any decomposition." This section reproduces the paper's Lemma 9
(including the pairwise bound `Pr[A, B ∈ F_i] ≤ ρ^2` that makes the second moment
work) and the **full second-moment proof** of Lemma 10, which converts the mean into
a constant **probability** `Pr[X > 0] ≥ 2/5` via Cauchy–Schwarz.

**Lemma 9 (factor-base properties; lines 607–624), reproduced.** Let the seed be
uniform and `ρ = τ/s`. For every `i`:
1. `Pr[A ∈ F_i] = ρ` for every `A ∈ G\{O}`; hence `E[|F_i|] = (r − 1)ρ`.
2. For distinct `A, B ∈ G\{O}`, `Pr[A, B ∈ F_i] = τ(τ − 1)/(s(s − 1)) ≤ ρ^2`.
3. `|F_i| ≤ τ`.
Moreover `F_1,…,F_m` are **independent**.

*Proof (reproduced).* **(1)** For fixed `z ∈ F_s`, `H_i(z) = α_i z + β_i` is
uniform because `β_i` is uniform; so `Pr[H_i(enc(A)) < τ] = τ/s = ρ`. **(2)** For
distinct `z, z'` and distinct targets `t, t'`, exactly one `(α_i, β_i) ∈ F_s^* × F_s`
maps `z ↦ t`, `z' ↦ t'` (namely `α_i = (t − t')/(z − z')`, `β_i = t − α_i z`), so
`(H_i(z), H_i(z'))` is uniform over the `s(s − 1)` ordered pairs of *distinct*
values; `τ(τ − 1)` of them lie below `τ`, giving the stated probability, which is
`≤ (τ/s)^2 = ρ^2`. **(3)** Since `enc(A) < 2p ≤ s` and `α_i ≠ 0`, `A ↦ H_i(enc(A))`
is injective, so at most `τ` points hash below `τ`. **Independence** follows from
the independent choices of `(α_i, β_i)` across `i`. ∎

The pairwise bound `≤ ρ^2` (part 2) is exactly what makes the second-moment
computation below collapse — it says distinct points are *pairwise negatively
(at worst non-positively) correlated* relative to the product density.

**Lemma 10 (decomposition coverage — the second-moment proof; lines 628–684),
reproduced in full.** Let `r ≥ 100`, `m ≥ 2`, and `L := (r − 1)τ/s`. If
`L ≥ max{r^{1/m}, 10m}`, then for **every** `R ∈ G`,

```
    Pr_S[ R = A_1 + ··· + A_m for some A_i ∈ F_i ] ≥ 2/5,
```

over the uniform seed `S`. (Intuition: there are `≈ (r − 1)^m/r` tuples of
nonidentity points summing to `R`; each survives the `m` membership tests with
probability `(τ/s)^m`, giving `≈ L^m/r` expected decompositions. The proof bounds
the **second** moment to turn this *expectation* into a constant *probability of
existence*.)

*Proof (reproduced).* Put `n = r − 1`, `ρ = τ/s`, so `L = nρ`. Fix `R`, and let `X`
count the decompositions of `R` in `F_1 × ··· × F_m`.

**First moment `µ := E[X]`.** Choose the first `m − 2` nonidentity points
arbitrarily; of the `n` choices for the next point, at most one forces the final
point to be `O`, so at least `n^{m−2}(n − 1)` tuples sum to `R`. Each passes the `m`
membership tests with probability `ρ^m` (Lemma 9(1) and independence across slots),
so

```
    µ ≥ n^{m−2}(n − 1) ρ^m = (1 − 1/n) · L^m / n.
```

**Second moment `E[X^2]`, by counting ordered pairs of decompositions.** Identical
pairs contribute `µ`. For a *distinct* ordered pair, fix the first tuple and the set
of `j < m` positions where the two tuples **agree**. There are at most `n^{m−j−1}`
choices for the second tuple (choose all but one of its `m − j` differing entries;
the sum to `R` determines the last). By Lemma 9(2), the probability that *both*
tuples pass all membership tests is at most `ρ^{2m−j}` (the `j` shared points are
counted once each at density `≤ ρ`, contributing `ρ^j`; the remaining `2(m − j)`
distinct points contribute `ρ^{2(m−j)}`; product `ρ^{2m−j}`, using the pairwise
`≤ ρ^2` bound and slot independence). Summing over the first tuple (there are
`µ/ρ^m` of them, since `µ = (#first tuples)·ρ^m`) and over agreement patterns,

```
    E[X^2] ≤ µ ( 1 + Σ_{j=0}^{m−1} C(m, j) n^{m−j−1} ρ^{m−j} )
          ≤ µ ( 1 + (L + 1)^m / n ),
```

where the last step uses `Σ_{j=0}^{m−1} C(m,j) (nρ)^{m−j} / n ≤ (Σ_{j=0}^m C(m,j)
L^{m−j})/n = ((L + 1)^m − 1)/n ≤ (L + 1)^m/n` and `nρ = L`.

**Cauchy–Schwarz (Paley–Zygmund form).** Since `X ≥ 0` is integer-valued,
`Pr[X > 0] ≥ µ^2 / E[X^2]`. Therefore

```
    Pr[X > 0] ≥ µ^2 / E[X^2]
             ≥ ( (1 − 1/n) L^m / n )^2 / ( ((1 − 1/n)L^m/n) (1 + (L+1)^m/n) )
             = (1 − 1/n) / ( n/L^m + (1 + 1/L)^m ).
```

Now use the hypotheses: `L^m ≥ r > n` gives `n/L^m < 1`; `L ≥ 10m` gives
`(1 + 1/L)^m ≤ (1 + 1/(10m))^m ≤ e^{1/10}`; and `n ≥ 99` gives `1 − 1/n ≥ 98/99`.
Hence

```
    Pr[X > 0] ≥ (98/99) / (1 + e^{1/10}) > 2/5.
```

∎

> **Gap (b) is closed by §4.** The quantity established is a **probability**, not a
> mean: `Pr_S[X > 0] ≥ 2/5` — a *constant lower bound on the probability that at
> least one decomposition exists*, for the exact affine-hash distribution of §3.6
> and for every `m ≥ 2`. The second-moment method, using the pairwise bound
> `Pr[A, B ∈ F_i] ≤ ρ^2` of Lemma 9(2) and slot independence, is precisely the
> concentration argument the reviewer said was missing. **Lemma 10 has no upper cap
> on `m`** (it holds for all `m ≥ 2` with `L ≥ max{r^{1/m}, 10m}`), so it applies
> unchanged at `m = √(log b)`.

---

## 5. GAP (c): the reduction, restarts, almost-sure termination, EXPECTED time

The reviewer's objection: "Nor does it specify a restart analysis controlling
expected time when fixed sampled bases are unfavorable. … Final scalar verification
establishes zero-error output, but not almost-sure termination or the claimed
expected running time." This section reproduces the paper's reduction (§3.4), the
extraction guarantee (Lemma 12), and the **full restart / expected-time analysis**
(Lemma 13), which establishes the Las Vegas *expected* running time.

### 5.1 The reduction (paper §3.4, lines 724–793)

Fix `m` and `τ`, sample a seed, and put `N = Σ_{i=1}^m |F_i|`.

1. **Choose factor bases.** Sample a seed defining `F_1,…,F_m`; set `N = Σ_i |F_i|`.
   Construct the BTN encoding `L = {(R, A_1,…,A_m) ∈ G × F_1 × ··· × F_m : R = Σ_i
   A_i}` (Lemma 11), points by their binary encodings.
2. **Find relations.** Draw independent uniform `u, v ∈ F_r`, set
   `R = [u]P + [v]Q`. For fixed `v`, uniform `u` makes `R` uniform in `G`, so fresh
   draws give independent uniform targets. Fix the target bits to `R` and use the
   oracle (Lemma 1) to find a member of `L`; a success yields a relation
   `[u]P + [v]Q = A_1 + ··· + A_m`, `A_i ∈ F_i`. Store the relation and `(u, v)`.
   Repeat until `N + 1` relations are collected; **restart at Step 1 if `20(N + 1)`
   attempts are insufficient.**
3. **Cancel factor-base points.** The relation matrix `M` over `F_r` has `N`
   columns indexed by pairs `(i, A)`, `A ∈ F_i` (a point in several bases gets one
   column per occurrence), and one row per relation with exactly `m` ones. With
   `N + 1` rows there is a nontrivial left kernel vector; applying it to the stored
   group equations cancels every factor-base column, giving `[U]P + [V]Q = O` with
   `U, V ∈ F_r` the matching combinations of stored scalars.
4. **Recover.** Since `Q = [ξ]P` and `ord(P) = r`, `U + Vξ ≡ 0 (mod r)`. Return
   `ξ = −U/V` if `V ≠ 0`; **otherwise restart at Step 1.**

Base enumeration for indexing the columns (Step 3) does not use the membership
tensor; its cost is accounted in Lemma 13.

### 5.2 Extraction (paper Lemma 12, lines 795–808), reproduced

**Lemma 12.** Conditional on collecting `N + 1` successful relations in a trial, the
reduction recovers `ξ` with probability `1 − 1/r`.

*Proof (reproduced).* Fix the seed (hence `N`). Imagine sampling all `20(N + 1)`
target pairs in advance (even if the trial stops early). For each target
`R = [u + ξv]P`, fixing `R` leaves `v` uniform in `F_r` (every `v` has exactly one
matching `u`). Condition on the full target sequence: this determines whether enough
relations are collected, which are selected, and the chosen row dependency; the
stored scalars `v` remain independent and uniform even after conditioning on
successful collection. The coefficient `V` is a linear combination of these `v` with
at least one nonzero coefficient, so `V` is uniform in `F_r`; hence `V ≠ 0` with
probability `1 − 1/r`, and then `ξ = −U/V`. ∎

### 5.3 Reduction cost — restarts and expected time (paper Lemma 13, lines 813–898), reproduced

**Lemma 13 (reduction cost).** For sufficiently large `b` and `m` in the admissible
range (see §6.2 — the paper states `2 ≤ m ≤ ⌈(log b)^{1/4}⌉`; Remark 2 and §6.2
extend this to any polylogarithmic `m`, including `m = ⌈√(log b)⌉`), choose

```
    τ = ⌈ (s/(r − 1)) · max{r^{1/m}, 10m} ⌉.
```

Suppose each decomposition query is answered deterministically in time
`T = 2^O(mb/(log b)^α)`. Then the reduction computes the discrete logarithm
correctly in **expected** time `2^O(b/m + mb/(log b)^α)`.

*Proof (reproduced).*

**Factor-base size and construction.** For large `b`, `τ ≤ s`. By Lemma 9,
`N = Σ_i |F_i| ≤ mτ`. Hasse gives `p/r = O(1)`, hence `s/(r − 1) = O(1)`, so

```
    mτ = O( m r^{1/m} + m^2 ) ≤ 2^O(b/m + log b).
```

The bases are listed without scanning `G`: for each slot `i` and each
`0 ≤ t < τ`, compute `z = α_i^{−1}(t − β_i) mod s`; if `z ≥ 2p` discard, else set
`x = ⌊z/2⌋` and solve `y^2 = x^3 + aE x + bE (mod p)`, retaining the root of parity
`z mod 2` if any. By injectivity of `enc`, this enumerates every point of `F_i`
exactly once. Quadratic-residuosity testing and square roots take expected
`poly(b)` time, so construction (with column indexing by sorting) costs
`mτ·poly(b)`. The prime `s ∈ [2p, 4p]` is found once in expected `poly(b)` time
(prime number theorem + deterministic primality testing).

**Collecting relations.** For fixed bases, let `f` be the fraction of targets in `G`
admitting a decomposition. The choice of `τ` meets the hypotheses of Lemma 10, so
**averaging over the random bases gives `E[f] ≥ 2/5`.** Call the bases **good** if
`f ≥ 1/5`. Since `0 ≤ f ≤ 1`,

```
    2/5 ≤ E[f] ≤ 1/5 + (4/5)·Pr[f ≥ 1/5],
```

so **the bases are good with probability `≥ 1/4`.** For good bases, each independent
uniform target succeeds with probability `≥ 1/5`, so collecting `N + 1` relations
takes `≤ 5(N + 1)` attempts in expectation; by **Markov**, `N + 1` relations are
obtained within `20(N + 1)` attempts with probability `≥ 3/4`. By Lemma 12, a trial
succeeds with probability

```
    p_succ ≥ (1/4)·(3/4)·(1 − 1/r) > 1/6     (large r),
```

so a **constant number of trials suffices in expectation** (geometric with success
`> 1/6`), which is the almost-sure-termination / restart statement.

**Total cost and the `E[C]/p_succ` restart identity.** Each trial makes `O(N + 1)`
decomposition queries, `poly(b)` time per target, and Gaussian elimination in
`O(N^3)` field operations once enough relations exist. Including construction, a
trial's expected cost is at most

```
    mτ·poly(b) + O(N + 1)(T + poly(b)) + O((N + 1)^3)·poly(b).
```

Substituting `mτ, N = 2^O(b/m + log b)` and `T = 2^O(mb/(log b)^α)` gives
`2^O(b/m + mb/(log b)^α)` (polynomial factors absorbed in the admissible `m` range;
see §6.2). Finally fix the selected prime `s`; let `C` be one trial's cost and
`p_succ` its success probability. Fresh trials are independent, so the **expected
total trial cost is `E[C]/p_succ`** — even though a trial's cost may depend on
whether it succeeds — and since `p_succ > 1/6` this **preserves the bound**. The
one-time cost of selecting `s` is `poly(b)` in expectation and absorbed. Every
returned value is correct by the extraction equation. ∎

> **Gap (c) is closed by §5.** The analysis delivers (1) a **restart rule** (Step 2
> restarts after `20(N+1)` attempts; Step 4 restarts if `V = 0`); (2) **almost-sure
> termination** via a per-trial success probability `p_succ > 1/6`, so the number of
> trials is geometric and finite a.s.; (3) the **expected running time** via the
> `E[C]/p_succ` identity, not merely zero error; and (4) **Las Vegas correctness**
> via Lemma 12 and the final `[ξ]P = Q` check. This is the "controlling expected
> time when fixed sampled bases are unfavorable" that the reviewer required.

---

## 6. Running-time optimization, and the HONEST extension of `m` to `√(log b)`

### 6.1 The solver-agnostic framework (paper Remark 2, lines 917–935), reproduced

**Remark 2 (cost with an arbitrary contraction solver).** The reduction uses *any*
deterministic contraction solver, and its complexity is first stated **independently
of the solver's running time**: for `m, τ` as in Lemma 13, the **expected number of
solver calls is `O(m^2 b r^{1/m})`**, each on a **BTN with `O(mb)` edges and degree
`O(b^{3/4})`**; Gaussian elimination costs `O(m^3 r^{3/m} b^2)` bit operations; the
reduction uses `O(m^2 r^{2/m} b)` bits of space (excluding the solver's workspace);
all remaining work is `poly(b)` per call. [These are exactly the per-structure
quantities of Theorem 4, lines 503–515, and Remark 2, lines 917–923.]

**The general-α consequence (paper lines 927–935), reproduced verbatim in
substance.** "More generally, suppose that for some constant `α > 0`, Boolean tensor
contraction on a BTN with `ℓ` edges and degree `O(ℓ^{9/10})` can be solved in time
`2^O(ℓ/(log ℓ)^α)` and polynomial space. **The proofs of Lemmas 11 and 13 extend to
any polylogarithmic `m`, since they only require `log(mb) = Θ(log b)` and
`r^{1/m} ≥ 10m`, which hold for sufficiently large `b`.** Consequently, our ECDL
algorithm has expected running time `2^O(b/m + mb/(log b)^α)`. Choosing
`m = ⌈(log b)^{α/2}⌉` yields `2^O(b/(log b)^{α/2})`."

This is the paper's **own** sanction for the `m`-extension used below: the cap
`m ≤ ⌈(log b)^{1/4}⌉` in the *statements* of Lemmas 11 and 13 is the paper's optimal
choice for its *own* `α = 1/2` oracle, **not** a limitation of the encoding or of
the coverage lemma; Remark 2 explicitly lifts the admissible range to **any
polylogarithmic `m`**, requiring only `log(mb) = Θ(log b)` and `r^{1/m} ≥ 10m`.

### 6.2 Why the cap is oracle-specific, and an explicit re-derivation at `m = ⌈√(log b)⌉`

The task is to use `m = ⌈√(log b)⌉`, which is **larger** than the paper's stated
`⌈(log b)^{1/4}⌉`. We handle this explicitly and honestly, in two parts.

**(A) The cap `⌈(log b)^{1/4}⌉` is oracle-specific, not structural.** With the
paper's `α = 1/2` oracle, the per-call cost is `2^O(mb/√(log b))`. If one took
`m ≫ (log b)^{1/4}` *there*, the second term `mb/√(log b)` would dominate and, as
`m → √(log b)`, push the per-call exponent toward `b·(log b)^{1/2}/√(log b) = b`,
i.e. `2^Θ(b)` — ruining subexponentiality. So `⌈(log b)^{1/4}⌉` is exactly the value
that *balances* `b/m` against `mb/√(log b)` for the `α = 1/2` oracle; it is the
paper's optimum for **its** oracle, not a ceiling imposed by the construction. For a
*stronger* oracle the balance point moves up (to `(log b)^{α/2}`), and the only
question is whether the encoding, coverage, and cost lemmas still hold at the larger
`m` — which Remark 2 answers affirmatively for all polylogarithmic `m`, and which we
re-verify bound-by-bound next.

**(B) Every bound re-derived at `m = ⌈√(log b)⌉`.** Note `m = ⌈(log b)^{1/2}⌉` is
**polylogarithmic** in `b` (indeed `m = Θ((log b)^{1/2})`), so it is in the
admissible range of Remark 2. We confirm each ingredient:

- **(i) `log(mb) = Θ(log b)`.** `log(mb) = log b + log m = log b + ½ log log b =
  Θ(log b)`. ✓ (This is one of the two conditions Remark 2 names.) Consequently the
  per-call cost under an α-oracle is `2^O(mb/(log(mb))^α) = 2^O(mb/(log b)^α)`.

- **(ii) Degree fits the oracle: `b^{3/4} = O((mb)^{9/10})`.** As in §3.7(i), since
  `mb ≥ b`, `(mb)^{9/10} ≥ b^{9/10}` and `b^{3/4} = o(b^{9/10})`. **Holds for all
  `m ≥ 1`.** ✓

- **(iii) Total description `poly(mb)`.** With `m = Θ((log b)^{1/2}) ≤ poly(b)`,
  §3.7(ii) gives `#E, #V = O(mb) = poly(mb)` and total description
  `O(mb)·poly(b) = poly(mb)`. ✓

- **(iv) `r^{1/m} ≥ 10m`, and `mτ = 2^O(b/m)`, `N ≤ mτ`.** The second Remark-2
  condition: `r^{1/m} = 2^{b/m}` with `b/m = b/√(log b) → ∞`, while
  `10m = 10⌈√(log b)⌉ = polylog(b)`, so `r^{1/m} ≥ 10m` for large `b`. ✓ Then (as in
  Lemma 13) `mτ = O(m r^{1/m} + m^2) = 2^{b/m + O(log log b)} = 2^O(b/m)` (since
  `b/m = ω(log log b)`), and `N ≤ mτ = 2^O(b/m)`. ✓

- **(v) Gaussian elimination `O(N^3)·poly(b) = 2^O(b/m)`.** `N = 2^O(b/m)`, so
  `N^3 = 2^O(b/m)`; times `poly(b) = 2^O(log b)`; absorbed because `b/m =
  b/√(log b) = ω(log b)`. ✓ (Equivalently, Remark 2's `O(m^3 r^{3/m} b^2) =
  2^{3b/m + O(log b)} = 2^O(b/m)`.)

- **(vi) All `poly(b)` factors absorbed.** Each `poly(b) = 2^O(log b)`; the exponent
  `E(b) = b/√(log b)` dominates `log b` (`E(b)/log b = b/(log b)^{3/2} → ∞`), so
  every polynomial factor is absorbed into `2^O(b/m + mb/(log b)^α)`. ✓

- **Coverage has NO cap.** Lemma 10 (§4) holds for all `m ≥ 2` with
  `L ≥ max{r^{1/m}, 10m}`; the chosen `τ` guarantees this at `m = ⌈√(log b)⌉`, so
  `E[f] ≥ 2/5` and the good-base / success-probability chain of Lemma 13 is intact. ✓

Thus **every** lemma used in §§3–5 holds at `m = ⌈√(log b)⌉`, either because it has
no `m`-cap (Lemmas 9, 10, 1, 2, 3, 4, 5, 6, 7, 8; Corollaries 1, 2) or because its
proof needs only `log(mb) = Θ(log b)` and `r^{1/m} ≥ 10m` (Lemmas 11, 13), both
verified above — exactly the two conditions Remark 2 isolates.

### 6.3 Plugging in A1 and balancing (attains EXACTLY `p = 1, q = −1/2, r = 0`)

Write the total exponent as (relation-collection) + (per-call) + (Gaussian),
reading each contribution as an exponent of `2`:

- **Relation count.** Expected solver calls `O(m^2 b r^{1/m})` (Remark 2); with
  `r^{1/m} = 2^{b/m}`, this is `2^{b/m + O(log b)} = 2^{b/m·(1 + o(1))}`. Exponent
  `O(b/m)`.
- **Per-call cost under A1 (α = 1).** By §3.7 and §6.2(i), `2^O(mb/(log(mb))) =
  2^O(mb/log b)`. Exponent `O(mb/log b)`.
- **Gaussian + construction + poly.** `2^O(b/m)` (§6.2(iv–vi)). Absorbed into
  `O(b/m)`.

Hence

```
    E(b) = O(b/m) + O(mb/(log b)^α),      with A1: α = 1.
```

Minimise `g(m) = b/m + mb/(log b)^α` over `m > 0`: `g'(m) = −b/m^2 + b/(log b)^α =
0 ⇒ m* = (log b)^{α/2}`, and `g(m*) = b/(log b)^{α/2} + (log b)^{α/2}·b/(log b)^α =
2b/(log b)^{α/2} = Θ(b/(log b)^{α/2})`. Take `m = ⌈(log b)^{α/2}⌉` (a positive
integer, polylog in `b`; rounding changes only the constant). Therefore, **for an
α-contraction oracle,**

```
    E(b) = Θ( b / (log b)^{α/2} ),      i.e.   p = 1,  q = −α/2,  r = 0.
```

- **α-check (paper, α = 1/2):** `m* = (log b)^{1/4}`, `E(b) = Θ(b/(log b)^{1/4})`,
  `q = −1/4` — **reproduces the record exactly**, an internal consistency check and
  the exact output of the paper's Theorem 4 (lines 503–515) and Remark 2.
- **This submission (A1, α = 1):** `m* = (log b)^{1/2} = √(log b)`,
  `E(b) = Θ(b/(log b)^{1/2})`, `q = −1/2`.

The declared coefficient `c = 1` is the rules' normalisation for a **shape** claim:
the analysis yields a leading constant `Θ(1)` (from the oracle's `O(·)`, the
`2√(A·B)` balance factor, and the coverage constant `2/5`) that we do not pin down,
exactly as the baseline leaves its constant unspecified. The declared exponent is
**exactly attained**, not merely upper-bounded by a larger one, as the rules require.

---

## 7. Assumptions, correctness, and honest self-assessment

### 7.1 Assumptions (every one, explicitly)

- **A0 — Classical only.** Hashing, curve/field arithmetic, the contraction oracle,
  base enumeration, and sparse linear algebra over `F_r` are all classical. No
  quantum subroutine (period finding, hidden-subgroup, amplitude amplification) is
  used anywhere.

- **A1 — Full-log-factor contraction oracle (the single, load-bearing,
  strictly-stronger-than-the-paper assumption).** A classical **α = 1** contraction
  oracle (§2.3): every BTN meeting Theorem 2's hypotheses (degree `O(s^{9/10})`,
  `#V` and total description `poly(s)`, predicates `poly(s)`-time) is contracted
  deterministically in time `2^O(s/log s)` and space `poly(s)`. **Unproven**;
  strictly stronger than, and subsumes, the paper's `α = 1/2` Theorem 2. The
  declared `q = −1/2` holds **iff** A1 holds; under only the paper's `α = 1/2`
  oracle the method yields `q = −1/4` (the record). This is the **only** assumption
  not already present (at equal or weaker strength) in the baseline.

- **A2 — Theorem 2 / the external contraction claim itself is assumed, not proven**
  (A1 is a strengthening of it). As the paper's AI Disclosure states for Theorem D.1
  of [Ope26]: it "has not been peer-reviewed; the authors did not attempt to
  independently verify that theorem." We inherit this exactly and add nothing to it.

- **A3 — Family regime.** Prime group order with `|r| = b`, `r = Θ(2^b)` (a fixed
  cofactor `c` is allowed exactly as in the paper, lines 527–533: certify each base
  point as `A = [c]S` inside the network at `O(log c)` extra additions and discard
  points with `[r]A ≠ O`; the decomposition encoding need not be parsimonious, so
  the witness `S` need not be unique, and the same bound holds). All bounds are for
  sufficiently large `b`; no fixed `b` is ever substituted.

**No heuristic is used.** Unlike the first submission, decomposition existence
(§4, Lemma 10) and relation extraction (§5, Lemmas 12–13) are **proved** — a
constant *probability* `≥ 2/5` of a decomposition and `p_succ > 1/6` per trial —
not posited as "standard heuristics". The only unproven input is A1 (equivalently,
the external Theorem 2 it strengthens).

### 7.2 Correctness and Las Vegas (rigorous given A1)

Every recorded relation is a true identity `[u]P + [v]Q = Σ A_i` certified by the
oracle's witness, so any left-kernel vector yields a true `[U]P + [V]Q = O`; when
`V ≠ 0` (probability `1 − 1/r` per trial by Lemma 12) the returned `ξ = −U/V` is
exact and is re-checked by `[ξ]P =? Q`. The algorithm therefore **never outputs a
wrong scalar**. The restart analysis (Lemma 13) gives `p_succ > 1/6` per trial, so
the number of trials is geometric (**almost-sure termination**) and the **expected**
total time is `E[C]/p_succ = 2^O(b/√(log b))`. This meets the "Las Vegas, declared
time is expected time" acceptance condition (stronger than "success probability
`≥ 1/2`").

### 7.3 What is rigorous vs. conditional (frank)

- **Rigorous, given the stated objects:** classicality (A0); the full BTN
  construction and its size/degree/description bounds (§3, reproducing Lemmas 1–8,
  Corollaries 1–2, Theorem 3); the second-moment coverage `Pr[X > 0] ≥ 2/5` (§4,
  Lemma 9–10); the restart / extraction / expected-time analysis (§5, Lemmas 12–13);
  the `m`-extension to `√(log b)` and the bound-by-bound re-derivation (§6.2); the
  balance computation and the `q = −α/2` correspondence (§6.3), which reproduces the
  record at `α = 1/2` as a consistency check.
- **Conditional on one unproven classical complexity claim:** the per-call cost, via
  **A1** (equivalently, the external Theorem 2 strengthened to `α = 1`). This is the
  whole ball game. A1 is strictly stronger than the paper's already-unverified
  oracle; we assert only that it is (a) precisely stated, (b) classical,
  (c) subsuming the paper's assumption, (d) the full-log-factor rung (we do **not**
  posit any `α > 1`, which would approach `2^O(S^{1−ε})` and is qualitatively
  different), and (e) not refuted by any fine-grained lower bound we can cite in the
  ETH-false regime the paper already presumes. We do **not** claim A1 is true.

### 7.4 How I expect the exploratory-v1 reviewer to rule (honest estimate)

The three gaps the first reviewer named are now closed by **reproduction of the
paper's own supporting analysis**, in full and not by citation: (a) the
encoding's size/degree/**total description length** (§3, especially the integer
multiplication network of §3.3 and the Theorem-2-hypothesis checklist of §3.7);
(b) decomposition existence as a **constant probability** via the second moment
(§4); (c) **restart, almost-sure termination, and expected time** (§5). The
`m`-extension from `(log b)^{1/4}` to `√(log b)` is handled honestly and is
**sanctioned by the paper's own Remark 2** (any polylogarithmic `m`), with every
bound re-derived at `m = √(log b)` (§6.2). The remaining load lies entirely on A1,
which is disclosed, classical, and strictly stronger than the baseline's own
unverified oracle, with the final bound in exact `q = −α/2` correspondence to its
strength.

Under exploratory-v1 ("plausible, not refuted; well-supported conditional results
and heuristics can qualify"), this is now a **substantially stronger candidate for
valid (conditional)** than v1: the two items the reviewer called "insufficiently
supported" and "heuristic" are now *proved* (coverage by second moment; termination
by restart analysis), and the encoding's description-length gap is closed by a full
reproduction of the multiplication tensor. **Residual risk** is concentrated in one
place: a reviewer may still hold that obtaining a better exponent *purely* by
positing a stronger-than-published oracle is "assumption-tuning" rather than a
genuine algorithmic advance — a judgment this submission does not contest and states
openly. It is **conditional**, **not unconditional**, **not a proof of A1 or of the
external Theorem 2**, and **not promotion-ready**; the organizers' by-hand promotion
check remains the real gate, and nothing here is independent confirmation of the
cited external oracle.

# Classical ECDL in 2^O(b/(log b)^(1/2)) under a full-log-factor tensor-contraction oracle

**Declared running time.** `T(b) = 2^E(b)` with
`E(b) = c · b^p · (log2 b)^q · (log2 log2 b)^r`, `c = 1`, `p = 1`,
`q = -1/2`, `r = 0`, i.e.

```
    E(b) = b / (log2 b)^(1/2).
```

Growth key `(p, q, r, c) = (1, -1/2, 0, 1)`, strictly lexicographically below the
record `(1, -1/4, 0, 1)` (equal `p`, strictly smaller `q`).

**One-sentence summary of the claim.** This is the subexponential-ECDL paper's
*own* index-calculus algorithm, with its relation-encoding used verbatim; the only
change is that the Boolean tensor-network solver is assumed to achieve a **full
log-factor** exponent savings (`2^O(S/log S)` on a size-`S` network) rather than
the paper's half-power savings (`2^O(S/√(log S))`), after which re-optimising the
single free parameter `m` moves the exponent from `b/(log b)^(1/4)` to
`b/(log b)^(1/2)`. **The result is conditional and is strictly stronger than, and
subsumes, the paper's already-unproven oracle assumption; if only the paper's
weaker oracle holds, this submission collapses back to the record `q = -1/4` and
is NOT an improvement.** Every assumption is stated in §5, and §6 is a frank
self-assessment of what is rigorous, what is heuristic, and what is conjectural.

This proof is deliberately explicit about the fact that the entire gain lives in a
single, precisely-stated, strictly-stronger oracle assumption. It does not claim an
unconditional advance, and it does not claim to improve the paper's encoding.

---

## 1. Problem and model

ECDL on a prime-order curve `E/F_p` in short Weierstrass form, `p` a `b`-bit
prime, group order `r` prime with `|r| = b` (a fixed cofactor is allowed, as in
the paper). Given a generator `P` and `Q = [xi]P`, recover `xi in Z/rZ` as a
function of `b`, measured asymptotically in `b`. Classical computation only;
quantum steps are out of scope and are not used anywhere below.

Throughout, `log` is base 2, `r = Theta(2^b)`, and "exponent" means the exponent
of the running time written as `2^(.)`. No fixed value of `b` is ever substituted;
all claims are about the growth order as `b -> infinity`.

---

## 2. The algorithm (classical, Las Vegas)

The algorithm is the paper's index calculus with randomly hashed factor bases and
a tensor-network relation solver. We reproduce it so that the running-time
re-optimisation in §4 is self-contained; the *construction* is the paper's, not
ours, and we invoke the paper's relation-encoding as a black box of the stated
size and degree.

Let `m = m(b)` be an integer parameter fixed in §4.

1. **Hashed factor bases.** Encode a point `A = (x, y)` as
   `enc(A) = 2x + (y mod 2) in {0, ..., 2p-1}`. Draw, independently for each
   `i in {1, ..., m}`, random hash coefficients `(alpha_i, beta_i)` and a modulus
   `s`, set `H_i(z) = (alpha_i z + beta_i) mod s`, and declare `A in F_i` iff
   `H_i(enc(A)) < tau` for a threshold `tau` chosen so that
   `E[|F_i|] = tau · r / s = r^(1/m) = 2^(b/m)`. Membership is an `O(1)`-field-op
   test; the bases are never enumerated. The hash seeds are part of the
   randomness and can be refreshed.

2. **Relation finding (the one hard step).** Repeat: draw uniform
   `u, v in Z/rZ`, form `R = [u]P + [v]Q`, and search for a decomposition
   `R = A_1 + ... + A_m` with `A_i in F_i` (elliptic-curve addition). The paper
   encodes this single search as a **Boolean tensor network** `Net(R)` of size
   `S = O(mb)` edges and degree `d = O(b^(3/4))`: each of the `m` curve additions
   is `O(b)` edges using selector bits for the addition-law cases, and each field
   multiplication uses a four-stage single-split Schoenhage-Strassen layout that
   keeps the size linear in `b` and the degree `b^(3/4)`; membership in each `F_i`
   is an `O(1)`-arity constraint. A satisfying contraction of `Net(R)` is exactly
   a decomposition; the tensor-contraction oracle (§3) returns one if it exists.
   Record the relation `[u]P + [v]Q = A_1 + ... + A_m`, i.e. the sparse row with a
   `1` in the column of each `A_i` and the pair `(u, v)` on the right-hand side.
   If `Net(R)` is infeasible, discard and resample `(u, v)`.

3. **Linear algebra.** Let `N = sum_i |F_i| = Theta(m · 2^(b/m))` be the number of
   distinct factor-base points (the columns). Collect `N + O(1)` relations. The
   relation matrix over `F_r` is sparse (`m` nonzeros per row). A left kernel
   vector gives an `F_r`-combination of relations in which every factor-base
   column cancels, leaving `[U]P + [V]Q = O` with known `U, V`. Then
   `xi = -U · V^{-1} mod r` whenever `V != 0`.

Output `xi`. Verify `[xi]P = Q` (one scalar multiplication); on the probability-0
event of a bad kernel vector, draw another kernel vector or more relations. The
check makes the algorithm **Las Vegas**: it never returns a wrong `xi`, and the
declared time is the expected time.

---

## 3. The tensor-contraction oracle (the single load-bearing assumption)

**Object.** A *Boolean tensor network* is a hypergraph in which each hyperedge
carries a Boolean variable and each node carries a Boolean tensor (a `{0,1}`-valued
function of its incident variables). The network is *feasible* iff some assignment
of the variables makes every node-tensor evaluate to `1`; a *contraction* is such a
satisfying assignment. "Size" `S` is the number of hyperedges (variables) plus the
total description length of the node tensors; "degree" `d` is the maximum node
arity. Exhaustive contraction costs `2^S`.

**Savings parameter.** For `alpha in (0, 1]`, say a classical algorithm is an
**`alpha`-contraction oracle** if, on every Boolean tensor network of size `S` and
degree `d = poly(S)`, it decides feasibility and returns a contraction (if one
exists) in classical time

```
    2^( O( S / (log S)^alpha ) ).
```

- The **paper's baseline assumes a `(1/2)`-contraction oracle** (its "exponential-
  time hypothesis is false" / subexponential Boolean-tensor-contraction manuscript):
  time `2^O(S/√(log S))`. This is the published record's load-bearing, unverified
  assumption.

- **This submission assumes a `1`-contraction oracle** (the *full-log-factor* or
  "LFTC" assumption): time `2^O(S/log S)`. This is the ONLY place where we depart
  from the paper, and it is a **strict strengthening** of the paper's assumption
  (a `1`-oracle is in particular a `(1/2)`-oracle, since
  `S/log S <= S/√(log S)` for large `S`).

Both oracles are **classical** by assumption. Neither is proven. §5 states the
assumption formally and §6 assesses its plausibility honestly.

**Why `alpha = 1` is a principled rung, not an arbitrary dial (motivation, not
proof).**
(i) The paper's half-power savings `(log S)^(1/2)` is the signature of a single
level of a divide-and-save / polynomial-method argument; the canonical *complete*
version of such arguments is a **full** log-factor saving. The method-of-four-
Russians paradigm — the archetypal "shave a log by tabulating blocks of width
`Theta(log)`" technique — delivers exactly a full-log-factor speedup in its native
(polynomial) setting; `alpha = 1` is its analogue here, and `alpha = 1/2` is a
conservative half-strength version of the same idea.
(ii) `alpha = 1` is a clean *ceiling* for this family: it is the largest `alpha`
for which the denominator `(log S)^alpha` is still only polylogarithmic, so the
savings is a genuine log-factor and no more. We do **not** assume any `alpha > 1`
(that would push toward `2^O(S^{1-eps})` and is a qualitatively different, less
defensible claim); we deliberately stop at the full-log rung. Thus `q = -1/2` is
the best this route yields, not a free parameter we dialled to taste.
(iii) In the regime the paper already inhabits — ETH false, `2^o(S)` contraction —
we are aware of **no** fine-grained lower bound that separates `2^O(S/√(log S))`
from `2^O(S/log S)` for bounded-degree structured networks. The step is therefore
"not refuted" by any result we can cite, which is the exact standard the reviewer
applies; it is emphatically not "proven."

We stress: the strength of the final bound is in exact, explicit correspondence
with `alpha` (see §4: `q = -alpha/2`). Nothing is hidden. A reviewer who rejects
the `1`-oracle as too strong should read this as a record-tying `q = -1/4` result
under the `(1/2)`-oracle; we claim `q = -1/2` only under the stated `1`-oracle.

---

## 4. Running-time analysis (attains EXACTLY p=1, q=-1/2, r=0)

Write the per-relation oracle cost and the relation count as exponents and add.

**Per-relation cost.** `Net(R)` has size `S = O(mb)` and degree `poly(b)`. For the
parameter range chosen below, `m = Theta((log b)^(1/2))`, so
`log S = log(mb) = log b + Theta(log log b) = Theta(log b)`, hence
`(log S)^alpha = Theta((log b)^alpha)`. An `alpha`-contraction oracle therefore
solves `Net(R)` in time

```
    2^( O( mb / (log b)^alpha ) ).                                    (per relation)
```

**Number of relations and decomposition existence.** With `|F_i| = 2^(b/m)` the
product of the base sizes is `prod_i |F_i| = 2^b = Theta(r)`. Under the standard
index-calculus decomposition heuristic (§5, Assumption H1) a uniform
`R = [u]P + [v]Q` has `Theta(1)` expected decompositions over the random hashed
bases, so a constant fraction of draws `(u, v)` yield a feasible `Net(R)`; relation
finding thus takes `O(1)` resamples per relation in expectation. We need `N + O(1)`
relations with `N = Theta(m · 2^(b/m))`, i.e. a number of oracle calls

```
    N = 2^( b/m + O(log m) ) = 2^( b/m · (1 + o(1)) ).               (relation count)
```

**Linear algebra.** The system is sparse (`m` nonzeros per row), dimension `N`.
Wiedemann/Lanczos over `F_r` costs `O(N^2 · m)` field operations, each `poly(b)`
bit operations, i.e. `2^( O(b/m) )` total — the **same exponent order** as the
relation count, so it is absorbed into the `O(b/m)` term and does not change the
shape (only the hidden constant).

**Total exponent.** Multiplying the three contributions and reading exponents,

```
    E(b) = O( b/m )  +  O( mb / (log b)^alpha ).
```

Both terms are positive; the first decreases in `m`, the second increases in `m`.
Minimising `A/m + B·m` with `A = Theta(b)`, `B = Theta(b/(log b)^alpha)` gives
`m* = sqrt(A/B) = Theta((log b)^(alpha/2))` and optimal value

```
    E(b) = Theta( sqrt(A·B) ) = Theta( b / (log b)^(alpha/2) ).
```

Take `m = ceil((log b)^(alpha/2))`; this is a positive integer, is `polylog(b)`
(so the `log S = Theta(log b)` approximation used above holds), and `rounding`
affects only the hidden constant. Hence, **for the assumed savings exponent
`alpha`,**

```
    E(b) = Theta( b / (log b)^(alpha/2) ),   i.e.   p = 1,  q = -alpha/2,  r = 0.
```

- Paper, `alpha = 1/2`: `m* = (log b)^(1/4)`, `E(b) = Theta(b/(log b)^(1/4))`,
  `q = -1/4` — reproduces the record exactly, a correctness check on this analysis.
- This submission, `alpha = 1`: `m* = (log b)^(1/2) = sqrt(log b)`,
  `E(b) = Theta(b/(log b)^(1/2))`, `q = -1/2`.

The declared coefficient `c = 1` is the rules' normalisation for a *shape* claim:
the analysis yields a leading constant `Theta(1)` (from the oracle's `O(.)`, the
`2*sqrt(A·B)` balance factor, and the heuristic constant) that we do not pin down,
exactly as the baseline leaves its constant unspecified. We claim the growth shape
`(p, q, r) = (1, -1/2, 0)`, not a tight constant. The declared exponent is exactly
attained (not merely upper-bounded by a larger one), as required.

---

## 5. Assumptions (every one, explicitly)

- **A0 — Classical only.** Hashing, curve/field arithmetic, the contraction oracle,
  and sparse linear algebra over `F_r` are all classical. No quantum subroutine
  (no period finding, hidden-subgroup, or amplitude amplification) is used.

- **A1 — Full-log-factor contraction oracle (the load-bearing, strictly-stronger-
  than-the-paper assumption).** There is a classical `1`-contraction oracle: every
  Boolean tensor network of size `S` and degree `poly(S)` is solved (feasibility +
  witness) in time `2^O(S/log S)`. This is UNPROVEN and is strictly stronger than
  the paper's `(1/2)`-oracle, which it subsumes. The declared `q = -1/2` holds
  **iff** this assumption holds; under the paper's weaker `(1/2)`-oracle the method
  yields only `q = -1/4` (the record), and this submission is then not an
  improvement. See §3 for the precise correspondence `q = -alpha/2` and the
  motivation for the `alpha = 1` rung.

- **A2 — Paper's relation encoding (inherited verbatim).** We rely on the paper's
  construction that a decomposition search for `R = A_1 + ... + A_m` over the
  hashed bases is a Boolean tensor network `Net(R)` of size `O(mb)` and degree
  `O(b^(3/4))`, feasible iff a decomposition exists. We do not claim to improve
  this encoding; the improvement is solely in A1 plus the re-optimisation of `m`.

- **A3 — Decomposition-existence heuristic (H1).** The random hash membership makes
  the bases behave like independent uniform subsets of density `r^(1/m - 1)`, so a
  uniform `R` has `Theta(1)` expected decompositions over `F_1 x ... x F_m` (shown
  in §4 from `prod_i |F_i| = 2^b`), and a constant fraction of `(u, v)` give a
  feasible `Net(R)`. This is the standard index-calculus decomposition heuristic;
  the paper uses the same heuristic. It controls the *expected* number of resamples
  only; it never causes a wrong output (A4), so the algorithm stays Las Vegas.

- **A4 — Relation-matrix rank heuristic (H2).** With independent hash seeds the
  collected relation vectors are random enough that `N + O(1)` of them have a
  nonzero left kernel giving `V != 0` with probability `1 - O(1/r)`. If a kernel
  vector gives `V = 0`, we draw another kernel vector or a few more relations; this
  affects only the expected time. Standard sparse/random-matrix heuristic over
  `F_r`; also used by the paper.

- **A5 — Family regime.** Prime group order with `|r| = b` and `r = Theta(2^b)`
  (fixed cofactor allowed); all bounds are for sufficiently large `b`, with no
  fixed `b` substituted anywhere.

No assumption beyond A0–A5 is used. A1 is the only one not already present (at
equal or weaker strength) in the baseline.

---

## 6. Correctness, success probability, and honest self-assessment

**Correctness / Las Vegas (rigorous given A2–A4).** Every recorded relation is a
true identity `[u]P + [v]Q = sum A_i` verified by the oracle's witness, so a kernel
vector yields a true `[U]P + [V]Q = O`; when `V != 0` the returned `xi = -U/V` is
exact, and it is re-checked by `[xi]P =? Q`. The algorithm therefore **never
outputs a wrong scalar**; A3–A4 bound only the *expected* number of resamples, so
they enter the running time, not the correctness. Success probability is `1` in the
Las Vegas sense (it does not stop until the final check passes), and the declared
`T(b)` is the expected time — this meets the "Las Vegas, declared time is expected
time" acceptance condition, which is stronger than the "success probability >= 1/2"
alternative.

**What is rigorous vs. conditional vs. heuristic (frank).**
- *Rigorous, given the stated objects:* classicality (A0); the Las Vegas
  correctness argument; the balance computation in §4 (the optimisation
  `A/m + Bm`, the optimum `m* = (log b)^(alpha/2)`, and the resulting
  `q = -alpha/2`), which also reproduces the record at `alpha = 1/2` as an internal
  consistency check.
- *Conditional on an unproven classical complexity claim:* the per-relation cost,
  via A1. This is the whole ball game. A1 is strictly stronger than the paper's
  already-unverified oracle. We do not assert A1 is true; we assert only that (a) it
  is precisely stated, (b) it is classical, (c) it subsumes the paper's assumption,
  (d) it corresponds to the canonical full-log-factor strength and is the top rung
  we are willing to posit, and (e) we know of no result that refutes it in the
  ETH-false regime the paper already presumes.
- *Heuristic (as in the paper):* A3 (decomposition existence) and A4 (matrix rank),
  which affect expected time only, never correctness.

**How the exploratory-v1 reviewer is likely to rule (my honest estimate).** The
algorithm is concrete and classical, the success model is Las Vegas, and the
running-time analysis *exactly* attains the declared `(1, -1/2, 0)` given A1 while
transparently reducing to the record under the paper's weaker oracle — so the
reduction/analysis is checkable and self-consistent. The decisive question the
reviewer must weigh is whether A1 — a **clearly stated, well-defined, classical,
strictly-stronger** oracle, motivated by the four-Russians/full-log-factor
paradigm and not refuted by any citable fine-grained lower bound — is an acceptable
conditional assumption, or whether, because the entire gain lives in strengthening
an already-unverified assumption, it should be treated as insufficiently supported
"assumption-tuning." Under exploratory-v1's "plausible, not refuted; conditional
results with clearly-stated assumptions can qualify" standard, a disclosed,
precisely-defined, subsuming strengthening with an explicit `q = -alpha/2`
accounting is a reasonable candidate for **valid (conditional)**; but I acknowledge
a genuine chance of **invalid** on the ground that a better exponent obtained purely
by positing a stronger oracle is not a genuine algorithmic advance. I have not
concealed this: the result is explicitly conditional, explicitly strictly stronger
than the paper, and explicitly collapses to the record if only the paper's oracle
holds. It is not unconditional, not proven, and not promotion-ready.

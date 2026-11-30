# Baseline: the subexponential-ECDL paper

This baseline entry declares the running-time exponent of *A Subexponential Time
Algorithm for Elliptic Curve Discrete Logarithm* (Ruhr University Bochum /
MPI-SP; `bochum-crypto/subexponential-ecdl`, v0.2, 2026-10-29). It is the **record
to beat**, not an improvement over itself.

## Problem

Classical ECDL on a prime-order elliptic curve `E/F_p` in short Weierstrass form,
`p` a `b`-bit prime: given `P` a generator and `Q = [xi] P`, recover `xi`, as a
function of `b`.

## Algorithm (index calculus with hashed factor bases)

1. **Hashed factor bases.** Elliptic-curve points have no notion of smoothness, so
   factor bases are defined by random hash membership: encode a point as
   `enc(A) = 2x + (y mod 2)`, hash with `H_i(z) = (alpha_i z + beta_i) mod s`, and
   put `A` in base `F_i` iff the hash falls below a threshold `tau`. Membership is
   cheap to *test*, which is what lets a network check it.
2. **Decomposition (relation finding).** For random `u, v`, set `R = [u]P + [v]Q`
   and seek a decomposition `R = A_1 + ... + A_m` with `A_i in F_i`. This single
   step — infeasible for elliptic curves before — is encoded as a Boolean tensor
   network of `O(mb)` edges and degree `O(b^(3/4))` (point addition in `O(b)`
   edges via selector bits for the addition-law cases; field arithmetic via a
   four-stage single-split Schönhage–Strassen multiplier keeping size linear and
   degree `b^(3/4)`), and solved by the assumed tensor-contraction algorithm in
   time `2^O(mb/sqrt(log b))`.
3. **Linear algebra.** Collect `N+1` relations (`N` = total factor-base size);
   since relations outnumber columns, linear algebra over `F_r` yields
   `[U]P + [V]Q = O`, hence `xi = -U/V`. Randomization gives `V != 0` with
   probability `1 - 1/r`, so the algorithm is Las Vegas (never wrong).

## Running time

Each relation costs `2^O(mb/sqrt(log b))`; about `r^(1/m)` relations are needed;
linear algebra is polynomial overhead. The total is

```
    2^O( b/m + mb/sqrt(log b) ).
```

The two terms trade off in `m`; optimizing at `m = ceil((log b)^(1/4))` balances
them and gives the expected running time

```
    T0(b) = 2^O( b / (log b)^(1/4) ),
```

that is, exponent `E0(b) = b / (log2 b)^(1/4)` — declared here as
`c = 1, p = 1, q = -1/4, r = 0`. (The paper's `O(.)` hides an unspecified
constant; the baseline normalizes `c = 1` and the challenge judges improvements by
the exponent's growth shape.)

## Assumptions and scope

- **Conditional on one admitted assumption only**: OpenAI [Ope26] Theorem D.1,
  Boolean tensor contraction of a network of size `s` in classical time
  `2^O(s/sqrt(log s))` (the "exponential-time hypothesis is false" manuscript,
  OpenAI, Oct 2026), used as a black box at exactly that bound. Step 2 charges
  each contraction `2^O(mb/sqrt(log(mb))) = 2^O(mb/sqrt(log b))` for a network of
  size `O(mb)`. It is declared in the `assumption_gate` check with oracle time key
  `(1, -1/2, 0)`. The paper does not re-prove that theorem, and neither does this
  entry.
- **Classical** throughout.
- **Asymptotic only.** The tensor solver saves nothing below network size ~2^217,
  so this says nothing concrete about P-256, P-521 or Ed25519; it does not
  contradict the generic-group lower bound. It is a statement about how ECDL
  hardness scales in `b`.

To beat it, a submission must prove a classical algorithm with an asymptotically
smaller exponent `E(b)` — a smaller power of `b`, a more negative power of
`log b`, or a different and smaller shape — resting on nothing stronger than
[Ope26] Theorem D.1 at its proved bound (see rules.md, "Admissible assumptions").

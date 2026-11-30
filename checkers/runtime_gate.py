"""Organizer-owned running-time gate for the ECDL subexponential-speedup challenge.

A submission declares a running-time exponent

    E(b) = c * b^p * (log2 b)^q * (log2 log2 b)^r,   T(b) = 2^E(b),

with exact rational c > 0, p >= 0, and q, r (q, r may be negative), supplied as
numerator/denominator string pairs. Algorithms are compared by the ASYMPTOTIC
growth of E(b) as b -> infinity, with NO reference value of b ever substituted.

For this grammar the asymptotic order of E(b) is the lexicographic order of the
growth key (p, q, r, c): a smaller power of b dominates everything else; at equal
p a smaller power of log b dominates; then the power of log log b; then the
coefficient. Smaller key = slower-growing exponent = faster algorithm = better.

This gate:
  * validates the grammar (well-formed rationals, c > 0, p >= 0);
  * passes only when the declared growth key is lexicographically no larger than
    the paper baseline's (p=1, q=-1/4, r=0) -- i.e. asymptotically no slower than
    2^O(b/(log b)^(1/4)) -- using EXACT rational comparison, no value of b;
  * reports a single growth index g that renders that order for the leaderboard
    (g ~= p, refined by the sub-leading terms; lower is faster).

It never establishes that any algorithm attains the declared running time: a pass
binds the score to the declared growth key; the LLM reviewer and the by-hand
promotion check decide whether the proof attains it, and whether it strictly
asymptotically dominates the standing record. The exact rational key (p, q, r, c)
is authoritative; the growth index is only its monotone rendering.
"""
import json
import math
import sys
from fractions import Fraction
from pathlib import Path

# Fixed protected path, never a path supplied by the requester.
BASE = json.loads(Path("/snapshot/files/checkers/baseline.json").read_text(encoding="utf-8"))

# Leaderboard growth-index band weights: p dominates, then q, then r, then c.
# g = p + Wq*u(q) + Wr*u(r) + Wc*u(log c), with u(x) = 1/2 + atan(x)/pi in (0,1).
WQ, WR, WC = 1e-3, 1e-6, 1e-9
EXP_CAP = 1e9


def frac(obj):
    num = int(str(obj["numerator"]).strip())
    den = int(str(obj["denominator"]).strip())
    if den == 0:
        raise ValueError("zero denominator")
    return Fraction(num, den)


def u(x):
    return 0.5 + math.atan(x) / math.pi


def clamp(x, lo, hi):
    try:
        xf = float(x)
    except (TypeError, ValueError, OverflowError):
        return hi
    if not math.isfinite(xf):
        return hi
    return max(lo, min(hi, xf))


def lex_le(key, base):
    """True iff key <=_lex base, comparing exact Fractions (p, q, r)."""
    return key <= base  # tuple of Fractions compares lexicographically, exactly


def growth_index(p, q, r, c):
    """Monotone rendering of the lexicographic key (p, q, r, c); lower = faster."""
    try:
        logc = math.log(float(c)) if float(c) > 0 else -EXP_CAP
        g = float(p) + WQ * u(float(q)) + WR * u(float(r)) + WC * u(logc)
    except (OverflowError, ValueError):
        return EXP_CAP
    return g


def emit(passed, g, p, q, r, c, message):
    out = {
        "passed": bool(passed),
        "runtime_growth_index": clamp(g, 0.0, EXP_CAP),
        "b_exponent": clamp(p, -EXP_CAP, EXP_CAP),
        "log_exponent": clamp(q, -EXP_CAP, EXP_CAP),
        "loglog_exponent": clamp(r, -EXP_CAP, EXP_CAP),
        "coefficient": clamp(c, 0.0, EXP_CAP),
        "message": str(message)[:128],
    }
    print(json.dumps(out, ensure_ascii=True))


def main():
    inputs = json.load(sys.stdin)
    try:
        c = frac(inputs["coefficient"])
        p = frac(inputs["b_exponent"])
        q = frac(inputs["log_exponent"])
        r = frac(inputs["loglog_exponent"])
    except (KeyError, ValueError, TypeError) as exc:
        emit(False, EXP_CAP, 0, 0, 0, 0, "malformed declared exponent: " + str(exc)[:80])
        return

    bp, bq, br = (frac(BASE["baseline"]["b_exponent"]),
                  frac(BASE["baseline"]["log_exponent"]),
                  frac(BASE["baseline"]["loglog_exponent"]))

    if c <= 0:
        emit(False, EXP_CAP, p, q, r, c, "coefficient must be positive")
        return
    if p < 0:
        emit(False, EXP_CAP, p, q, r, c, "b-exponent must be >= 0")
        return

    g = growth_index(p, q, r, c)
    # Eligibility: the growth SHAPE (p, q, r) is lexicographically no larger than
    # the paper baseline's -> asymptotically no slower than 2^O(b/(log b)^(1/4)).
    if lex_le((p, q, r), (bp, bq, br)):
        if (p, q, r) == (bp, bq, br):
            msg = "declared exponent matches the baseline growth shape (p=1, q=-1/4, r=0)"
        else:
            msg = "declared exponent is of strictly smaller asymptotic growth order than the baseline"
        emit(True, g, p, q, r, c, msg)
    else:
        emit(False, g, p, q, r, c, "declared exponent grows asymptotically at least as fast as the baseline (no speedup)")


if __name__ == "__main__":
    main()

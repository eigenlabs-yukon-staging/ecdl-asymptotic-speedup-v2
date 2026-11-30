"""Organizer-owned assumption gate for the ECDL subexponential-speedup challenge.

The baseline is conditional on exactly one external result, OpenAI [Ope26]
Theorem D.1: Boolean tensor contraction in time 2^O(s/sqrt(log s)) on networks of
size s. That result has a proof in a separate paper. A submission may not reach a
better ECDL running time by assuming something stronger and unproven (for example a
contraction oracle running in 2^O(s/log s) or 2^O(s^(1-e))), however clearly it
discloses it.

A submission declares every external assumption its running-time and success
analysis uses: the assumption's id and, for an oracle, the running time at which
the proof invokes it, as T_oracle(s) = 2^O(s^a (log2 s)^b (log2 log2 s)^c) with
exact rationals a, b, c. This gate passes only when

  * every declared id is in the protected registry checkers/assumptions.json, and
  * every declared oracle running time is no faster than the bound proved for it,
    i.e. (a, b, c) >=_lex the registry's proved key (exact rational comparison;
    for [Ope26] Thm D.1 the proved key is (1, -1/2, 0)).

An empty list means the submission claims an unconditional result. The gate checks
the declaration only; the reviewer checks that proof.md uses nothing beyond what is
declared here (rules.md, "Admissible assumptions").
"""
import json
import sys
from fractions import Fraction
from pathlib import Path

REG = json.loads(Path("/snapshot/files/checkers/assumptions.json").read_text(encoding="utf-8"))
ADMITTED = {a["id"]: a for a in REG["admitted"]}


def frac(obj):
    num = int(str(obj["numerator"]).strip())
    den = int(str(obj["denominator"]).strip())
    if den == 0:
        raise ValueError("zero denominator")
    return Fraction(num, den)


def key(obj):
    return (frac(obj["s_exponent"]), frac(obj["log_exponent"]), frac(obj["loglog_exponent"]))


def show(k):
    return "(%s, %s, %s)" % tuple(str(x) for x in k)


def emit(passed, n_declared, n_rejected, message):
    print(json.dumps({
        "passed": bool(passed),
        "declared_assumptions": int(n_declared),
        "rejected_assumptions": int(n_rejected),
        "unconditional": bool(passed and n_declared == 0),
        "message": str(message)[:256],
    }, ensure_ascii=True))


def main():
    inputs = json.load(sys.stdin)
    declared = inputs.get("assumptions", [])
    seen, problems = set(), []
    for item in declared:
        aid = str(item.get("id", "")).strip()
        if aid in seen:
            problems.append("duplicate id '%s'" % aid[:40])
            continue
        seen.add(aid)
        entry = ADMITTED.get(aid)
        if entry is None:
            problems.append("'%s' is not an admitted assumption" % aid[:60])
            continue
        proved = key(entry["oracle_time_exponent"])
        try:
            used = key(item["oracle_time_exponent"])
        except (KeyError, ValueError, TypeError) as exc:
            problems.append("'%s': malformed oracle_time_exponent (%s)" % (aid[:40], str(exc)[:40]))
            continue
        if used < proved:
            problems.append("'%s' invoked at %s, faster than the proved %s: a stronger, unproven oracle"
                            % (aid[:40], show(used), show(proved)))
    if problems:
        emit(False, len(declared), len(problems), "; ".join(problems))
    elif not declared:
        emit(True, 0, 0, "no external assumption declared: the result is claimed unconditional")
    else:
        emit(True, len(declared), 0, "every declared assumption is admitted and invoked no faster than its proved bound")


if __name__ == "__main__":
    main()

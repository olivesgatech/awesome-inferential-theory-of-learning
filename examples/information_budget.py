#!/usr/bin/env python3
"""Enumerate two finite inference systems. No downloads or random sampling."""
import argparse
from collections import defaultdict
from itertools import product
from math import isclose, isfinite, log2


def entropy(worlds, *fields):
    """Joint Shannon entropy (bits) of named variables in a weighted table."""
    mass = defaultdict(float)
    for weight, row in worlds:
        mass[tuple(row[k] for k in fields)] += weight
    return -sum(p * log2(p) for p in mass.values() if p > 0)


def information(worlds, x, y, given=()):
    """I(X;Y | given), using four joint entropies on the same distribution."""
    raw = (entropy(worlds, x, *given) + entropy(worlds, y, *given)
           - entropy(worlds, *given) - entropy(worlds, x, y, *given))
    return 0.0 if abs(raw) < 1e-12 else raw


def accuracy(worlds, field):
    """A fixed decoder reads the first coordinate of any state."""
    return sum(p for p, row in worlds if row[field][0] == row["target"])


def internal_worlds():
    # The target is exactly determined by the observed pair, before and after recoding.
    return [(0.25, {"target": a ^ b, "before": (a, b), "after": (a ^ b, b),
                    "observation": None})
            for a, b in product((0, 1), repeat=2)]


def external_worlds(noise):
    rows = []
    for target, flip in product((0, 1), repeat=2):
        z = target ^ flip
        weight = 0.5 * (noise if flip else 1 - noise)
        rows.append((weight, {"target": target, "prior": (0,), "observation": z,
                              "retained": (z,), "replay": z, "dropped": (0,)}))
    return rows


def self_check():
    w = internal_worlds()
    assert isclose(information(w, "target", "before"), 1)
    assert isclose(information(w, "target", "after"), 1)
    assert isclose(information(w, "target", "observation", ("before",)), 0)
    assert isclose(accuracy(w, "before"), 0.5) and isclose(accuracy(w, "after"), 1)
    for q in (0, 0.01, 0.2, 0.37, 0.5):
        w = external_worlds(q)
        assert isclose(sum(p for p, _ in w), 1)
        binary_entropy = -sum(p * log2(p) for p in (q, 1 - q) if p)
        expected = 1 - binary_entropy
        gain = information(w, "target", "retained") - information(w, "target", "prior")
        bound = information(w, "target", "observation", ("prior",))
        assert isclose(gain, expected, abs_tol=1e-12) and isclose(bound, gain, abs_tol=1e-12)
        assert information(w, "target", "replay", ("retained",)) == 0
        assert information(w, "target", "dropped") == 0
        assert isclose(accuracy(w, "prior"), 0.5) and isclose(accuracy(w, "retained"), 1 - q)
    print("Checks passed: XOR recoding, observation bound, replay, discard, and decoder accuracy.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--noise", type=float, default=0.2, help="Observation error probability, 0 to 0.5")
    parser.add_argument("--call-cost", type=float, default=0.1, help="Acquisition cost in units of a correct answer")
    parser.add_argument("--check", action="store_true", help="Run exact finite-case checks and exit")
    args = parser.parse_args()
    if not (0 <= args.noise <= 0.5):
        parser.error("--noise must be in [0, 0.5]")
    if not (isfinite(args.call_cost) and args.call_cost >= 0):
        parser.error("--call-cost must be a finite nonnegative number")
    if args.check:
        self_check()
        return
    internal = internal_worlds()
    print("INTERNAL RECODING (same readout: first coordinate)")
    for state in ("before", "after"):
        print(f"  {state:8} I(target; state) = {information(internal, 'target', state):.6f} bits"
              f"   accuracy = {accuracy(internal, state):.3f}")
    w = external_worlds(args.noise)
    print(f"EXTERNAL OBSERVATION (error probability = {args.noise:g})")
    for state in ("prior", "retained", "dropped"):
        print(f"  {state:8} I(target; state) = {information(w, 'target', state):.6f} bits"
              f"   accuracy = {accuracy(w, state):.3f}")
    fresh = information(w, "target", "observation", ("prior",))
    replay = information(w, "target", "replay", ("retained",))
    print(f"  Observation given prior: {fresh:.6f} bits")
    print(f"  Same reply given retained state: {replay:.6f} bits")
    now = accuracy(w, "prior")
    buy = accuracy(w, "retained") - args.call_cost
    decision = "tie" if isclose(now, buy, abs_tol=1e-12) else ("observe" if buy > now else "stop")
    print(f"  Utility: stop = {now:.3f}; observe = {buy:.3f}; best = {decision}")


if __name__ == "__main__":
    main()

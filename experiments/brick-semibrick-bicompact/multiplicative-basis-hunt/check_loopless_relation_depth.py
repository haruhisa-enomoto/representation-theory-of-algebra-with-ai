"""Check the finite word tests used to detect brick-finiteness at radical degree 14."""

import argparse
from collections import Counter
from functools import cache
from itertools import permutations
import json
from pathlib import Path

LABELS = "012"
PERIODS = ("01", "012", "0102", "010102", "0101020102")
RELABELINGS = tuple(str.maketrans(LABELS, "".join(p)) for p in permutations(LABELS))


def relabeled(word):
    return {s for t in RELABELINGS for s in (word.translate(t), word.translate(t)[::-1])}


def rotations(body):
    return {body[i:] + body[:i] for i in range(len(body))}


def phases(body):
    return {phase for image in relabeled(body) for phase in rotations(image)}


@cache
def unbordered(word):
    return all(word[:i] != word[-i:] for i in range(1, len(word)))


def factors(word):
    return {word[i:j] for i in range(len(word)) for j in range(i + 1, len(word) + 1)}


def wrong_extensions(body, exponent):
    wrong = set()
    for phase in phases(body):
        power = phase * exponent + phase[0]
        wrong.update(power + x for x in LABELS if x not in (phase[0], phase[1]))
        wrong.update(x + power for x in LABELS if x not in (phase[0], phase[-1]))
    return wrong


def distinguishing_extensions(body, exponent):
    cuts = set()
    for phase in phases(body):
        power = phase * exponent + phase[0]
        rivals = [r for r in rotations(phase) if r[0] == phase[0] and r != phase]
        for side in ("left", "right"):
            def segment(phase, length):
                if side == "right":
                    return (phase * 2)[1:1 + length]
                return phase[len(phase) - length:]
            for length in range(len(body) + 1):
                part = segment(phase, length)
                if all(segment(r, length) != part for r in rivals):
                    cuts.add(power + part if side == "right" else part + power)
                    break
            else:
                raise AssertionError("indistinguishable cyclic phases")
    return cuts


def certify(seeds):
    upper = seeds["finite"]
    lower = seeds["infinite"]
    assert len(upper) == 53 and len(lower) == 11
    allowed = {v for maximum in upper for word in maximum
               for u in factors(word) if unbordered(u) for v in relabeled(u)}
    by_length = dict(sorted(Counter(map(len, allowed)).items()))
    assert by_length == {1:3, 2:6, 3:6, 4:12, 5:12, 6:24, 7:12, 9:12, 10:24, 13:12, 15:12}
    words = set(LABELS)
    levels = [len(words)]
    for _ in range(2, 17):
        words = {v for w in words for x in LABELS if x != w[-1] for v in [w+x]
                 if all(v[i:] in allowed or not unbordered(v[i:]) for i in range(len(v)))}
        levels.append(len(words))
    assert levels == [3,6,12,24,36,54,66,66,72,84,96,108,126,120,132,120]
    shallow = set(LABELS)
    missing = []
    for n in range(2, 17):
        shallow = {v for w in shallow for x in LABELS if x != w[-1] for v in [w+x]
                   if all(v[i:] in allowed or not unbordered(v[i:]) for i in range(max(0,n-14),n))}
        if n == 15:
            assert len(shallow) == 132
            for w in shallow:
                start, end = w[0], w[-1]
                if start == end:
                    continue
                assert start in w[1:-1] and end in w[1:-1]
                elem = {u for u in factors(w) if u[0] == start and u[-1] == end
                        and start not in u[1:-1] and end not in u[1:-1]}
                if len(elem) == 1:
                    connector = next(iter(elem))
                    assert w.startswith(connector) or w.endswith(connector)
        if n >= 15:
            missing.extend(min(relabeled(w)) for w in shallow if unbordered(w) and w not in allowed)
    bad_phases = sorted(set(missing))
    assert len(shallow) == 144 and bad_phases == ['0101020101020102','0101210101210121']
    assert shallow - set().union(*(relabeled(w) for w in bad_phases)) == words
    reduction_obstructions = ('01020202','01010201020102','01020102010202',
                              '0101020101020102','0102010202010202')
    assert all(unbordered(w) and w not in allowed for w in reduction_obstructions)
    sharp_maxima, sharp_weight = lower[9]
    assert sharp_maxima == ['01020102010102', '010201020102'] and sharp_weight == [-3,1,4]
    sharp_faces = {u for w in sharp_maxima for u in factors(w) if len(u) <= 13}
    assert sharp_faces <= {u[::-1] for w in upper[30] for u in factors(w)}
    cycles = {}
    for body in PERIODS:
        for phase in phases(body):
            vertex_word = (phase * 16)[:16]
            cycles.setdefault(min(rotations(phase)), set()).add(vertex_word)
    assert set().union(*cycles.values()) == words
    assert all(len(edges) == len(body) for body, edges in cycles.items())
    assert len({w[:-1] for w in words}) == len({w[1:] for w in words}) == len(words)
    assert {w[:-1] for w in words} == {w[1:] for w in words}
    multiplicities = dict(sorted(Counter(map(len, cycles)).items()))
    assert multiplicities == {2:3,3:2,4:3,6:6,10:6}
    deep_checks = {}
    for body, exponent in [("010102", 3), ("0101020102", 2)]:
        wrong = wrong_extensions(body, exponent)
        assert all(any(v[i:i+16] not in words for i in range(len(v)-15)) for v in wrong)
        deep_checks[body] = len(wrong)
    assert deep_checks == {"010102":72, "0101020102":120}
    longest_lower = max(len(w)-1 for maximum, weight in lower for w in maximum)
    assert longest_lower == 13

    # For a linear quotient of the bimodule socle, only proper factors can be tested.
    @cache
    def proper_ok(word):
        return all(u in allowed or not unbordered(u) for u in factors(word) - {word})

    cuts = set()
    steps = []
    for body, exponent in zip(PERIODS, [4,2,4,3,2], strict=True):
        wrong = wrong_extensions(body, exponent)
        assert all(not proper_ok(w) or any(c in w for c in cuts) for w in wrong)
        new = distinguishing_extensions(body, exponent)
        steps.append([body, exponent, len(wrong), len(new),
                      min(map(len,new))-1, max(map(len,new))-1])
        cuts.update(new)
    words = set(LABELS)
    reduced_levels = []
    while words:
        words = {u for w in words for c in LABELS if c != w[-1] for u in [w+c]
                 if proper_ok(u) and all(v not in u for v in cuts)}
        reduced_levels.append(len(words))
        assert len(reduced_levels) <= 27
    assert reduced_levels == [6,12,24,48,54,78,84,60,72,90,96,114,132,120,132,102,96,90,84,72,60,54,48,36,24,12,0]
    return dict(unbordered_by_length=by_length, length_1_to_16=levels,
                cycles_by_length=multiplicities, degree_14_obstructions=bad_phases,
                degree_13_sharp_example=sharp_maxima, wrong_deep_extensions=deep_checks,
                longest_lower_arrow_length=longest_lower, socle_reduction=steps,
                socle_reduced_positive_levels=reduced_levels)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seeds", type=Path, default=Path(__file__).with_name("loopless_cover_seeds.json"))
    args = parser.parse_args()
    print(json.dumps(certify(json.loads(args.seeds.read_text())), indent=2))

"""Count fourth-degree mixed supports and independent projective-arm cochains."""

import json
from collections import Counter, defaultdict
from functools import cache
from itertools import product
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
OLD = run_path(str(HERE / "verify_five_site_rotated_units.py"))
CENSUS = run_path(str(HERE / "verify_five_site_mixed_arm_census.py"))
legal = OLD["legal"]
generators = OLD["generators"]


def arrows(vertex):
    return [(vertex, sign, color) for sign, color in product((1, -1), (0, 1))]


def end(arrow):
    return (arrow[0] + arrow[1]) % 5


def reverse(word):
    return tuple((end(a), -a[1], a[2]) for a in reversed(word))


@cache
def right_parameters(x, y):
    """Full flattened support at each arrow or dimer of S_x tensor e_yB."""
    support = {}
    first = free_socle = 0
    gauges = []
    for a in arrows(y):
        z = end(a)
        successors = [b for b in arrows(z) if legal(a, b)]
        allowed = [
            w
            for w in generators(x, z)
            if all(OLD["extended_class"](w, "R", b)[1] == 0 for b in successors)
        ]
        support[(a,)] = set(allowed)
        first += len(allowed)
        for b in successors:
            free = generators(x, end(b))
            free_socle += len(free)
            # The equation d(t_ab) = -t_a b is solved separately on each
            # flattened word. A primitive for w b has that same flattened word.
            support[a, b] = set(free) | {w + (b,) for w in allowed}
        # A change of first-radical generator by a second class h moves the
        # dimer coordinates by h b, jointly for all legal successors b.
        gauges.append(
            sum(
                len(h) == 3 or any(not legal(h[-1], b) for b in successors)
                for h in OLD["second_returns"](z, x)
            )
        )
    top_gauge = len(OLD["second_returns"](y, x))
    counts = dict(
        first_arrow=first,
        free_socle=free_socle,
        top_gauge=top_gauge,
        first_arrow_gauges=gauges,
        dimension=first + free_socle - top_gauge - sum(gauges),
    )
    return support, counts


def split_at_last_block(word):
    """Flattened first two blocks and the last block of each basis monomial."""
    for dimer in OLD["basis"](word):
        last_length = 2 if dimer == len(word) - 2 else 1
        yield word[:-last_length], word[-last_length:]


def degree_five_necklaces():
    necklaces = set()
    for n in range(6, 10):
        for signs in product((1, -1), repeat=n):
            if sum(signs) % 5:
                continue
            for colors in product((0, 1), repeat=n):
                if CENSUS["supports_degree"](signs, colors, 5):
                    necklaces.update(
                        CENSUS["physical_necklace"](x, signs, colors) for x in range(5)
                    )
    assert len(necklaces) == 2090
    return necklaces


def mixed_support():
    # In the opposite algebra the right arm at (3,1) becomes L_13.
    right, _ = right_parameters(3, 1)
    left = {reverse(p): {reverse(w) for w in words} for p, words in right.items()}
    far = generators(4, 1)
    tails = defaultdict(set)
    for w in far:
        for prefix, last in split_at_last_block(w):
            tails[prefix].update(left[last])
    assert len(far) == 22 and Counter(map(len, tails)) == {2: 8, 3: 12}

    prefix_hits = [set(), set()]
    full_hits = [set(), set()]
    for w in degree_five_necklaces():
        for j, b in enumerate(w):
            if b[:2] != (3, 1):
                continue
            rest = w[j + 1 :] + w[:j]
            for k in (2, 3):
                prefix = rest[:k]
                if prefix in tails:
                    prefix_hits[b[2]].add(w)
                    if rest[k:] in tails[prefix]:
                        full_hits[b[2]].add(w)

    def counts(hits):
        joint = hits[0] | hits[1]
        return dict(
            per_color=list(map(len, hits)),
            union=len(joint),
            by_length=dict(sorted(Counter(map(len, joint)).items())),
        )

    prefix, full = counts(prefix_hits), counts(full_hits)
    assert prefix == dict(
        per_color=[333, 333], union=650, by_length={7: 32, 8: 418, 9: 200}
    )
    assert full == dict(per_color=[64, 64], union=128, by_length={7: 32, 8: 96})
    return dict(
        prefix_only=prefix,
        with_projective_arm=full,
        fourth_lower_bounds={m: 26 * m - full["union"] for m in (38, 54)},
    )


if __name__ == "__main__":
    slots = [
        ("R", 1, 0),
        ("R", 1, 2),
        ("R", 4, 0),
        ("L", 4, 0),
        ("L", 1, 0),
        ("L", 1, 2),
        ("L", 1, 3),
    ]
    capacities = []
    for side, i, j in slots:
        _, counts = right_parameters(i, j) if side == "R" else right_parameters(j, i)
        capacities.append(dict(slot=[side, i, j], **counts))
    assert [c["dimension"] for c in capacities] == [118, 126, 126, 118, 126, 118, 178]
    print(
        json.dumps(
            dict(mixed_support=mixed_support(), projective_slots=capacities), indent=2
        )
    )

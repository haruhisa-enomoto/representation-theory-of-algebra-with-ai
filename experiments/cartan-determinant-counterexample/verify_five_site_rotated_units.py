"""Verify two scalar-unit matrices and the unconstrained 104-source comparison."""

import json
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from itertools import product

from sympy import Matrix, eye, ones, zeros


def legal(a, b):
    _, sign_a, color_a = a
    _, sign_b, color_b = b
    if sign_a == sign_b:
        return color_a != color_b
    return sign_a == 1


def physical_word(start, signs, colors):
    word = []
    site = start
    for sign, color in zip(signs, colors, strict=True):
        word.append((site, sign, color))
        site = (site + sign) % 5
    assert site == start
    return word


def all_donors():
    for sign, color in product((1, -1), range(2)):
        yield f"5/{sign}/{color}", physical_word(0, [sign] * 5, [color] * 5)
    runs = [(1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
    for x, (r, s), p, m in product(range(5), runs, range(2), range(2)):
        plus = [p]
        minus = [m]
        for bond in range(2):
            plus.append(plus[-1] ^ (bond >= 2 - r))
            minus.append(minus[-1] ^ (bond < s))
        yield f"6/{x}/{r}{s}/{p}{m}", physical_word(x, [1] * 3 + [-1] * 3, plus + minus)


def donor_graph():
    neighbors = defaultdict(list)
    donors = dict(all_donors())
    for name, word in donors.items():
        for index in range(len(word)):
            rotated = word[index:] + word[:index]
            first, second, *complement = rotated
            if legal(first, second):
                continue
            bonds = [legal(u, v) for u, v in zip(complement, complement[1:])]
            supported = (
                not any(bonds)
                if len(complement) == 3
                else any(u and v for u, v in zip(bonds, bonds[1:]))
            )
            if supported:
                slot = (complement[0][0], first[0], first[2], second[2])
                assert name not in neighbors[slot]
                neighbors[slot].append(name)
    assert len(donors) == 104
    assert len(neighbors) == 40
    for (i, j, _, _), options in neighbors.items():
        assert len(options) == (5 if i == j else 9)
    return neighbors


def base_demands(diagonal):
    demands = Counter()
    for i, n in enumerate(diagonal):
        for a, b in product(range(2), repeat=2):
            demands[i, i, a, b] = n
    for i, j in [(1, 3), (2, 4), (3, 0), (4, 1), (2, 0)]:
        for c in range(2):
            demands[i, j, c, c] = 2
    return demands


def expand_and_match(demands, neighbors):
    slots = [(group, k) for group in sorted(demands) for k in range(demands[group])]
    donor_slot = {}

    def augment(slot, seen):
        for donor in neighbors[slot[0]]:
            if donor in seen:
                continue
            seen.add(donor)
            if donor not in donor_slot or augment(donor_slot[donor], seen):
                donor_slot[donor] = slot
                return True
        return False

    for slot in slots:
        augment(slot, set())

    missing = set(slots) - set(donor_slot.values())
    reached = set(missing)
    queue = list(sorted(missing))
    used_donors = set()
    while queue:
        slot = queue.pop()
        for donor in neighbors[slot[0]]:
            if donor in used_donors:
                continue
            used_donors.add(donor)
            assert donor in donor_slot
            other = donor_slot[donor]
            if other not in reached:
                reached.add(other)
                queue.append(other)
    assert len(reached) - len(used_donors) == len(missing)
    return slots, donor_slot, reached, used_donors


def arrow(x, sign, color):
    return (x % 5, sign, color)


def define_diagonals():
    # Each top is defined by its site and (side, physical arrow, image) actions.
    tops = {}

    def top(name, x, *actions):
        tops[name] = (x % 5, list(actions))

    for x in (2, 3, 4):
        for count in range(8):
            u = f"u/{x}/first/{count}"
            top(u, x + 1, *[("L", arrow(x, 1, c), (u, c)) for c in range(2)])
        for a, d in product(range(2), repeat=2):
            u = f"u/{x}/second/{a}{d}"
            if x != 4:
                top(u, x + 1, *[("R", arrow(x + 1, -1, c), (u, c)) for c in range(2)])
            else:
                top(u, x, ("L", arrow(x - 1, 1, 1 - a), (u,)))

    for p, d in product(range(2), repeat=2):
        a = arrow(1, 1, p)
        n = ("shared1", p, d)
        top(f"root1/U1/{p}{d}", 1, ("R", a, n))
        top(f"root1/U2/{p}{d}", 2, ("L", a, n))
        u = f"root1/single/{p}{d}"
        top(u, 2, *[("L", arrow(1, 1, c), (u, c)) for c in range(2)])

        b = arrow(1, -1, d)
        n = ("shared0", p, d)
        first = f"root0/U0/{p}{d}"
        second = f"root0/U1/{p}{d}"
        top(first, 0, ("L", b, n))
        top(second, 1, ("R", b, n))
        u = f"root0/both/{p}{d}"
        if p == d:
            n2 = ("shared0b", p, d)
            tops[second][1].append(("R", arrow(1, -1, 1 - d), n2))
            top(u, 0, ("L", b, n2), ("L", arrow(4, 1, 1 - p), (u,)))
        else:
            top(u, 1, *[("R", arrow(1, -1, c), (u, c)) for c in range(2)])
    assert len(tops) == 60
    return tops


@cache
def basis(word):
    # Dual ordinary degree-3 representatives, in single-dimer coordinates.
    bonds = [legal(a, b) for a, b in zip(word, word[1:])]
    if len(word) == 3:
        return (-1,) if not any(bonds) else None
    for j in range(2):
        if bonds[j] and bonds[j + 1]:
            return (j, j + 1)
    return None


@cache
def generators(x, y):
    output = []
    for length in (3, 4):
        for steps in product(((1, 0), (1, 1), (-1, 0), (-1, 1)), repeat=length):
            site = x
            w = []
            for sign, color in steps:
                w.append(arrow(site, sign, color))
                site = (site + sign) % 5
            w = tuple(w)
            if site == y and basis(w) is not None:
                output.append(w)
    return output


def extended_class(w, side, a):
    # Return signed ordinary H⁴ coordinate on the extended physical word.
    v = (a,) + w if side == "L" else w + (a,)
    bonds = [i for i in range(len(v) - 1) if legal(v[i], v[i + 1])]
    if len(w) == 3:
        return v, int(not bonds)
    if not bonds:
        return v, 0
    group = {bonds[0]}
    while True:
        more = {j for j in bonds if any(abs(j - k) > 1 for k in group)}
        if more <= group:
            break
        group |= more
    shifted = [j + (side == "L") for j in basis(w)]
    value = sum((-1) ** j for j in shifted if j in group)
    # If the matching graph is connected every cocycle has value zero.
    return v, value


def supported_choices(tops):
    cells = {name: (site, site, actions) for name, (site, actions) in tops.items()}
    return {
        entry
        for entry, parameter in variable_components(cells).items()
        if parameter is None
    }


donors = dict(all_donors())


def graph_for_top(u, x, y, actions, is_banned):
    slots = {}
    for donor, word in donors.items():
        for i in range(len(word)):
            rotation = word[i:] + word[:i]
            b, a, *rest = rotation
            w = tuple(rest)
            if b[0] != y or w[0][0] != x or legal(b, a):
                continue
            if basis(w) is None or is_banned(w):
                continue
            if any(
                (side == "R" and b == edge) or (side == "L" and a == edge)
                for side, edge, *_ in actions
            ):
                continue
            slots.setdefault((u, b[2], a[2]), set()).add(donor)
    # Include protected slots with no permitted incoming donor as well.
    for b in (arrow(y, s, c) for s, c in product((1, -1), range(2))):
        for sign, c in product((1, -1), range(2)):
            a = arrow(y + b[1], sign, c)
            if (a[0] + a[1]) % 5 != x or legal(b, a):
                continue
            if not any(
                (h == "R" and e == b) or (h == "L" and e == a) for h, e, *_ in actions
            ):
                slots.setdefault((u, b[2], a[2]), set())
    return {key: sorted(value) for key, value in slots.items()}


def one_run(x, mode):
    # First sextuple ABCDEF, second sextuple DEFABC; both choices of side.
    result = {}
    for a, d in product(range(2), repeat=2):
        original = physical_word(x, [1, 1, 1, -1, -1, -1], [a, 1 - a, a, d, 1 - d, d])
        w = original if mode[0] == "A" else original[3:] + original[:3]
        if mode[1] == "R":
            tail, head = w[0][0], w[4][0]
            edge = w[4]
            side = "R"
            s = (tail, w[5][0])
        else:
            tail, head = w[2][0], w[0][0]
            edge = w[1]
            side = "L"
            s = (w[1][0], head)
        if s[0] == 0 or s[1] == 1:
            return None
        name = f"far/{x}/{mode}/{a}{d}"
        action = [(side, edge, None)]
        result.update(
            graph_for_top(
                name,
                tail,
                head,
                action,
                lambda q: extended_class(q, side, edge)[1] != 0,
            )
        )
    assert len(result) == 4
    return result


def matching(graph):
    # Independent of the reference matching helper's expanded-group format.
    assignment = {}

    def augment(slot, seen):
        for d in graph[slot]:
            if d in seen:
                continue
            seen.add(d)
            if d not in assignment or augment(assignment[d], seen):
                assignment[d] = slot
                return True
        return False

    for slot in sorted(graph):
        augment(slot, set())
    return assignment


def constrained_comparisons():
    tops = define_diagonals()
    banned = supported_choices(tops)
    base = {}
    for u, (x, acts) in tops.items():
        base.update(graph_for_top(u, x, x, acts, lambda w: (u, w) in banned))
    assert len(base) == 56
    opts = []
    for x in range(5):
        groups = {mode: one_run(x, mode) for mode in ("AR", "AL", "DR", "DL")}
        opts.append({key: val for key, val in groups.items() if val is not None})
    counts = defaultdict(int)
    best = -1
    cert = None
    samples = {}
    for rule in product(*(list(s) for s in opts)):
        g = dict(base)
        for x, mode in enumerate(rule):
            g.update(opts[x][mode])
        assert len(g) == 76
        assignment = matching(g)
        n = len(assignment)
        counts[n] += 1
        if rule in [("DR", "AR", "AR", "AR", "AR"), ("DL", "AR", "AR", "AR", "AR")]:
            samples["/".join(rule)] = n
        if n > best:
            best = n
            cert = {d: list(k) for d, k in sorted(assignment.items())}

    assert len(base) == 56 and len(matching(base)) == 38
    assert dict(counts) == {58: 162}
    return {
        "diagonal_slots": len(base),
        "diagonal_matching": len(matching(base)),
        "admissible_modes_by_site": [list(s) for s in opts],
        "orientation_counts_by_matching_size": dict(counts),
        "sample_matchings": samples,
        "maximum": best,
        "example_assignment": cert,
    }


def matching_certificate(opening):
    graph = donor_graph()
    demand = base_demands((5, 5, 2, 0, 2))
    if opening:
        i, j = (3, 1) if opening == "right" else (1, 3)
        for c in range(2):
            demand[2, 0, c, c] -= 2
            demand[i, j, c, c] += 2
    slots, matching, reached, targets = expand_and_match(demand, graph)
    return {
        "number_of_slots": len(slots),
        "matched": len(matching),
        "deficient_set_size": len(reached),
        "number_of_neighbors": len(targets),
        "assignment": [
            [*slot[0], slot[1], donor] for donor, slot in sorted(matching.items())
        ],
    }


def physical_tops():
    tops = {k: v for k, v in define_diagonals().items() if k.startswith("u/")}

    def top(label, x, *actions):
        tops[label] = (x, x, list(actions))

    tops = {k: (x, x, a) for k, (x, a) in tops.items()}
    for p in range(2):
        for d in range(2):
            suffix = f"/{p}{d}"
            primary = ("primary0", p, d)
            root1 = ("primary1", p, d)
            root4 = (f"u/4/first/{2 * d}", p)
            top(
                "r0U" + suffix,
                0,
                ("L", arrow(1, -1, d), primary),
                ("L", arrow(4, 1, 1 - p), root4),
            )
            top("r0V" + suffix, 1, ("R", arrow(1, -1, 1 - d), primary))
            if p == d:
                top("r0T" + suffix, 0, ("L", arrow(4, 1, 1 - p), ("r0T", p, d)))
            else:
                top(
                    "r0T" + suffix,
                    1,
                    *[("R", arrow(1, -1, c), ("r0T", p, d, c)) for c in range(2)],
                )
            negative_target = ("r1negative", p, d) if p == d else primary
            top(
                "r1U" + suffix,
                1,
                ("R", arrow(1, 1, p), root1),
                ("R", arrow(1, -1, d), negative_target),
            )
            top("r1V" + suffix, 2, ("L", arrow(1, 1, 1 - p), root1))
            top(
                "r1T" + suffix,
                2,
                *[("L", arrow(1, 1, c), ("r1T", p, d, c)) for c in range(2)],
            )

    for x in range(5):
        for a in range(2):
            for d in range(2):
                word = physical_word(
                    x, [1, 1, 1, -1, -1, -1], [a, 1 - a, a, d, 1 - d, d]
                )
                w = word if x else word[3:] + word[:3]
                u = f"far/{x}/{a}{d}"
                tops[u] = (w[0][0], w[4][0], [("R", w[4], ("far", u))])
    return tops


def variable_components(tops):
    equations = defaultdict(Counter)
    variables = set()
    for u, (x, y, acts) in tops.items():
        for w in generators(x, y):
            variables.add((u, w))
            for side, a, s in acts:
                v, c = extended_class(w, side, a)
                if c:
                    equations[s, v][u, w] += c * (-1 if side == "L" else 1)
    links = defaultdict(list)
    zeros = set()
    for row in equations.values():
        terms = [(v, c) for v, c in row.items() if c]
        if len(terms) == 1:
            zeros.add(terms[0][0])
        elif len(terms) == 2:
            (v, c), (w, b) = terms
            assert abs(c) == abs(b) == 1
            links[v].append((w, -c * b))
            links[w].append((v, -c * b))
        else:
            assert len(terms) == 0
    param = {}
    for root in sorted(variables):
        if root in param:
            continue
        stack = [root]
        sign = {root: 1}
        bad = False
        while stack:
            v = stack.pop()
            if v in zeros:
                bad = True
            for w, c in links[v]:
                target = sign[v] * c
                if w not in sign:
                    sign[w] = target
                    stack.append(w)
                elif sign[w] != target:
                    bad = True
        param.update({w: None if bad else (root, sgn) for w, sgn in sign.items()})
    return param


def connecting_matrix(tops, param):
    rows = {}
    for u, (x, y, a) in tops.items():
        graph = graph_for_top(u, x, y, a, lambda w: param[u, w] is None)
        rows.update({slot: {} for slot in graph})
        for slot, sources in graph.items():
            for label in sources:
                word = donors[label]
                chosen = None
                if len(word) == 6:
                    bonds = [j for j in range(6) if legal(word[j], word[(j + 1) % 6])]
                    # A one-dimer ordinary HC4 representative isolated in
                    # the disjointness graph on legal bonds.
                    chosen = next(
                        j for j in bonds if all((k - j) % 6 in (0, 1, 5) for k in bonds)
                    )
                for j in range(len(word)):
                    rotated = word[j:] + word[:j]
                    b, head, *complement = rotated
                    w = tuple(complement)
                    if (b[0], w[0][0], b[2], head[2]) != (y, x, slot[1], slot[2]):
                        continue
                    if legal(b, head) or basis(w) is None or param[u, w] is None:
                        continue
                    if chosen is not None and (chosen - j - 2) % 6 not in basis(w):
                        continue
                    assert label not in rows[slot]
                    rows[slot][label] = param[u, w]
                assert label in rows[slot]
    return rows


def prescribed_readings(tops, param):
    """The single active ordinary word on each named top, root by root."""

    def quartet(x, colors, rotation=0):
        w = physical_word(x, [1, 1, -1, -1], colors)
        return tuple(w[rotation:] + w[:rotation])

    assigned = {}
    for x in (2, 3, 4):
        for count in range(8):
            a, c, d = count // 4, (count // 2) % 2, count % 2
            assigned[f"u/{x}/first/{count}"] = quartet(x, [a, 1 - a, c, d], 3)
        for a in range(2):
            for d in range(2):
                assigned[f"u/{x}/second/{a}{d}"] = quartet(
                    x, [a, a, d, 1 - d], int(x != 4)
                )
    for p in range(2):
        for d in range(2):
            suffix = f"/{p}{d}"
            assigned["r0U" + suffix] = quartet(0, [p, 1 - p, d, 1 - d])
            assigned["r0V" + suffix] = quartet(0, [p, 1 - p, d, d], 3)
            assigned["r0T" + suffix] = quartet(0, [p, p, d, 1 - d], int(p != d))
            assigned["r1U" + suffix] = quartet(1, [1 - p, p, d, 1 - d])
            assigned["r1V" + suffix] = quartet(1, [p, p, d, 1 - d], 1)
            assigned["r1T" + suffix] = quartet(1, [p, 1 - p, d, d], 3)
            for x in range(5):
                w = physical_word(x, [1, 1, 1, -1, -1, -1], [p, 1 - p, p, d, 1 - d, d])
                if x == 0:
                    w = w[3:] + w[:3]
                assigned[f"far/{x}/{p}{d}"] = tuple(w[:4])
    assert set(assigned) == set(tops)
    values = {}
    for (u, w), variable in param.items():
        value = int(assigned[u] == w)
        if variable is None:
            assert value == 0, (u, w)
            continue
        root, sign = variable
        required = value * sign
        if root in values:
            assert values[root] == required, (u, w)
        values[root] = required
    assert all(param[u, w] is not None for u, w in assigned.items())
    return values


def rank_table(rows, seed=1, prime=65521, assignments=None):
    columns = sorted(donors)
    pivots = {}

    def coeff(key):
        if assignments is not None:
            return assignments[key]
        h = sha256(repr((seed, key)).encode()).hexdigest()
        return 1 + int(h, 16) % (prime - 1)

    for slot in sorted(rows):
        vec = [0] * len(columns)
        for j, label in enumerate(columns):
            if label in rows[slot]:
                root, sign = rows[slot][label]
                vec[j] = (sign * coeff(root)) % prime
        for j in range(len(vec)):
            if not vec[j]:
                continue
            if j in pivots:
                factor = vec[j]
                vec = [(x - factor * y) % prime for x, y in zip(vec, pivots[j])]
            else:
                inv = pow(vec[j], -1, prime)
                pivots[j] = [(x * inv) % prime for x in vec]
                break
    return len(pivots)


def corrected_comparison():
    tops = physical_tops()
    param = variable_components(tops)
    rows = connecting_matrix(tops, param)
    graph = {slot: sorted(entries) for slot, entries in rows.items()}
    diag = {s: r for s, r in rows.items() if not s[0].startswith("far/")}
    assert len(diag) == 44 and len(rows) == 64
    answer = dict(
        rows=len(rows),
        diagonal=len(diag),
        donors=len(donors),
        empty=[list(s) for s, r in rows.items() if not r],
        full_matching=len(matching(graph)),
        diagonal_matching=len(matching({s: sorted(r) for s, r in diag.items()})),
        physical_rank_mod_65521=rank_table(rows),
        diagonal_rank_mod_65521=rank_table(diag),
        seed=1,
    )
    prescribed = prescribed_readings(tops, param)
    actual = {
        s: {d: v for d, v in r.items() if prescribed[v[0]]} for s, r in rows.items()
    }
    actual_diag = {s: r for s, r in actual.items() if s in diag}
    for label, rs in [("prescribed", actual), ("prescribed_diagonal", actual_diag)]:
        upper = len(matching({s: sorted(r) for s, r in rs.items()}))
        lower = rank_table(rs, assignments=prescribed)
        answer[label + "_support_matching"] = upper
        answer[label + "_rank_mod_65521"] = lower
        answer[label + "_zero_rows"] = sum(not r for r in rs.values())
    answer["prescribed_empty"] = [list(s) for s, r in sorted(actual.items()) if not r]
    assert (
        answer["prescribed_support_matching"]
        == answer["prescribed_rank_mod_65521"]
        == 40
    )
    assert (
        answer["prescribed_diagonal_support_matching"]
        == answer["prescribed_diagonal_rank_mod_65521"]
        == 20
    )
    assert answer["physical_rank_mod_65521"] == answer["full_matching"] == 56
    assert answer["diagonal_rank_mod_65521"] == answer["diagonal_matching"] == 36
    return answer


def main():
    ordinary = 3 * eye(5) + 2 * ones(5)
    base = Matrix(
        [
            [14, 0, 0, 0, 0],
            [32, 10, 34, 12, 0],
            [12, 0, 8, 37, 12],
            [12, 0, 9, 12, 41],
            [39, 12, 0, 10, 16],
        ]
    )
    choices = [
        ("right", ((3, 1), (3, 2)), (8, 0, 10, 1), (4, 6, 25)),
        ("left", ((1, 3), (2, 3)), (18, 11, 16, 1), (0, 14, 13)),
    ]
    result = {
        "before_rotation": matching_certificate(None),
        "with_action_equations": constrained_comparisons(),
        "revised_actions": corrected_comparison(),
    }
    assert result["before_rotation"]["matched"] == 74
    for opening, destinations, arms_at_zero, arms_at_two in choices:
        core = base.copy()
        core[2, 0] -= 4
        core[1, 0] -= 4
        for row, col in destinations:
            core[row, col] += 4
        arm_incidence = zeros(5)
        for x, count in zip((1, 2, 3, 4), arms_at_zero):
            arm_incidence[x, 0] = count
        for x, count in zip((1, 3, 4), arms_at_two):
            arm_incidence[x, 2] = count
        kernel = core + arm_incidence * ordinary
        signed = ordinary - kernel
        report = matching_certificate(opening)
        assert signed.det() == -1 and report["matched"] == 76
        result[opening] = {
            "matching": report,
            "core": core.tolist(),
            "right_projective_summands": arm_incidence.tolist(),
            "full_kernel": kernel.tolist(),
            "signed_matrix": signed.tolist(),
            "leading_minors": [int(signed[:n, :n].det()) for n in range(1, 6)],
            "last_row_cofactors": list(map(int, signed.cofactor_matrix()[4, :])),
        }
    print(json.dumps(result, default=int, indent=2))


def split_core(openings=()):
    """The core before projective additions, including all six split images."""
    tops = physical_tops()
    for p, d in product(range(2), repeat=2):
        suffix = f"/{p}{d}"
        actions = tops["r0U" + suffix][2]
        actions[1] = ("L", arrow(4, 1, 1 - p), ("dedicated0", p, d))
        new_zero = ("new0", p, d)
        actions.append(("L", arrow(4, 1, p), new_zero))
        tops["partner0" + suffix] = (4, 1, [("R", arrow(1, -1, 1 - d), new_zero)])

        actions = tops["r1U" + suffix][2]
        if p != d:
            actions[1] = ("R", arrow(1, -1, d), ("dedicated1", p, d))
        new_one = ("new1", p, d)
        actions.append(("R", arrow(1, -1, 1 - d), new_one))
        tops["partner1" + suffix] = (2, 0, [("L", arrow(1, 1, 1 - p), new_one)])

    for x, p, f, a in product(range(5), range(2), range(2), range(2)):
        u = f"double/{x}/{p}{f}{a}"
        if x == 1:
            tops[u] = (2, 0, [("L", arrow(1, 1, c), (u, c)) for c in range(2)])
        else:
            tops[u] = (
                (x - 1) % 5,
                (x + 1) % 5,
                [("R", arrow(x + 1, -1, c), (u, c)) for c in range(2)],
            )
        if x == 3 and p == 0:
            # The additional -+++ terms couple these four double-run tops
            # to the (1,3) single-run tops without changing any dimensions.
            for d in range(2):
                tops[f"far/1/{a}{d}"][2].append(("L", arrow(2, -1, f), (u, d)))
    for x, sg in product(range(5), (1, -1)):
        t = x if x != 0 and (x - sg) % 5 != 1 else (x - sg) % 5
        tops[f"passive/{x}/{sg}"] = (t, (t - sg) % 5, [])
    for x, p, d, mode in openings:
        assert (x, mode) in {
            (0, "DR"),
            (0, "DL"),
            (0, "AL"),
            (2, "AR"),
            (2, "DL"),
            (2, "AL"),
            (3, "AR"),
            (3, "DR"),
            (3, "AL"),
            (4, "AR"),
            (4, "DL"),
        }
        old = physical_word(x, [1, 1, 1, -1, -1, -1], [p, 1 - p, p, d, 1 - d, d])
        w = old if mode[0] == "A" else old[3:] + old[:3]
        u = f"far/{x}/{p}{d}"
        if mode[1] == "R":
            tops[u] = (w[0][0], w[4][0], [("R", w[4], ("far", u))])
        else:
            tops[u] = (w[2][0], w[0][0], [("L", w[1], ("far", u))])
    return tops


def radical_comparison(tops):
    """Eliminate image variables via distinct physical arrows at one end."""
    images = {}
    for i, j, actions in tops.values():
        for side, e, s in actions:
            x, sg, _ = e
            endpoints = (x, j) if side == "L" else (i, (x + sg) % 5)
            assert images.setdefault(s, endpoints) == endpoints
            assert (endpoints[0] - endpoints[1]) % 5 in (1, 4)
    remaining = set(images)
    rounds = []
    while remaining:
        eliminate = set()
        for i, j, actions in tops.values():
            acts = [(side, e, s) for side, e, s in actions if s in remaining]
            if len({side for side, _, _ in acts}) == 1 and len(
                {e for _, e, _ in acts}
            ) == len(acts):
                eliminate.update(s for _, _, s in acts)
        if not eliminate:
            break
        rounds.append(len(eliminate))
        remaining -= eliminate
    return dict(
        images=len(images),
        target=4 * len(images),
        rounds=rounds,
        unresolved=len(remaining),
    )


@cache
def seven_letter_functional(bits):
    """A rational functional on two-dimer matchings, zero on boundaries."""
    from itertools import combinations

    # Cut just after the unique negative-positive bond, which is forbidden.
    assert not bits[-1]
    eligible = [j for j, present in enumerate(bits) if present]
    faces = {
        k: [
            v
            for v in combinations(eligible, k)
            if all(b - a > 1 for a, b in zip(v, v[1:]))
        ]
        for k in (1, 2, 3)
    }

    def split(k):
        mat = zeros(len(faces[k - 1]), len(faces[k]))
        for col, v in enumerate(faces[k]):
            for t, j in enumerate(v):
                i = faces[k - 1].index(v[:t] + v[t + 1 :])
                mat[i, col] = (-1) ** (j - t)
        return mat

    large = split(3)
    small = split(2)
    assert small * large == zeros(small.rows, large.cols)
    boundaries = small.T
    rank = boundaries.rank()
    answer = []
    for v in large.T.nullspace():
        extended = boundaries.row_join(v)
        if extended.rank() > rank:
            assert all(z.q == 1 for z in v)
            answer.append({j: int(z) for j, z in zip(faces[2], v) if z})
            rank += 1
            boundaries = extended
    assert len(answer) <= 1
    return answer[0] if answer else None


@cache
def fourth_cyclic_donors():
    """Old five-block cyclic chains, encoded by integral matching coordinates."""
    result = {}
    for label, w in all_donors():
        if len(w) == 5:
            functional = {(): 1}
        else:
            bonds = [j for j in range(6) if legal(w[j], w[(j + 1) % 6])]
            isolated = next(
                j for j in bonds if all((k - j) % 6 in (0, 1, 5) for k in bonds)
            )
            functional = {(isolated,): 1}
        result[label] = (w, functional)
    for x in range(5):
        for signs in ((1,) * 6 + (-1,), (1,) + (-1,) * 6):
            for colors in product(range(2), repeat=7):
                w = physical_word(x, signs, colors)
                bits = tuple(legal(a, b) for a, b in zip(w, w[1:] + w[:1]))
                functional = seven_letter_functional(bits)
                if functional is not None:
                    label = f"seven/{x}/{signs[1]}/" + "".join(map(str, colors))
                    result[label] = (w, functional)
    return result


@cache
def cyclic_product_index():
    """Index by full oriented word and sorted local dimer positions."""
    result = defaultdict(Counter)
    for donor, (word, functional) in fourth_cyclic_donors().items():
        length = len(word)
        for shift in range(length):
            w = tuple(word[shift:] + word[:shift])
            for dimers, value in functional.items():
                mask = tuple(sorted((k - shift) % length for k in dimers))
                result[w, mask][donor] += value
    return result


@cache
def cyclic_product(complement, closing):
    """Sparse HC4 reading of one ordinary HH3 basis cochain times an HH2 one."""
    w = tuple(complement)
    r = tuple(closing)
    if len(r) == 2 and not legal(r[0], r[1]):
        tail = (-1,)
    elif len(r) == 3 and legal(r[0], r[1]) and legal(r[1], r[2]):
        tail = (0, 1)
    else:
        return {}
    result = Counter()
    head = basis(w)
    if head is not None:
        index = cyclic_product_index()
        for a, b in product(head, tail):
            dimers = (() if a == -1 else (a,)) + (() if b == -1 else (len(w) + b,))
            result.update(index.get((w + r, dimers), {}))
    return {key: value for key, value in result.items() if value}


@cache
def second_returns(x, y):
    words = []
    for length in [2, 3]:
        for data in product(product((1, -1), range(2)), repeat=length):
            t = y
            word = []
            for sign, color in data:
                word.append(arrow(t, sign, color))
                t = (t + sign) % 5
            if t != x:
                continue
            bonds = [legal(a, b) for a, b in zip(word, word[1:])]
            if (length == 2 and not any(bonds)) or (length == 3 and all(bonds)):
                words.append(tuple(word))
    return words


def joint_matrices(tops, seed=1, prime=65521):
    """Symbolic entries and a consistent signed integer evaluation modulo prime."""
    params = variable_components(tops)
    symbolic = {}
    specialized = {}
    values = {}
    for u, (x, y, _) in tops.items():
        for r in second_returns(x, y):
            entries = defaultdict(Counter)
            for w in generators(x, y):
                param = params[u, w]
                if param is None:
                    continue
                root, sign = param
                for col, value in cyclic_product(w, r).items():
                    entries[col][root] += sign * value
            all_nonzero = {}
            numeric = {}
            for col, terms in entries.items():
                terms = {key: v for key, v in terms.items() if v}
                if not terms:
                    continue
                all_nonzero[col] = terms
                for key in terms:
                    if key not in values:
                        digest = sha256(repr((seed, key)).encode()).hexdigest()
                        values[key] = 1 + int(digest, 16) % (prime - 1)
                numeric[col] = sum(values[k] * v for k, v in terms.items()) % prime
            symbolic[u, r] = all_nonzero
            specialized[u, r] = numeric
    return params, symbolic, specialized


def independent_row_indices(rows, prime=65521):
    """Ordered indices of independent sparse rows at the indicated prime."""
    pivots = {}
    keys = []
    for key, entries in sorted(rows.items()):
        row = {k: v % prime for k, v in entries.items() if v % prime}
        while row:
            j = min(row)
            if j not in pivots:
                inv = pow(row[j], -1, prime)
                pivots[j] = {k: v * inv % prime for k, v in row.items()}
                keys.append(key)
                break
            multiple = row[j]
            for k, v in pivots[j].items():
                z = (row.get(k, 0) - multiple * v) % prime
                if z:
                    row[k] = z
                else:
                    row.pop(k, None)
    return keys


def split_return_report(openings=(), seed=1, prime=65521, include_hall=False):
    tops = split_core(openings)
    _, symbolic, numeric = joint_matrices(tops, seed, prime)
    faces = {}
    for u, r in numeric:
        if len(r) != 2:
            continue
        for side, edge, image in tops[u][2]:
            if side == "R" and edge == r[0]:
                faces.setdefault((image, r[1]), Counter())[u, r] += 1
            if side == "L" and edge == r[1]:
                faces.setdefault((image, r[0]), Counter())[u, r] -= 1
    for terms in faces.values():
        total = Counter()
        for slot, mult in terms.items():
            for col, v in numeric[slot].items():
                total[col] += mult * v
        assert all(v % prime == 0 for v in total.values())
    primitive = {s: r for s, r in numeric.items() if len(s[1]) == 2}
    cubic = {s: r for s, r in numeric.items() if len(s[1]) == 3}
    # Actual target is the action kernel on primitives, together with all cubics.
    # Use repr keys for action images mixing string and tuple labels.
    exterior_rank = len(
        independent_row_indices({repr(k): v for k, v in faces.items()}, prime)
    )
    primitive_coordinates = independent_row_indices(primitive, prime)
    assert len(primitive_coordinates) == len(primitive) - exterior_rank
    dual_keys = primitive_coordinates + list(cubic)
    graph = {s: sorted(symbolic[s]) for s in dual_keys}
    assignment = matching(graph)
    reached = set(dual_keys) - set(assignment.values())
    while True:
        cols = {c for s in reached for c in graph[s]}
        other = {assignment[c] for c in cols if c in assignment}
        if other <= reached:
            break
        reached.update(other)
    joint_rank = len(independent_row_indices(numeric, prime))
    assert len(reached) - len(cols) == len(dual_keys) - len(assignment)
    report = dict(
        donors=dict(Counter(len(word) for word, _ in fourth_cyclic_donors().values())),
        radical=radical_comparison(tops),
        seed=seed,
        prime=prime,
        primitive_slots=len(primitive),
        exterior_rank=exterior_rank,
        primitive_rank=len(primitive_coordinates),
        cubic_slots=len(cubic),
        cubic_rank=len(independent_row_indices(cubic, prime)),
        joint_rank=joint_rank,
        support_matching=len(assignment),
        hall_rows=len(reached),
        hall_donors=len(cols),
    )
    if include_hall:
        report.update(reached=sorted(reached), neighbors=sorted(cols))
    return report


def split_return_cli(args):
    from argparse import ArgumentParser

    parser = ArgumentParser()
    parser.add_argument("--open", action="append", default=[], metavar="SITE,P,D,MODE")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--hall", action="store_true")
    options = parser.parse_args(args)
    openings = []
    for setting in options.open:
        x, p, d, mode = setting.split(",")
        openings.append((int(x), int(p), int(d), mode))
    result = split_return_report(openings, options.seed, include_hall=options.hall)
    print(json.dumps(result, separators=(",", ":")))


def opposite_image_actions(tops, count):
    """Attach the private positive-tail and negative-head images of layout 15."""
    if count not in (16, 24, 28):
        raise ValueError("Choose 16, 24, or 28 new images.")
    cohorts = [2, 1]
    if count >= 24:
        cohorts.append(0)
    if count == 28:
        cohorts.append(3)
    attached = []
    for x in cohorts:
        for p, f, a in product(range(2), repeat=3):
            if x == 3 and p != 1:
                continue
            u = f"double/{x}/{p}{f}{a}"
            i, j, actions = tops[u]
            if x == 1:
                side = "L"
                color = p
                e = arrow(i + 1, -1, 1 - color)
                cell = ((i + 1) % 5, j)
                r = tuple(arrow(j - k, -1, color) for k in range(2))
                image = ("extra-minus", u)
            else:
                side = "R"
                color = a
                e = arrow(j, 1, 1 - color)
                cell = (i, (j + 1) % 5)
                r = tuple(arrow(j + 1 + k, 1, color) for k in range(2))
                image = ("extra-plus", u)
            actions.append((side, e, image))
            attached.append((u, side, e, image, r, cell))
    assert len(attached) == count
    return attached


def opposite_radical_rows(attached, readings, value):
    """Supported and specialized scalar corrections for the new radical cycles."""
    numeric = {}
    supports = {}
    for u, side, edge, image, r, cell in attached:
        entries = Counter()
        possible = set()
        for g in generators(*cell):
            for donor, n in cyclic_product(g, r).items():
                possible.add(donor)
                entries[donor] += n * value((str(image), g))
        for w, coef in readings[u].items():
            assert len(w) == 4
            if side == "R":
                h = w[:3]
                g = (w[-1], edge, *r)
                assert w[-1][1:] == (1, r[0][2]) and basis(g) == (0, 1)
            else:
                h = w[1:]
                g = (*r, edge, w[0])
                assert w[0][1:] == (-1, r[0][2]) and basis(g) == (1, 2)
            assert all(legal(b, c) for b, c in zip(h, h[1:]))
            # The right forced term is -h h_(Aer0) r1.  On a left image,
            # choose the negative free cochain, and negate its entire row.
            for donor, n in cyclic_product(g, h).items():
                possible.add(donor)
                entries[donor] -= coef * n
        numeric[image] = entries
        supports[image] = possible
    return numeric, supports


def balanced_two_coefficient_dimension(tops, image_sites, rank):
    """Ordinary cyclic balancing on two degree-one coefficient letters."""
    cells = {u: (i, j) for u, (i, j, _) in tops.items()}
    cells.update({repr(s): ij for s, ij in image_sites.items()})
    by_cell = defaultdict(list)
    for name, ij in cells.items():
        by_cell[ij].append(name)
    pairs = {
        tuple(sorted((u, v))) for u, (x, y) in cells.items() for v in by_cell[y, x]
    }
    actions = defaultdict(list)
    for u, (_, _, ls) in tops.items():
        for side, e, s in ls:
            actions[u, side, e].append(repr(s))
    balancing = []
    for u, (x, y) in cells.items():
        for sign, color in product((1, -1), range(2)):
            edge = arrow(y, sign, color)
            for z in by_cell[(y + sign) % 5, x]:
                row = Counter()
                for image in actions[u, "R", edge]:
                    row[tuple(sorted((image, z)))] += 1
                for image in actions[z, "L", edge]:
                    row[tuple(sorted((u, image)))] -= 1
                if row:
                    balancing.append(row)
    return len(pairs), rank(balancing)


def opposite_image_report(
    tops,
    attached,
    primary,
    symbolic,
    readings,
    image_sites,
    boundary,
    square,
    secondary,
    secondary_support,
    value,
    rank,
):
    additional, radical_support = opposite_radical_rows(attached, readings, value)
    primitive = {s: r for s, r in primary.items() if len(s[1]) == 2}
    elementary = set(independent_row_indices(primitive))
    assert len(elementary) == 64
    elementary.update(s for s in primary if len(s[1]) == 3)
    graph = {("top", s): sorted(symbolic[s]) for s in elementary}
    graph.update(
        {("radical", key): sorted(entries) for key, entries in radical_support.items()}
    )
    graph.update(
        {("square", key): sorted(entries) for key, entries in secondary_support.items()}
    )
    assignment = matching(graph)
    hall = set(graph) - set(assignment.values())
    while True:
        donors = {c for s in hall for c in graph[s]}
        other = {assignment[c] for c in donors if c in assignment}
        if other <= hall:
            break
        hall.update(other)
    combinations, balancing_rank = balanced_two_coefficient_dimension(
        tops, image_sites, rank
    )
    image_rank = rank(boundary.values())
    two_kernel = len(square) + image_rank - rank([*boundary.values(), *square.values()])
    assert combinations - balancing_rank == len(square)
    complete_one = rank([*primary.values(), *additional.values()])
    joint = rank([*primary.values(), *secondary.values(), *additional.values()])
    count = len(attached)
    expected = {16: (320, 0, 0, 64), 24: (326, 226, 224, 64), 28: (326, 238, 232, 68)}[
        count
    ]
    assert (joint, len(hall), len(donors), two_kernel) == expected
    assert joint == len(assignment) and complete_one == 240 + count
    # The known 64 secondary classes give a uniform independent target even
    # at the 28-image point, where four more first obstructions vanish.
    return dict(
        added_images=count,
        images=len(image_sites),
        radical_HH2_dimension=sum(
            len(second_returns(*ij)) for ij in image_sites.values()
        ),
        radical_action_rank=image_rank,
        radical_cokernel=count,
        one_coefficient_dimension=240 + count,
        one_coefficient_incoming_rank=complete_one,
        ordinary_square_pairs=combinations,
        balancing_rank=balancing_rank,
        ordinary_two_coefficient_dimension=len(square),
        square_classes_after_first_obstruction=two_kernel,
        selected_secondary_classes=len(secondary),
        independent_target=len(graph),
        incoming_rank=joint,
        support_matching=len(assignment),
        hall_rows=len(hall),
        hall_donors=len(donors),
        uniform_third_homology_lower_bound=len(graph) - joint,
    )


@cache
def fifth_cocycle_at_cut(donor, cut):
    """Test whether an open cocycle at this cut pairs nontrivially with the donor."""
    from itertools import combinations

    word, _ = fourth_cyclic_donors()[donor]
    n = len(word)
    site = word[cut][0]
    rooted = word[cut:] + word[:cut]
    bonds = [j for j in range(n - 1) if legal(rooted[j], rooted[j + 1])]

    def faces(size):
        if size < 0:
            return []
        return [
            f
            for f in combinations(bonds, size)
            if all(b - a > 1 for a, b in zip(f, f[1:]))
        ]

    domain = faces(n - 5)
    target = faces(n - 6)
    differential = zeros(len(target), len(domain))
    for col, face in enumerate(domain):
        for t, j in enumerate(face):
            differential[target.index(face[:t] + face[t + 1 :]), col] = (-1) ** (j - t)
    # All five ordinary blocks have suspended degree one, so rotation has
    # positive sign. Sum all occurrences when a rooted word is periodic.
    cyclic_index = cyclic_product_index()
    tested = [
        cyclic_index.get((tuple(rooted), face), {}).get(donor, 0) for face in domain
    ]
    for vector in differential.nullspace():
        evaluation = sum(x * y for x, y in zip(vector, tested))
        if evaluation:
            return dict(
                site=site,
                donor=donor,
                word=rooted,
                terms=[[f, str(x / evaluation)] for f, x in zip(domain, vector) if x],
            )
    return None


def rooted_fifth_cocycle(donor, site, allow_legal):
    word, _ = fourth_cyclic_donors()[donor]
    for cut, a in enumerate(word):
        if a[0] == site and (allow_legal or not legal(word[cut - 1], a)):
            result = fifth_cocycle_at_cut(donor, cut)
            if result:
                return result
    return None


def high_diagonal_report(core, rows, profile):
    """Complement the 320 old tests by 24 supported Hochschild fifth cochains."""
    from random import Random
    from sympy import diag

    if profile == "site-ranks":
        from itertools import combinations

        choices = {site: set() for site in range(5)}
        for col, (word, _) in fourth_cyclic_donors().items():
            for site in {a[0] for a in word}:
                if rooted_fifth_cocycle(col, site, True):
                    choices[site].add(col)

        def rank(data):
            return len(independent_row_indices(dict(enumerate(data))))

        base_rank = rank(rows)
        assert base_rank == 320
        groups = {}
        for size in (1, 2, 3):
            for sites in combinations(range(5), size):
                columns = sorted(set.union(*(choices[i] for i in sites)))
                increment = rank([*rows, *({col: 1} for col in columns)]) - base_rank
                groups[",".join(map(str, sites))] = increment
                if size == 3:
                    assert increment == 24
        assert [groups[str(i)] for i in range(5)] == [24, 20, 4, 20, 24]
        assert all(
            groups[f"{i},{j}"] == (20 if (i, j) in ((1, 2), (2, 3)) else 24)
            for i, j in combinations(range(5), 2)
        )
        return dict(prime=65521, available_old_classes=24, increments=groups)

    profiles = {
        "site-zero": (
            (24, 0, 0, 0, 0),
            [(1, 0, 67), (1, 2, 7)],
            [(4, 0, 2), (1, 2, 45), (1, 3, 9)],
        ),
        "nonneighbors": ((1, 4, 0, 7, 12), [(1, 0, 10), (1, 2, 16)], [(1, 3, 71)]),
        "left": ((3, 9, 3, 7, 2), [], [(4, 0, 3), (1, 0, 1), (1, 2, 5), (1, 3, 93)]),
        "mixed": ((0, 11, 2, 10, 1), [(1, 0, 12), (1, 2, 8)], [(1, 3, 38)]),
        "mixed-alternate": ((1, 6, 2, 6, 9), [(1, 0, 10), (1, 2, 2)], [(1, 3, 54)]),
    }
    quota, right_slots, left_slots = profiles[profile]

    # Sparse pivot reduction of the 344 tests, initialized by the old comparisons.
    def independent(row, pivots):
        row = {i: a % 65521 for i, a in row.items() if a % 65521}
        while row:
            i = min(row)
            c = row[i]
            if i not in pivots:
                inverse = pow(c, -1, 65521)
                pivots[i] = {j: x * inverse % 65521 for j, x in row.items()}
                return True
            for j, x in pivots[i].items():
                z = (row.get(j, 0) - c * x) % 65521
                if z:
                    row[j] = z
                else:
                    row.pop(j, None)
        return False

    pivots = {}
    for row in rows:
        independent(row, pivots)
    assert len(pivots) == 320
    eligible = []
    allow_legal = profile not in ("site-zero", "nonneighbors")
    for col, (word, _) in sorted(fourth_cyclic_donors().items()):
        sites = {a[0] for a in word}
        eligible.extend(
            (i, col)
            for i in sorted(sites)
            if quota[i] and rooted_fifth_cocycle(col, i, allow_legal)
        )
    rng = Random(320)
    for _ in range(500):
        # Each successful selection explicitly certifies all 24 coordinate pivots.
        rng.shuffle(eligible)
        basis_rows = pivots.copy()
        counts = Counter()
        chosen = []
        for i, col in eligible:
            if counts[i] < quota[i] and independent({col: 1}, basis_rows):
                counts[i] += 1
                chosen.append((i, col))
        if len(chosen) == 24:
            break
    assert len(basis_rows) == 344 and [counts[i] for i in range(5)] == list(quota)
    cochains = [rooted_fifth_cocycle(col, i, allow_legal) for i, col in chosen]
    right, left = zeros(5), zeros(5)
    for mat, slots in ((right, right_slots), (left, left_slots)):
        for i, j, n in slots:
            assert core[j, i] == 0 and i != j
            mat[i, j] = n
    assert right * right == left * left == left * right == zeros(5)
    ordinary = 3 * eye(5) + 2 * ones(5)
    signed = ordinary - core - right * ordinary - ordinary * left - diag(*quota)
    assert signed.det() == -1
    return dict(
        profile=profile,
        degree_three_multiplicities=quota,
        cochains=cochains,
        old_rank=320,
        combined_rank=344,
        core=core.tolist(),
        right_projective_counts=right_slots,
        left_projective_counts=left_slots,
        signed_euler_matrix=signed.tolist(),
        leading_minors=[int(signed[:i, :i].det()) for i in range(1, 6)],
    )


def four_vanishing_report(
    reciprocal_arm=False, opposite_images=0, layout=15, high=None
):
    """All degree-three comparisons on the specified 82-summand realization."""
    from itertools import combinations_with_replacement

    modes = (
        ("AL", "AL", "AL", "AL"),
        ("AR", "AR", "AR", "AR"),
        ("DL", "AL", "AL", "DL"),
        ("AL", "AL", "AL", "AR"),
        ("AR", "DL", "DL", "AR"),
    )
    if layout == 6:
        assert opposite_images == 16
        modes = (
            ("AL", "AL", "AL", "AL"),
            ("AR", "AR", "AR", "AR"),
            ("AL", "AR", "DL", "AL"),
            ("AL", "AL", "AL", "AL"),
            ("DL", "AR", "DL", "DL"),
        )
    else:
        assert layout == 15
    openings = [
        (x, p, d, modes[x][2 * p + d])
        for x, p, d in product(range(5), range(2), range(2))
        if x != 1
    ]
    tops = split_core(openings)
    attached = opposite_image_actions(tops, opposite_images) if opposite_images else []
    prime = 65521

    def value(variable):
        return 1 + int(sha256(repr((1, variable)).encode()).hexdigest(), 16) % (
            prime - 1
        )

    def rank(rows):
        return len(independent_row_indices(dict(enumerate(rows)), prime))

    params, symbolic, primary = joint_matrices(tops)
    readings = {u: {} for u in tops}
    for (u, word), entry in params.items():
        if entry is not None:
            key, sign = entry
            readings[u][word] = sign * value(key)

    image_sites = {}
    boundary = defaultdict(Counter)
    for u, (x, y, acts) in tops.items():
        for side, a, image in acts:
            i, j = (a[0], y) if side == "L" else (x, (a[0] + a[1]) % 5)
            assert image_sites.setdefault(image, (i, j)) == (i, j)
            for h in second_returns(i, j):
                w = h + (a,) if side == "L" else (a,) + h
                if basis(w) is not None:
                    boundary[image, h][u, w] += 1

    square = {}
    for u, v in combinations_with_replacement(sorted(tops), 2):
        if tops[u][:2] != tuple(reversed(tops[v][:2])):
            continue
        row = Counter()
        for t, z in [(u, v), (v, u)]:
            for w, coefficient in readings[z].items():
                row[t, w] += coefficient
        square[u, v] = row

    secondary = {}
    secondary_support = {}
    for x in (2, 3):
        left_tops = [u for u in tops if u.startswith(f"u/{x}/first/")]
        right_tops = [u for u in tops if u.startswith(f"u/{x}/second/")]
        for u, v in product(left_tops, right_tops):
            row = Counter()
            possible = set()
            for t, z, side in [(u, v, "R"), (v, u, "L")]:
                for word, coefficient in readings[t].items():
                    a = word[0] if side == "R" else word[-1]
                    h = word[1:] if side == "R" else word[:3]
                    assert len(word) == 4 and all(legal(b, c) for b, c in zip(h, h[1:]))
                    [image] = [
                        s
                        for direction, edge, s in tops[z][2]
                        if direction == side and edge == a
                    ]
                    for w in generators(*image_sites[image]):
                        scale = coefficient * value((str(image), w))
                        for col, number in cyclic_product(w, h).items():
                            row[col] += scale * number
                            possible.add(col)
            secondary[u, v] = row
            secondary_support[u, v] = possible

    if attached:
        result = opposite_image_report(
            tops,
            attached,
            primary,
            symbolic,
            readings,
            image_sites,
            boundary,
            square,
            secondary,
            secondary_support,
            value,
            rank,
        )

        result["layout"] = layout
        if layout == 6:
            core = zeros(5)
            for x, y, _ in tops.values():
                core[x, y] += 1
            for x, y in image_sites.values():
                core[x, y] += 1
            ordinary = 3 * eye(5) + 2 * ones(5)
            if high:
                additional, _ = opposite_radical_rows(attached, readings, value)
                return high_diagonal_report(
                    core,
                    [*primary.values(), *secondary.values(), *additional.values()],
                    high,
                )
            right = zeros(5)
            left = zeros(5)
            right[1, 0] = right[4, 0] = 4
            left[1, 0], left[1, 2], left[1, 3] = 4, 6, 108
            for arm in (right, left):
                for i, j in product(range(5), repeat=2):
                    if arm[i, j]:
                        assert i != j and core[j, i] == 0
            assert right * right == left * left == left * right == zeros(5)
            signed = ordinary - core - right * ordinary - ordinary * left
            minors = [int(signed[:j, :j].det()) for j in range(1, 6)]
            assert minors == [-17, 373, 829, 73635, -1]
            result.update(
                core=core.tolist(),
                right_projective_counts=right.tolist(),
                left_projective_counts=left.tolist(),
                leading_minors=minors,
            )
        return result

    core = zeros(5)
    for x, y, _ in tops.values():
        core[x, y] += 1
    for x, y in image_sites.values():
        core[x, y] += 1
    ordinary = 3 * eye(5) + 2 * ones(5)
    right = zeros(5)
    left = zeros(5)
    right_slots = [(1, 0, 1), (4, 0, 4)]
    left_slots = [(4, 0, 1), (1, 0, 2), (1, 2, 6), (1, 3, 68)]
    arm_rows = []
    if reciprocal_arm:
        right_slots = [(4, 2, 1), (1, 0, 10), (1, 2, 16)]
        left_slots = [(1, 0, 2), (1, 2, 5), (1, 3, 58)]
        socle_readings = (("0111", "1000", "1110"), ("0100", "0101", "1011", "1110"))
        for u, (x, y, _) in tops.items():
            if (x, y) != (2, 4):
                continue
            row = Counter()
            for w, coefficient in readings[u].items():
                if len(w) != 4 or 0 not in basis(w) or (w[0][1], w[1][1]) != (1, 1):
                    continue
                assert w[1][2] == 1 - w[0][2]
                for colors in socle_readings[w[0][2]]:
                    g = tuple(physical_word(4, [1, 1, -1, -1], list(map(int, colors))))
                    for col, number in cyclic_product(g, w[2:]).items():
                        row[col] += number * coefficient
            arm_rows.append(row)
        assert len(arm_rows) == 8
    for i, j, n in right_slots:
        right[i, j] = n
    for i, j, n in left_slots:
        left[i, j] = n
    for incidence in (right, left):
        for i, j in product(range(5), repeat=2):
            if incidence[i, j]:
                assert i != j
                expected = (
                    8
                    if reciprocal_arm and incidence is right and (i, j) == (4, 2)
                    else 0
                )
                assert core[j, i] == expected
    assert right * right == left * left == zeros(5) and left * right == zeros(5)
    kernel = core + right * ordinary + ordinary * left
    signed = ordinary - kernel
    largest = int(max(kernel))
    scalar = (signed + 169 * largest * ones(5)).row_join(13 * ones(5, 1))
    scalar = scalar.col_join((13 * largest * ones(1, 5)).row_join(eye(1)))
    assert scalar.det() == signed.det() == -1
    image_rank = rank(boundary.values())
    missing = len(square) + image_rank - rank([*boundary.values(), *square.values()])
    primary_rank = rank(primary.values())
    joint_rank = rank([*primary.values(), *secondary.values(), *arm_rows])
    assert (
        len(tops),
        len(image_sites),
        rank(readings.values()),
        image_rank,
        missing,
    ) == (138, 206, 138, 824, 64)
    assert (
        len(secondary) == 64
        and primary_rank == 240
        and joint_rank == 304 + len(arm_rows)
    )
    return {
        "openings": modes,
        "coefficient_ranks": split_return_report(openings),
        "independent_open_third_classes": rank(readings.values()),
        "cyclic_pairs_of_tops": len(square),
        "image_comparison_rank": image_rank,
        "square_defect_before_secondary": missing,
        "ordinary_rank_including_secondary": joint_rank,
        "old_fourth_classes_lifting_at_least": len(fourth_cyclic_donors()) - joint_rank,
        "core": core.tolist(),
        "right_projective_counts": right.tolist(),
        "left_projective_counts": left.tolist(),
        "signed_matrix": signed.tolist(),
        "leading_minors": [int(signed[:i, :i].det()) for i in range(1, 6)],
        "coefficient_dimension": int(sum(kernel)),
        "largest_fiber": largest,
        "ordinary_scalar_cartan": scalar.tolist(),
        "ordinary_algebra_dimension": int(sum(scalar)),
    }


if __name__ == "__main__":
    import sys

    if sys.argv[1:2] == ["--split-returns"]:
        split_return_cli(sys.argv[2:])
    elif len(sys.argv) == 3 and sys.argv[1] == "--degree-three-socles":
        profile = sys.argv[2]
        if profile == "general-cuts":
            result = {
                name: four_vanishing_report(opposite_images=16, layout=6, high=name)
                for name in ("left", "mixed", "mixed-alternate")
            }
        else:
            result = four_vanishing_report(opposite_images=16, layout=6, high=profile)
        print(json.dumps(result, indent=2, default=int))
    elif sys.argv[1:] == ["--reciprocal-arm"]:
        print(json.dumps(four_vanishing_report(True), indent=2, default=int))
    elif sys.argv[1:2] == ["--opposite-images"]:
        from argparse import ArgumentParser

        parser = ArgumentParser()
        parser.add_argument("count", type=int, choices=(16, 24, 28))
        parser.add_argument("--layout", type=int, choices=(6, 15), default=15)
        options = parser.parse_args(sys.argv[2:])
        if options.layout == 6 and options.count != 16:
            parser.error("Layout 6 supports the 16-image comparison.")
        print(
            json.dumps(
                four_vanishing_report(
                    opposite_images=options.count, layout=options.layout
                ),
                indent=2,
                default=int,
            )
        )
    elif sys.argv[1:] == ["--four-vanishings"]:
        print(json.dumps(four_vanishing_report(), indent=2, default=int))
    else:
        main()

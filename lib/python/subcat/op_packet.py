"""Sigma-arrow-orbit coordinates for the corank-four OP packet.

The input is an AR-mesh dictionary produced by :mod:`subcat.armesh`.
Arrow valuations are assumed to be one; this is the algebraically closed
field convention used by the OP corank-four campaign.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass


@dataclass
class TranslationQuiver:
    n: int
    incoming: dict[int, set[int]]
    projective: set[int]
    injective: set[int]
    tau: dict[int, int]

    def __post_init__(self) -> None:
        self.outgoing = {vertex: set() for vertex in range(self.n)}
        for target, sources in self.incoming.items():
            for source in sources:
                self.outgoing[source].add(target)

    @classmethod
    def from_mesh(cls, mesh: dict) -> "TranslationQuiver":
        n = int(mesh["n"])
        proj_map = {int(key): bool(value) for key, value in mesh["proj"].items()}
        inj_map = {int(key): bool(value) for key, value in mesh["inj"].items()}
        tau = {int(key): int(value) for key, value in mesh["tau"].items()}
        mid = {int(key): [int(x) for x in value] for key, value in mesh["mid"].items()}
        radp = {int(key): [int(x) for x in value] for key, value in mesh["radp"].items()}
        incoming = {
            vertex: set(radp.get(vertex, []) if proj_map[vertex]
                        else mid.get(vertex, []))
            for vertex in range(n)
        }
        return cls(
            n=n,
            incoming=incoming,
            projective={vertex for vertex, flag in proj_map.items() if flag},
            injective={vertex for vertex, flag in inj_map.items() if flag},
            tau=tau,
        )

    def dual(self) -> "TranslationQuiver":
        return TranslationQuiver(
            n=self.n,
            incoming={vertex: set(self.outgoing[vertex]) for vertex in range(self.n)},
            projective=set(self.injective),
            injective=set(self.projective),
            tau={image: source for source, image in self.tau.items()},
        )


@dataclass(frozen=True)
class E1Term:
    hook_orbit: int
    satellite_orbit: int
    kind: str
    sign: int
    mesh: tuple[int, int, int]
    satellite: int
    satellite_edge: tuple[int, int]


def sigma_arrow_orbits(tq: TranslationQuiver) -> tuple[dict[tuple[int, int], int], int]:
    """Return orbit ids for ``sigma(a->b)=(tau b)->a``."""
    arrows = {(source, target) for target, sources in tq.incoming.items()
              for source in sources}
    tau_inverse = {image: source for source, image in tq.tau.items()}
    ids: dict[tuple[int, int], int] = {}
    seen: set[tuple[int, int]] = set()
    orbit = 0
    for edge in arrows:
        if edge in seen:
            continue
        component: set[tuple[int, int]] = set()
        stack = [edge]
        while stack:
            source, target = stack.pop()
            if (source, target) in component:
                continue
            component.add((source, target))
            if target in tq.tau:
                stack.append((tq.tau[target], source))
            if source in tau_inverse:
                stack.append((target, tau_inverse[source]))
        for member in component:
            ids[member] = orbit
        seen.update(component)
        orbit += 1
    return ids, orbit


def chain_sigma_orbits(tq: TranslationQuiver) -> list[list[int]]:
    """Return occurrence words ``y_0,...,y_L`` for noncyclic sigma-orbits."""
    arrows = {(source, target) for target, sources in tq.incoming.items()
              for source in sources}
    tau_inverse = {image: source for source, image in tq.tau.items()}
    seen: set[tuple[int, int]] = set()
    words: list[list[int]] = []
    for edge in sorted(arrows):
        if edge in seen:
            continue
        chain = [edge]
        cyclic = False
        current = edge
        while current[0] in tau_inverse:
            previous = (current[1], tau_inverse[current[0]])
            if previous not in arrows:
                break
            if previous in chain:
                cyclic = True
                break
            chain.insert(0, previous)
            current = previous
        if not cyclic:
            current = edge
            while current[1] in tq.tau:
                following = (tq.tau[current[1]], current[0])
                if following not in arrows:
                    break
                if following in chain:
                    cyclic = True
                    break
                chain.append(following)
                current = following
        seen.update(chain)
        if not cyclic:
            words.append([target for _, target in chain] + [chain[-1][0]])
    return words


def decorated_visit_components(
    tq: TranslationQuiver, word: list[int]
) -> list[set[tuple[tuple[int, int], int]]]:
    """Lemma-DR components of all decorated head visits to ``word``."""
    length = len(word) - 1
    visits = {
        ((source, word[position]), position)
        for position in range(length + 1)
        for source in tq.incoming[word[position]]
    }
    unseen = set(visits)
    components = []
    while unseen:
        stack = [next(iter(unseen))]
        component: set[tuple[tuple[int, int], int]] = set()
        while stack:
            arrow, position = stack.pop()
            item = (arrow, position)
            if item in component:
                continue
            component.add(item)
            source, _ = arrow
            if source in tq.tau and position + 2 <= length:
                following = ((tq.tau[source], word[position + 2]), position + 2)
                if following in visits:
                    stack.append(following)
            for candidate in visits:
                (previous_source, _), previous_position = candidate
                if (previous_position + 2 == position
                        and previous_source in tq.tau
                        and tq.tau[previous_source] == source):
                    stack.append(candidate)
        unseen.difference_update(component)
        components.append(component)
    return components


def e1_terms(
    tq: TranslationQuiver,
    original: TranslationQuiver | None = None,
    side: str = "Q",
) -> list[E1Term]:
    """The four signed E1 monomial channels in ordered orbit coordinates.

    For ``side='S'``, ``tq`` is the reversed translation quiver and arrows
    are transposed back into the orbit space of ``original``.
    """
    original = tq if original is None else original
    orbit_ids, _ = sigma_arrow_orbits(original)

    def convert(edge: tuple[int, int]) -> tuple[int, int]:
        return edge if side == "Q" else (edge[1], edge[0])

    terms: list[E1Term] = []

    def add(main: tuple[int, int], satellite_edge: tuple[int, int], kind: str,
            sign: int, mesh: tuple[int, int, int], satellite: int) -> None:
        main_original = convert(main)
        satellite_original = convert(satellite_edge)
        terms.append(E1Term(
            hook_orbit=orbit_ids[main_original],
            satellite_orbit=orbit_ids[satellite_original],
            kind=kind,
            sign=sign,
            mesh=mesh,
            satellite=satellite,
            satellite_edge=satellite_original,
        ))

    for endpoint, translated in tq.tau.items():
        for middle in tq.incoming[endpoint]:
            if (middle in tq.projective or middle == translated
                    or endpoint in tq.incoming[middle]):
                continue
            mesh = (translated, middle, endpoint)
            main = (translated, middle)
            middle_in = tq.incoming[middle]
            endpoint_in = tq.incoming[endpoint]
            if translated in tq.projective:
                for satellite in tq.projective & middle_in:
                    add(main, (satellite, middle), "q2", -1, mesh, satellite)
                for satellite in tq.projective & endpoint_in:
                    add(main, (satellite, endpoint), "q3", -1, mesh, satellite)
                fed = ((tq.outgoing[middle] | tq.outgoing[endpoint])
                       - tq.projective - middle_in - endpoint_in - {endpoint})
                for satellite in fed:
                    edges = ([(middle, satellite)] if satellite in tq.outgoing[middle] else [])
                    edges += ([(endpoint, satellite)] if satellite in tq.outgoing[endpoint] else [])
                    if len(edges) != 1:
                        raise AssertionError((side, mesh, satellite, edges))
                    add(main, edges[0], "q5", 1, mesh, satellite)
            else:
                for satellite in tq.projective & tq.incoming[translated]:
                    add(main, (satellite, translated), "q6", 1, mesh, satellite)
    return terms


def e1_matrix(terms: list[E1Term]) -> Counter[tuple[int, int]]:
    matrix: Counter[tuple[int, int]] = Counter()
    for term in terms:
        matrix[term.hook_orbit, term.satellite_orbit] += term.sign
    return matrix


def packet_formula_rows(tq: TranslationQuiver) -> list[dict]:
    """Evaluate the old DR formula (2) and its self-exit correction."""
    orbit_ids, _ = sigma_arrow_orbits(tq)
    q_terms = e1_terms(tq)
    s_terms = e1_terms(tq.dual(), original=tq, side="S")
    rows = []
    for word in chain_sigma_orbits(tq):
        length = len(word) - 1
        if length < 5:
            continue
        orbit = orbit_ids[word[1], word[0]]
        incidences = {
            satellite: {position for position in range(length + 1)
                        if satellite in tq.incoming[word[position]]}
            for satellite in range(tq.n)
        }
        q_central = sum(
            len(tq.projective & tq.incoming[word[position]])
            for position in range(2, length - 3)
        )
        s_central = sum(
            len(tq.injective & tq.incoming[word[position]])
            for position in range(2, length - 3)
        )
        q_fed = {
            satellite for satellite in range(tq.n)
            if satellite not in tq.projective
            and incidences[satellite] & {length - 5, length - 4}
            and not incidences[satellite] & {length - 3, length - 2}
            and satellite != word[length - 3]
        }
        s_fed = {
            satellite for satellite in range(tq.n)
            if satellite not in tq.injective
            and incidences[satellite] & {2, 3}
            and not incidences[satellite] & {0, 1}
            and satellite != word[3]
        }
        own_arrows = {(word[position + 1], word[position])
                      for position in range(length)}
        crossing = [
            component for component in decorated_visit_components(tq, word)
            if min(position for _, position in component) <= length - 4
            and max(position for _, position in component) >= 2
        ]
        foreign = sum(
            not any(arrow in own_arrows for arrow, _ in component)
            for component in crossing
        )
        self_count = len(crossing) - foreign
        q_self_exits = sum(
            term.kind == "q5" and term.hook_orbit == term.satellite_orbit == orbit
            for term in q_terms
        )
        s_self_exits = sum(
            term.kind == "q5" and term.hook_orbit == term.satellite_orbit == orbit
            for term in s_terms
        )
        old_rhs = foreign + self_count / 2
        rows.append({
            "orbit": orbit,
            "length": length,
            "word": word,
            "q_packet": q_central + len(q_fed),
            "s_packet": s_central + len(s_fed),
            "foreign_crossings": foreign,
            "self_crossings": self_count,
            "old_formula_rhs": old_rhs,
            "q_self_exits": q_self_exits,
            "s_self_exits": s_self_exits,
            "q_corrected_rhs": old_rhs + q_self_exits - 1,
            "s_corrected_rhs": old_rhs + s_self_exits - 1,
        })
    return rows


def descent_orbit_matrix(
    tq: TranslationQuiver,
    original: TranslationQuiver | None = None,
    side: str = "Q",
) -> tuple[Counter[tuple[int, int]], int, int]:
    """Return the tau-marked B4 descent channel in ordered orbit coordinates.

    The first orbit contains the strict-wall feeder ``P->u``.  The second
    contains ``tau^-u->u`` (equivalently its sigma-square ``u->tau u``).
    The two integers are the raw eligible wall-event count and the ``ptau``
    count from the old B4 formula.
    """
    original = tq if original is None else original
    orbit_ids, _ = sigma_arrow_orbits(original)
    tau_inverse = {image: source for source, image in tq.tau.items()}

    def convert(edge: tuple[int, int]) -> tuple[int, int]:
        return edge if side == "Q" else (edge[1], edge[0])

    matrix: Counter[tuple[int, int]] = Counter()
    raw_count = 0
    ptau_count = 0
    for wall in tq.projective - tq.injective:
        for position in tq.outgoing[wall]:
            if position in tq.projective or position in tq.injective:
                continue
            raw_count += 1
            predecessor = tau_inverse.get(position)
            if predecessor is not None and predecessor in tq.incoming[position]:
                feeder = convert((wall, position))
                descent = convert((predecessor, position))
                matrix[orbit_ids[feeder], orbit_ids[descent]] += 1
            translated = tq.tau.get(position)
            if translated is not None and translated in tq.outgoing[wall]:
                ptau_count += 1
    return matrix, raw_count, ptau_count

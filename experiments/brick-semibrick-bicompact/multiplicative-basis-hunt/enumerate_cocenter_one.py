"""Enumerate rank-three monomial path languages in two finite strata."""
import argparse
from functools import cache
from itertools import permutations
import json

import networkx as nx


VERTICES = "012"
IDS = frozenset(VERTICES)
ARROWS = tuple(s + t for s in VERTICES for t in VERTICES)
CUBES = {body * 3 + body[0] for length in (1, 2, 3)
         for cycle in permutations(VERTICES, length) for body in ["".join(cycle)]}
EXPECTED_LEVELS = {
    "cocenter-one": (2, 4, 10, 19, 26, 22, 17, 16, 11, 11, 0),
    "simple-scc": (2, 5, 9, 7, 4, 3, 1, 1, 0),
}


@cache
def factors(word):
    return frozenset(word[i:j] for i in range(len(word)) for j in range(i + 1, len(word) + 1))


@cache
def rotations(body):
    return frozenset(body[i:] + body[:i] for i in range(len(body)))


def small_cocenter(words):
    cycles = {w[:-1] for w in words if len(w) >= 2 and w[0] == w[-1]}
    full_class = set()
    for body in cycles:
        if body in full_class:
            continue
        necklace = rotations(body)
        if necklace <= cycles:
            if full_class:
                return False
            full_class.update(necklace)
    return True


@cache
def simple_components(arrows):
    quiver = nx.DiGraph()
    quiver.add_nodes_from(VERTICES)
    quiver.add_edges_from(tuple(edge) for edge in arrows)
    for vertices in nx.strongly_connected_components(quiver):
        subgraph = quiver.subgraph(vertices)
        if any(degree > 1 for _, degree in subgraph.out_degree()):
            return False
        if any(degree > 1 for _, degree in subgraph.in_degree()):
            return False
    return True


def admissible_language(words, stratum):
    """Necessary conditions on a nonempty set closed under contiguous factors."""
    if stratum == "cocenter-one":
        if not small_cocenter(words):
            return False
    elif not CUBES.isdisjoint(words) or not simple_components(tuple(e for e in ARROWS if e in words)):
        return False
    return hook_conditions(words)


def hook_conditions(words):
    for source, target in permutations(VERTICES, 2):
        block = [w for w in words if w[0] == source and w[-1] == target]
        if not block:
            continue
        heads = [w for w in block if source not in w[1:-1] and target not in w[1:-1]]
        if len(heads) != 1:
            return False
        head = heads[0]
        if any(not w.startswith(head) and not w.endswith(head) for w in block):
            return False
        fresh = sorted((w for w in block if source not in w[1:]), key=len)
        if any(not longer.startswith(shorter) for shorter, longer in zip(fresh, fresh[1:])):
            return False
        final = sorted((w for w in block if target not in w[:-1]), key=len)
        if any(not longer.endswith(shorter) for shorter, longer in zip(final, final[1:])):
            return False
    return True


def path_words(stratum):
    """List individual words, normalized by order of first occurrence, until exhaustion."""
    words = ["0"]
    result = []
    counts = []
    expected = EXPECTED_LEVELS[stratum]
    while words:
        words = [w + v for w in words for v in VERTICES[:len(set(w)) + 1]
                 if admissible_language(factors(w + v), stratum)]
        counts.append(len(words))
        result.extend(words)
        if len(counts) > len(expected):
            raise ValueError("Word enumeration exceeded its certified last level")
    if tuple(counts) != expected:
        raise ValueError(f"Unexpected numbers of surviving words: {counts}")
    return result


def enumerate_languages(stratum):
    swap = str.maketrans("12", "21")
    star = sorted({u for w in path_words(stratum) for u in (w, w.translate(swap)) if u[-1] != "0"})
    expected_star, expected_cliques, expected_languages = (166, 75, 194) if stratum == "cocenter-one" else (52, 15, 172)
    if len(star) != expected_star:
        raise ValueError(f"Unexpected number of potential maximal paths: {len(star)}")
    graph = nx.Graph()
    graph.add_nodes_from(star)
    for i, w in enumerate(star):
        graph.add_edges_from((w, t) for t in star[:i] if admissible_language(factors(w) | factors(t), stratum))
    cliques = list(nx.find_cliques(graph))
    if len(cliques) != expected_cliques:
        raise ValueError(f"Unexpected number of maximal compatibility cliques: {len(cliques)}")
    languages = set()
    for clique in cliques:
        subsets = {IDS}
        for w in clique:
            subsets.update({language | factors(w) for language in subsets})
        languages.update(subsets)
    canonical = set()
    for language in languages:
        if not all(any(v in w and len(w) > 1 for w in language) for v in VERTICES):
            continue
        if admissible_language(language, stratum):
            canonical.add(min(tuple(sorted(language)), tuple(sorted(w.translate(swap) for w in language))))
    if len(canonical) != expected_languages:
        raise ValueError(f"Unexpected number of final labeled path languages: {len(canonical)}")
    if stratum == "simple-scc":
        canonical = {language for language in canonical if not small_cocenter(language)}
        if len(canonical) != 147:
            raise ValueError("Incorrect number of simple-component cases with cocenter excess above one")
    return sorted(canonical, key=lambda language: (len(language), language))



LOOPLESS_WITNESSES = (
    ("01020202", (-1,-1,2)),
    ("01010201020102", (-1,-1,4)),
    ("01020102010202", (-1,-1,2)),
    ("0101020101020102", (-1,0,2)),
    ("0102010202010202", (-1,-2,3)),
)
LOOPLESS_PERIODS = (("0102",3), ("010102",3), ("0101020102",2))
LOOPLESS_LEVELS = (1,2,4,6,9,10,10,11,12,14,16,18,16,18,16,16,16,15,14,12,10,9,8,6,4,2,0)


def all_labelings(word):
    return {word.translate(str.maketrans(VERTICES, "".join(p))) for p in permutations(VERTICES)}


def distinguishing_words(body, exponent):
    """Monomials individually killed by the radical central rotation sum."""
    others = [s for s in rotations(body) if s != body and s[0] == body[0]]
    cut = body * exponent + body[0]
    for right in (True, False):
        for size in range(len(body) + 1):
            def extension(word):
                if right:
                    return (word * 2)[1:1 + size]
                return (word * 2)[len(word) - size:len(word)]
            witness = extension(body)
            if all(extension(s) != witness for s in others):
                yield cut + witness if right else witness + cut
                break


def loopless_reduction():
    forbidden = set(CUBES)
    for word, _ in LOOPLESS_WITNESSES:
        forbidden.update(all_labelings(word) | all_labelings(word[::-1]))

    def admissible(words):
        return (not any(v * 2 in words for v in VERTICES)
                and forbidden.isdisjoint(words) and hook_conditions(words))

    checks = []
    for body, exponent in LOOPLESS_PERIODS:
        bodies = {b for w in all_labelings(body) | all_labelings(body[::-1]) for b in rotations(w)}
        wrong = set()
        for b in bodies:
            power = b * exponent + b[0]
            for v in VERTICES:
                if v != b[0] and v != b[1]:
                    wrong.add(power + v)
                if v != b[0] and v != b[-1]:
                    wrong.add(v + power)
        if any(admissible(factors(w)) for w in wrong):
            raise ValueError(f"A wrong continuation of period {body} survives")
        cuts = {w for b in bodies for w in distinguishing_words(b, exponent)}
        checks.append((len(wrong), len(cuts), min(map(len,cuts))-1, max(map(len,cuts))-1))
        forbidden.update(cuts)

    words = ["0"]
    result = []
    levels = []
    while words:
        words = [w+v for w in words for v in VERTICES[:len(set(w))+1] if admissible(factors(w+v))]
        levels.append(len(words))
        result.extend(words)
        if len(levels) > len(LOOPLESS_LEVELS):
            raise ValueError("The reduced loopless word language exceeded the expected length")
    if tuple(levels) != LOOPLESS_LEVELS or checks != [(24,18,12,13), (72,60,18,21), (120,108,22,27)]:
        raise ValueError(f"Unexpected levels or rotation checks: {levels}, {checks}")
    swap = str.maketrans("12","21")
    star = sorted({u for w in result for u in (w,w.translate(swap)) if u[-1] != "0"})
    graph = nx.Graph()
    graph.add_nodes_from(star)
    for i, w in enumerate(star):
        graph.add_edges_from((w,t) for t in star[:i] if admissible(factors(w) | factors(t)))
    cliques = list(nx.find_cliques(graph))
    envelopes = sorted(tuple(sorted(set().union(IDS, *(factors(w) for w in clique)))) for clique in cliques)
    if len(star) != 344 or sorted(map(len,envelopes)) != [24,24,462,462,497]:
        raise ValueError("Unexpected loopless maximal-word envelope counts")
    return {"witnesses": LOOPLESS_WITNESSES, "checks": checks, "levels": levels, "envelopes": envelopes}



def binary_excursion_bound(ambient_loops=False):
    """Compress two simple excursions to 0-1-0 and 0-2-0."""
    if ambient_loops:
        forbidden = {body * 4 + body[0] for cycle in permutations(VERTICES, 2)
                     for body in ["".join(cycle)]}
    else:
        forbidden = set(CUBES)
    for word, _ in LOOPLESS_WITNESSES:
        forbidden.update(all_labelings(word) | all_labelings(word[::-1]))

    def possible(word, exclusions):
        subwords = factors(word)
        return exclusions.isdisjoint(subwords) and hook_conditions(subwords)

    powers = set()
    checked = []
    for body, _ in LOOPLESS_PERIODS:
        wrong = set()
        for phase in rotations(body) | rotations(body[::-1]):
            fifth = phase * 5 + phase[0]
            for v in VERTICES:
                if v != phase[0] and v != phase[1]:
                    wrong.add(fifth + v)
                if v != phase[0] and v != phase[-1]:
                    wrong.add(v + fifth)
            powers.update(all_labelings(phase * 6 + phase[0]))
        if any(possible(w, forbidden) for w in wrong):
            raise ValueError(f"Additional internal continuation for period {body}")
        checked.append(len(wrong))

    exclusions = forbidden | powers
    words = ["0"]
    levels = []
    while words:
        words = [w + v for w in words for v in ("12" if w[-1] == "0" else "0")
                 if possible(w + v, exclusions)]
        levels.append(len(words))
        if len(levels) > 60:
            raise ValueError("Binary excursion bound exceeded")
    if checked != [8, 12, 20] or len(levels) != 60:
        raise ValueError("Unexpected binary excursion count")
    return {"wrong_extensions": checked, "word_counts": levels}



LOOP_EXCURSION_WITNESSES = (
    ("000100010010", (-1, 2, 0)),
    ("001001001010", (-2, 3, 0)),
    ("001010010010100101", (-3, 4, 0)),
    ("000100100010010010", (-1, 2, 0)),
)
LOOP_EXCURSION_PERIODS = (
    "01", "001", "0001", "00101", "0001001", "0010101", "00100101",
    "0001001001", "001010010101", "00101001010010101",
)


def loop_excursion_reduction():
    """One hub with its sole ordinary loop and one nonloop excursion."""
    exchange = str.maketrans("01", "10")
    forbidden = set()
    for word, _ in LOOP_EXCURSION_WITNESSES:
        for oriented in (word, word[::-1]):
            forbidden.update((oriented, oriented.translate(exchange)))

    def admissible(word):
        while len(set(word)) > 1:
            if ("00" in word and "11" in word) or "0000" in word or "1111" in word:
                return False
            if any(pattern in word for pattern in forbidden):
                return False
            # Retain each visit to a nondoubled vertex and mark each loop at the other.
            single = "1" if "00" in word else "0"
            word = "".join("1" if label == single else "0"
                           for i, label in enumerate(word)
                           if label == single or (i and word[i-1] == label))
        return True

    cuts = set()
    checks = []
    for body in LOOP_EXCURSION_PERIODS:
        wrong = set()
        for phase in rotations(body) | rotations(body[::-1]):
            cuts.add(phase * 6 + phase[0])
            if phase[0] == "0":
                fifth = phase * 5 + "0"
                wrong.add(fifth + phase[1].translate(exchange))
                wrong.add(phase[-1].translate(exchange) + fifth)
        if any(admissible(word) for word in wrong):
            raise ValueError(f"Additional continuation at the hub for {body}")
        checks.append(len(wrong))

    words = [""]
    levels = []
    while words:
        words = [word + letter for word in words for letter in "01"
                 if "11" not in word + letter and "0000" not in word + letter
                 and admissible(word + letter)
                 and not any((word + letter).endswith(cut) for cut in cuts)]
        levels.append(len(words))
        if len(levels) > 103:
            raise ValueError("Mixed loop and excursion length bound exceeded")
    if len(levels) != 103:
        raise ValueError("Unexpected last level for the loop and excursion alphabet")
    return {"witnesses": LOOP_EXCURSION_WITNESSES, "checks": checks, "word_counts": levels}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stratum", choices=(*EXPECTED_LEVELS, "loopless-reduction", "binary-excursions", "bare-excursions", "loop-excursions"))
    args = parser.parse_args()
    if args.stratum == "bare-excursions":
        print(json.dumps(binary_excursion_bound(ambient_loops=True)))
    elif args.stratum == "loop-excursions":
        print(json.dumps(loop_excursion_reduction()))
    elif args.stratum == "binary-excursions":
        print(json.dumps(binary_excursion_bound()))
    elif args.stratum == "loopless-reduction":
        print(json.dumps(loopless_reduction()))
    else:
        print(json.dumps(enumerate_languages(args.stratum)))

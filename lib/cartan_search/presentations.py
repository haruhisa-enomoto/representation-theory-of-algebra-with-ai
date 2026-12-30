"""Fixed-order factorial languages and reduced ``GF(2)`` overlap data."""

from __future__ import annotations

import itertools
from collections import defaultdict
from typing import Iterable, Sequence

from .profiles import LayerProfile


Arrow = tuple[int, int, int]
PathWord = tuple[int, ...]
NormalLanguage = tuple[tuple[PathWord, ...], ...]
TailCoordinate = tuple[PathWord, PathWord]
AnfMonomial = frozenset[int]
Anf = frozenset[AnfMonomial]


def _arrow_tuple(arrows: Sequence[Sequence[int]]) -> tuple[Arrow, ...]:
    checked = tuple(tuple(arrow) for arrow in arrows)
    if any(len(arrow) != 3 for arrow in checked):
        raise ValueError("each arrow must be (source, target, parallel_index)")
    if any(
        not isinstance(value, int) or isinstance(value, bool)
        for arrow in checked
        for value in arrow
    ):
        raise TypeError("arrow entries must be integers")
    if any(source < 0 or target < 0 or parallel < 0 for source, target, parallel in checked):
        raise ValueError("arrow entries must be nonnegative")
    return checked


def arrows_from_multiplicities(
    matrix: Sequence[Sequence[int]],
) -> tuple[Arrow, ...]:
    """Expand ``arrows[source][target]`` into fixed labeled arrows."""

    checked = tuple(tuple(row) for row in matrix)
    size = len(checked)
    if any(len(row) != size for row in checked):
        raise ValueError("arrow multiplicities must form a square matrix")
    if any(
        not isinstance(value, int)
        or isinstance(value, bool)
        or value < 0
        for row in checked
        for value in row
    ):
        raise ValueError("arrow multiplicities must be nonnegative integers")
    return tuple(
        (source, target, parallel)
        for source in range(size)
        for target in range(size)
        for parallel in range(checked[source][target])
    )


def composable_words(
    arrows: Sequence[Sequence[int]],
    length: int,
) -> tuple[PathWord, ...]:
    """Return all composable fixed-label arrow words of one length."""

    checked = _arrow_tuple(arrows)
    if length < 0:
        raise ValueError("word length must be nonnegative")
    words: list[PathWord] = [()]
    for _ in range(length):
        words = [
            (*prefix, arrow)
            for prefix in words
            for arrow in range(len(checked))
            if not prefix
            or checked[prefix[-1]][1] == checked[arrow][0]
        ]
    return tuple(words)


def path_endpoints(
    arrows: Sequence[Sequence[int]],
    word: Sequence[int],
) -> tuple[int, int]:
    """Return the source and target of a nonempty path word."""

    checked = _arrow_tuple(arrows)
    path = tuple(word)
    if not path:
        raise ValueError("path word must be nonempty")
    if any(index < 0 or index >= len(checked) for index in path):
        raise ValueError("path word contains an unknown arrow index")
    if any(
        checked[left][1] != checked[right][0]
        for left, right in zip(path, path[1:])
    ):
        raise ValueError("path word is not composable")
    return checked[path[0]][0], checked[path[-1]][1]


def factorial_normal_languages(
    arrows: Sequence[Sequence[int]],
    profile: LayerProfile,
) -> tuple[NormalLanguage, ...]:
    """Enumerate normal monomial languages realizing a layer profile.

    The arrow labels use length-left-lex order. Profile matrices are indexed
    by target and source and include the degree-one layer.
    """

    checked_arrows = _arrow_tuple(arrows)
    if not profile:
        raise ValueError("profile must include the degree-one layer")
    size = len(profile[0])
    if any(
        len(layer) != size or any(len(row) != size for row in layer)
        for layer in profile
    ):
        raise ValueError("profile layers must be square matrices of one size")
    words = {
        degree: composable_words(checked_arrows, degree)
        for degree in range(2, len(profile) + 1)
    }
    languages: list[NormalLanguage] = []

    def visit(
        degree: int,
        previous: frozenset[PathWord],
        chosen_layers: NormalLanguage,
    ) -> None:
        if degree > len(profile):
            languages.append(chosen_layers)
            return
        allowed = words[degree]
        if degree > 2:
            allowed = tuple(
                word
                for word in allowed
                if word[:-1] in previous and word[1:] in previous
            )
        by_corner: dict[tuple[int, int], list[PathWord]] = defaultdict(list)
        for word in allowed:
            by_corner[path_endpoints(checked_arrows, word)].append(word)
        corner_choices = []
        layer = profile[degree - 1]
        for source in range(size):
            for target in range(size):
                required = layer[target][source]
                available = by_corner[(source, target)]
                if required > len(available):
                    return
                corner_choices.append(
                    tuple(itertools.combinations(available, required))
                )
        for choices in itertools.product(*corner_choices):
            selected = frozenset(
                word for corner in choices for word in corner
            )
            visit(
                degree + 1,
                selected,
                (*chosen_layers, tuple(sorted(selected))),
            )

    visit(2, frozenset(), ())
    return tuple(languages)


def normal_words(
    arrow_count: int,
    language: NormalLanguage,
) -> tuple[PathWord, ...]:
    """Flatten arrows and higher layers into the complete normal-word list."""

    if arrow_count < 0:
        raise ValueError("arrow count must be nonnegative")
    return tuple((arrow,) for arrow in range(arrow_count)) + tuple(
        word for layer in language for word in layer
    )


def minimal_forbidden_tips(
    arrows: Sequence[Sequence[int]],
    normal: Iterable[PathWord],
) -> tuple[PathWord, ...]:
    """Return the minimal monomial tips for a factorial normal language."""

    checked_arrows = _arrow_tuple(arrows)
    normal_set = frozenset(tuple(word) for word in normal)
    maximum = max(map(len, normal_set), default=1)
    tips = []
    for length in range(2, maximum + 2):
        for word in composable_words(checked_arrows, length):
            if word in normal_set:
                continue
            if all(
                word[:cut] in normal_set and word[cut:] in normal_set
                for cut in range(1, length)
            ):
                tips.append(word)
    return tuple(sorted(tips, key=lambda word: (len(word), word)))


def reduced_tail_coordinates(
    arrows: Sequence[Sequence[int]],
    normal: Iterable[PathWord],
    tips: Iterable[PathWord],
) -> tuple[TailCoordinate, ...]:
    """Return reduced tails for the ordinary length-first path order.

    Shorter paths precede longer paths.  Thus an inhomogeneous coordinate
    replaces a longer tip by a shorter normal path.  These coordinates
    parametrize ordinary reduced Groebner bases, but their normal-word counts
    need not be the radical-layer dimensions of an inhomogeneous quotient.
    """

    checked_arrows = _arrow_tuple(arrows)
    checked_normal = tuple(
        sorted((tuple(word) for word in normal), key=lambda word: (len(word), word))
    )
    checked_tips = tuple(tuple(tip) for tip in tips)
    return tuple(
        (tip, tail)
        for tip in checked_tips
        for tail in checked_normal
        if len(tail) >= 2
        and path_endpoints(checked_arrows, tip)
        == path_endpoints(checked_arrows, tail)
        and (len(tail), tail) < (len(tip), tip)
    )


def radical_filtered_tail_coordinates(
    arrows: Sequence[Sequence[int]],
    normal: Iterable[PathWord],
    tips: Iterable[PathWord],
) -> tuple[TailCoordinate, ...]:
    """Return tails for a radical-filtration-adapted reduced basis.

    The leading term has the smallest path length in each relation; within
    one length, the fixed lexicographic order is unchanged.  A reduced tail
    may therefore be a lexicographically earlier normal path of the same
    length or any longer parallel normal path.  With a factorial normal
    language whose degree counts are ``dim J^d/J^(d+1)``, these are the
    filtered deformations of its path-length-graded monomial presentation.
    """

    checked_arrows = _arrow_tuple(arrows)
    checked_normal = tuple(
        sorted((tuple(word) for word in normal), key=lambda word: (len(word), word))
    )
    checked_tips = tuple(tuple(tip) for tip in tips)
    return tuple(
        (tip, tail)
        for tip in checked_tips
        for tail in checked_normal
        if len(tail) >= 2
        and path_endpoints(checked_arrows, tip)
        == path_endpoints(checked_arrows, tail)
        and (
            len(tail) > len(tip)
            or (len(tail) == len(tip) and tail < tip)
        )
    )


def _anf_add(left: Anf, right: Anf) -> Anf:
    return left.symmetric_difference(right)


def _anf_mul(left: Anf, right: Anf) -> Anf:
    answer: set[AnfMonomial] = set()
    for left_term in left:
        for right_term in right:
            product = left_term | right_term
            if product in answer:
                answer.remove(product)
            else:
                answer.add(product)
    return frozenset(answer)


def _anf_variable(index: int) -> Anf:
    return frozenset({frozenset({index})})


def gf2_anf_evaluate(poly: Anf, values: Sequence[int]) -> int:
    """Evaluate an algebraic-normal-form polynomial over ``GF(2)``."""

    if any(value not in (0, 1, False, True) for value in values):
        raise ValueError("GF(2) values must be zero or one")
    return sum(
        all(values[index] for index in term)
        for term in poly
    ) % 2


def _find_reduction(
    word: PathWord,
    tips: Sequence[PathWord],
) -> tuple[int, PathWord] | None:
    candidates = []
    for tip in tips:
        for position in range(len(word) - len(tip) + 1):
            if word[position : position + len(tip)] == tip:
                candidates.append((position, tip))
    return min(
        candidates,
        default=None,
        key=lambda item: (item[0], len(item[1]), item[1]),
    )


def _reduce_symbolic(
    polynomial: dict[PathWord, Anf],
    tips: Sequence[PathWord],
    tails: dict[PathWord, list[tuple[PathWord, int]]],
) -> dict[PathWord, Anf]:
    polynomial = dict(polynomial)
    while True:
        reducible = [
            word for word in polynomial if _find_reduction(word, tips)
        ]
        if not reducible:
            return polynomial
        word = max(reducible, key=lambda value: (len(value), value))
        coefficient = polynomial.pop(word)
        reduction = _find_reduction(word, tips)
        assert reduction is not None
        position, tip = reduction
        prefix = word[:position]
        suffix = word[position + len(tip) :]
        for tail, variable in tails[tip]:
            replacement = prefix + tail + suffix
            value = _anf_mul(coefficient, _anf_variable(variable))
            value = _anf_add(
                polynomial.get(replacement, frozenset()),
                value,
            )
            if value:
                polynomial[replacement] = value
            else:
                polynomial.pop(replacement, None)


def _reduce_symbolic_radical_filtered(
    polynomial: dict[PathWord, Anf],
    tips: Sequence[PathWord],
    tails: dict[PathWord, list[tuple[PathWord, int]]],
    maximum_normal_length: int,
) -> dict[PathWord, Anf]:
    """Reduce in the finite inverse-length chart with ``J^(L+1)=0``."""

    polynomial = {
        word: value
        for word, value in polynomial.items()
        if len(word) <= maximum_normal_length and value
    }
    while True:
        reducible = [
            word for word in polynomial if _find_reduction(word, tips)
        ]
        if not reducible:
            return polynomial
        word = max(reducible, key=lambda value: (-len(value), value))
        coefficient = polynomial.pop(word)
        reduction = _find_reduction(word, tips)
        assert reduction is not None
        position, tip = reduction
        prefix = word[:position]
        suffix = word[position + len(tip) :]
        for tail, variable in tails[tip]:
            replacement = prefix + tail + suffix
            if len(replacement) > maximum_normal_length:
                continue
            value = _anf_mul(coefficient, _anf_variable(variable))
            value = _anf_add(
                polynomial.get(replacement, frozenset()),
                value,
            )
            if value:
                polynomial[replacement] = value
            else:
                polynomial.pop(replacement, None)


def _anf_key(poly: Anf) -> tuple[tuple[int, ...], ...]:
    return tuple(sorted(tuple(sorted(term)) for term in poly))


def gf2_overlap_equations(
    tips: Sequence[PathWord],
    coordinates: Sequence[TailCoordinate],
) -> tuple[Anf, ...]:
    """Return the reduced overlap equations over ``GF(2)``."""

    checked_tips = tuple(tuple(tip) for tip in tips)
    tails = {tip: [] for tip in checked_tips}
    for variable, (tip, tail) in enumerate(coordinates):
        if tip not in tails:
            raise ValueError("tail coordinate refers to an unknown tip")
        tails[tip].append((tuple(tail), variable))
    equations: set[Anf] = set()
    for left in checked_tips:
        for right in checked_tips:
            for overlap_length in range(
                1,
                min(len(left), len(right)),
            ):
                if left[-overlap_length:] != right[:overlap_length]:
                    continue
                prefix = left[:-overlap_length]
                suffix = right[overlap_length:]
                composition: dict[PathWord, Anf] = {}
                for tail, variable in tails[left]:
                    word = tail + suffix
                    composition[word] = _anf_add(
                        composition.get(word, frozenset()),
                        _anf_variable(variable),
                    )
                for tail, variable in tails[right]:
                    word = prefix + tail
                    composition[word] = _anf_add(
                        composition.get(word, frozenset()),
                        _anf_variable(variable),
                    )
                remainder = _reduce_symbolic(
                    {
                        word: value
                        for word, value in composition.items()
                        if value
                    },
                    checked_tips,
                    tails,
                )
                equations.update(remainder.values())
    equations.discard(frozenset())
    return tuple(sorted(equations, key=_anf_key))


def gf2_radical_filtered_overlap_equations(
    tips: Sequence[PathWord],
    coordinates: Sequence[TailCoordinate],
    *,
    maximum_normal_length: int,
) -> tuple[Anf, ...]:
    """Return overlap equations for a radical-filtered ``GF(2)`` chart.

    Paths longer than ``maximum_normal_length`` vanish.  Reduction uses the
    inverse-length order in which a shortest-length term leads; this is the
    finite standard-basis chart compatible with the radical filtration.
    """

    if maximum_normal_length < 1:
        raise ValueError("maximum_normal_length must be positive")
    checked_tips = tuple(tuple(tip) for tip in tips)
    tails = {tip: [] for tip in checked_tips}
    for variable, (tip, tail) in enumerate(coordinates):
        if tip not in tails:
            raise ValueError("tail coordinate refers to an unknown tip")
        if len(tail) > maximum_normal_length:
            raise ValueError("tail exceeds the maximum normal length")
        if not (
            len(tail) > len(tip)
            or (len(tail) == len(tip) and tuple(tail) < tip)
        ):
            raise ValueError(
                "tail does not follow the radical-filtered order"
            )
        tails[tip].append((tuple(tail), variable))
    equations: set[Anf] = set()
    for left in checked_tips:
        for right in checked_tips:
            for overlap_length in range(
                1,
                min(len(left), len(right)),
            ):
                if left[-overlap_length:] != right[:overlap_length]:
                    continue
                prefix = left[:-overlap_length]
                suffix = right[overlap_length:]
                composition: dict[PathWord, Anf] = {}
                for tail, variable in tails[left]:
                    word = tail + suffix
                    if len(word) <= maximum_normal_length:
                        composition[word] = _anf_add(
                            composition.get(word, frozenset()),
                            _anf_variable(variable),
                        )
                for tail, variable in tails[right]:
                    word = prefix + tail
                    if len(word) <= maximum_normal_length:
                        composition[word] = _anf_add(
                            composition.get(word, frozenset()),
                            _anf_variable(variable),
                        )
                remainder = _reduce_symbolic_radical_filtered(
                    {
                        word: value
                        for word, value in composition.items()
                        if value
                    },
                    checked_tips,
                    tails,
                    maximum_normal_length,
                )
                equations.update(remainder.values())
    equations.discard(frozenset())
    return tuple(sorted(equations, key=_anf_key))

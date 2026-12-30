"""Certify widths 1, 2, and 3 in the rational framed commutator category.

Run with uv run --with python-flint==0.9.0 python verify_trace_generic_ranks.py.
Standard output is JSON. Every reported lower certificate specifies an actual
nonzero minor with word columns and (representation seed, input, output) rows.
The independent upper certificate is an exact matrix rank over Q(c).
"""
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from importlib.metadata import version
import json
import random
from sys import version_info

from flint import fmpz_mat, nmod_mat
from sympy import Matrix, Poly, QQ, diag, eye, factor, ilcm, symbols, zeros
from sympy.polys.matrices import DomainMatrix

PRIME = 1009
SPECIALIZED_C = 17
C = symbols("c")
FUNCTION_FIELD = QQ.frac_field(C)
ARROWS = {
    "X": ("V", "V"),
    "x": ("V", "V"),
    "T": ("V", "V"),
    "u": ("V", "V"),
    "N": ("V", "V"),
    "v": ("W", "V"),
    "l": ("V", "W"),
}
RANKS = {
    1: ((6, 1), (1, 1)),
    2: ((26, 4), (5, 1)),
    3: ((94, 13), (18, 4)),
}


def all_words(width, source, target):
    """Apply letters in string order, so X followed by T is the operator TX."""
    words = []

    def extend(word, current):
        if current == target:
            words.append(word)
        if len(word) == width:
            return
        for letter, (domain, codomain) in ARROWS.items():
            if current == domain:
                extend(word + letter, codomain)

    extend("", source)
    return words


def apply_covector(term):
    """Reduce l X^a T = l X^(a/2) for even a, and l X^(2a) v = l X^a v."""
    exponent, operators, tail = term
    while operators.startswith("T") and exponent % 2 == 0:
        operators = operators[1:]
        exponent //= 2
    if not operators and tail is not None:
        if exponent == 0:
            return tail, C
        while exponent % 2 == 0:
            exponent //= 2
    return (exponent, operators, tail), 1


def affine_expansion(letter, term):
    """Use relations to expand a left generator times an existing term."""
    if letter == "v":
        return [((0, "", term), 1)]
    if letter == "l":
        return [apply_covector(term)]

    exponent, operators, tail = term
    if letter in ("X", "x"):
        shift = 1 if letter == "X" else -1
        return [((exponent + shift, operators, tail), 1)]
    if letter in ("T", "u"):
        operators = "T" + operators if operators or tail is None else ""
        return [((2 * exponent - (letter == "u"), operators, tail), 1)]

    # N X^a = X^a N + a X^a + a signed sum of X^(a-i) v l X^i.
    result = [
        ((exponent, "N" + operators, tail), 1),
        ((exponent, operators, tail), exponent),
    ]
    indices = range(exponent) if exponent >= 0 else range(exponent, 0)
    sign = -1 if exponent > 0 else 1
    for index in indices:
        frame_term, scalar = apply_covector((index, operators, tail))
        result.append(((exponent - index, "", frame_term), sign * scalar))
    return result


def expand_word(word, source):
    result = {(0, "", None) if source == "V" else (): 1}
    for letter in word:
        next_result = defaultdict(int)
        for term, coefficient in result.items():
            for image, scalar in affine_expansion(letter, term):
                next_result[image] += coefficient * scalar
        result = {key: value for key, value in next_result.items() if value}
    return result


def upper_bound(words, source):
    expansions = [expand_word(word, source) for word in words]
    terms = list(dict.fromkeys(term for row in expansions for term in row))
    rows = [
        [FUNCTION_FIELD.convert(row.get(term, 0)) for term in terms]
        for row in expansions
    ]
    matrix = DomainMatrix.from_list(rows, FUNCTION_FIELD)
    return matrix.rank(), len(terms)


class LaurentRepresentation:
    """A family over Q[c], evaluated modulo PRIME at c=SPECIALIZED_C.

    V has basis e_j for j in Z and W has one basis vector.
    X shifts j by one, T doubles it, v(1)=e_0, and l(e_j)=moment(j).
    The commutator determines N recursively from N(e_0).
    """

    def __init__(self, seed):
        random_source = random.Random(seed)
        self.moments = {
            index: random_source.randrange(PRIME)
            for index in range(-501, 502, 2)
        }
        self.moments[0] = SPECIALIZED_C
        self.initial_n = {
            index: random_source.randrange(PRIME)
            for index in (-5, -2, 0, 1, 3, 7)
        }

    def moment(self, index):
        while index and index % 2 == 0:
            index //= 2
        # The formula extends by zero at all unspecified odd integers.
        return self.moments.get(index, 0)

    @lru_cache(maxsize=None)
    def n_action(self, index):
        result = defaultdict(
            int, {index + i: coefficient for i, coefficient in self.initial_n.items()}
        )
        result[index] += index
        indices = range(index) if index >= 0 else range(index, 0)
        sign = -1 if index > 0 else 1
        for i in indices:
            result[index - i] += sign * self.moment(i)
        return self.reduce(result)

    @staticmethod
    def reduce(vector):
        return {i: coefficient % PRIME for i, coefficient in vector.items() if coefficient % PRIME}

    def evaluate(self, word, index):
        vector = {index: 1}
        for letter in word:
            if letter == "l":
                scalar = sum(a * self.moment(i) for i, a in vector.items()) % PRIME
                vector = {0: scalar}
            elif letter == "v":
                continue
            elif letter == "N":
                result = defaultdict(int)
                for i, coefficient in vector.items():
                    for j, value in self.n_action(i).items():
                        result[j] += coefficient * value
                vector = self.reduce(result)
            elif letter in ("X", "x"):
                shift = 1 if letter == "X" else -1
                vector = {i + shift: coefficient for i, coefficient in vector.items()}
            else:
                shift = 0 if letter == "T" else -1
                vector = {2 * i + shift: coefficient for i, coefficient in vector.items()}
        return vector


def pivot_columns(matrix):
    rref, rank = matrix.rref()
    pivots = []
    next_column = 0
    for row in range(rank):
        while not rref[row, next_column]:
            next_column += 1
        pivots.append(next_column)
        next_column += 1
    return pivots


def lower_certificate(words, source):
    rows = []
    descriptors = []
    for seed in range(8):
        module = LaurentRepresentation(seed)
        inputs = (0,) if source == "W" else (-7, -3, -1, 0, 1, 4, 7)
        for index in inputs:
            columns = [module.evaluate(word, index) for word in words]
            for output in sorted({i for column in columns for i in column}):
                rows.append([column.get(output, 0) for column in columns])
                descriptors.append((seed, index, output))

    matrix = nmod_mat(rows, PRIME)
    columns = pivot_columns(matrix)
    restricted = nmod_mat([[row[column] for column in columns] for row in rows], PRIME)
    indices = pivot_columns(restricted.transpose())
    minor = nmod_mat([[rows[i][j] for j in columns] for i in indices], PRIME)
    determinant = int(minor.det())
    if not determinant:
        raise ValueError("The proposed lower-rank certificate is singular.")
    return {
        "rank": len(columns),
        "minor_determinant_mod_1009": determinant,
        "word_columns": [words[j] for j in columns],
        "evaluation_rows": [descriptors[i] for i in indices],
    }



def word_weight(word):
    return word.count("N") + word.count("l")


@lru_cache(maxsize=None)
def bundle_basis(width, source, target):
    """Choose independent words and certify their homogeneous spanning relations."""
    if width < 0:
        return ()
    words = sorted(all_words(width, source, target), key=word_weight)
    if not words:
        return ()
    expansions = [expand_word(word, source) for word in words]
    terms = list(dict.fromkeys(term for row in expansions for term in row))
    columns = [
        [FUNCTION_FIELD.convert(row.get(term, 0)) for row in expansions]
        for term in terms
    ]
    reduced, pivots = DomainMatrix.from_list(columns, FUNCTION_FIELD).rref()
    coordinates = reduced.to_list()
    for i, pivot in enumerate(pivots):
        for j, word in enumerate(words):
            coefficient = coordinates[i][j]
            if coefficient:
                assert coefficient.denom.degree() == 0
                assert coefficient.numer.degree() <= word_weight(word) - word_weight(words[pivot])
    assert len(pivots) == (int(source == target) if width == 0 else
                           RANKS[width]["VW".index(target)]["VW".index(source)])
    return tuple(words[i] for i in pivots)


@lru_cache(maxsize=None)
def projective_sections(source, target):
    i, color_i, twist_i = source
    j, color_j, twist_j = target
    width = i - j
    return tuple(
        (word, exponent) for word in bundle_basis(width, color_j, color_i)
        for exponent in range(width + twist_j - twist_i - word_weight(word) + 1)
    )


@lru_cache(maxsize=None)
def multiply_section(word, color, exponent, section):
    constant, linear = section
    result = defaultdict(int)
    for term, coefficient in expand_word(word, color).items():
        for (power,), value in Poly(coefficient, C).terms():
            degree = power + exponent
            result[term, degree] += int(value) * constant
            result[term, degree + 1] += int(value) * linear
    return {term: value for term, value in result.items() if value}


def flag_hom(source, target):
    upper, lower, source_section = source
    target_upper, target_lower, target_section = target
    upper_maps = projective_sections(upper, target_upper)
    lower_maps = projective_sections(lower, target_lower)
    if not upper_maps or not lower_maps:
        return 0
    rows = [multiply_section(w, target_upper[1], k, source_section) for w, k in upper_maps]
    rows.extend(multiply_section(w, target_lower[1], k, target_section) for w, k in lower_maps)
    terms = list(dict.fromkeys(term for row in rows for term in row))
    rank = fmpz_mat([[row.get(term, 0) for term in terms] for row in rows]).rank()
    return len(rows) - rank


def distinct_flags():
    vertices = [(i, c, h) for i in range(4) for c in "VW" for h in (0, 1)]
    cartan = Matrix([[len(projective_sections(a, b)) for b in vertices] for a in vertices])
    flags = [
        ((i,c,h), (i+1,c,h), (2*i+"VW".index(c)+1, 1))
        for i in range(3) for c in "VW" for h in (0,1)
    ]
    flags.extend(((3,c,1), (3,c,0), (1,0)) for c in "VW")
    identity = eye(len(vertices))
    upper = identity[:, [vertices.index(f[0]) for f in flags]]
    lower = identity[:, [vertices.index(f[1]) for f in flags]]
    hom = Matrix([[flag_hom(f,g) for g in flags] for f in flags])
    degree_zero = hom - upper.T * cartan * lower
    difference = upper - lower
    degree_one = degree_zero - difference.T * cartan * difference
    multiplicities = diag(*[3 if c == "V" else 1 for _, c, _ in vertices])
    recurrence = (identity - cartan * difference * degree_zero.inv() * difference.T) * multiplicities
    dimension = int(sum(cartan))
    v_dimension = int(sum(sum(cartan[i,:]) for i, (_, c, _) in enumerate(vertices) if c == "V"))
    bimodule_dimension = dimension + 2*v_dimension
    determinants = [int(m.det()) for m in (cartan, degree_zero, degree_one, recurrence)]
    assert determinants == [1, 1, 1098, 7203978]
    assert (dimension, v_dimension, bimodule_dimension) == (2548, 2172, 6892)
    splittings = [
        {"width": d, "source": s, "target": t,
         "basis_weights": dict(sorted(Counter(map(word_weight, bundle_basis(d,s,t))).items()))}
        for d in range(4) for s in "VW" for t in "VW"
    ]
    print(json.dumps({
        "field": "Q", "python": ".".join(map(str, version_info[:3])),
        "sympy": version("sympy"), "python_flint": version("python-flint"),
        "bundle_splittings": splittings, "cartan": cartan.tolist(),
        "roots": [-1,-2,-3,-4,-5,-6], "flag_hom": hom.tolist(),
        "degree_one_flag_hom": degree_one.tolist(), "determinants": determinants,
        "B_dimension": dimension, "V_row_dimension": v_dimension,
        "FB_dimension": bimodule_dimension, "species_dimension": 3*dimension+bimodule_dimension,
    }, indent=2, default=int))


Vertex = tuple[int, str, int]
VERTICES = [(i, c, h) for i in range(4) for c in "VW" for h in (0, 1)]
INDEX = {vertex: index for index, vertex in enumerate(VERTICES)}
@lru_cache(maxsize=None)
def expanded_section_word(word, color):
    return {(term, power[0]): int(value)
            for term, coefficient in expand_word(word, color).items()
            for power, value in Poly(coefficient, C).terms()}


@dataclass(frozen=True)
class Entry:
    lower_index: int
    upper_index: int
    word: str


@dataclass(frozen=True)
class Flag:
    name: str
    upper: tuple[Vertex, ...]
    lower: tuple[Vertex, ...]
    entries: tuple[Entry, ...]


def ordinary_transport(layer):
    return Flag(f"B{layer}", ((layer, "V", 0),), ((layer + 1, "V", 1),),
                (Entry(0, 0, ""),))


def triangular_transport(layer):
    return Flag(f"D{layer}", ((layer, "V", 0), (layer, "W", 0)),
                ((layer + 1, "V", 1), (layer + 1, "W", 1)),
                (Entry(0, 0, ""), Entry(0, 1, "v"), Entry(1, 1, "")))


def derivative_transport(layer, lower_zero=False, top=False):
    h = 0 if lower_zero else 1
    name_suffix = "low" if lower_zero else "top" if top else ""
    return Flag(f"H{layer}{name_suffix}",
                ((layer, "V", h), (layer, "W", 1 if top else 0)),
                ((layer + 1, "V", h), (layer + 1, "W", h)),
                (Entry(0, 0, "N"), Entry(0, 1, "v"), Entry(1, 0, "l")))


@lru_cache(maxsize=None)
def square_dimension(source, target):
    """Kernel dimension of (a,b) -> a f - g b on projective endpoint Hom.

    All calculations use exact global sections, expressed on s0=1. Each
    coefficient has source word w and power c^k of the base coordinate.
    String letters are applied in their displayed order.
    """
    rows = []
    for i, u in enumerate(source.upper):
        for j, upper_target in enumerate(target.upper):
            for word, exponent in projective_sections(u, upper_target):
                row = defaultdict(int)
                for entry in source.entries:
                    if entry.upper_index != i:
                        continue
                    composed = word + entry.word
                    for (term, degree), scalar in expanded_section_word(composed, upper_target[1]).items():
                        row[entry.lower_index, j, term, degree + exponent] += scalar
                rows.append(row)
    for i, lower in enumerate(source.lower):
        for j, lower_target in enumerate(target.lower):
            for word, exponent in projective_sections(lower, lower_target):
                row = defaultdict(int)
                for entry in target.entries:
                    if entry.lower_index != j:
                        continue
                    composed = entry.word + word
                    incoming_color = target.upper[entry.upper_index][1]
                    for (term, degree), scalar in expanded_section_word(composed, incoming_color).items():
                        row[i, entry.upper_index, term, degree + exponent] -= scalar
                rows.append(row)
    terms = list(dict.fromkeys(term for row in rows for term in row if row[term]))
    if not terms:
        return len(rows)
    matrix = fmpz_mat([[row.get(term, 0) for term in terms] for row in rows])
    return len(rows) - matrix.rank()


def integer_rows(matrix):
    return [[int(x) for x in row] for row in matrix.tolist()]


def mixed_flag_certificate(flags, cartan, multiplicity, eta):
    upper = zeros(len(VERTICES), len(flags))
    lower = upper.copy()
    for j, flag in enumerate(flags):
        for vertex in flag.upper:
            upper[INDEX[vertex], j] += 1
        for vertex in flag.lower:
            lower[INDEX[vertex], j] += 1
    squares = Matrix([[square_dimension(f, g) for g in flags] for f in flags])
    differences = upper - lower
    degree_zero = squares - upper.T * cartan * lower
    degree_one = degree_zero - differences.T * cartan * differences
    assert degree_zero.det() == 1
    recurrence = ((eye(len(VERTICES)) - cartan * differences * degree_zero.inv()
                   * differences.T) * multiplicity)
    primitive = eta * multiplicity
    second = recurrence ** 2
    result = {
        "names": [f.name for f in flags],
        "L": integer_rows(degree_zero),
        "Lprime": integer_rows(degree_one),
        "ranks_of_S_powers_0_to_3": [(recurrence ** n).rank() for n in range(4)],
        "rank_after_adjoining_etaR_to_S_squared": second.col_join(primitive).rank(),
        "first_coordinate_etaR_S_squared": int((primitive * second)[0]),
        "characteristic_polynomial": str(factor(recurrence.charpoly().as_expr())),
    }
    for vector in second.nullspace():
        if (primitive * vector)[0]:
            denominator = ilcm(*[x.q for x in vector])
            witness = denominator * vector
            assert second * witness == zeros(len(VERTICES), 1)
            result["w"] = [int(x) for x in witness]
            result["S_w"] = [int(x) for x in recurrence * witness]
            result["etaR_w"] = int((primitive * witness)[0])
            break
    return result


def mixed_flags():
    cartan = Matrix([[len(projective_sections(i, j)) for j in VERTICES] for i in VERTICES])
    multiplicity = diag(*[3 if c == "V" else 1 for _, c, _ in VERTICES])
    orbit = Matrix([[2 if c == "V" else 1 for _, c, _ in VERTICES]])
    eta = orbit * cartan.inv()
    first_four = [flag for i in (0, 1) for flag in
                  (ordinary_transport(i), triangular_transport(i))]
    first_five = first_four + [derivative_transport(1)]
    terminal = first_five + [derivative_transport(2), derivative_transport(2, True)]
    all_layers = terminal + [derivative_transport(0, top=True)]
    tested_vertices = {v for flag in all_layers for v in (*flag.upper, *flag.lower)}
    assert tested_vertices == set(VERTICES)
    reports = [mixed_flag_certificate(packet, cartan, multiplicity, eta)
               for packet in (first_four, first_five, terminal, all_layers)]
    assert reports[0]["ranks_of_S_powers_0_to_3"] == [16, 14, 14, 14]
    assert reports[0]["rank_after_adjoining_etaR_to_S_squared"] == 14
    for report in reports[1:]:
        assert report["ranks_of_S_powers_0_to_3"] == [16, 15, 14, 14]
        assert report["rank_after_adjoining_etaR_to_S_squared"] == 15
        assert report["etaR_w"] and report["first_coordinate_etaR_S_squared"]
    print(json.dumps({"vertex_order": VERTICES, "packets": reports}, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--distinct-flags", action="store_true",
                        help="Compute the word-bundle splittings and the fourteen flag matrices.")
    parser.add_argument("--mixed-flags", action="store_true",
                        help="Compute the four derivative and frame flag configurations.")
    args = parser.parse_args()
    if args.mixed_flags:
        mixed_flags()
        return
    if args.distinct_flags:
        distinct_flags()
        return
    report = {
        "python": ".".join(map(str, version_info[:3])),
        "sympy": version("sympy"),
        "python_flint": version("python-flint"),
        "lower_prime": PRIME,
        "lower_c": SPECIALIZED_C,
        "matrix_convention": "target rows and source columns, both in order V,W",
        "letter_convention": "x=X^-1, u=X^-1 T, l=ell; string letters act in displayed order",
        "bounds": [],
    }
    for width in (1, 2, 3):
        for target_index, target in enumerate(("V", "W")):
            for source_index, source in enumerate(("V", "W")):
                words = all_words(width, source, target)
                upper, term_count = upper_bound(words, source)
                certificate = lower_certificate(words, source)
                if upper != certificate["rank"] or upper != RANKS[width][target_index][source_index]:
                    raise ValueError(f"Rank gap for degree {width}, {source} to {target}.")
                report["bounds"].append({
                    "width": width, "source": source, "target": target,
                    "word_count": len(words), "formal_term_count": term_count,
                    "rank_upper_Q(c)": upper, **certificate,
                })

    gamma = [(2, 1)]
    for degree in (1, 2, 3):
        previous = [
            sum(gamma[degree - s][row] * RANKS[s][row][column]
                for s in range(1, degree + 1) for row in range(2))
            for column in range(2)
        ]
        gamma.append((2 - previous[0], 1 - previous[1]))
    if gamma != [(2, 1), (-11, -2), (13, 5), (9, -1)]:
        raise ValueError(f"Unexpected inverse-Cartan row: {gamma}")
    report["gamma_terminal_first"] = gamma
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

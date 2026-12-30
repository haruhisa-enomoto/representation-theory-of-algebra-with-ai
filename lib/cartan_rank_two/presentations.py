"""Rank-two seed loading and QPA presentation construction.

Paths are written left to right.  The first ``p`` arrow names go from vertex
0 to vertex 1 and the next ``q`` names go from vertex 1 to vertex 0.  Cartan
matrices returned here use the repository convention: rows are targets and
columns are projective sources.  QPA's row-projective matrix is transposed at
the boundary.
"""

from __future__ import annotations

import json
import string
from dataclasses import dataclass, field as dataclass_field
from pathlib import Path
from types import MappingProxyType
from typing import Any, Callable, Iterable, Mapping, Sequence

import qpa


MONOMIAL_SEED_FRONTIER_SCHEMA = (
    "cartan-two-point-monomial-seed-frontier-gf2-v1"
)
MONOMIAL_SEED_FRONTIER_METADATA = {
    "field": "GF(2)",
    "module_side": "right",
    "path_order": "length, then left lexicographic",
    "path_product_convention": "left to right",
}
CartanMatrix = tuple[tuple[int, int], tuple[int, int]]


def _cartan_matrix(value: Sequence[Sequence[int]]) -> CartanMatrix:
    if len(value) != 2 or any(len(row) != 2 for row in value):
        raise ValueError("a rank-two Cartan matrix must be 2 by 2")
    return (
        (int(value[0][0]), int(value[0][1])),
        (int(value[1][0]), int(value[1][1])),
    )


def arrow_names(forward_count: int, backward_count: int) -> tuple[str, ...]:
    """Return stable arrow names, with forward arrows listed first."""

    if forward_count <= 0 or backward_count <= 0:
        raise ValueError("both arrow counts must be positive")
    arrow_count = forward_count + backward_count
    if arrow_count > len(string.ascii_lowercase):
        raise ValueError("the stable one-letter arrow namespace is exhausted")
    return tuple(string.ascii_lowercase[:arrow_count])


def _arrow_endpoints(
    forward_count: int,
    backward_count: int,
    names: Sequence[str] | None = None,
) -> dict[str, tuple[int, int]]:
    names = tuple(names or arrow_names(forward_count, backward_count))
    if len(names) != forward_count + backward_count or len(set(names)) != len(names):
        raise ValueError("arrow names must be distinct and match the arrow counts")
    return {
        name: ((0, 1) if index < forward_count else (1, 0))
        for index, name in enumerate(names)
    }


def _path_parts(path: str) -> tuple[str, ...]:
    parts = tuple(path.split("*"))
    if not parts or any(not part for part in parts):
        raise ValueError(f"invalid path string: {path!r}")
    return parts


def path_length(path: str) -> int:
    """Return the number of arrows in a nontrivial path string."""

    return len(_path_parts(path))


def path_endpoints(
    path: str,
    forward_count: int,
    backward_count: int,
    names: Sequence[str] | None = None,
) -> tuple[int, int]:
    """Validate a left-to-right path and return ``(source, target)``."""

    endpoints = _arrow_endpoints(forward_count, backward_count, names)
    parts = _path_parts(path)
    try:
        arrow_endpoints = tuple(endpoints[part] for part in parts)
    except KeyError as error:
        raise ValueError(f"unknown arrow {error.args[0]!r} in path {path!r}") from error
    for left, right in zip(arrow_endpoints, arrow_endpoints[1:]):
        if left[1] != right[0]:
            raise ValueError(f"noncomposable path: {path!r}")
    return arrow_endpoints[0][0], arrow_endpoints[-1][1]


def _path_element(generators: Mapping[str, Any], path: str):
    parts = _path_parts(path)
    try:
        answer = generators[parts[0]]
        for arrow in parts[1:]:
            answer = answer * generators[arrow]
    except KeyError as error:
        raise ValueError(f"unknown arrow {error.args[0]!r} in path {path!r}") from error
    return answer


@dataclass(frozen=True)
class TailCoordinate:
    tip: str
    tail: str


@dataclass(frozen=True)
class RankTwoSeed:
    """Typed view of one combinatorial seed from the maintained frontier."""

    source_index: int
    forward_arrow_count: int
    backward_arrow_count: int
    coordinate_count: int
    minimal_tips: tuple[str, ...]
    tail_coordinates: tuple[TailCoordinate, ...]
    normal_signature: tuple[str, ...]
    cartan_matrix: CartanMatrix | None = None
    dimension: int | None = None
    loewy_length: int | None = None
    record: Mapping[str, Any] = dataclass_field(
        default_factory=dict,
        repr=False,
        compare=False,
    )

    @property
    def arrow_pair(self) -> tuple[int, int]:
        return self.forward_arrow_count, self.backward_arrow_count

    @property
    def names(self) -> tuple[str, ...]:
        return arrow_names(self.forward_arrow_count, self.backward_arrow_count)

    @classmethod
    def from_record(cls, source_index: int, record: Mapping[str, Any]) -> RankTwoSeed:
        forward = int(record["forward_arrow_count"])
        backward = int(record["backward_arrow_count"])
        names = arrow_names(forward, backward)
        tips = tuple(str(value) for value in record["minimal_tips"])
        if len(tips) != len(set(tips)):
            raise ValueError("minimal tips must be distinct")
        coordinates = tuple(
            TailCoordinate(str(row["tip"]), str(row["tail"]))
            for row in record["tail_coordinates"]
        )
        if len(coordinates) != len(set(coordinates)):
            raise ValueError("tail coordinates must be distinct")
        coordinate_count = int(record["coordinate_count"])
        if coordinate_count != len(coordinates):
            raise ValueError("coordinate_count does not match tail_coordinates")
        for path in (*tips, *(row.tip for row in coordinates), *(row.tail for row in coordinates)):
            path_endpoints(path, forward, backward, names)
        for coordinate in coordinates:
            if coordinate.tip not in tips:
                raise ValueError("a tail coordinate refers to an unknown tip")
            if path_endpoints(coordinate.tip, forward, backward, names) != path_endpoints(
                coordinate.tail, forward, backward, names
            ):
                raise ValueError("a tip and tail must have the same endpoints")
        normal = tuple(str(value) for value in record.get("normal_signature", ()))
        if len(normal) != len(set(normal)):
            raise ValueError("normal paths must be distinct")
        if set(tips) & set(normal):
            raise ValueError("a minimal tip cannot also be a normal path")
        for path in normal:
            path_endpoints(path, forward, backward, names)
        allowed_tails = {*names, *normal}
        arrow_order = {name: index for index, name in enumerate(names)}
        for coordinate in coordinates:
            if coordinate.tail not in allowed_tails:
                raise ValueError("a coordinate tail must be a recorded normal path")
            tip_key = (
                path_length(coordinate.tip),
                tuple(arrow_order[name] for name in _path_parts(coordinate.tip)),
            )
            tail_key = (
                path_length(coordinate.tail),
                tuple(arrow_order[name] for name in _path_parts(coordinate.tail)),
            )
            if tail_key >= tip_key:
                raise ValueError("a coordinate tail must precede its tip")
        cartan = (
            _cartan_matrix(record["cartan_matrix"])
            if record.get("cartan_matrix") is not None
            else None
        )
        dimension = (
            int(record["dimension"]) if record.get("dimension") is not None else None
        )
        if cartan is not None and dimension is not None:
            if sum(sum(row) for row in cartan) != dimension:
                raise ValueError("Cartan entries do not sum to the recorded dimension")
        expected_dimension = 2 + len(names) + len(normal)
        if dimension is not None and dimension != expected_dimension:
            raise ValueError("dimension does not match the recorded normal paths")
        return cls(
            source_index=source_index,
            forward_arrow_count=forward,
            backward_arrow_count=backward,
            coordinate_count=coordinate_count,
            minimal_tips=tips,
            tail_coordinates=coordinates,
            normal_signature=normal,
            cartan_matrix=cartan,
            dimension=dimension,
            loewy_length=(
                int(record["loewy_length"])
                if record.get("loewy_length") is not None
                else None
            ),
            record=MappingProxyType(dict(record)),
        )


@dataclass(frozen=True)
class RankTwoSeedFrontier:
    schema: str
    field: str
    module_side: str
    path_order: str
    path_product_convention: str
    seeds: tuple[RankTwoSeed, ...]


def load_seed_frontier(path: str | Path) -> RankTwoSeedFrontier:
    """Load and validate the maintained combinatorial seed frontier."""

    source = json.loads(Path(path).read_text())
    if source.get("schema") != MONOMIAL_SEED_FRONTIER_SCHEMA:
        raise ValueError("unexpected rank-two seed-frontier schema")
    for field, expected in MONOMIAL_SEED_FRONTIER_METADATA.items():
        if source.get(field) != expected:
            raise ValueError(f"unexpected rank-two seed-frontier {field}")
    seeds = tuple(
        RankTwoSeed.from_record(index, record)
        for index, record in enumerate(source["seed_orbits"])
    )
    return RankTwoSeedFrontier(
        schema=source["schema"],
        field=str(source["field"]),
        module_side=str(source["module_side"]),
        path_order=str(source["path_order"]),
        path_product_convention=str(source["path_product_convention"]),
        seeds=seeds,
    )


def select_seeds(
    seeds: Iterable[RankTwoSeed],
    *,
    arrow_pair: tuple[int, int] | None = None,
    dimension: int | None = None,
    cartan_matrix: Sequence[Sequence[int]] | None = None,
    coordinate_count: int | None = None,
    predicate: Callable[[RankTwoSeed], bool] | None = None,
) -> tuple[RankTwoSeed, ...]:
    """Select seeds by common exact frontier fields."""

    cartan = _cartan_matrix(cartan_matrix) if cartan_matrix is not None else None
    return tuple(
        seed
        for seed in seeds
        if (arrow_pair is None or seed.arrow_pair == arrow_pair)
        and (dimension is None or seed.dimension == dimension)
        and (cartan is None or seed.cartan_matrix == cartan)
        and (coordinate_count is None or seed.coordinate_count == coordinate_count)
        and (predicate is None or predicate(seed))
    )


@dataclass(frozen=True)
class BuiltRankTwoPresentation:
    seed: RankTwoSeed
    coefficients: tuple[int, ...]
    prime: int
    names: tuple[str, ...]
    parent: qpa.PathAlgebra
    quotient: qpa.QuotientAlgebra

    def quiver_algebra(self) -> qpa.QuiverAlgebra:
        if not self.quotient.is_admissible:
            raise ValueError("an inadmissible quotient has no quiver-algebra boundary")
        return qpa.QuiverAlgebra.from_quotient_algebra(self.quotient)


def build_coefficient_quotient(
    seed: RankTwoSeed,
    coefficients: Sequence[int],
    *,
    prime: int = 2,
) -> BuiltRankTwoPresentation:
    """Build the seed deformation over a prime field through QPA."""

    values = tuple(int(value) for value in coefficients)
    if len(values) != seed.coordinate_count:
        raise ValueError("coefficient count does not match the seed")
    if any(value < 0 or value >= prime for value in values):
        raise ValueError("coefficients must be canonical prime-field representatives")
    names = seed.names
    arrows = tuple(
        ("v0", "v1", names[index])
        for index in range(seed.forward_arrow_count)
    ) + tuple(
        ("v1", "v0", names[seed.forward_arrow_count + index])
        for index in range(seed.backward_arrow_count)
    )
    qpa_field = qpa.Field.prime(prime)
    parent = qpa.PathAlgebra(qpa_field, qpa.Quiver(["v0", "v1"], arrows))
    generators = {name: parent.generator(name) for name in names}
    active_tails: dict[str, list[tuple[int, str]]] = {
        tip: [] for tip in seed.minimal_tips
    }
    for coefficient, coordinate in zip(values, seed.tail_coordinates, strict=True):
        if coefficient:
            active_tails[coordinate.tip].append((coefficient, coordinate.tail))
    relations = []
    for tip in seed.minimal_tips:
        relation = _path_element(generators, tip)
        for coefficient, tail in active_tails[tip]:
            tail_element = _path_element(generators, tail)
            relation = relation + tail_element.scale_left(
                qpa_field.element(coefficient)
            )
        relations.append(relation)
    return BuiltRankTwoPresentation(
        seed=seed,
        coefficients=values,
        prime=prime,
        names=names,
        parent=parent,
        quotient=parent.quotient(relations),
    )


def cartan_from_nontips(
    nontips: Iterable[str],
    forward_count: int,
    backward_count: int,
    names: Sequence[str] | None = None,
) -> CartanMatrix:
    """Compute Cartan rows-targets/columns-sources from normal paths."""

    names = tuple(names or arrow_names(forward_count, backward_count))
    matrix = [[0, 0], [0, 0]]
    for path in nontips:
        if path == "v0":
            source = target = 0
        elif path == "v1":
            source = target = 1
        else:
            source, target = path_endpoints(
                path, forward_count, backward_count, names
            )
        matrix[target][source] += 1
    return _cartan_matrix(matrix)


def cartan_determinant(cartan: Sequence[Sequence[int]]) -> int:
    matrix = _cartan_matrix(cartan)
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


@dataclass(frozen=True)
class ReducedRankTwoPresentation:
    relation_strings: tuple[str, ...]
    tips: frozenset[str]
    nontips: frozenset[str]
    nominally_inhomogeneous: bool
    actually_inhomogeneous: bool
    fixed_tip: bool
    admissible: bool
    dimension: int
    cartan_matrix: CartanMatrix
    cartan_determinant: int
    loewy_length: int | None


def reduce_presentation(
    built: BuiltRankTwoPresentation,
) -> ReducedRankTwoPresentation:
    """Return the QPA-reduced presentation and repository-convention invariants."""

    reduced = built.quotient.groebner_basis.completely_reduced_basis()
    basis = reduced.as_list
    relation_strings = tuple(str(relation) for relation in basis)
    tips = frozenset(
        str(built.parent.tip_monomial_and_coefficient_of_vector([relation])[1])
        for relation in basis
    )
    nontips = frozenset(str(value) for value in reduced.nontips())
    actual_inhomogeneous = any(
        len({int(path.length) for path, _coefficient in relation.terms}) > 1
        for relation in basis
    )
    nominal_inhomogeneous = any(
        coefficient
        and path_length(coordinate.tip) != path_length(coordinate.tail)
        for coefficient, coordinate in zip(
            built.coefficients, built.seed.tail_coordinates, strict=True
        )
    )
    expected_nontips = frozenset(
        {"v0", "v1", *built.names, *built.seed.normal_signature}
    )
    dimension_value = built.quotient.dimension()
    if dimension_value is None:
        raise ValueError("QPA did not certify a finite-dimensional quotient")
    dimension = int(dimension_value)
    if dimension != len(nontips):
        raise RuntimeError("QPA dimension and nontip count disagree")
    cartan = cartan_from_nontips(
        nontips,
        built.seed.forward_arrow_count,
        built.seed.backward_arrow_count,
        built.names,
    )
    admissible = bool(built.quotient.is_admissible)
    loewy_length = None
    if admissible:
        qpa_cartan = built.quiver_algebra().cartan_matrix()
        if qpa_cartan is None:
            raise RuntimeError("QPA returned no Cartan matrix")
        qpa_in_repository_convention = _cartan_matrix(
            tuple(zip(*qpa_cartan, strict=True))
        )
        if qpa_in_repository_convention != cartan:
            raise RuntimeError("QPA and nontip Cartan matrices disagree")
        loewy_length = int(built.quotient.loewy_length)
    return ReducedRankTwoPresentation(
        relation_strings=relation_strings,
        tips=tips,
        nontips=nontips,
        nominally_inhomogeneous=nominal_inhomogeneous,
        actually_inhomogeneous=actual_inhomogeneous,
        fixed_tip=(
            tips == frozenset(built.seed.minimal_tips)
            and nontips == expected_nontips
        ),
        admissible=admissible,
        dimension=dimension,
        cartan_matrix=cartan,
        cartan_determinant=cartan_determinant(cartan),
        loewy_length=loewy_length,
    )

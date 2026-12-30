"""Exact GF(2) counts of brick-chain filtrations for small QPA modules.

This is a disposable discovery probe.  It counts actual submodule chains, not
only isomorphism classes, using QPA's complete finite-field submodule census.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from itertools import product
from math import factorial
import argparse

import qpa


@dataclass
class Counter:
    """Memoized brick-chain counter for modules over one QPA algebra."""

    prime: int = 2
    representatives: list[qpa.MatrixModule] = field(default_factory=list)
    homogeneous_cache: dict[int, int | None] = field(default_factory=dict)
    filtrations_cache: dict[int, dict[tuple[int, ...], int]] = field(
        default_factory=dict
    )
    submodules_cache: dict[int, list[qpa.ModuleHomomorphism]] = field(
        default_factory=dict
    )
    brick_cache: dict[int, bool] = field(default_factory=dict)

    def intern(self, module: qpa.MatrixModule) -> int:
        for index, representative in enumerate(self.representatives):
            if module.dimension_vector != representative.dimension_vector:
                continue
            if module.isomorphic_to(representative):
                return index
        self.representatives.append(module)
        return len(self.representatives) - 1

    def submodules(self, module_id: int) -> list[qpa.ModuleHomomorphism]:
        if module_id not in self.submodules_cache:
            module = self.representatives[module_id]
            self.submodules_cache[module_id] = module.all_submodules().flattened
        return self.submodules_cache[module_id]

    def is_brick(self, module_id: int) -> bool:
        if module_id in self.brick_cache:
            return self.brick_cache[module_id]
        module = self.representatives[module_id]
        if module.is_zero:
            self.brick_cache[module_id] = False
            return False
        basis = module.hom_basis_to(module)
        assert basis is not None and basis
        # A finite endomorphism ring is a division ring precisely when all its
        # nonzero elements are units.  The search families use prime fields.
        result = True
        coefficient_field = qpa.Field.prime(self.prime)
        for coefficients in product(range(self.prime), repeat=len(basis)):
            if not any(coefficients):
                continue
            endomorphism = module.zero_map_to(module)
            for coefficient, generator in zip(coefficients, basis, strict=True):
                if coefficient:
                    endomorphism = endomorphism.add(
                        generator.scale(coefficient_field.element(coefficient))
                    )
            if not endomorphism.is_isomorphism:
                result = False
                break
        self.brick_cache[module_id] = result
        return result

    def homogeneous_type(self, module_id: int) -> int | None:
        """Return the unique brick type if the module is homogeneous."""

        if module_id in self.homogeneous_cache:
            return self.homogeneous_cache[module_id]
        module = self.representatives[module_id]
        if module.is_zero:
            self.homogeneous_cache[module_id] = None
            return None
        if self.is_brick(module_id):
            self.homogeneous_cache[module_id] = module_id
            return module_id

        self.homogeneous_cache[module_id] = None  # break recursive re-entry
        for inclusion in self.submodules(module_id):
            submodule = inclusion.source
            if submodule.is_zero or submodule.dimension == module.dimension:
                continue
            quotient = inclusion.cokernel()
            submodule_id = self.intern(submodule)
            quotient_id = self.intern(quotient)
            left_type = self.homogeneous_type(submodule_id)
            if left_type is None:
                continue
            right_type = self.homogeneous_type(quotient_id)
            if right_type is None:
                continue
            if self.representatives[left_type].isomorphic_to(
                self.representatives[right_type]
            ):
                self.homogeneous_cache[module_id] = left_type
                return left_type
        return None

    def filtration_types(self, module_id: int) -> dict[tuple[int, ...], int]:
        """Count brick-chain filtrations, grouped by ordered brick type."""

        if module_id in self.filtrations_cache:
            return self.filtrations_cache[module_id]
        module = self.representatives[module_id]
        result: dict[tuple[int, ...], int] = defaultdict(int)
        homogeneous_type = self.homogeneous_type(module_id)
        if homogeneous_type is not None:
            result[(homogeneous_type,)] += 1

        # Cache before descending: every recursive module has smaller length,
        # but this also makes accidental re-entry fail harmlessly.
        self.filtrations_cache[module_id] = result
        for inclusion in self.submodules(module_id):
            submodule = inclusion.source
            if submodule.is_zero or submodule.dimension == module.dimension:
                continue
            quotient_id = self.intern(inclusion.cokernel())
            final_type = self.homogeneous_type(quotient_id)
            if final_type is None:
                continue
            final_brick = self.representatives[final_type]
            submodule_id = self.intern(submodule)
            for prefix, count in self.filtration_types(submodule_id).items():
                if all(
                    self.representatives[brick].hom_basis_to(final_brick) == []
                    for brick in prefix
                ):
                    result[prefix + (final_type,)] += count
        return result

    def count(self, module: qpa.MatrixModule) -> dict[str, int]:
        module_id = self.intern(module)
        by_type = self.filtration_types(module_id)
        count = sum(by_type.values())
        return {
            "length": module.dimension,
            "count": count,
            "factorial": factorial(module.dimension),
            "type_count": len(by_type),
            "first_type_count": len({types[0] for types in by_type}),
            "last_type_count": len({types[-1] for types in by_type}),
            "module_iso_classes_seen": len(self.representatives),
        }

    def endpoint_length_profile(self, module: qpa.MatrixModule) -> dict[str, list[int]]:
        module_id = self.intern(module)
        types = self.filtration_types(module_id)
        return {
            "first_type_lengths": sorted(
                self.representatives[brick].dimension
                for brick in {sequence[0] for sequence in types}
            ),
            "last_type_lengths": sorted(
                self.representatives[brick].dimension
                for brick in {sequence[-1] for sequence in types}
            ),
        }

    def foundation_profile(self, module: qpa.MatrixModule) -> dict[str, object]:
        module_id = self.intern(module)
        types = self.filtration_types(module_id)
        first_bricks = {sequence[0] for sequence in types}
        torsion_lengths: list[int] = []
        for brick_id in first_bricks:
            brick = self.representatives[brick_id]
            candidates: list[int] = []
            if self.homogeneous_type(module_id) is not None and brick.isomorphic_to(
                self.representatives[self.homogeneous_type(module_id)]
            ):
                candidates.append(module.dimension)
            for inclusion in self.submodules(module_id):
                submodule = inclusion.source
                if submodule.is_zero or submodule.dimension == module.dimension:
                    continue
                submodule_id = self.intern(submodule)
                homogeneous_type = self.homogeneous_type(submodule_id)
                if homogeneous_type is None or not brick.isomorphic_to(
                    self.representatives[homogeneous_type]
                ):
                    continue
                quotient = inclusion.cokernel()
                if brick.hom_basis_to(quotient) == []:
                    candidates.append(submodule.dimension)
            if not candidates:
                raise RuntimeError("foundation brick without homogeneous torsion part")
            torsion_lengths.append(max(candidates))
        weighted_sum = sum(
            factorial(module.dimension - length) for length in torsion_lengths
        )
        return {
            "foundation_torsion_lengths": sorted(torsion_lengths),
            "foundation_weight": weighted_sum,
        }


def smoke_examples() -> None:
    field = qpa.Field.prime(2)

    discrete = qpa.PathAlgebra(field, qpa.Quiver(["1", "2", "3"], []))
    semisimple = qpa.MatrixModule.direct_sum(discrete.simple_modules())
    assert semisimple is not None
    print({"example": "three_distinct_simples", **Counter().count(semisimple)})

    line = qpa.PathAlgebra(
        field,
        qpa.Quiver(["1", "2", "3"], [("1", "2", "a"), ("2", "3", "b")]),
    )
    for index, projective in enumerate(line.indecomposable_projectives()):
        print({"example": f"A3_projective_{index}", **Counter().count(projective)})


def search_algebra(
    wrapper: qpa.QuiverAlgebra,
    family: str,
    length_bound: int,
    inspect_index: int | None = None,
    prime: int = 2,
) -> None:
    modules = wrapper.all_modules_of_length_at_most(length_bound)
    best_by_length: dict[int, dict[str, int]] = {}
    for index, module in enumerate(modules):
        if module.is_zero:
            continue
        counter = Counter(prime=prime)
        outcome = counter.count(module)
        foundation = counter.foundation_profile(module)
        outcome.update(foundation)
        if foundation["foundation_weight"] > outcome["factorial"]:
            print(
                {
                    "foundation_weight_counterexample": family,
                    "module_index": index,
                    "dimension_vector": module.dimension_vector,
                    **outcome,
                },
                flush=True,
            )
        if inspect_index == index:
            print(
                {
                    "inspection": family,
                    "module_index": index,
                    "dimension_vector": module.dimension_vector,
                    **outcome,
                    **counter.endpoint_length_profile(module),
                },
                flush=True,
            )
        length = outcome["length"]
        previous = best_by_length.get(length)
        if previous is None or outcome["count"] > previous["count"]:
            best_by_length[length] = {"module_index": index, **outcome}
        if outcome["count"] > outcome["factorial"]:
            print(
                {
                    "counterexample": True,
                    "family": family,
                    "module_index": index,
                    "dimension_vector": module.dimension_vector,
                    **outcome,
                },
                flush=True,
            )
            return
    print(
        {
            "family": family,
            "module_count": len(modules),
            "best_by_length": best_by_length,
        },
        flush=True,
    )


def search_line_quiver(vertices: int, length_bound: int, prime: int = 2) -> None:
    field = qpa.Field.prime(prime)
    names = [str(index) for index in range(1, vertices + 1)]
    arrows = [
        (str(index), str(index + 1), f"a{index}")
        for index in range(1, vertices)
    ]
    algebra = qpa.PathAlgebra(field, qpa.Quiver(names, arrows))
    search_algebra(
        qpa.QuiverAlgebra.from_path_algebra(algebra),
        f"A{vertices}-GF({prime})",
        length_bound,
        prime=prime,
    )


def search_d4(
    length_bound: int, inspect_index: int | None = None, prime: int = 2
) -> None:
    algebra = qpa.PathAlgebra(
        qpa.Field.prime(prime),
        qpa.Quiver(
            ["0", "1", "2", "3"],
            [("0", "1", "a"), ("0", "2", "b"), ("0", "3", "c")],
        ),
    )
    search_algebra(
        qpa.QuiverAlgebra.from_path_algebra(algebra),
        f"D4-GF({prime})",
        length_bound,
        inspect_index,
        prime,
    )


def relation_path(
    parent: qpa.PathAlgebra, rank: int, start: int, length: int
):
    result = parent.generator(f"a{start}")
    for offset in range(1, length):
        result = result * parent.generator(f"a{(start + offset) % rank}")
    return result


def search_cyclic_nakayama(
    kupisch: tuple[int, ...], length_bound: int, prime: int = 2
) -> None:
    rank = len(kupisch)
    vertices = [f"v{index}" for index in range(rank)]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(prime),
        qpa.Quiver(
            vertices,
            [
                (vertices[index], vertices[(index + 1) % rank], f"a{index}")
                for index in range(rank)
            ],
        ),
    )
    quotient = parent.quotient(
        [
            relation_path(parent, rank, start, length)
            for start, length in enumerate(kupisch)
        ]
    )
    search_algebra(
        qpa.QuiverAlgebra.from_quotient_algebra(quotient),
        f"Nakayama{kupisch}-GF({prime})",
        length_bound,
        prime=prime,
    )


def probe_multiarrow(arrows: int, prime: int) -> None:
    algebra = qpa.PathAlgebra(
        qpa.Field.prime(prime),
        qpa.Quiver(
            ["0", "1"],
            [("0", "1", f"a{index}") for index in range(arrows)],
        ),
    )
    modules = [
        (f"P{index}", module)
        for index, module in enumerate(algebra.indecomposable_projectives())
    ]
    modules.extend(
        (f"I{index}", module)
        for index, module in enumerate(algebra.indecomposable_injectives())
    )
    for name, module in modules:
        counter = Counter(prime=prime)
        print(
            {
                "family": f"{arrows}-Kronecker-GF({prime})",
                "module": name,
                "dimension_vector": module.dimension_vector,
                **counter.count(module),
                **counter.endpoint_length_profile(module),
                **counter.foundation_profile(module),
            },
            flush=True,
        )


def search_multiarrow_all(arrows: int, prime: int, length_bound: int) -> None:
    algebra = qpa.PathAlgebra(
        qpa.Field.prime(prime),
        qpa.Quiver(
            ["0", "1"],
            [("0", "1", f"a{index}") for index in range(arrows)],
        ),
    )
    search_algebra(
        qpa.QuiverAlgebra.from_path_algebra(algebra),
        f"{arrows}-Kronecker-GF({prime})",
        length_bound,
        prime=prime,
    )


def search_multiarrow_matrices(
    arrows: int, dimensions: tuple[int, int], prime: int, limit: int | None
) -> None:
    names = [f"a{index}" for index in range(arrows)]
    algebra = qpa.PathAlgebra(
        qpa.Field.prime(prime),
        qpa.Quiver(["0", "1"], [("0", "1", name) for name in names]),
    )
    rows, columns = dimensions
    coefficient_count = arrows * rows * columns
    best: dict[str, object] | None = None
    for index, coefficients in enumerate(
        product(range(prime), repeat=coefficient_count)
    ):
        if limit is not None and index >= limit:
            break
        actions = []
        offset = 0
        for name in names:
            matrix = []
            for _ in range(rows):
                matrix.append(list(coefficients[offset : offset + columns]))
                offset += columns
            actions.append((name, matrix))
        module = algebra.module_from_integer_matrices(list(dimensions), actions)
        counter = Counter(prime=prime)
        outcome = counter.count(module)
        foundation = counter.foundation_profile(module)
        outcome.update(foundation)
        if foundation["foundation_weight"] > outcome["factorial"]:
            print(
                {
                    "foundation_weight_counterexample": True,
                    "family": f"{arrows}-Kronecker-GF({prime})",
                    "dimensions": dimensions,
                    "matrix_index": index,
                    "coefficients": coefficients,
                    **outcome,
                },
                flush=True,
            )
        if best is None or outcome["count"] > best["count"]:
            best = {
                "matrix_index": index,
                "coefficients": coefficients,
                **outcome,
                **counter.endpoint_length_profile(module),
            }
            print(
                {
                    "improved": f"{arrows}-Kronecker-GF({prime})",
                    "dimensions": dimensions,
                    **best,
                },
                flush=True,
            )
        if outcome["count"] > outcome["factorial"]:
            print(
                {
                    "counterexample": True,
                    "family": f"{arrows}-Kronecker-GF({prime})",
                    "dimensions": dimensions,
                    "matrix_index": index,
                    "coefficients": coefficients,
                    **outcome,
                },
                flush=True,
            )
            return
    print(
        {
            "search_complete": f"{arrows}-Kronecker-GF({prime})",
            "dimensions": dimensions,
            "matrices_tested": index + 1,
            "best": best,
        },
        flush=True,
    )
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--line", type=int)
    parser.add_argument("--d4", action="store_true")
    parser.add_argument("--nakayama", type=str)
    parser.add_argument("--inspect-index", type=int)
    parser.add_argument("--prime", type=int, default=2)
    parser.add_argument("--kronecker", type=int)
    parser.add_argument("--matrix-dims", type=str)
    parser.add_argument("--matrix-limit", type=int)
    parser.add_argument("--all-modules", action="store_true")
    parser.add_argument("--length-bound", type=int, default=6)
    arguments = parser.parse_args()
    if arguments.line is not None:
        search_line_quiver(arguments.line, arguments.length_bound, arguments.prime)
    elif arguments.d4:
        search_d4(arguments.length_bound, arguments.inspect_index, arguments.prime)
    elif arguments.nakayama is not None:
        search_cyclic_nakayama(
            tuple(int(value) for value in arguments.nakayama.split(",")),
            arguments.length_bound,
            arguments.prime,
        )
    elif arguments.kronecker is not None and arguments.all_modules:
        search_multiarrow_all(
            arguments.kronecker, arguments.prime, arguments.length_bound
        )
    elif arguments.kronecker is not None and arguments.matrix_dims is not None:
        search_multiarrow_matrices(
            arguments.kronecker,
            tuple(int(value) for value in arguments.matrix_dims.split(",")),
            arguments.prime,
            arguments.matrix_limit,
        )
    elif arguments.kronecker is not None:
        probe_multiarrow(arguments.kronecker, arguments.prime)
    else:
        smoke_examples()

"""Exact D4 test of socle/top formulas for the stable-dominator FL1 model.

For hereditary D4 over GF(2), reconstruct the costable Auslander boundary
algebra B at the level of stable Hom spaces.  Maps factoring through
injectives are quotiented explicitly.  We compute:

* the coordinate-trace inclusions pBe_yB <= pBe_uB and Be_zBt <= Be_uBt;
* soc(pB) by joint kernels of postcomposition with every radical stable map;
* soc(_B Bt) by the dual joint kernels of precomposition;
* top(_B Bt) from its primitive projective summands.

This is a fixed theorem-killer probe, not a census.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from functools import lru_cache
from pathlib import Path

from subcat import faithful_oracle as fo
from subcat import nonsb_op_test as nt


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_JSON = REPO_ROOT / "data/faithful-coefficient/stable_boundary_socle_probe.json"
DEFAULT_MD = REPO_ROOT / "results/faithful-coefficient/stable_boundary_socle_probe.md"


class Basis:
    """Reduced GF(2) row space, represented by packed integers."""

    def __init__(self) -> None:
        self.pivots: dict[int, int] = {}

    def reduce(self, vector: int) -> int:
        while vector:
            pivot = vector.bit_length() - 1
            if pivot not in self.pivots:
                break
            vector ^= self.pivots[pivot]
        return vector

    def add(self, vector: int) -> bool:
        vector = self.reduce(vector)
        if not vector:
            return False
        pivot = vector.bit_length() - 1
        self.pivots[pivot] = vector
        for other, row in list(self.pivots.items()):
            if other != pivot and (row >> pivot) & 1:
                self.pivots[other] = row ^ vector
        return True

    def contains(self, vector: int) -> bool:
        return self.reduce(vector) == 0

    @property
    def dimension(self) -> int:
        return len(self.pivots)


def pack(rows: list[list[int]]) -> int:
    answer = 0
    offset = 0
    for row in rows:
        for bit in row:
            if bit:
                answer |= 1 << offset
            offset += 1
    return answer


def unpack(vector: int, source_dim: int, target_dim: int) -> list[int]:
    rows: list[int] = []
    for _ in range(source_dim):
        row = 0
        for column in range(target_dim):
            if vector & 1:
                row |= 1 << column
            vector >>= 1
        rows.append(row)
    return rows


def matrix_rank(rows: list[int]) -> int:
    basis = Basis()
    for row in rows:
        basis.add(row)
    return basis.dimension


def simple_line_count_gf2(multiplicity: int) -> int:
    return (1 << multiplicity) - 1


def compute() -> dict:
    status, output = nt.run_gap_program(
        fo.oracle_program(fo.FL1_CASES["D4_hereditary"]), 300
    )
    if status != "ok":
        raise RuntimeError(output[-1000:])
    oracle = fo.parse_oracle(output)
    dimensions = oracle["dimensions"]
    injectives = set(oracle["injectives"])
    projectives = set(oracle["projectives"])
    vertices = tuple(i for i in range(len(dimensions)) if i not in injectives)

    @lru_cache(None)
    def hom_maps(source: int, target: int) -> tuple[int, ...]:
        rows = oracle["images"].get((source, target), [])
        source_dim = dimensions[source]
        if len(rows) % source_dim:
            raise AssertionError("Hom rows do not split into source-sized blocks")
        return tuple(
            pack(rows[start : start + source_dim])
            for start in range(0, len(rows), source_dim)
        )

    def compose(
        first: int,
        source: int,
        middle: int,
        second: int,
        target: int,
    ) -> int:
        first_rows = unpack(first, dimensions[source], dimensions[middle])
        second_rows = unpack(second, dimensions[middle], dimensions[target])
        result_rows: list[int] = []
        for row in first_rows:
            result = 0
            position = 0
            while row:
                if row & 1:
                    result ^= second_rows[position]
                row >>= 1
                position += 1
            result_rows.append(result)
        answer = 0
        shift = 0
        for row in result_rows:
            answer |= row << shift
            shift += dimensions[target]
        return answer

    @lru_cache(None)
    def factor_basis(source: int, target: int) -> Basis:
        basis = Basis()
        for injective in injectives:
            for first in hom_maps(source, injective):
                for second in hom_maps(injective, target):
                    basis.add(compose(first, source, injective, second, target))
        return basis

    def quotient_representatives(
        vectors: tuple[int, ...], subspace: Basis
    ) -> tuple[int, ...]:
        basis = Basis()
        for row in subspace.pivots.values():
            basis.add(row)
        answer: list[int] = []
        for vector in vectors:
            if basis.add(vector):
                answer.append(vector)
        return tuple(answer)

    @lru_cache(None)
    def stable_representatives(source: int, target: int) -> tuple[int, ...]:
        return quotient_representatives(
            hom_maps(source, target), factor_basis(source, target)
        )

    @lru_cache(None)
    def radical_representatives(source: int, target: int) -> tuple[int, ...]:
        hom = hom_maps(source, target)
        if source != target:
            radical = hom
        else:
            radical_basis = Basis()
            for mask in range(1 << len(hom)):
                morphism = 0
                for index, basis_map in enumerate(hom):
                    if (mask >> index) & 1:
                        morphism ^= basis_map
                if matrix_rank(
                    unpack(morphism, dimensions[source], dimensions[target])
                ) < dimensions[source]:
                    radical_basis.add(morphism)
            radical = tuple(radical_basis.pivots.values())
        return quotient_representatives(radical, factor_basis(source, target))

    def right_socle_component(projective: int, vertex: int) -> int:
        candidates = stable_representatives(projective, vertex)
        good = 0
        for mask in range(1 << len(candidates)):
            morphism = 0
            for index, basis_map in enumerate(candidates):
                if (mask >> index) & 1:
                    morphism ^= basis_map
            killed = True
            for target in vertices:
                factor = factor_basis(projective, target)
                for radical_map in radical_representatives(vertex, target):
                    if not factor.contains(
                        compose(morphism, projective, vertex, radical_map, target)
                    ):
                        killed = False
                        break
                if not killed:
                    break
            if killed:
                good += 1
        if not good or good & (good - 1):
            raise AssertionError("right socle kernel is not a GF(2) subspace")
        return good.bit_length() - 1

    def left_socle_component(vertex: int, terminal: int) -> int:
        candidates = stable_representatives(vertex, terminal)
        good = 0
        for mask in range(1 << len(candidates)):
            morphism = 0
            for index, basis_map in enumerate(candidates):
                if (mask >> index) & 1:
                    morphism ^= basis_map
            killed = True
            for source in vertices:
                factor = factor_basis(source, terminal)
                for radical_map in radical_representatives(source, vertex):
                    if not factor.contains(
                        compose(radical_map, source, vertex, morphism, terminal)
                    ):
                        killed = False
                        break
                if not killed:
                    break
            if killed:
                good += 1
        if not good or good & (good - 1):
            raise AssertionError("left socle kernel is not a GF(2) subspace")
        return good.bit_length() - 1

    def row_product_dimension(projective: int, through: int, target: int) -> int:
        factor = factor_basis(projective, target)
        span = Basis()
        for row in factor.pivots.values():
            span.add(row)
        before = span.dimension
        for first in stable_representatives(projective, through):
            for second in stable_representatives(through, target):
                span.add(compose(first, projective, through, second, target))
        return span.dimension - before

    def column_product_dimension(source: int, through: int, terminal: int) -> int:
        factor = factor_basis(source, terminal)
        span = Basis()
        for row in factor.pivots.values():
            span.add(row)
        before = span.dimension
        for first in stable_representatives(source, through):
            for second in stable_representatives(through, terminal):
                span.add(compose(first, source, through, second, terminal))
        return span.dimension - before

    t_vertices = tuple(sorted(oracle["tau"][i] for i in injectives))

    row_dimensions = {
        vertex: sum(
            len(stable_representatives(projective, vertex))
            for projective in projectives
        )
        for vertex in vertices
    }
    row_edges = [
        (through, target)
        for through in vertices
        for target in vertices
        if through != target
        and sum(
            row_product_dimension(projective, through, target)
            for projective in projectives
        )
        == row_dimensions[target]
    ]
    row_minima = [
        vertex for vertex in vertices if not any(a == vertex for a, _ in row_edges)
    ]

    right_socle = {
        vertex: sum(
            right_socle_component(projective, vertex)
            for projective in projectives
        )
        for vertex in vertices
    }
    right_socle = {vertex: value for vertex, value in right_socle.items() if value}

    # Vertex 9 is the unique right-socle support in this case.  Record the
    # embedded terminal subspace L_u e_9 for every coordinate trace L_u.
    terminal = 8  # zero-based module number 9
    row_table = {
        vertex: {
            "pBe_u_dimension": row_dimensions[vertex],
            "socle_coordinate_multiplicity": right_socle.get(vertex, 0),
            "dimension_of_L_u_e_9": sum(
                row_product_dimension(projective, vertex, terminal)
                for projective in projectives
            ),
        }
        for vertex in vertices
    }

    column_dimensions = {
        vertex: sum(
            len(stable_representatives(vertex, terminal_vertex))
            for terminal_vertex in t_vertices
        )
        for vertex in vertices
    }
    column_edges = [
        (through, source)
        for through in vertices
        for source in vertices
        if through != source
        and sum(
            column_product_dimension(source, through, terminal_vertex)
            for terminal_vertex in t_vertices
        )
        == column_dimensions[source]
    ]
    column_minima = [
        vertex
        for vertex in vertices
        if not any(a == vertex for a, _ in column_edges)
    ]
    left_socle = {
        vertex: sum(
            left_socle_component(vertex, terminal_vertex)
            for terminal_vertex in t_vertices
        )
        for vertex in vertices
    }
    left_socle = {vertex: value for vertex, value in left_socle.items() if value}
    column_table = {
        vertex: {
            "e_u_B_t_dimension": column_dimensions[vertex],
            "left_socle_coordinate_multiplicity": left_socle.get(vertex, 0),
        }
        for vertex in vertices
    }

    expected_vertices = (0, 1, 2, 3, 8, 9, 10, 11)
    expected_minima = (1, 2, 3, 8, 9, 10, 11)
    assert vertices == expected_vertices
    assert tuple(row_edges) == ((0, 8), (0, 9), (0, 10), (0, 11))
    assert tuple(row_minima) == expected_minima
    assert right_socle == {8: 5}
    assert [row_table[u]["dimension_of_L_u_e_9"] for u in vertices] == [
        5, 1, 1, 1, 5, 3, 3, 3
    ]
    assert t_vertices == (8, 9, 10, 11)
    assert tuple(column_edges) == ((0, 1), (0, 2), (0, 3))
    assert tuple(column_minima) == expected_minima
    assert left_socle == {1: 3, 2: 3, 3: 3}

    one_based = lambda values: [value + 1 for value in values]
    encode_table = lambda table: {
        str(vertex + 1): record for vertex, record in table.items()
    }
    right_socle_encoded = {str(vertex + 1): value for vertex, value in right_socle.items()}
    left_socle_encoded = {str(vertex + 1): value for vertex, value in left_socle.items()}
    top_multiplicities = {str(vertex + 1): 1 for vertex in t_vertices}

    return {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": (
            "bash tools/uv-run python "
            "experiments/faithful-coefficient/stable_boundary_socle_probe.py"
        ),
        "field": "GF(2)",
        "module_convention": "right A-modules; pB right B, Bt left B",
        "case": "D4_hereditary",
        "quiver": "0->1, 0->2, 0->3",
        "stable_hom_method": (
            "QPA Hom matrices modulo the span of maps factoring through all "
            "injectives; all coordinate products and radical joint kernels "
            "computed by exact GF(2) row reduction"
        ),
        "boundary_vertices": one_based(vertices),
        "p_vertices": one_based(sorted(projectives)),
        "t_vertices": one_based(t_vertices),
        "row": {
            "coordinate_table": encode_table(row_table),
            "dominator_edges": [[a + 1, b + 1] for a, b in row_edges],
            "minimal_coordinate_ideals": one_based(row_minima),
            "f_Q_1": len(row_minima),
            "socle_pB_multiplicities": right_socle_encoded,
            "socle_simple_support_count": len(right_socle),
            "socle_composition_length": sum(right_socle.values()),
            "number_of_actual_simple_submodules_GF2": sum(
                simple_line_count_gf2(value) for value in right_socle.values()
            ),
        },
        "column": {
            "coordinate_table": encode_table(column_table),
            "dominator_edges": [[a + 1, b + 1] for a, b in column_edges],
            "minimal_coordinate_ideals": one_based(column_minima),
            "f_S_1": len(column_minima),
            "top_Bt_multiplicities": top_multiplicities,
            "top_simple_support_count": len(top_multiplicities),
            "top_composition_length": sum(top_multiplicities.values()),
            "number_of_simple_quotient_kernels_GF2": sum(
                simple_line_count_gf2(value) for value in top_multiplicities.values()
            ),
            "socle_Bt_multiplicities": left_socle_encoded,
            "socle_simple_support_count": len(left_socle),
            "socle_composition_length": sum(left_socle.values()),
            "number_of_actual_simple_submodules_GF2": sum(
                simple_line_count_gf2(value) for value in left_socle.values()
            ),
        },
        "scope_warning": (
            "This refutes simple-socle/top formulas for the special D4 FL1 "
            "boundary pair; it does not refute FL1, which holds here 7=7."
        ),
    }


def write_markdown(payload: dict, path: Path) -> None:
    row = payload["row"]
    column = payload["column"]
    rows = []
    for vertex, record in row["coordinate_table"].items():
        left = column["coordinate_table"][vertex]
        rows.append(
            f"| {vertex} | {record['pBe_u_dimension']} | "
            f"{record['socle_coordinate_multiplicity']} | "
            f"{record['dimension_of_L_u_e_9']} | "
            f"{left['e_u_B_t_dimension']} | "
            f"{left['left_socle_coordinate_multiplicity']} |"
        )
    text = f"""# Stable-boundary socle/top probe: hereditary D4

Date: {payload['date']}

Command: `{payload['command']}`

Conventions: {payload['field']}; {payload['module_convention']}.

Method: {payload['stable_hom_method']}.

The costable boundary vertices are `{payload['boundary_vertices']}`, with
`p={payload['p_vertices']}` and `t={payload['t_vertices']}`.

| u | dim pBe_u | mult S_u in soc(pB) | dim L_u e_9 | dim e_uBt | mult left S_u in soc(Bt) |
|---:|---:|---:|---:|---:|---:|
{chr(10).join(rows)}

Exact coordinate-ideal orders:

```text
row dominator edges:    {row['dominator_edges']}
row minima:             {row['minimal_coordinate_ideals']}
column dominator edges: {column['dominator_edges']}
column minima:          {column['minimal_coordinate_ideals']}
```

Thus `f_Q^1=f_S^1=7`.  By contrast,

```text
soc(pB): support={row['socle_pB_multiplicities']},
          support count={row['socle_simple_support_count']},
          composition length={row['socle_composition_length']},
          actual simple submodules over GF(2)={row['number_of_actual_simple_submodules_GF2']};

top(Bt): support={column['top_Bt_multiplicities']},
         support count={column['top_simple_support_count']},
         composition length={column['top_composition_length']},
         simple quotient kernels over GF(2)={column['number_of_simple_quotient_kernels_GF2']};

soc(Bt): support={column['socle_Bt_multiplicities']},
         support count={column['socle_simple_support_count']},
         composition length={column['socle_composition_length']},
         actual simple submodules over GF(2)={column['number_of_actual_simple_submodules_GF2']}.
```

Six of the seven row-minimal coordinate ideals are nonsimple.  Their terminal
socle images `L_u e_9` have dimensions `1` or `3`, proper subspaces of the
five-dimensional full coordinate `L_9 e_9=pBe_9`.  Hence the nonzero radical
inside `L_u` does not contain the full coordinate ideal `L_9`; minimality is
controlled by full factorization spans, not by simple socle support or
multiplicity.

{payload['scope_warning']}
"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_MD)
    args = parser.parse_args()
    payload = compute()
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    write_markdown(payload, args.out_md)
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()

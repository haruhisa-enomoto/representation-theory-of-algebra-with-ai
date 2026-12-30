"""Verify two small monomial witnesses for the two-forest leaf question.

The calculation is field-independent: it enumerates the surviving path basis of
each monomial algebra, then reads off J/J^2, the two-sided radical socle

    Omega = {z in J : Jz = 0 = zJ},

and the relevant one-sided socles.  It is a fixed structural certificate, not a
representation census.
"""
from __future__ import annotations

import json
from collections import defaultdict, deque
from datetime import datetime
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = REPO_ROOT / "data/op-invariance/two_forest_leaf_obstruction.json"
OUT_MD = REPO_ROOT / "results/op-invariance/two_forest_leaf_obstruction.md"


CASES = {
    "lollipop": {
        "vertices": ["1", "2"],
        "arrows": [
            ("a", "1", "2"),
            ("x", "2", "2"),
        ],
        "relations": [("a", "x"), ("x", "x", "x")],
    },
    "d5_hidden_layer": {
        "vertices": ["h", "i", "v", "j", "k"],
        "arrows": [
            ("b", "h", "i"),
            ("u", "i", "v"),
            ("a", "v", "j"),
            ("c", "v", "k"),
        ],
        "relations": [("b", "u", "a")],
    },
}


class MonomialAlgebra:
    """Tiny path-basis calculator for a finite monomial presentation."""

    def __init__(self, config: dict, max_length: int = 12) -> None:
        self.vertices = tuple(config["vertices"])
        self.arrows = {
            name: (source, target) for name, source, target in config["arrows"]
        }
        self.relations = tuple(tuple(relation) for relation in config["relations"])
        self.max_length = max_length
        self.outgoing: dict[str, list[str]] = defaultdict(list)
        self.incoming: dict[str, list[str]] = defaultdict(list)
        for name, (source, target) in self.arrows.items():
            self.outgoing[source].append(name)
            self.incoming[target].append(name)
        self.paths = self._enumerate_paths()

    def _is_zero(self, word: tuple[str, ...]) -> bool:
        return any(
            word[start : start + len(relation)] == relation
            for relation in self.relations
            for start in range(len(word) - len(relation) + 1)
        )

    def source(self, word: tuple[str, ...]) -> str:
        return self.arrows[word[0]][0]

    def target(self, word: tuple[str, ...]) -> str:
        return self.arrows[word[-1]][1]

    def _enumerate_paths(self) -> tuple[tuple[str, ...], ...]:
        seen = {(name,) for name in self.arrows if not self._is_zero((name,))}
        frontier = deque(seen)
        while frontier:
            word = frontier.popleft()
            live_extensions = []
            for arrow in self.outgoing[self.target(word)]:
                extended = word + (arrow,)
                if not self._is_zero(extended):
                    live_extensions.append(extended)
            if len(word) >= self.max_length and live_extensions:
                raise RuntimeError("path-length cap reached before nilpotence")
            for extended in live_extensions:
                if extended not in seen:
                    seen.add(extended)
                    frontier.append(extended)
        return tuple(sorted(seen, key=lambda word: (len(word), word)))

    def live_left_extensions(self, word: tuple[str, ...]) -> list[tuple[str, ...]]:
        return [
            (arrow,) + word
            for arrow in self.incoming[self.source(word)]
            if not self._is_zero((arrow,) + word)
        ]

    def live_right_extensions(self, word: tuple[str, ...]) -> list[tuple[str, ...]]:
        return [
            word + (arrow,)
            for arrow in self.outgoing[self.target(word)]
            if not self._is_zero(word + (arrow,))
        ]

    def omega_paths(self) -> list[tuple[str, ...]]:
        return [
            word
            for word in self.paths
            if not self.live_left_extensions(word)
            and not self.live_right_extensions(word)
        ]

    def right_projective_paths(self, vertex: str) -> list[str]:
        return [f"e_{vertex}"] + [
            display(word) for word in self.paths if self.source(word) == vertex
        ]

    def left_projective_paths(self, vertex: str) -> list[str]:
        return [f"e_{vertex}"] + [
            display(word) for word in self.paths if self.target(word) == vertex
        ]

    def right_socle_paths(self, vertex: str) -> list[tuple[str, ...]]:
        return [
            word
            for word in self.paths
            if self.source(word) == vertex and not self.live_right_extensions(word)
        ]

    def left_socle_paths(self, vertex: str) -> list[tuple[str, ...]]:
        return [
            word
            for word in self.paths
            if self.target(word) == vertex and not self.live_left_extensions(word)
        ]

    def radical_edges(self) -> list[tuple[str, str]]:
        # Both presentations have no relations of length one, so the arrows are
        # exactly a basis of J/J^2.
        return sorted(
            {(f"{source}+", f"{target}-") for source, target in self.arrows.values()}
        )

    def socle_edges(self) -> list[tuple[str, str]]:
        return sorted(
            {
                (f"{self.source(word)}+", f"{self.target(word)}-")
                for word in self.omega_paths()
            }
        )


def display(word: tuple[str, ...]) -> str:
    return "".join(word)


def degrees(edges: list[tuple[str, str]]) -> dict[str, int]:
    neighbors: dict[str, set[str]] = defaultdict(set)
    for left, right in edges:
        neighbors[left].add(right)
        neighbors[right].add(left)
    return {vertex: len(adjacent) for vertex, adjacent in sorted(neighbors.items())}


def graph_is_forest(vertices: list[str], edges: list[tuple[str, str]]) -> bool:
    nodes = {f"{vertex}{sign}" for vertex in vertices for sign in ("+", "-")}
    adjacent: dict[str, set[str]] = {node: set() for node in nodes}
    for left, right in edges:
        adjacent[left].add(right)
        adjacent[right].add(left)
    visited: set[str] = set()
    for root in nodes:
        if root in visited:
            continue
        component_nodes = 0
        degree_sum = 0
        stack = [root]
        visited.add(root)
        while stack:
            node = stack.pop()
            component_nodes += 1
            degree_sum += len(adjacent[node])
            for neighbor in adjacent[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)
        if degree_sum // 2 != component_nodes - 1:
            return False
    return True


def case_record(algebra: MonomialAlgebra) -> dict:
    radical_edges = algebra.radical_edges()
    socle_edges = algebra.socle_edges()
    return {
        "nonzero_positive_paths": [display(word) for word in algebra.paths],
        "radical_basis_J_mod_J2": sorted(algebra.arrows),
        "omega_basis": [display(word) for word in algebra.omega_paths()],
        "G_rad_edges": [list(edge) for edge in radical_edges],
        "G_soc_edges": [list(edge) for edge in socle_edges],
        "G_rad_degrees_on_support": degrees(radical_edges),
        "G_soc_degrees_on_support": degrees(socle_edges),
        "G_rad_is_forest": graph_is_forest(list(algebra.vertices), radical_edges),
        "G_soc_is_forest": graph_is_forest(list(algebra.vertices), socle_edges),
    }


def main() -> None:
    lollipop = MonomialAlgebra(CASES["lollipop"])
    d5 = MonomialAlgebra(CASES["d5_hidden_layer"])

    lollipop_record = case_record(lollipop)
    lollipop_record.update(
        {
            "right_projective_bases": {
                vertex: lollipop.right_projective_paths(vertex)
                for vertex in lollipop.vertices
            },
            "right_injective_dimensions": {
                vertex: len(lollipop.left_projective_paths(vertex))
                for vertex in lollipop.vertices
            },
            "left_socle_Ae2": [
                display(word) for word in lollipop.left_socle_paths("2")
            ],
        }
    )
    assert lollipop_record["omega_basis"] == ["a", "xx"]
    assert lollipop_record["G_rad_edges"] == lollipop_record["G_soc_edges"]
    assert lollipop_record["G_rad_is_forest"]
    assert lollipop_record["G_soc_is_forest"]
    assert {
        vertex: len(paths)
        for vertex, paths in lollipop_record["right_projective_bases"].items()
    } == {"1": 2, "2": 3}
    assert lollipop_record["right_injective_dimensions"] == {"1": 1, "2": 4}
    assert lollipop_record["left_socle_Ae2"] == ["a", "xx"]

    d5_record = case_record(d5)
    d5_record.update(
        {
            "selected_socle_edge": ["i+", "j-"],
            "right_projective_Pi_basis": d5.right_projective_paths("i"),
            "right_socle_Pi_basis": [
                display(word) for word in d5.right_socle_paths("i")
            ],
            "left_projective_Aej_basis": d5.left_projective_paths("j"),
            "left_socle_Aej_basis": [
                display(word) for word in d5.left_socle_paths("j")
            ],
            "right_injective_Ij_dimension": len(d5.left_projective_paths("j")),
            "exposed_socle_edge": ["h+", "k-"],
            "right_projective_Ph_basis": d5.right_projective_paths("h"),
            "right_socle_Ph_basis": [
                display(word) for word in d5.right_socle_paths("h")
            ],
            "left_projective_Aek_basis": d5.left_projective_paths("k"),
            "left_socle_Aek_basis": [
                display(word) for word in d5.left_socle_paths("k")
            ],
            "right_injective_Ik_dimension": len(d5.left_projective_paths("k")),
            "representation_finite_certificate": (
                "quotient of the hereditary path algebra of Dynkin type D5"
            ),
        }
    )
    assert d5_record["omega_basis"] == ["ua", "buc"]
    assert d5_record["G_rad_is_forest"]
    assert d5_record["G_soc_is_forest"]
    assert d5_record["G_rad_degrees_on_support"]["i+"] == 1
    assert d5_record["G_rad_degrees_on_support"]["j-"] == 1
    assert d5_record["G_soc_degrees_on_support"]["i+"] == 1
    assert d5_record["G_soc_degrees_on_support"]["j-"] == 1
    assert d5_record["right_projective_Pi_basis"] == ["e_i", "u", "ua", "uc"]
    assert d5_record["right_socle_Pi_basis"] == ["ua", "uc"]
    assert d5_record["left_projective_Aej_basis"] == ["e_j", "a", "ua"]
    assert d5_record["left_socle_Aej_basis"] == ["ua"]
    assert d5_record["right_injective_Ij_dimension"] == 3
    assert d5_record["right_projective_Ph_basis"] == [
        "e_h",
        "b",
        "bu",
        "buc",
    ]
    assert d5_record["right_socle_Ph_basis"] == ["buc"]
    assert d5_record["left_projective_Aek_basis"] == [
        "e_k",
        "c",
        "uc",
        "buc",
    ]
    assert d5_record["left_socle_Aek_basis"] == ["buc"]
    assert d5_record["right_injective_Ik_dimension"] == 4

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    command = (
        "bash tools/uv-run python "
        "experiments/op-invariance/two_forest_leaf_obstruction.py"
    )
    payload = {
        "date": now,
        "command": command,
        "field_scope": "every field",
        "module_convention": "right modules",
        "path_convention": "path words are composed left-to-right",
        "scope": (
            "fixed path-basis verification for the lollipop and D5 hidden-layer "
            "witnesses; not a representation census"
        ),
        "cases": {
            "lollipop": lollipop_record,
            "d5_hidden_layer": d5_record,
        },
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    OUT_MD.write_text(
        f"""# Two-forest leaf obstruction certificate

Date: `{now}`

Command: `{command}`

Conventions: right modules over an arbitrary field; path words are composed
left-to-right.  For each monomial presentation the script enumerates the
surviving path basis and calculates `J/J^2`,
`Omega = {{z in J : Jz=0=zJ}}`, and the displayed one-sided socles.  This is a
fixed structural certificate, not a representation census.

## Two-vertex lollipop

The algebra is `k(1 -a-> 2, x:2->2)/(a x, x^3)`.  Both separated graphs have
the same edges

`1+ -- 2-` and `2+ -- 2-`,

so both are `A3 disjoint-union A1`.  The path calculation gives
`Omega = k a direct-sum k x^2`.  The right projective dimensions are `(2,3)`,
whereas the right injective dimensions are `(1,4)`.  Hence there is no
projective-injective indecomposable and therefore no simultaneous one-object
quotient/submodule rejection.  Moreover `soc(_A A e_2)=k a direct-sum k x^2`,
which displays the left leakage missed by either plus-side leaf.

## Hidden-layer D5 witness

Take `h -b-> i -u-> v -a-> j` and `v -c-> k`, with the one relation
`b u a=0`.  This algebra is representation-finite because it is a quotient of
the hereditary algebra of Dynkin type `D5`.

The radical forest has the four arrow edges.  The two-sided socle forest has
exactly the isolated edges

`i+ -- j-` (path `u a`) and `h+ -- k-` (path `b u c`).

Thus both endpoints `i+` and `j-` of the selected socle edge are leaves in
both separated forests.  Nevertheless

`P_i = <e_i,u,u a,u c>` and `soc(P_i)=<u a,u c>`,

while `A e_j=<e_j,a,u a>`, `soc(_A A e_j)=<u a>`, and
`dim I_j=dim D(Ae_j)=3`.  The extra path `u c` is right-socle leakage: it is
not in the two-sided socle because `b u c` survives.  Consequently
`P_i` (dimension `4`) is not `I_j`, despite the isolated socle edge and the
four leaf incidences.  In contrast, the other edge is genuinely exposed on
both sides:

`soc(P_h)=k(b u c)=soc(_A A e_k)` and
`dim P_h=4=dim D(Ae_k)`.

Thus this same witness distinguishes the valid two-sided-exposure criterion
from the invalid graph-leaf criterion.
""",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()

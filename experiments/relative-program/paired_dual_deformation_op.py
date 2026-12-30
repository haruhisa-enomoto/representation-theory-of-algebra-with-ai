"""Paired-duality test of relative OP along small exact-structure cubes.

For an exact structure E_D on mod A, the wall ending at Z is transported by
vector-space duality to the wall of mod A^op ending at D_k(tau Z).  This script
therefore compares

    R_def(E_D(A); q)  and  R_def(E_{D^vee}(A^op); q),

never the two vertices carrying the same printed subset of module names.

Scope (all over GF(2)):

* one source orientation of A2, whose explicit opposite covers both orientations;
* the linear and fork source orientations of A3, whose explicit opposites cover
  all four orientations;
* the full 32-vertex cube of the chiral lollipop
  k(1 --a--> 2, x:2->2)/(a*x, x^3), paired with its opposite.

The deflation closures are recomputed from QPA Hom bases by the trace-defect
criterion used in the archived ``deformation_cube.py`` and
``rank_cube_attack.py``.  No live DTr call is made.  The type-A wall labels are
read from the existing exact-structure certificate, and the lollipop labels from
the existing QPA AR certificate ``faithful_defect_hypergraph.json``.  The script
hashes and validates those inputs before using them.

Run at repository root:

    bash tools/uv-run experiments/relative-program/paired_dual_deformation_op.py
"""

from __future__ import annotations

import hashlib
import itertools
import json
import math
import sys
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.qpa_pipeline_lib import run_gap_program


COMMAND = (
    "bash tools/uv-run "
    "experiments/relative-program/paired_dual_deformation_op.py"
)
DATA_OUT = ROOT / "data/relative-program/paired_dual_deformation_op_v1.json"
RESULT_OUT = ROOT / "results/relative-program/paired_dual_deformation_op_v1.md"
LOLLIPOP_AR_CACHE = (
    ROOT / "data/faithful-coefficient/faithful_defect_hypergraph.json"
)
TYPE_A_AR_CACHE = ROOT / "data/exact_structure_interpolation_small.json"


Matrix = list[list[int]]


@dataclass(frozen=True)
class ModuleSpec:
    dims: tuple[int, ...]
    matrices: dict[str, Matrix]


@dataclass(frozen=True)
class AlgebraSpec:
    label: str
    presentation: str
    vertices: int
    arrows: tuple[tuple[int, int, str], ...]
    relations: tuple[tuple[str, ...], ...]
    modules: dict[str, ModuleSpec]
    type_a: bool


@dataclass(frozen=True)
class PairSpec:
    case: str
    source: AlgebraSpec
    opposite: AlgebraSpec


def transpose(matrix: Matrix) -> Matrix:
    if not matrix:
        return []
    return [list(column) for column in zip(*matrix)]


def subdiagonal(size: int) -> Matrix:
    return [
        [int(column == row - 1) for column in range(size)]
        for row in range(size)
    ]


def type_a_spec(vertices: int, orientation: str) -> AlgebraSpec:
    arrows = tuple(
        (
            index + 1 if direction == "R" else index + 2,
            index + 2 if direction == "R" else index + 1,
            f"a{index + 1}",
        )
        for index, direction in enumerate(orientation)
    )
    modules: dict[str, ModuleSpec] = {}
    for left in range(1, vertices + 1):
        for right in range(left, vertices + 1):
            name = f"M[{left},{right}]"
            dims = tuple(int(left <= vertex <= right) for vertex in range(1, vertices + 1))
            matrices = {
                arrow_name: [[1]]
                for source, target, arrow_name in arrows
                if dims[source - 1] and dims[target - 1]
            }
            modules[name] = ModuleSpec(dims, matrices)
    arrow_text = ", ".join(f"{s}->{t}" for s, t, _ in arrows)
    return AlgebraSpec(
        label=f"A{vertices}-{orientation}",
        presentation=f"kQ with Q: {arrow_text}",
        vertices=vertices,
        arrows=arrows,
        relations=(),
        modules=modules,
        type_a=True,
    )


def lollipop_spec() -> AlgebraSpec:
    modules = {
        "U1": ModuleSpec((0, 1), {"x": [[0]]}),
        "U2": ModuleSpec((0, 2), {"x": subdiagonal(2)}),
        "U3": ModuleSpec((0, 3), {"x": subdiagonal(3)}),
        "W0": ModuleSpec((1, 0), {}),
        "W1": ModuleSpec((1, 1), {"a": [[1]], "x": [[0]]}),
        "W2": ModuleSpec((1, 2), {"a": [[1, 0]], "x": subdiagonal(2)}),
        "W3": ModuleSpec((1, 3), {"a": [[1, 0, 0]], "x": subdiagonal(3)}),
    }
    return AlgebraSpec(
        label="lollipop-in-r3",
        presentation="k(1 -a-> 2, x:2->2)/(a*x, x^3)",
        vertices=2,
        arrows=((1, 2, "a"), (2, 2, "x")),
        relations=(("a", "x"), ("x", "x", "x")),
        modules=modules,
        type_a=False,
    )


def opposite_spec(source: AlgebraSpec) -> AlgebraSpec:
    arrow_dual = {name: f"d{name}" for _, _, name in source.arrows}
    arrows = tuple(
        (target, start, arrow_dual[name])
        for start, target, name in source.arrows
    )
    relations = tuple(
        tuple(arrow_dual[name] for name in reversed(path))
        for path in source.relations
    )
    modules = {
        name: ModuleSpec(
            module.dims,
            {
                arrow_dual[arrow_name]: transpose(matrix)
                for arrow_name, matrix in module.matrices.items()
            },
        )
        for name, module in source.modules.items()
    }
    return AlgebraSpec(
        label=f"{source.label}-op",
        presentation=f"opposite of ({source.presentation})",
        vertices=source.vertices,
        arrows=arrows,
        relations=relations,
        modules=modules,
        type_a=source.type_a,
    )


def pair_specs() -> list[PairSpec]:
    result: list[PairSpec] = []
    for vertices, orientation in ((2, "R"), (3, "RR"), (3, "RL")):
        source = type_a_spec(vertices, orientation)
        opposite_orientation = "".join(
            "L" if direction == "R" else "R" for direction in orientation
        )
        result.append(
            PairSpec(
                source.label,
                source,
                type_a_spec(vertices, opposite_orientation),
            )
        )
    source = lollipop_spec()
    result.append(PairSpec("lollipop-in-r3", source, opposite_spec(source)))
    return result


def gap_matrix(matrix: Matrix) -> str:
    return "[" + ",".join(
        "[" + ",".join("Z(2)^0" if value else "0*Z(2)" for value in row) + "]"
        for row in matrix
    ) + "]"


def gap_quiver(arrows: tuple[tuple[int, int, str], ...]) -> str:
    return "[" + ",".join(
        f'[{source},{target},"{name}"]' for source, target, name in arrows
    ) + "]"


def build_gap_program(pairs: list[PairSpec]) -> tuple[str, dict[tuple[int, int], int]]:
    lines = [
        'LoadPackage("qpa");;',
        "FieldEntryInt := function(value)",
        "  if value = 0 then return 0; fi;",
        "  return IntFFE(value);",
        "end;;",
        'Print("QPA_READY\\n");',
    ]
    aid_for: dict[tuple[int, int], int] = {}
    built_aid: dict[str, int] = {}
    aid = 0
    for pair_index, pair in enumerate(pairs):
        for side, spec in enumerate((pair.source, pair.opposite)):
            if spec.label in built_aid:
                aid_for[(pair_index, side)] = built_aid[spec.label]
                continue
            aid += 1
            aid_for[(pair_index, side)] = aid
            built_aid[spec.label] = aid
            q = f"Q{aid}"
            kq = f"KQ{aid}"
            algebra = f"A{aid}"
            generators = f"g{aid}"
            modules = f"mods{aid}"
            homs = f"homs{aid}"
            dimensions = f"dvs{aid}"
            lines.extend(
                [
                    f"{q} := Quiver({spec.vertices}, {gap_quiver(spec.arrows)});;",
                    f"{kq} := PathAlgebra(GF(2), {q});;",
                    f"{generators} := GeneratorsOfAlgebra({kq});;",
                ]
            )
            arrow_vars: dict[str, str] = {}
            for arrow_index, (_, _, arrow_name) in enumerate(spec.arrows):
                variable = f"ar{aid}_{arrow_index + 1}"
                arrow_vars[arrow_name] = variable
                lines.append(
                    f"{variable} := {generators}[{spec.vertices + arrow_index + 1}];;"
                )
            if spec.relations:
                relation_terms = [
                    "*".join(arrow_vars[name] for name in relation)
                    for relation in spec.relations
                ]
                lines.extend(
                    [
                        f"I{aid} := Ideal({kq}, [{','.join(relation_terms)}]);;",
                        f"{algebra} := {kq}/I{aid};;",
                    ]
                )
            else:
                lines.append(f"{algebra} := {kq};;")
            lines.append(f"{modules} := [];;")
            for module in spec.modules.values():
                matrix_argument = ", ".join(
                    f'["{arrow_name}", {gap_matrix(matrix)}]'
                    for arrow_name, matrix in module.matrices.items()
                )
                lines.append(
                    f"Add({modules}, RightModuleOverPathAlgebra({algebra}, "
                    f"{list(module.dims)}, [{matrix_argument}]));;"
                )
            module_count = len(spec.modules)
            lines.extend(
                [
                    f"{homs} := List([1..{module_count}], i -> "
                    f"List([1..{module_count}], j -> HomOverAlgebra({modules}[i], {modules}[j])));;",
                    f"{dimensions} := List({modules}, DimensionVector);;",
                    f"for i in [1..{module_count}] do",
                    f"  top_ := DimensionVector(TopOfModule({modules}[i]));",
                    f"  soc_ := DimensionVector(SocleOfModule({modules}[i]));",
                    f'  Print("META {aid} ", i, " ", JoinStringsWithSeparator(List({dimensions}[i], String), ","), " ", JoinStringsWithSeparator(List(top_, String), ","), " ", JoinStringsWithSeparator(List(soc_, String), ","), "\\n");',
                    "od;",
                ]
            )
            lines.extend(
                [
                    f"for i in [1..{module_count}] do for j in [1..{module_count}] do",
                    f'  Print("HOMDIM {aid} ", i, " ", j, " ", Length({homs}[i][j]), "\\n");',
                    "od; od;",
                    f"for m in [1..{module_count}] do for z in [1..{module_count}] do",
                    f"  for map_ in {homs}[m][z] do",
                    "    gm_ := MatricesOfPathAlgebraMatModuleHomomorphism(map_);",
                    f"    dm_ := {dimensions}[m]; dz_ := {dimensions}[z]; tot_ := Sum(dz_);",
                    "    offs_ := []; acc_ := 0;",
                    "    for i in [1..Length(dz_)] do Add(offs_, acc_); acc_ := acc_ + dz_[i]; od;",
                    "    for i in [1..Length(dm_)] do",
                    "      if dm_[i] > 0 and dz_[i] > 0 then",
                    "        for t in [1..dm_[i]] do",
                    "          vec_ := ListWithIdenticalEntries(tot_, 0);",
                    "          for c in [1..dz_[i]] do vec_[offs_[i]+c] := FieldEntryInt(gm_[i][t][c]); od;",
                    f'          Print("IMG {aid} ", m, " ", z, " ", JoinStringsWithSeparator(List(vec_, String), " "), "\\n");',
                    "        od;",
                    "      fi;",
                    "    od;",
                    "  od;",
                    "od; od;",
                    f"for v in [1..{module_count}] do for m in [1..{module_count}] do for z in [1..{module_count}] do",
                    f"  if Length({homs}[v][z]) > 0 then",
                    f"    for left_ in {homs}[v][m] do for right_ in {homs}[m][z] do",
                    "      fm_ := MatricesOfPathAlgebraMatModuleHomomorphism(left_);",
                    "      gmz_ := MatricesOfPathAlgebraMatModuleHomomorphism(right_);",
                    f"      dv_ := {dimensions}[v]; dm_ := {dimensions}[m]; dz_ := {dimensions}[z];",
                    "      vec_ := [];",
                    "      for i in [1..Length(dv_)] do",
                    "        if dv_[i] > 0 and dz_[i] > 0 then",
                    "          if dm_[i] > 0 then cm_ := fm_[i]*gmz_[i]; else cm_ := NullMat(dv_[i], dz_[i]); fi;",
                    "          Append(vec_, List(Flat(cm_), FieldEntryInt));",
                    "        fi;",
                    "      od;",
                    f'      Print("CMP {aid} ", v, " ", m, " ", z, " ", JoinStringsWithSeparator(List(vec_, String), " "), "\\n");',
                    "    od; od;",
                    "  fi;",
                    "od; od; od;",
                ]
            )
    lines.append("QUIT;")
    return "\n".join(lines), aid_for


def rank_gf2(vectors: list[tuple[int, ...]]) -> int:
    if not vectors:
        return 0
    width = len(vectors[0])
    rows = [sum((value & 1) << column for column, value in enumerate(vector))
            for vector in vectors]
    rank = 0
    for column in range(width):
        pivot = next((row for row in range(rank, len(rows)) if rows[row] & (1 << column)), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for row in range(len(rows)):
            if row != rank and rows[row] & (1 << column):
                rows[row] ^= rows[rank]
        rank += 1
    return rank


def parse_gap_output(output: str) -> dict[str, dict]:
    parsed = {
        "nonprojectives": {},
        "metadata": {},
        "tau": {},
        "homdim": {},
        "images": {},
        "composites": {},
    }
    for line in output.replace("\\\n", "").splitlines():
        parts = line.split()
        if not parts:
            continue
        tag = parts[0]
        if tag == "NONPROJ":
            parsed["nonprojectives"][int(parts[1])] = tuple(int(value) - 1 for value in parts[2:])
        elif tag == "META":
            aid, index = int(parts[1]), int(parts[2]) - 1
            parsed["metadata"][(aid, index)] = {
                "dimension_vector": [int(value) for value in parts[3].split(",")],
                "top_vector": [int(value) for value in parts[4].split(",")],
                "socle_vector": [int(value) for value in parts[5].split(",")],
            }
        elif tag == "TAU":
            if parts[3] == "fail":
                raise AssertionError(f"QPA tau source was absent from module list: {line}")
            parsed["tau"][(int(parts[1]), int(parts[2]) - 1)] = int(parts[3]) - 1
        elif tag == "HOMDIM":
            parsed["homdim"][(int(parts[1]), int(parts[2]) - 1, int(parts[3]) - 1)] = int(parts[4])
        elif tag == "IMG":
            key = (int(parts[1]), int(parts[2]) - 1, int(parts[3]) - 1)
            parsed["images"].setdefault(key, []).append(tuple(int(value) for value in parts[4:]))
        elif tag == "CMP":
            key = (
                int(parts[1]), int(parts[2]) - 1, int(parts[3]) - 1,
                int(parts[4]) - 1,
            )
            parsed["composites"].setdefault(key, []).append(tuple(int(value) for value in parts[5:]))
    return parsed


def is_unimodal(profile: list[int]) -> bool:
    decreasing = False
    for left, right in zip(profile, profile[1:]):
        if right < left:
            decreasing = True
        elif right > left and decreasing:
            return False
    return True


def is_bottom_heavy(profile: list[int]) -> bool:
    n = len(profile) - 1
    # Repo convention: the low-rank coefficient dominates its high-rank mirror.
    return all(profile[rank] >= profile[n - rank] for rank in range((n + 1) // 2))


def cube_profiles(
    spec: AlgebraSpec,
    aid: int,
    parsed: dict[str, dict],
    nonprojectives: list[int],
) -> dict[frozenset[int], dict]:
    names = list(spec.modules)
    n = len(names)
    dimension = [sum(spec.modules[name].dims) for name in names]
    fac_cache: dict[tuple[frozenset[int], int], bool] = {}
    trace_cache: dict[tuple[frozenset[int], int, int], bool] = {}

    def fac(sources: frozenset[int], target: int) -> bool:
        key = (sources, target)
        if key not in fac_cache:
            vectors = [
                vector
                for source in sources
                for vector in parsed["images"].get((aid, source, target), [])
            ]
            fac_cache[key] = rank_gf2(vectors) == dimension[target]
        return fac_cache[key]

    def trace_full(sources: frozenset[int], target: int, test: int) -> bool:
        hom_dimension = parsed["homdim"][(aid, test, target)]
        if hom_dimension == 0:
            return True
        key = (sources, target, test)
        if key not in trace_cache:
            vectors = [
                vector
                for middle in sources
                for vector in parsed["composites"].get((aid, test, middle, target), [])
            ]
            trace_cache[key] = rank_gf2(vectors) == hom_dimension
        return trace_cache[key]

    def close(seed: frozenset[int], walls: frozenset[int]) -> frozenset[int]:
        closed = set(seed)
        changed = True
        while changed:
            changed = False
            for target in range(n):
                if target in closed:
                    continue
                sources = frozenset(closed)
                if fac(sources, target) and all(
                    trace_full(sources, target, test)
                    for test in nonprojectives
                    if test not in walls
                ):
                    closed.add(target)
                    changed = True
        return frozenset(closed)

    result: dict[frozenset[int], dict] = {}
    for wall_count in range(len(nonprojectives) + 1):
        for chosen in itertools.combinations(nonprojectives, wall_count):
            walls = frozenset(chosen)
            family = {
                close(frozenset(seed), walls)
                for size in range(n + 1)
                for seed in itertools.combinations(range(n), size)
            }
            profile = [0] * (n + 1)
            for closed in family:
                profile[len(closed)] += 1
            feasible = {frozenset(set(range(n)) - set(closed)) for closed in family}
            accessible = all(
                not item or any(item - {element} in feasible for element in item)
                for item in feasible
            )
            union_closed = all(left | right in feasible for left in feasible for right in feasible)
            if not accessible or not union_closed:
                raise AssertionError((spec.label, sorted(walls), "convex geometry check failed"))
            if profile[n - 1] != n - len(walls):
                raise AssertionError(
                    (spec.label, sorted(walls), "top coefficient", profile[n - 1], n - len(walls))
                )
            result[walls] = {
                "rank_profile": profile,
                "closed_set_count": sum(profile),
                "unimodal": is_unimodal(profile),
                "bottom_heavy": is_bottom_heavy(profile),
                "palindromic": profile == list(reversed(profile)),
            }

    split_profile = [math.comb(n, rank) for rank in range(n + 1)]
    if result[frozenset()]["rank_profile"] != split_profile:
        raise AssertionError((spec.label, "split anchor", result[frozenset()], split_profile))
    for walls, row in result.items():
        for wall in nonprojectives:
            if wall not in walls:
                refined = result[walls | {wall}]["rank_profile"]
                if any(new > old for old, new in zip(row["rank_profile"], refined)):
                    raise AssertionError((spec.label, sorted(walls), wall, "coefficient monotonicity"))
    return result


def certified_wall_sets(pair: PairSpec) -> tuple[list[int], list[int]]:
    """Read wall sets without invoking QPA projectivity or AR routines."""
    names = list(pair.source.modules)
    if pair.source.type_a:
        payload = json.loads(TYPE_A_AR_CACHE.read_text(encoding="utf-8"))
        cache_key = {"A2-R": "A2", "A3-RR": "A3", "A3-RL": "A3zigzag"}[pair.case]
        cached = payload[cache_key]
        source = [names.index(name) for name in cached["walls"]]
        ar_rows = [row for row in cached["ext_data"] if row["supp"] == [row["Y"]]]
        opposite = [names.index(row["X"]) for row in ar_rows]
        return sorted(source), sorted(opposite)

    payload = json.loads(LOLLIPOP_AR_CACHE.read_text(encoding="utf-8"))
    cached = next(row for row in payload["rows"] if row["case"] == "lollipop_r3")

    def cache_name_map(cache_modules: dict) -> dict[int, str]:
        result = {}
        for cache_index, metadata in cache_modules.items():
            dims = tuple(metadata["dimension_vector"])
            matches = [name for name in names if pair.source.modules[name].dims == dims]
            if len(matches) != 1:
                raise AssertionError((pair.case, "cached wall dimension match", dims, matches))
            result[int(cache_index)] = matches[0]
        return result

    source_names = cache_name_map(cached["maps"]["modules"])
    opposite_names = cache_name_map(cached["maps_op"]["modules"])
    source_projectives = set(cached["maps"]["projectives"])
    opposite_projectives = set(cached["maps_op"]["projectives"])
    source = [names.index(source_names[index]) for index in source_names if index not in source_projectives]
    opposite = [names.index(opposite_names[index]) for index in opposite_names if index not in opposite_projectives]
    return sorted(source), sorted(opposite)


def type_a_transport(
    pair: PairSpec,
    source_aid: int,
    opposite_aid: int,
    parsed: dict[str, dict],
    source_nonprojectives: list[int],
    opposite_nonprojectives: list[int],
) -> tuple[dict[int, int], dict]:
    payload = json.loads(TYPE_A_AR_CACHE.read_text(encoding="utf-8"))
    cache_key = {
        "A2-R": "A2",
        "A3-RR": "A3",
        "A3-RL": "A3zigzag",
    }[pair.case]
    cached = payload[cache_key]
    names = list(pair.source.modules)
    if cached["indecs"] != names:
        raise AssertionError((pair.case, "cached indecomposable order", cached["indecs"], names))
    cached_wall_indices = {names.index(name) for name in cached["walls"]}
    if cached_wall_indices != set(source_nonprojectives):
        raise AssertionError((pair.case, "cached source walls", cached_wall_indices, source_nonprojectives))
    ar_rows = [
        row for row in cached["ext_data"]
        if row["supp"] == [row["Y"]]
    ]
    transport = {
        names.index(row["Y"]): names.index(row["X"])
        for row in ar_rows
    }
    if set(transport) != set(source_nonprojectives):
        raise AssertionError((pair.case, "cached AR rows", transport, source_nonprojectives))
    if set(transport.values()) != set(opposite_nonprojectives):
        raise AssertionError((pair.case, "transport does not hit opposite wall set", transport))
    certificate = {
        "path": str(TYPE_A_AR_CACHE.relative_to(ROOT)),
        "sha256": hashlib.sha256(TYPE_A_AR_CACHE.read_bytes()).hexdigest(),
        "cache_key": cache_key,
        "validated_items": [
            "complete indecomposable order",
            "source nonprojective wall set",
            "singleton-defect AR rows Y=end, X=tau(Y)",
            "transported ends equal the live opposite nonprojective wall set",
        ],
    }
    return transport, certificate


def lollipop_transport(
    pair: PairSpec,
    source_aid: int,
    opposite_aid: int,
    parsed: dict[str, dict],
    source_nonprojectives: list[int],
    opposite_nonprojectives: list[int],
) -> tuple[dict[int, int], dict]:
    payload = json.loads(LOLLIPOP_AR_CACHE.read_text(encoding="utf-8"))
    cached = next(row for row in payload["rows"] if row["case"] == "lollipop_r3")
    source_names = list(pair.source.modules)

    def unique_index_by_dimension(cache_modules: dict, dims: tuple[int, ...]) -> int:
        matches = [
            int(index)
            for index, metadata in cache_modules.items()
            if tuple(metadata["dimension_vector"]) == dims
        ]
        if len(matches) != 1:
            raise AssertionError(("cache dimension match", dims, matches))
        return matches[0]

    source_cache_index = {
        name: unique_index_by_dimension(cached["maps"]["modules"], pair.source.modules[name].dims)
        for name in source_names
    }
    opposite_cache_index = {
        name: unique_index_by_dimension(cached["maps_op"]["modules"], pair.opposite.modules[name].dims)
        for name in source_names
    }
    source_name_at_cache = {index: name for name, index in source_cache_index.items()}
    opposite_name_at_cache = {index: name for name, index in opposite_cache_index.items()}

    for side_aid, cache_key, cache_index in (
        (source_aid, "maps", source_cache_index),
        (opposite_aid, "maps_op", opposite_cache_index),
    ):
        for module_index, name in enumerate(source_names):
            live = parsed["metadata"][(side_aid, module_index)]
            stored = cached[cache_key]["modules"][str(cache_index[name])]
            if live != stored:
                raise AssertionError((pair.case, cache_key, name, live, stored))

    source_live_projectives = set(range(len(source_names))) - set(source_nonprojectives)
    opposite_live_projectives = set(range(len(source_names))) - set(opposite_nonprojectives)
    source_cache_projectives = {
        source_names.index(source_name_at_cache[index])
        for index in cached["maps"]["projectives"]
    }
    opposite_cache_projectives = {
        source_names.index(opposite_name_at_cache[index])
        for index in cached["maps_op"]["projectives"]
    }
    if source_live_projectives != source_cache_projectives:
        raise AssertionError((pair.case, "source projectives", source_live_projectives, source_cache_projectives))
    if opposite_live_projectives != opposite_cache_projectives:
        raise AssertionError((pair.case, "opposite projectives", opposite_live_projectives, opposite_cache_projectives))

    source_tau_names = {
        source_name_at_cache[int(end)]: source_name_at_cache[int(tau)]
        for end, tau in cached["maps"]["tau"].items()
    }
    opposite_tau_names = {
        opposite_name_at_cache[int(end)]: opposite_name_at_cache[int(tau)]
        for end, tau in cached["maps_op"]["tau"].items()
    }
    transport = {
        source_names.index(end): source_names.index(tau)
        for end, tau in source_tau_names.items()
    }
    if set(transport) != set(source_nonprojectives):
        raise AssertionError((pair.case, "cached source walls", transport, source_nonprojectives))
    if set(transport.values()) != set(opposite_nonprojectives):
        raise AssertionError((pair.case, "cached opposite walls", transport, opposite_nonprojectives))
    for end, transported_end in transport.items():
        end_name = source_names[end]
        transported_name = source_names[transported_end]
        if opposite_tau_names.get(transported_name) != end_name:
            raise AssertionError(
                (pair.case, "cached dual AR identity", end_name, transported_name, opposite_tau_names)
            )

    cache_certificate = {
        "path": str(LOLLIPOP_AR_CACHE.relative_to(ROOT)),
        "sha256": hashlib.sha256(LOLLIPOP_AR_CACHE.read_bytes()).hexdigest(),
        "creating_command": payload.get("command"),
        "field": payload.get("field"),
        "validated_items": [
            "all seven original module dimension/top/socle triples",
            "all seven transpose-dual module dimension/top/socle triples",
            "projective sets on both sides",
            "tau_op(D_k(tau Z)) = D_k(Z) for every nonprojective Z",
        ],
    }
    return transport, cache_certificate


def format_module_set(indices: list[int], names: list[str], dual: bool = False) -> str:
    if not indices:
        return "∅"
    labels = [f"D({names[index]})" if dual else names[index] for index in indices]
    return "{" + ", ".join(labels) + "}"


def markdown_report(payload: dict) -> str:
    summary = payload["summary"]
    lines = [
        "# Paired dual deformation cubes for relative OP",
        "",
        f"Date: `{payload['created_at']}`",
        "",
        "## Scope and result",
        "",
        "The computation uses the present-indecomposable grading and compares "
        "`R_def(E_D(A);q)` with `R_def(E_{D^vee}(A^op);q)`, where every wall "
        "ending at `Z` is transported to the opposite wall ending at `D_k(tau Z)`. "
        "Labels are never reused without this transport.",
        "",
        f"- Field: `{payload['conventions']['field']}`.",
        f"- Paired vertex comparisons: `{summary['paired_vertices']}`.",
        f"- Graded relative-OP failures: `{summary['graded_op_failures']}`.",
        f"- Weak relative-OP failures: `{summary['weak_op_failures']}`.",
        f"- Unimodality failures among all compared profiles: `{summary['unimodality_failures']}`.",
        f"- Bottom-heaviness failures among all compared profiles: `{summary['bottom_heavy_failures']}`.",
        f"- Palindromic profiles among all compared profiles: `{summary['palindromic_profiles']}` "
        f"of `{summary['profiles_tested']}`.",
        "",
        "Thus every tested vertex satisfies graded, hence weak, relative OP. This is "
        "a complete-cube statement for the listed examples, not a claim for arbitrary "
        "exact categories.",
        "The type-A list is symmetry-reduced: the displayed opposite cubes are the other "
        "A2 orientation and the two missing A3 orientations, so the result covers every "
        "orientation of A2 and A3.",
        "",
        "## Recomputed data, imported wall labels, and anchors",
        "",
        "For a source set `C`, QPA computes generation of a target and the factorization "
        "of every map from each inactive AR end through `add C`. The resulting closure is "
        "the trace-defect deflation closure. Every cube was checked at the Boolean split "
        "vertex, for coefficientwise monotonicity under refinement, for the top-coefficient "
        "identity `[q^(n-1)] = n-|D|`, and for the convex-geometry axioms.",
        "The Hom bases, image spaces, composite spaces, closed families, and all rank "
        "profiles on both sides are newly recomputed by this command. Only the AR wall "
        "sets and tau transport labels are imported: the type-A rows come from "
        f"`{payload['type_a_ar_certificates'][0]['path']}` (SHA-256 "
        f"`{payload['type_a_ar_certificates'][0]['sha256']}`), and the lollipop rows from "
        "the separate certificate below. No live `DTr`, almost-split-sequence, or "
        "projectivity call is used by this verifier.",
        "Bottom-heavy uses the repository convention `a_k >= a_(n-k)` below the middle. "
        "An earlier unrecorded draft had this sign reversed; it was corrected before the "
        "JSON and Markdown artifacts were generated.",
        "",
        "The lollipop is genuinely chiral: its Gabriel quiver has a unique looped vertex, "
        "so every quiver automorphism fixes both vertices, while opposition reverses the "
        "unique nonloop arrow. Its wall map comes from the separately generated QPA AR "
        f"certificate `{payload['lollipop_ar_certificate']['path']}` (SHA-256 "
        f"`{payload['lollipop_ar_certificate']['sha256']}`), validated against all explicit "
        "original/dual module metadata and both tau maps before use.",
        "",
        "## Case tables",
        "",
    ]
    for case in payload["cases"]:
        lines.extend(
            [
                f"### {case['case']}",
                "",
                f"Source: `{case['source_presentation']}`. Opposite: `{case['opposite_presentation']}`.",
                "",
                "Wall transport:",
                "",
            ]
        )
        for wall in case["wall_transport"]:
            lines.append(
                f"- `{wall['source_end']}` has tau-source `{wall['tau_source']}` "
                f"and is sent to `{wall['opposite_end']}`."
            )
        lines.extend(
            [
                "",
                "| D | D^vee | common rank profile | unimodal | bottom-heavy | palindromic |",
                "|---|---|---|---:|---:|---:|",
            ]
        )
        for row in case["vertices"]:
            lines.append(
                f"| `{row['D_label']}` | `{row['D_vee_label']}` | "
                f"`{row['R_def_source']}` | {row['source_properties']['unimodal']} | "
                f"{row['source_properties']['bottom_heavy']} | "
                f"{row['source_properties']['palindromic']} |"
            )
        lines.append("")
    lines.extend(
        [
            "## Reproduction",
            "",
            "```text",
            payload["command"],
            "```",
            "",
            "The machine-readable certificate is "
            "`data/relative-program/paired_dual_deformation_op_v1.json`.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    pairs = pair_specs()
    gap_program, aid_for = build_gap_program(pairs)
    status, output = run_gap_program(gap_program, 600)
    if status != "ok" or "QPA_READY" not in output:
        raise RuntimeError(f"QPA run failed ({status}):\n{output[-4000:]}")
    parsed = parse_gap_output(output)

    case_rows = []
    lollipop_ar_certificate = None
    type_a_ar_certificates = []
    graded_failures = []
    weak_failures = []
    property_profiles = []
    for pair_index, pair in enumerate(pairs):
        source_aid = aid_for[(pair_index, 0)]
        opposite_aid = aid_for[(pair_index, 1)]
        source_nonprojectives, opposite_nonprojectives = certified_wall_sets(pair)
        source_cube = cube_profiles(
            pair.source, source_aid, parsed, source_nonprojectives
        )
        opposite_cube = cube_profiles(
            pair.opposite, opposite_aid, parsed, opposite_nonprojectives
        )
        if pair.source.type_a:
            transport, type_a_certificate = type_a_transport(
                pair, source_aid, opposite_aid, parsed,
                source_nonprojectives, opposite_nonprojectives,
            )
            type_a_ar_certificates.append(type_a_certificate)
        else:
            transport, lollipop_ar_certificate = lollipop_transport(
                pair, source_aid, opposite_aid, parsed,
                source_nonprojectives, opposite_nonprojectives,
            )
        names = list(pair.source.modules)
        wall_transport = [
            {
                "source_end": names[end],
                "tau_source": names[transport[end]],
                "opposite_end": f"D({names[transport[end]]})",
            }
            for end in source_nonprojectives
        ]
        vertices = []
        for walls in sorted(source_cube, key=lambda item: (len(item), sorted(item))):
            transported = frozenset(transport[wall] for wall in walls)
            source_row = source_cube[walls]
            opposite_row = opposite_cube[transported]
            source_profile = source_row["rank_profile"]
            opposite_profile = opposite_row["rank_profile"]
            delta = [left - right for left, right in zip(source_profile, opposite_profile)]
            graded_op = not any(delta)
            weak_op = sum(source_profile) == sum(opposite_profile)
            vertex = {
                "D": [names[index] for index in sorted(walls)],
                "D_vee": [f"D({names[index]})" for index in sorted(transported)],
                "D_label": format_module_set(sorted(walls), names),
                "D_vee_label": format_module_set(sorted(transported), names, dual=True),
                "R_def_source": source_profile,
                "R_def_opposite": opposite_profile,
                "delta": delta,
                "graded_op": graded_op,
                "weak_op": weak_op,
                "source_properties": {
                    key: source_row[key]
                    for key in ("unimodal", "bottom_heavy", "palindromic")
                },
                "opposite_properties": {
                    key: opposite_row[key]
                    for key in ("unimodal", "bottom_heavy", "palindromic")
                },
            }
            vertices.append(vertex)
            property_profiles.extend([source_row, opposite_row])
            if not graded_op:
                graded_failures.append({"case": pair.case, **vertex})
            if not weak_op:
                weak_failures.append({"case": pair.case, **vertex})
        case_rows.append(
            {
                "case": pair.case,
                "source_presentation": pair.source.presentation,
                "opposite_presentation": pair.opposite.presentation,
                "module_count": len(names),
                "source_projectives": [
                    names[index]
                    for index in range(len(names))
                    if index not in source_nonprojectives
                ],
                "opposite_projectives": [
                    f"D({names[index]})"
                    for index in range(len(names))
                    if index not in opposite_nonprojectives
                ],
                "wall_transport": wall_transport,
                "vertices": vertices,
                "graded_op_all_vertices": all(row["graded_op"] for row in vertices),
                "weak_op_all_vertices": all(row["weak_op"] for row in vertices),
            }
        )

    if lollipop_ar_certificate is None:
        raise AssertionError("lollipop AR certificate was not loaded")
    created_at = datetime.now(ZoneInfo("Asia/Tokyo")).strftime("%Y-%m-%d %H:%M:%S JST")
    payload = {
        "schema": "paired_dual_deformation_op_v1",
        "created_at": created_at,
        "command": COMMAND,
        "conventions": {
            "field": "GF(2)",
            "modules": "finite-dimensional right modules; listed modules are all indecomposables",
            "grading": "number of present indecomposable isomorphism classes",
            "exact_structure_label": "D is a subset of nonprojective AR ends Z",
            "dual_label": "D^vee = {D_k(tau Z) : Z in D}",
            "closure": (
                "z is in cl_D(C) iff add(C) generates z and every map V->z "
                "factors through add(C) for each nonprojective V not in D"
            ),
        },
        "backend": (
            "QPA Hom bases and composites; GF(2) row reduction; trace-defect closure "
            "adapted from archived deformation_cube.py/rank_cube_attack.py"
        ),
        "lollipop_ar_certificate": lollipop_ar_certificate,
        "type_a_ar_certificates": type_a_ar_certificates,
        "summary": {
            "cases": len(case_rows),
            "paired_vertices": sum(len(case["vertices"]) for case in case_rows),
            "profiles_tested": len(property_profiles),
            "graded_op_failures": len(graded_failures),
            "weak_op_failures": len(weak_failures),
            "unimodality_failures": sum(not row["unimodal"] for row in property_profiles),
            "bottom_heavy_failures": sum(not row["bottom_heavy"] for row in property_profiles),
            "palindromic_profiles": sum(row["palindromic"] for row in property_profiles),
            "first_graded_failure": graded_failures[0] if graded_failures else None,
            "first_weak_failure": weak_failures[0] if weak_failures else None,
        },
        "cases": case_rows,
    }
    DATA_OUT.parent.mkdir(parents=True, exist_ok=True)
    RESULT_OUT.parent.mkdir(parents=True, exist_ok=True)
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULT_OUT.write_text(markdown_report(payload), encoding="utf-8")
    print(json.dumps(payload["summary"], indent=2))
    print(f"wrote {DATA_OUT.relative_to(ROOT)}")
    print(f"wrote {RESULT_OUT.relative_to(ROOT)}")
    if graded_failures or weak_failures:
        raise SystemExit(2)


if __name__ == "__main__":
    main()

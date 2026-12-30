from __future__ import annotations

import json
import os
import subprocess
import tempfile
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import networkx as nx


from .paths import REPO_ROOT
TRACE_TOP_UTILS = REPO_ROOT / "lib" / "gap" / "trace_top_utils.g"
STRONG_SPERNER_SCRIPT = REPO_ROOT / "lib" / "sage" / "exact_strong_sperner.sage.py"


@dataclass(frozen=True)
class ModuleData:
    index: int
    dimension_vector: list[int]
    top_vector: list[int]


@dataclass(frozen=True)
class NormalityCheck:
    lower_rank: int
    lower_size: int
    upper_size: int
    max_violation: int
    normal: bool
    witness_lower_bitmasks: list[int]
    witness_upper_bitmasks: list[int]


def repo_path(path: Path) -> Path:
    return path if path.is_absolute() else REPO_ROOT / path


def load_config(path: Path) -> dict[str, Any]:
    return json.loads(repo_path(path).read_text(encoding="utf-8"))


def gap_list(values: list[str]) -> str:
    if not values:
        return "[]"
    return "[" + ", ".join(values) + "]"


def gap_arrow_list(arrows: list[dict[str, Any]]) -> str:
    return gap_list(
        [
            f'[{arrow["source"]}, {arrow["target"]}, "{arrow["name"]}"]'
            for arrow in arrows
        ]
    )


def relation_name(relation: dict[str, Any]) -> str:
    if "name" in relation:
        return str(relation["name"])
    if "path" in relation:
        return "_".join(relation["path"])
    return str(relation["code"]).replace(" ", "")


def relation_code(relation: dict[str, Any]) -> str:
    if "code" in relation:
        return str(relation["code"])
    path = relation["path"]
    factors = [f"KQ.{arrow}" for arrow in path]
    return " * ".join(factors)


def config_relation_case(config: dict[str, Any]) -> str:
    relations = config.get("relations", [])
    return ",".join(relation_name(relation) for relation in relations) or "none"


def config_relation_label(config: dict[str, Any]) -> str:
    relations = config.get("relations", [])
    return ",".join(relation_code(relation) for relation in relations) or "none"


def config_quiver_label(config: dict[str, Any]) -> str:
    return ",".join(
        f'{arrow["source"]}->{arrow["target"]}:{arrow["name"]}'
        for arrow in config["arrows"]
    )


def config_field_size(config: dict[str, Any]) -> int:
    field = str(config.get("field", "GF(2)"))
    if field.startswith("GF(") and field.endswith(")"):
        return int(field[3:-1])
    raise ValueError(f"unsupported field label: {field}")


def monomial_string_certificate(config: dict[str, Any]) -> dict[str, Any]:
    vertices = int(config.get("vertices", 0))
    arrows = {
        str(arrow["name"]): (int(arrow["source"]), int(arrow["target"]))
        for arrow in config.get("arrows", [])
    }
    relation_paths: list[tuple[str, ...]] = []
    relations: set[tuple[str, str]] = set()
    for relation in config.get("relations", []):
        path = relation.get("path")
        if path is None or len(path) < 2:
            return {
                "supported": False,
                "reason": "only monomial path relations of length at least 2 are supported",
            }
        relation_path = tuple(str(arrow) for arrow in path)
        relation_paths.append(relation_path)
        if len(relation_path) == 2:
            relations.add((relation_path[0], relation_path[1]))

    incoming: dict[int, list[str]] = {}
    outgoing: dict[int, list[str]] = {}
    for name, (source, target) in arrows.items():
        outgoing.setdefault(source, []).append(name)
        incoming.setdefault(target, []).append(name)
    vertex_ok = all(len(names) <= 2 for names in incoming.values()) and all(
        len(names) <= 2 for names in outgoing.values()
    )

    arrow_ok = True
    for first, (_source, middle) in arrows.items():
        continuations = [
            second
            for second, (second_source, _second_target) in arrows.items()
            if second_source == middle
        ]
        allowed_after = [
            second
            for second in continuations
            if not monomial_path_zero((first, second), relation_paths)
        ]
        killed_after = [
            second
            for second in continuations
            if monomial_path_zero((first, second), relation_paths)
        ]
        if len(allowed_after) > 1 or len(killed_after) > 1:
            arrow_ok = False

        predecessors = [
            predecessor
            for predecessor, (_pre_source, pre_target) in arrows.items()
            if pre_target == arrows[first][0]
        ]
        allowed_before = [
            predecessor
            for predecessor in predecessors
            if not monomial_path_zero((predecessor, first), relation_paths)
        ]
        killed_before = [
            predecessor
            for predecessor in predecessors
            if monomial_path_zero((predecessor, first), relation_paths)
        ]
        if len(allowed_before) > 1 or len(killed_before) > 1:
            arrow_ok = False

    string_like = vertex_ok and arrow_ok
    length_2_monomial = all(len(path) == 2 for path in relation_paths)
    if length_2_monomial:
        has_band, band_witness = monomial_band_witness(arrows, relations)
    else:
        has_band, band_witness = monomial_general_band_witness(arrows, relation_paths)
    string_module_count = None
    if string_like and not has_band:
        if length_2_monomial:
            string_module_count = monomial_string_module_count(vertices, arrows, relations)
            count_method = "string_paths_mod_inverse"
        else:
            string_module_count = monomial_general_string_module_count(vertices, arrows, relation_paths)
            count_method = "string_automaton_mod_inverse"
    else:
        count_method = None
    return {
        "supported": True,
        "length_2_monomial": length_2_monomial,
        "max_relation_length": max((len(path) for path in relation_paths), default=0),
        "string_algebra_conditions": string_like,
        "has_band": has_band,
        "band_witness": band_witness,
        "string_module_count": string_module_count,
        "string_module_count_method": count_method if string_module_count is not None else None,
        "representation_finite_by_string_no_band": string_like and not has_band,
    }


def monomial_path_zero(path: tuple[str, ...], relation_paths: list[tuple[str, ...]]) -> bool:
    for relation in relation_paths:
        if len(relation) > len(path):
            continue
        for start in range(0, len(path) - len(relation) + 1):
            if path[start : start + len(relation)] == relation:
                return True
    return False


def monomial_letter_adjacency(
    arrows: dict[str, tuple[int, int]],
    relations: set[tuple[str, str]],
) -> dict[str, list[str]]:
    letters: list[tuple[str, int, int, int, str]] = []
    for name, (source, target) in arrows.items():
        letters.append((name, source, target, 1, name))
        letters.append((f"{name}^-1", target, source, -1, name))

    def valid_pair(first: tuple[str, int, int, int, str], second: tuple[str, int, int, int, str]) -> bool:
        _first_name, _first_source, first_target, first_sign, first_base = first
        _second_name, second_source, _second_target, second_sign, second_base = second
        if first_target != second_source:
            return False
        if first_base == second_base and first_sign == -second_sign:
            return False
        if first_sign == 1 and second_sign == 1 and (first_base, second_base) in relations:
            return False
        if first_sign == -1 and second_sign == -1 and (second_base, first_base) in relations:
            return False
        return True

    adjacency: dict[str, list[str]] = {letter[0]: [] for letter in letters}
    for first in letters:
        for second in letters:
            if valid_pair(first, second):
                adjacency[first[0]].append(second[0])
    return adjacency


def monomial_band_witness(arrows: dict[str, tuple[int, int]], relations: set[tuple[str, str]]) -> tuple[bool, list[str]]:
    adjacency = monomial_letter_adjacency(arrows, relations)
    state = {name: 0 for name in adjacency}
    stack: list[str] = []

    def visit(name: str) -> list[str] | None:
        state[name] = 1
        stack.append(name)
        for neighbor in adjacency[name]:
            if state[neighbor] == 0:
                found = visit(neighbor)
                if found is not None:
                    return found
            elif state[neighbor] == 1:
                return stack[stack.index(neighbor):] + [neighbor]
        stack.pop()
        state[name] = 2
        return None

    for name in adjacency:
        if state[name] == 0:
            found = visit(name)
            if found is not None:
                return True, found
    return False, []


def monomial_string_module_count(
    vertices: int,
    arrows: dict[str, tuple[int, int]],
    relations: set[tuple[str, str]],
) -> int | None:
    adjacency = monomial_letter_adjacency(arrows, relations)
    state = {name: 0 for name in adjacency}
    memo: dict[str, int] = {}

    def path_count_from(name: str) -> int | None:
        if state[name] == 1:
            return None
        if state[name] == 2:
            return memo[name]
        state[name] = 1
        total = 1
        for neighbor in adjacency[name]:
            neighbor_count = path_count_from(neighbor)
            if neighbor_count is None:
                return None
            total += neighbor_count
        state[name] = 2
        memo[name] = total
        return total

    directed_path_count = 0
    for name in adjacency:
        count = path_count_from(name)
        if count is None:
            return None
        directed_path_count += count
    if directed_path_count % 2 != 0:
        raise ValueError("nontrivial string path count should be even under inverse pairing")
    return vertices + directed_path_count // 2


GeneralLetter = tuple[str, int, int, int, str]


def monomial_general_letters(arrows: dict[str, tuple[int, int]]) -> dict[str, GeneralLetter]:
    letters: dict[str, GeneralLetter] = {}
    for name, (source, target) in arrows.items():
        letters[name] = (name, source, target, 1, name)
        letters[f"{name}^-1"] = (f"{name}^-1", target, source, -1, name)
    return letters


def monomial_general_valid_append(
    suffix: tuple[str, ...],
    next_name: str,
    *,
    letters: dict[str, GeneralLetter],
    relation_paths: list[tuple[str, ...]],
) -> bool:
    next_letter = letters[next_name]
    if suffix:
        previous = letters[suffix[-1]]
        if previous[2] != next_letter[1]:
            return False
        if previous[4] == next_letter[4] and previous[3] == -next_letter[3]:
            return False

    candidate = suffix + (next_name,)
    for relation in relation_paths:
        length = len(relation)
        if len(candidate) < length:
            continue
        tail = candidate[-length:]
        tail_letters = [letters[name] for name in tail]
        signs = [letter[3] for letter in tail_letters]
        bases = tuple(letter[4] for letter in tail_letters)
        if all(sign == 1 for sign in signs) and bases == relation:
            return False
        if all(sign == -1 for sign in signs) and tuple(reversed(bases)) == relation:
            return False
    return True


def monomial_general_next_states(
    state: tuple[str, ...],
    *,
    letters: dict[str, GeneralLetter],
    relation_paths: list[tuple[str, ...]],
    max_suffix: int,
) -> list[tuple[str, ...]]:
    next_states: list[tuple[str, ...]] = []
    for next_name in letters:
        if not monomial_general_valid_append(
            state,
            next_name,
            letters=letters,
            relation_paths=relation_paths,
        ):
            continue
        next_state = (state + (next_name,))[-max_suffix:]
        next_states.append(next_state)
    return next_states


def monomial_general_band_witness(
    arrows: dict[str, tuple[int, int]],
    relation_paths: list[tuple[str, ...]],
) -> tuple[bool, list[str]]:
    letters = monomial_general_letters(arrows)
    max_suffix = max((len(path) - 1 for path in relation_paths), default=1)
    state: dict[tuple[str, ...], int] = {}
    stack: list[tuple[str, ...]] = []

    def visit(current: tuple[str, ...]) -> list[str] | None:
        state[current] = 1
        stack.append(current)
        for neighbor in monomial_general_next_states(
            current,
            letters=letters,
            relation_paths=relation_paths,
            max_suffix=max_suffix,
        ):
            if state.get(neighbor, 0) == 0:
                found = visit(neighbor)
                if found is not None:
                    return found
            elif state[neighbor] == 1:
                return [" ".join(item) for item in stack[stack.index(neighbor) :] + [neighbor]]
        stack.pop()
        state[current] = 2
        return None

    for name in letters:
        initial = (name,)
        if state.get(initial, 0) == 0:
            found = visit(initial)
            if found is not None:
                return True, found
    return False, []


def monomial_general_string_module_count(
    vertices: int,
    arrows: dict[str, tuple[int, int]],
    relation_paths: list[tuple[str, ...]],
) -> int | None:
    letters = monomial_general_letters(arrows)
    max_suffix = max((len(path) - 1 for path in relation_paths), default=1)
    state: dict[tuple[str, ...], int] = {}
    memo: dict[tuple[str, ...], int] = {}

    def path_count_from(current: tuple[str, ...]) -> int | None:
        if state.get(current, 0) == 1:
            return None
        if state.get(current, 0) == 2:
            return memo[current]
        state[current] = 1
        total = 1
        for neighbor in monomial_general_next_states(
            current,
            letters=letters,
            relation_paths=relation_paths,
            max_suffix=max_suffix,
        ):
            neighbor_count = path_count_from(neighbor)
            if neighbor_count is None:
                return None
            total += neighbor_count
        state[current] = 2
        memo[current] = total
        return total

    directed_path_count = 0
    for name in letters:
        count = path_count_from((name,))
        if count is None:
            return None
        directed_path_count += count
    if directed_path_count % 2 != 0:
        raise ValueError("nontrivial string path count should be even under inverse pairing")
    return vertices + directed_path_count // 2


def gap_relation_list(config: dict[str, Any]) -> str:
    return gap_list([relation_code(relation) for relation in config.get("relations", [])])


def make_gap_program(config: dict[str, Any]) -> str:
    case = config["case"]
    vertices = int(config["vertices"])
    arrows = gap_arrow_list(config["arrows"])
    relations = gap_relation_list(config)
    field = config.get("field", "GF(2)")
    field_size = config_field_size(config)

    emit_call = f"""EmitTraceTopData(
    A,
    "{case}",
    "{field}",
    "{config_quiver_label(config)}",
    "{config_relation_case(config)}",
    "{config_relation_label(config)}"
  );"""
    if "max_modules" in config:
        emit_call = f"""EmitTraceTopDataWithLimitAndFieldSize(
    A,
    "{case}",
    "{field}",
    "{config_quiver_label(config)}",
    "{config_relation_case(config)}",
    "{config_relation_label(config)}",
    {int(config["max_modules"])},
    {field_size}
  );"""
    else:
        emit_call = f"""EmitTraceTopDataWithFieldSize(
    A,
    "{case}",
    "{field}",
    "{config_quiver_label(config)}",
    "{config_relation_case(config)}",
    "{config_relation_label(config)}",
    {field_size}
  );"""

    return f"""LoadPackage("qpa");
Read("{TRACE_TOP_UTILS}");

F := GF({field_size});
Q := Quiver({vertices}, {arrows});
KQ := PathAlgebra(F, Q);
A := KQ / {relations};

if not IsFiniteDimensional(A) then
  Print("SKIP\\tfinite_dimensional\\tfalse\\n");
else
  {emit_call}
fi;

QUIT;
"""


def run_gap_program(program: str, timeout_seconds: int | None) -> tuple[str, str]:
    with tempfile.NamedTemporaryFile("w", suffix=".g", delete=False, encoding="utf-8") as handle:
        handle.write(program)
        handle.flush()
        temp_path = Path(handle.name)
    try:
        completed = subprocess.run(
            ["gap", "-q", str(temp_path)],
            cwd=REPO_ROOT,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout_seconds,
            check=False,
        )
        if completed.returncode != 0 or completed.stderr.strip():
            return "error", completed.stdout + completed.stderr
        return "ok", completed.stdout
    except subprocess.TimeoutExpired as exc:
        def _text(stream):
            if stream is None:
                return ""
            if isinstance(stream, bytes):
                return stream.decode(errors="replace")
            return stream
        return "timeout", _text(exc.stdout) + _text(exc.stderr)
    finally:
        temp_path.unlink(missing_ok=True)


def run_gap_config(config: dict[str, Any], timeout_seconds: int | None) -> tuple[str, str]:
    return run_gap_program(make_gap_program(config), timeout_seconds)


def parse_vector(value: str) -> list[int]:
    if not value:
        return []
    return [int(part) for part in value.split(",")]


def parse_gap_output(text: str) -> tuple[dict[str, str], list[ModuleData], dict[tuple[int, int], int]]:
    summary: dict[str, str] = {}
    modules: list[ModuleData] = []
    traces: dict[tuple[int, int], int] = {}

    logical_lines: list[str] = []
    pending = ""
    for raw_line in text.splitlines():
        pending += raw_line
        if pending.endswith("\\"):
            pending = pending[:-1]
            continue
        logical_lines.append(pending)
        pending = ""
    if pending:
        logical_lines.append(pending)

    for raw_line in logical_lines:
        line = raw_line.strip()
        if not line:
            continue
        parts = line.split("\t")
        if parts[0] == "SUMMARY":
            if len(parts) != 3:
                raise ValueError(f"unexpected SUMMARY row: {raw_line}")
            summary[parts[1]] = parts[2]
        elif parts[0] == "MODULE":
            if len(parts) != 4:
                raise ValueError(f"unexpected MODULE row: {raw_line}")
            modules.append(ModuleData(int(parts[1]), parse_vector(parts[2]), parse_vector(parts[3])))
        elif parts[0] == "TRACE":
            if len(parts) != 5:
                raise ValueError(f"unexpected TRACE row: {raw_line}")
            traces[(int(parts[1]), int(parts[2]))] = int(parts[3])
        elif parts[0] == "SKIP":
            summary["skip_reason"] = "\t".join(parts[1:])
        else:
            raise ValueError(f"unknown GAP output row: {raw_line}")

    return summary, modules, traces


def mask_vectors(mask: int, dimension: int, field_size: int = 2) -> list[list[int]]:
    vectors: list[list[int]] = []
    for value in range(field_size**dimension):
        if mask & (1 << value):
            current = value
            vector: list[int] = []
            for _ in range(dimension):
                vector.append(current % field_size)
                current //= field_size
            vectors.append(vector)
    return vectors


def vector_basis(vectors: list[list[int]], field_size: int) -> list[list[int]]:
    basis: list[list[int]] = []
    pivots: list[int] = []
    for vector in vectors:
        row = [entry % field_size for entry in vector]
        for pivot, basis_row in zip(pivots, basis):
            if row[pivot]:
                factor = row[pivot]
                row = [
                    (entry - factor * basis_entry) % field_size
                    for entry, basis_entry in zip(row, basis_row)
                ]
        if not any(row):
            continue
        pivot = next(index for index, entry in enumerate(row) if entry)
        inverse = pow(row[pivot], -1, field_size)
        row = [(entry * inverse) % field_size for entry in row]
        basis.append(row)
        pivots.append(pivot)
    return basis


def span_mask(vectors: list[list[int]], dimension: int, field_size: int = 2) -> int:
    basis = vector_basis(vectors, field_size)
    mask = 0
    for combo in range(field_size ** len(basis)):
        vector = [0] * dimension
        current = combo
        for row in basis:
            coefficient = current % field_size
            current //= field_size
            if coefficient:
                vector = [
                    (value + coefficient * row_value) % field_size
                    for value, row_value in zip(vector, row)
                ]
        value = sum(bit * (field_size**i) for i, bit in enumerate(vector))
        mask |= 1 << value
    return mask


def join_masks(a: int, b: int, dimension: int, field_size: int = 2) -> int:
    rows = [
        vector
        for vector in mask_vectors(a, dimension, field_size) + mask_vectors(b, dimension, field_size)
        if any(vector)
    ]
    return span_mask(rows, dimension, field_size)


def full_mask(dimension: int, field_size: int = 2) -> int:
    return (1 << (field_size**dimension)) - 1


def is_subspace_subset(a: int, b: int) -> bool:
    return (a & ~b) == 0


def closure(
    seed: int,
    modules: list[ModuleData],
    traces: dict[tuple[int, int], int],
    field_size: int = 2,
) -> int:
    top_dimensions = {module.index: sum(module.top_vector) for module in modules}
    closed = seed
    changed = True
    while changed:
        changed = False
        for target in modules:
            bit = 1 << (target.index - 1)
            if closed & bit:
                continue
            dimension = top_dimensions[target.index]
            joined = 1
            for source in modules:
                source_bit = 1 << (source.index - 1)
                if closed & source_bit:
                    joined = join_masks(
                        joined,
                        traces[(source.index, target.index)],
                        dimension,
                        field_size,
                    )
            if joined == full_mask(dimension, field_size):
                closed |= bit
                changed = True
    return closed


def closed_sets(
    modules: list[ModuleData],
    traces: dict[tuple[int, int], int],
    field_size: int = 2,
) -> list[int]:
    bottom = closure(0, modules, traces, field_size)
    found = {bottom}
    queue = [bottom]
    # Exact closure-system generation: every closed set is reached by adding
    # elements one at a time and closing, without scanning all 2^n subsets.
    while queue:
        current = queue.pop()
        for bit_index in range(len(modules)):
            bit = 1 << bit_index
            if current & bit:
                continue
            candidate = closure(current | bit, modules, traces, field_size)
            if candidate not in found:
                found.add(candidate)
                queue.append(candidate)
    return sorted(found, key=lambda mask: (mask.bit_count(), mask))


def semilattice(generators: list[int], dimension: int, field_size: int = 2) -> list[int]:
    masks = {1}
    changed = True
    while changed:
        changed = False
        for current in list(masks):
            for generator in generators:
                joined = join_masks(current, generator, dimension, field_size)
                if joined not in masks:
                    masks.add(joined)
                    changed = True
    return sorted(masks)


def coatoms(masks: list[int], full: int) -> list[int]:
    proper = [mask for mask in masks if mask != full]
    return [
        mask
        for mask in proper
        if not any(mask != other and is_subspace_subset(mask, other) for other in proper)
    ]


def dependency_edges(
    modules: list[ModuleData],
    traces: dict[tuple[int, int], int],
    field_size: int = 2,
) -> tuple[list[tuple[int, int]], dict[int, dict[str, Any]]]:
    top_dimensions = {module.index: sum(module.top_vector) for module in modules}
    edges: list[tuple[int, int]] = []
    local_data: dict[int, dict[str, Any]] = {}

    for target in modules:
        dimension = top_dimensions[target.index]
        lattice = semilattice(
            [traces[(source.index, target.index)] for source in modules],
            dimension,
            field_size,
        )
        local_coatoms = coatoms(lattice, full_mask(dimension, field_size))
        local_data[target.index] = {
            "semilattice_masks": lattice,
            "coatom_masks": local_coatoms,
            "mu": len(local_coatoms),
        }
        for source in modules:
            if source.index == target.index:
                continue
            tau = traces[(source.index, target.index)]
            if any(not is_subspace_subset(tau, coatom) for coatom in local_coatoms):
                edges.append((source.index, target.index))

    return sorted(edges), local_data


def find_cycle(node_count: int, edges: list[tuple[int, int]]) -> list[int] | None:
    adjacency: dict[int, list[int]] = {i: [] for i in range(1, node_count + 1)}
    for source, target in edges:
        adjacency[source].append(target)

    state = {i: 0 for i in range(1, node_count + 1)}
    stack: list[int] = []

    def visit(node: int) -> list[int] | None:
        state[node] = 1
        stack.append(node)
        for neighbor in adjacency[node]:
            if state[neighbor] == 0:
                found = visit(neighbor)
                if found is not None:
                    return found
            elif state[neighbor] == 1:
                start = stack.index(neighbor)
                return stack[start:] + [neighbor]
        stack.pop()
        state[node] = 2
        return None

    for node in range(1, node_count + 1):
        if state[node] == 0:
            found = visit(node)
            if found is not None:
                return found
    return None


def is_rank_symmetric(coefficients: list[int]) -> bool:
    return coefficients == list(reversed(coefficients))


def is_unimodal(coefficients: list[int]) -> bool:
    if not coefficients:
        return True
    peak_index = max(range(len(coefficients)), key=coefficients.__getitem__)
    return all(coefficients[i] <= coefficients[i + 1] for i in range(peak_index)) and all(
        coefficients[i] >= coefficients[i + 1] for i in range(peak_index, len(coefficients) - 1)
    )


def is_log_concave(coefficients: list[int]) -> bool:
    return all(
        coefficients[i] * coefficients[i] >= coefficients[i - 1] * coefficients[i + 1]
        for i in range(1, len(coefficients) - 1)
    )


def rank_levels(closed: list[int], module_count: int) -> list[list[int]]:
    levels = [[] for _ in range(module_count + 1)]
    for item in closed:
        levels[item.bit_count()].append(item)
    return levels


def upper_neighbors(lower: int, upper_rank_set: set[int], module_count: int) -> list[int]:
    return [
        candidate
        for bit_index in range(module_count)
        if not lower & (1 << bit_index)
        if (candidate := lower | (1 << bit_index)) in upper_rank_set
    ]


def normality_between_ranks(
    lower_rank: int, lower_level: list[int], upper_level: list[int], module_count: int
) -> NormalityCheck:
    lower_size = len(lower_level)
    upper_size = len(upper_level)
    if lower_size == 0 or upper_size == 0:
        return NormalityCheck(lower_rank, lower_size, upper_size, 0, True, [], [])

    upper_rank_set = set(upper_level)
    graph = nx.DiGraph()
    source = "source"
    sink = "sink"
    positive_total = upper_size * lower_size
    infinity = 2 * positive_total + 1

    for lower in lower_level:
        lower_node = ("L", lower)
        graph.add_edge(source, lower_node, capacity=upper_size)
        for upper in upper_neighbors(lower, upper_rank_set, module_count):
            graph.add_edge(lower_node, ("U", upper), capacity=infinity)

    for upper in upper_level:
        graph.add_edge(("U", upper), sink, capacity=lower_size)

    cut_value, (selected, _unselected) = nx.minimum_cut(graph, source, sink, capacity="capacity")
    max_closure_weight = positive_total - int(cut_value)
    witness_lower = sorted(node[1] for node in selected if isinstance(node, tuple) and node[0] == "L")
    witness_upper = sorted(node[1] for node in selected if isinstance(node, tuple) and node[0] == "U")

    return NormalityCheck(
        lower_rank=lower_rank,
        lower_size=lower_size,
        upper_size=upper_size,
        max_violation=max_closure_weight,
        normal=max_closure_weight <= 0,
        witness_lower_bitmasks=witness_lower if max_closure_weight > 0 else [],
        witness_upper_bitmasks=witness_upper if max_closure_weight > 0 else [],
    )


def normality_checks(closed: list[int], module_count: int) -> list[NormalityCheck]:
    levels = rank_levels(closed, module_count)
    return [
        normality_between_ranks(rank, levels[rank], levels[rank + 1], module_count)
        for rank in range(module_count)
    ]


def exact_width(closed: list[int]) -> int:
    left_nodes = [("L", index) for index in range(len(closed))]
    graph = nx.Graph()
    graph.add_nodes_from(left_nodes, bipartite=0)
    graph.add_nodes_from([("R", index) for index in range(len(closed))], bipartite=1)

    for lower_index, lower in enumerate(closed):
        for upper_index, upper in enumerate(closed):
            if lower_index != upper_index and lower & ~upper == 0:
                graph.add_edge(("L", lower_index), ("R", upper_index))

    matching = nx.algorithms.bipartite.maximum_matching(graph, top_nodes=left_nodes)
    return len(closed) - len(matching) // 2


def peck_status(symmetric: bool, unimodal: bool, sperner: bool, normal: bool, peck: bool | None) -> str:
    if peck is True:
        return "peck"
    if peck is False:
        return "not_peck"
    if not symmetric:
        return "not_peck_rank_not_symmetric"
    if not unimodal:
        return "not_peck_rank_not_unimodal"
    if not sperner:
        return "not_peck_not_sperner"
    if normal:
        return "peck_certified_by_normalized_matching"
    return "rank_ok_but_strong_sperner_unknown"


def polynomial_string(coefficients: list[int]) -> str:
    terms: list[str] = []
    for degree, coeff in enumerate(coefficients):
        if coeff == 0:
            continue
        if degree == 0:
            term = str(coeff)
        elif degree == 1:
            term = "q" if coeff == 1 else f"{coeff}q"
        else:
            term = f"q^{degree}" if coeff == 1 else f"{coeff}q^{degree}"
        terms.append(term)
    return " + ".join(terms)


def module_payload(modules: list[ModuleData]) -> list[dict[str, Any]]:
    return [
        {
            "index": module.index,
            "dimension_vector": module.dimension_vector,
            "top_vector": module.top_vector,
        }
        for module in modules
    ]


def build_payload(
    config: dict[str, Any],
    raw_output: str,
    *,
    gap_status: str = "ok",
    gap_output_tail: str | None = None,
) -> dict[str, Any]:
    if gap_status != "ok":
        return {
            "case": config["case"],
            "config": config,
            "gap_status": gap_status,
            "gap_output_tail": gap_output_tail,
        }

    if raw_output.startswith("SKIP"):
        return {
            "case": config["case"],
            "config": config,
            "gap_status": "skip",
            "skip_reason": raw_output.strip(),
        }

    summary, modules, traces = parse_gap_output(raw_output)
    field_size = config_field_size(config)
    closed = closed_sets(modules, traces, field_size)
    rank_counts = Counter(mask.bit_count() for mask in closed)
    rank_polynomial = [rank_counts[i] for i in range(len(modules) + 1)]
    edges, local_data = dependency_edges(modules, traces, field_size)
    edge_set = set(edges)
    mutual_pairs = [
        [source, target]
        for source, target in edges
        if source < target and (target, source) in edge_set
    ]
    cycle = find_cycle(len(modules), edges)
    normality = normality_checks(closed, len(modules))
    normalized_matching = all(check.normal for check in normality)
    symmetric = is_rank_symmetric(rank_polynomial)
    unimodal = is_unimodal(rank_polynomial)
    log_concave = is_log_concave(rank_polynomial)
    width = exact_width(closed)
    max_rank_size = max(rank_polynomial)
    sperner = width == max_rank_size
    strong_by_normality = normalized_matching
    peck_by_normality = symmetric and unimodal and sperner and strong_by_normality
    rank_or_sperner_obstruction = not symmetric or not unimodal or not sperner
    if strong_by_normality:
        strong_sperner: bool | None = True
    else:
        strong_sperner = None

    if peck_by_normality:
        peck: bool | None = True
        method = "normalized_matching"
    elif rank_or_sperner_obstruction:
        peck = False
        method = "rank_or_sperner_obstruction"
    else:
        peck = None
        method = "unresolved"

    return {
        "case": summary["case"],
        "config": config,
        "gap_status": "ok",
        "field": summary["field"],
        "field_size": field_size,
        "quiver": summary["quiver"],
        "relation_case": summary["relation_case"],
        "relation": summary["relation"],
        "monomial_string_certificate": monomial_string_certificate(config),
        "module_count": len(modules),
        "modules": module_payload(modules),
        "closed_set_count": len(closed),
        "closed_sets_bitmasks": closed,
        "rank_polynomial": rank_polynomial,
        "rank_polynomial_string": polynomial_string(rank_polynomial),
        "rank_symmetric": symmetric,
        "rank_unimodal": unimodal,
        "rank_log_concave": log_concave,
        "width": width,
        "max_rank_size": max_rank_size,
        "sperner": sperner,
        "normalized_matching": normalized_matching,
        "normality_checks": [
            {
                "lower_rank": check.lower_rank,
                "lower_size": check.lower_size,
                "upper_size": check.upper_size,
                "max_violation": check.max_violation,
                "normal": check.normal,
                "witness_lower_bitmasks": check.witness_lower_bitmasks,
                "witness_upper_bitmasks": check.witness_upper_bitmasks,
            }
            for check in normality
        ],
        "strong_sperner": strong_sperner,
        "peck": peck,
        "peck_method": method,
        "peck_status": peck_status(symmetric, unimodal, sperner, normalized_matching, peck),
        "dependency_edges": [{"source": source, "target": target} for source, target in edges],
        "mutual_dependency_pairs": mutual_pairs,
        "dependency_cycle": cycle,
        "supersolvable_by_dependency_acyclicity": cycle is None,
        "local_trace_top_data": local_data,
        "trace_top_masks": [
            {"source": source, "target": target, "mask": mask}
            for (source, target), mask in sorted(traces.items())
        ],
        "raw_gap_output": raw_output,
    }


def write_payload(payload: dict[str, Any], path: Path) -> None:
    path = repo_path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def run_sage_strong_sperner(input_path: Path, data_out: Path, result_out: Path) -> dict[str, Any]:
    input_path = repo_path(input_path)
    data_out = repo_path(data_out)
    result_out = repo_path(result_out)
    env = os.environ.copy()
    env["DOT_SAGE"] = "/tmp/sage"
    completed = subprocess.run(
        [
            "sage",
            str(STRONG_SPERNER_SCRIPT),
            "--input",
            str(input_path),
            "--data-out",
            str(data_out),
            "--result-out",
            str(result_out),
        ],
        cwd=REPO_ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
        env=env,
    )
    if completed.stderr.strip():
        raise RuntimeError(completed.stderr)
    output = json.loads(data_out.read_text(encoding="utf-8"))
    return output["analyses"][0]


def apply_exact_strong_sperner(payload: dict[str, Any], analysis: dict[str, Any]) -> dict[str, Any]:
    payload["strong_sperner"] = bool(analysis["strong_sperner"])
    payload["peck"] = bool(analysis["peck"])
    payload["peck_method"] = "greene_kleitman"
    payload["peck_status"] = peck_status(
        bool(payload["rank_symmetric"]),
        bool(payload["rank_unimodal"]),
        bool(payload["sperner"]),
        bool(payload["normalized_matching"]),
        bool(analysis["peck"]),
    )
    payload["strong_sperner_k_results"] = analysis["k_results"]
    payload["strong_sperner_seconds"] = analysis["seconds"]
    return payload


def should_run_exact_peck(payload: dict[str, Any], mode: str) -> bool:
    if payload.get("gap_status") != "ok":
        return False
    if mode == "always":
        return True
    if mode == "never":
        return False
    if mode != "auto":
        raise ValueError(f"unknown exact Peck mode: {mode}")
    return payload.get("peck") is None and payload.get("rank_symmetric") and payload.get("rank_unimodal")

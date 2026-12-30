"""Valid APR boundary and PDS braid certificate for a five-point incidence algebra.

Run at repository root:

    bash tools/uv-run python \
      experiments/incidence-op/n5_apr_boundary_braid_certificate.py
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib" / "python"))

from subcat.nonsb_op_test import (
    gap_program,
    minimal_fac_source_masks,
    minimal_sub_source_masks,
    pack_row,
    packed_basis,
    vector_space_full_mask,
)
from subcat.qpa_pipeline_lib import run_gap_program

CONFIG = {
    "vertices": ["0", "1", "2", "3", "4"],
    "arrows": [
        ["a0", "0", "1"],
        ["a1", "2", "3"],
        ["a2", "0", "2"],
        ["a3", "0", "4"],
        ["a4", "1", "3"],
    ],
    "mono": [],
    "bi": [[["a2", "a1"], ["a0", "a4"]]],
}
SIMPLE_PROJECTIVE = 4  # zero-based QPA projective/module index, vertex 4
SOURCE = ROOT / "data/incidence-op/finite_d_bruhat_interval_battery.json"
DEFAULT_JSON = ROOT / "data/incidence-op/n5_apr_boundary_braid_certificate.json"
DEFAULT_MD = ROOT / "results/incidence-op/n5_apr_boundary_braid_certificate.md"

BRAID_RELATIONS = [
    [12, 4, 13, 5], [13, 3, 14, 5, 15, 3], [1, 3, 2, 1],
    [2, 4, 3, 1], [3, 5, 4, 1], [4, 3, 5, 1],
    [5, 2, 6, 1, 7, 2], [7, 5, 8, 2], [8, 4, 9, 2],
    [9, 3, 10, 2, 11, 3], [11, 4, 12, 3, 13, 4],
    [13, 5, 14, 4], [14, 3, 15, 4, 16, 3],
    [12, 5, 13, 3, 14, 5], [11, 5, 12, 4],
    [16, 2, 17, 3, 18, 2],
]

BOUNDARY_PROFILE = [1, 4, 11, 23, 39, 58, 76, 90, 97, 95, 85, 69, 51, 34, 20, 10, 4, 1, 0]


def qpa_data():
    program = gap_program(CONFIG)
    projective_marker = "mods := ShallowCopy(IndecProjectiveModules(A));;"
    apr_probe = r'''
Pprobe := IndecProjectiveModules(A);;
Sprobe := Pprobe[5];;
Nprobe := TrD(Sprobe);;
Tprobe := DirectSumOfQPAModules(Concatenation(Pprobe{[1..4]}, [Nprobe]));;
Print("APR_HOM ", List(Pprobe, P -> Length(HomOverAlgebra(Nprobe, P))), "\n");
Print("APR_NDV ", DimensionVector(Nprobe), "\n");
'''
    program = program.replace(projective_marker, apr_probe + "\n" + projective_marker, 1)
    marker = 'Print("DIMS "'
    extra = (
        'for m in [1..n] do Print("DVEC ", m, " ", '
        'JoinStringsWithSeparator(List(DimensionVector(mods[m]), String), " "), '
        '"\\n"); od;\n'
    )
    program = program.replace(marker, extra + marker, 1)
    status, output = run_gap_program(program, 580)
    output = output.replace("\\\n", "")
    if status != "ok" or "CAPPED" in output:
        raise RuntimeError((status, output[-2000:]))
    apr_hom = tuple(parse_gap_list_after(output, "APR_HOM"))
    apr_ndv = tuple(parse_gap_list_after(output, "APR_NDV"))
    vectors = {}
    images = defaultdict(list)
    for line in output.splitlines():
        parts = line.split()
        if not parts:
            continue
        if parts[0] == "DVEC":
            vectors[int(parts[1]) - 1] = tuple(map(int, parts[2:]))
        elif parts[0] == "IMG":
            images[(int(parts[1]) - 1, int(parts[2]) - 1)].append(list(map(int, parts[3:])))
    ordered = [vectors[i] for i in range(len(vectors))]
    edges = {(s, t) for (s, t), rows in images.items() if s != t and rows}
    return ordered, edges, images, apr_hom, apr_ndv


def parse_gap_list_after(output, key):
    marker = key + " "
    start = output.index(marker) + len(marker)
    while output[start].isspace():
        start += 1
    depth = 0
    for stop in range(start, len(output)):
        if output[stop] == "[":
            depth += 1
        elif output[stop] == "]":
            depth -= 1
            if depth == 0:
                return ast.literal_eval(output[start:stop+1])
    raise RuntimeError(key)


def apr_qpa_data():
    program = gap_program(CONFIG)
    marker = "mods := ShallowCopy(IndecProjectiveModules(A));;"
    insertion = r'''
Pold := IndecProjectiveModules(A);;
Sold := Pold[5];;
Nold := TrD(Sold);;
Tmods := Concatenation(Pold{[1..4]}, [Nold]);;
Tsum := DirectSumOfQPAModules(Tmods);;
if TiltingModule(Tsum, 1) = false then Error("not tilting"); fi;
oldmods := ShallowCopy(IndecProjectiveModules(A));;
oldaddnew := function(U)
  if Dimension(U) = 0 then return false; fi;
  if ForAny(oldmods, V -> DimensionVector(V) = DimensionVector(U)
        and IsomorphicModules(V, U)) then return false; fi;
  Add(oldmods, U); return true;
end;;
for oldN in IndecInjectiveModules(A) do oldaddnew(oldN); od;
for oldN in SimpleModules(A) do oldaddnew(oldN); od;
oldchanged := true;;
while oldchanged and Length(oldmods) < 60 do
  oldchanged := false;; oldk := 1;;
  while oldk <= Length(oldmods) and Length(oldmods) < 60 do
    oldM := oldmods[oldk];
    if not IsProjectiveModule(oldM) then
      oldass := AlmostSplitSequence(oldM);
      if oldaddnew(Source(oldass[1])) then oldchanged := true; fi;
      for oldN in DecomposeModule(Range(oldass[1])) do
        if oldaddnew(oldN) then oldchanged := true; fi;
      od;
    fi;
    if not IsInjectiveModule(oldM) then
      if oldaddnew(TrD(oldM)) then oldchanged := true; fi;
    fi;
    oldk := oldk + 1;
  od;
od;
Print("APR_A_DVECS ", List(oldmods, DimensionVector), "\n");
Print("APR_F_DVECS ", List(oldmods,
  oldM -> List(Tmods, oldN -> Length(HomOverAlgebra(oldN, oldM)))), "\n");
B0 := EndOfBasicModuleAsQuiverAlgebra(Tmods);;
A := OppositeAlgebra(B0);;
'''
    program = program.replace(marker, insertion + "\n" + marker, 1)
    dmarker = 'Print("DIMS "'
    extra = (
        'for m in [1..n] do Print("DVEC ", m, " ", '
        'JoinStringsWithSeparator(List(DimensionVector(mods[m]), String), " "), '
        '"\\n"); od;\n'
    )
    program = program.replace(dmarker, extra + dmarker, 1)
    status, output = run_gap_program(program, 580)
    output = output.replace("\\\n", "")
    if status != "ok" or "CAPPED" in output:
        raise RuntimeError((status, output[-2000:]))
    old_vectors = [tuple(v) for v in parse_gap_list_after(output, "APR_A_DVECS")]
    f_vectors = [tuple(v) for v in parse_gap_list_after(output, "APR_F_DVECS")]
    vectors = {}
    images = defaultdict(list)
    for line in output.splitlines():
        parts = line.split()
        if not parts:
            continue
        if parts[0] == "DVEC":
            vectors[int(parts[1]) - 1] = tuple(map(int, parts[2:]))
        elif parts[0] == "IMG":
            images[(int(parts[1]) - 1, int(parts[2]) - 1)].append(list(map(int, parts[3:])))
    ordered = [vectors[i] for i in range(len(vectors))]
    return old_vectors, f_vectors, ordered, images


def subspace_mask(rows):
    vectors = [0]
    for row in rows:
        vectors += [vector ^ row for vector in vectors]
    return sum(1 << vector for vector in vectors)


def fac_rules(vectors, images):
    dimensions = [sum(v) for v in vectors]
    bases = {k: packed_basis([pack_row(row) for row in rows]) for k, rows in images.items()}
    sources = [[] for _ in vectors]
    for s in range(len(vectors)):
        for t in range(len(vectors)):
            basis = bases.get((s, t), [])
            if basis:
                contribution = subspace_mask(basis)
                if contribution != 1:
                    sources[t].append((s, contribution))
    return [minimal_fac_source_masks(items, dimensions[t]) for t, items in enumerate(sources)]


def sub_rules(vectors, images):
    dims = [sum(v) for v in vectors]
    sources = [[] for _ in vectors]
    for (target, source), rows0 in images.items():
        data = [pack_row(row) for row in rows0]
        dz = dims[target]
        combined = [0] * dz
        offset = 0
        nh = len(data) // dz if dz else 0
        for h in range(nh):
            block = data[h * dz:(h + 1) * dz]
            for r in range(dz):
                combined[r] |= block[r] << offset
            offset += dims[source]
        kernel = 0
        for vec in range(1 << dz):
            image = 0
            for r in range(dz):
                if vec & (1 << r):
                    image ^= combined[r]
            if image == 0:
                kernel |= 1 << vec
        if kernel != vector_space_full_mask(dz):
            sources[target].append((source, kernel))
    return [minimal_sub_source_masks(items, dims[t]) for t, items in enumerate(sources)]


def closed_family(rules):
    n = len(rules)
    return {
        state for state in range(1 << n)
        if all(state & (1 << t) or all(p & ~state for p in ps) for t, ps in enumerate(rules))
    }


def missing_family(rules):
    n = len(rules)
    full = (1 << n) - 1
    answer = set()
    for closed in range(1 << n):
        if all(closed & (1 << t) or all(p & ~closed for p in ps) for t, ps in enumerate(rules)):
            answer.add(full ^ closed)
    return answer


def right_simple(w, simple):
    answer = list(w)
    if simple < len(w) - 1:
        answer[simple], answer[simple + 1] = answer[simple + 1], answer[simple]
    else:
        answer[-2], answer[-1] = -answer[-1], -answer[-2]
    return tuple(answer)


def simple_root(rank, simple):
    root = [0] * rank
    if simple < rank - 1:
        root[simple], root[simple + 1] = 1, -1
    else:
        root[-2] = root[-1] = 1
    return tuple(root)


def act(w, vector):
    answer = [0] * len(vector)
    for i, coefficient in enumerate(vector):
        if coefficient:
            image = w[i]
            answer[abs(image) - 1] += coefficient * (1 if image > 0 else -1)
    return tuple(answer)


def transform(basis, vector):
    return tuple(sum(vector[i] * basis[i][j] for i in range(len(basis))) for j in range(len(basis)))


def hom_word_solutions(edges, roots, force_first, limit=100):
    n = len(roots)
    rank = len(roots[0])
    outgoing = defaultdict(list)
    indegree = [0] * n
    for s, t in edges:
        outgoing[s].append(t)
        indegree[t] += 1
    ready = {i for i in range(n) if indegree[i] == 0}
    order = []
    word = []
    solutions = []

    def visit(prefix):
        if len(solutions) >= limit:
            return
        if len(order) == n:
            solutions.append((tuple(order), tuple(word), prefix))
            return
        candidates = sorted(ready)
        if not order:
            candidates = [force_first] if force_first in ready else []
        root_to_simple = {act(prefix, simple_root(rank, i)): i for i in range(rank)}
        for module in candidates:
            simple = root_to_simple.get(roots[module])
            if simple is None:
                continue
            ready.remove(module)
            order.append(module)
            word.append(simple)
            new = []
            for target in outgoing[module]:
                indegree[target] -= 1
                if indegree[target] == 0:
                    ready.add(target)
                    new.append(target)
            visit(right_simple(prefix, simple))
            for target in new:
                ready.remove(target)
            for target in outgoing[module]:
                indegree[target] += 1
            word.pop()
            order.pop()
            ready.add(module)

    visit(tuple(range(1, rank + 1)))
    return solutions


def weyl_lengths(rank):
    identity = tuple(range(1, rank + 1))
    lengths = {identity: 0}
    queue = [identity]
    for w in queue:
        for s in range(rank):
            image = right_simple(w, s)
            if image not in lengths:
                lengths[image] = lengths[w] + 1
                queue.append(image)
    return lengths


def word_product(word, rank):
    result = tuple(range(1, rank + 1))
    for simple in word:
        result = right_simple(result, simple)
    return result


def rank_profile(family, maximum):
    counts = Counter(mask.bit_count() for mask in family)
    return [counts[degree] for degree in range(maximum + 1)]


def lex_before(left, right):
    bit = (left ^ right) & -(left ^ right)
    return bool(left & bit)


def sorted_supports(word, rank, lengths):
    identity = tuple(range(1, rank + 1))
    states = {identity: (0, 0)}
    for position, simple in enumerate(word):
        enlarged = dict(states)
        for w, (length, support) in states.items():
            image = right_simple(w, simple)
            if lengths[image] != length + 1:
                continue
            candidate = support | (1 << position)
            old = enlarged.get(image)
            if old is None or lex_before(candidate, old[1]):
                enlarged[image] = (length + 1, candidate)
        states = enlarged
    return {support for _, support in states.values()}


def sorted_state_map(word, rank, lengths):
    identity = tuple(range(1, rank + 1))
    states = {identity: (0, 0)}
    for position, simple in enumerate(word):
        enlarged = dict(states)
        for w, (length, support) in states.items():
            image = right_simple(w, simple)
            if lengths[image] != length + 1:
                continue
            candidate = support | (1 << position)
            old = enlarged.get(image)
            if old is None or lex_before(candidate, old[1]):
                enlarged[image] = (length + 1, candidate)
        states = enlarged
    return {element: support for element, (_length, support) in states.items()}


def transport_family(supports, order):
    return {sum(1 << order[p] for p in range(len(order)) if mask & (1 << p)) for mask in supports}


def compact_word(text):
    return tuple(int(letter) - 1 for letter in text)


def coordinate_rank_signature(family, coordinate, maximum):
    counts = Counter(mask.bit_count() for mask in family if mask & (1 << coordinate))
    return tuple(counts[degree] for degree in range(maximum + 1))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_MD)
    args = parser.parse_args()

    rank = 5
    identity = tuple(range(1, rank + 1))
    source_bytes = SOURCE.read_bytes()
    source = json.loads(source_bytes)
    row = next(
        item for item in source["rows"]
        if item["case"] == "poset_n5_01_02_03_04_13_23"
    )
    expected_vectors = [None] * row["module_count"]
    for item in row["matches"][0]["canonical_module_root_correspondence"]:
        expected_vectors[item["module_index_1based"] - 1] = tuple(item["dimension_vector"])

    vectors, edges, images, apr_hom, apr_ndv = qpa_data()
    assert vectors == expected_vectors
    assert len(vectors) == 18 and len(edges) == 92
    assert vectors[SIMPLE_PROJECTIVE] == (0, 0, 0, 0, 1)
    assert apr_hom == (0, 0, 0, 0, 0)
    assert apr_ndv == (1, 1, 1, 1, 0)
    qmissing = missing_family(fac_rules(vectors, images))
    assert len(qmissing) == row["q_closed_state_count"] == 1536
    lengths = weyl_lengths(rank)

    passing = {}
    embedding_records = []
    for match_index, match in enumerate(row["matches"]):
        for basis_index, basis0 in enumerate(match["compatible_tits_bases_vertex_order"]):
            basis = tuple(tuple(root) for root in basis0)
            roots = [transform(basis, vector) for vector in vectors]
            solutions = hom_word_solutions(edges, roots, SIMPLE_PROJECTIVE, limit=1)
            record = {
                "match_index_zero_based": match_index,
                "basis_index_zero_based": basis_index,
                "hom_word_starting_at_S_found": bool(solutions),
            }
            if solutions:
                order, word, product = solutions[0]
                supports = sorted_supports(word, rank, lengths)
                assert word_product(word, rank) == product
                assert transport_family(supports, order) == qmissing
                seen = set()
                first_modules = []
                for module, simple in zip(order, word):
                    if simple not in seen:
                        seen.add(simple)
                        first_modules.append(module)
                assert tuple(first_modules) == (4, 3, 1, 2, 0)
                passing[(match_index, basis_index)] = (basis, roots, order, word, supports)
                record.update({
                    "module_order_zero_based": order,
                    "word_1based": [simple + 1 for simple in word],
                    "word_compact": "".join(str(simple + 1) for simple in word),
                    "pds_count": len(supports),
                    "pds_vs_quotient_deletions_symmetric_difference": 0,
                    "first_occurrence_modules_zero_based": first_modules,
                })
            embedding_records.append(record)
    assert sorted(passing) == [(0, 0), (0, 1)]

    canonical_basis, old_roots, old_order, old_word, old_supports = passing[(0, 0)]
    _basis2, _roots2, alternate_order, alternate_word, alternate_supports = passing[(0, 1)]
    assert old_order == alternate_order == (
        4, 3, 1, 2, 13, 0, 8, 10, 11, 17, 12, 15, 16, 14, 6, 7, 9, 5
    )
    assert old_word == compact_word("134532154325435423")
    assert alternate_word == compact_word("135432145324534523")
    assert len(alternate_supports) == 1536

    tail_product = word_product(old_word[1:], rank)
    appended = [
        simple for simple in range(rank)
        if act(tail_product, simple_root(rank, simple))
        == simple_root(rank, old_word[0])
    ]
    assert appended == [1]
    rotated_word = old_word[1:] + tuple(appended)
    assert rotated_word == compact_word("345321543254354232")
    assert word_product(rotated_word, rank) == word_product(old_word, rank)
    rotated_supports = sorted_supports(rotated_word, rank, lengths)
    assert len(rotated_supports) == 1536

    cyclic_supports = {
        (mask >> 1) | ((mask & 1) << (len(old_word) - 1))
        for mask in old_supports
    }
    old_first_half = {mask for mask in old_supports if mask & 1}
    new_last_half = {
        mask for mask in rotated_supports
        if mask & (1 << (len(rotated_word) - 1))
    }
    cyclic_first_half = {
        (mask >> 1) | (1 << (len(old_word) - 1))
        for mask in old_first_half
    }
    assert len(cyclic_supports ^ rotated_supports) == 1488
    assert (len(old_first_half), len(new_last_half)) == (768, 168)
    assert len(cyclic_first_half ^ new_last_half) == 888

    commute_table = {
        (0, 0): (0, 0), (1, 0): (0, 1),
        (0, 1): (1, 0), (1, 1): (1, 1),
    }
    three_braid_table = {
        (0, 0, 0): (0, 0, 0),
        (1, 0, 0): (0, 1, 0),
        (0, 1, 0): (1, 0, 0),
        (1, 1, 0): (0, 1, 1),
        (0, 1, 1): (1, 1, 0),
        (1, 1, 1): (1, 1, 1),
    }
    current = list(old_word)
    braid_records = []
    for step, relation in enumerate(BRAID_RELATIONS, 1):
        before = tuple(current)
        positions = [relation[index] - 1 for index in range(0, len(relation), 2)]
        values = [relation[index] - 1 for index in range(1, len(relation), 2)]
        old_map = sorted_state_map(before, rank, lengths)
        before_letters = [current[position] + 1 for position in positions]
        for position, value in zip(positions, values):
            current[position] = value
        new_map = sorted_state_map(tuple(current), rank, lengths)
        assert old_map.keys() == new_map.keys()
        affected = sum(1 << position for position in positions)
        local = defaultdict(set)
        for element, old_mask in old_map.items():
            new_mask = new_map[element]
            assert (old_mask & ~affected) == (new_mask & ~affected)
            assert old_mask.bit_count() == new_mask.bit_count()
            old_bits = tuple(int(bool(old_mask & (1 << position))) for position in positions)
            new_bits = tuple(int(bool(new_mask & (1 << position))) for position in positions)
            local[old_bits].add(new_bits)
        assert all(len(values0) == 1 for values0 in local.values())
        table = {bits: next(iter(values0)) for bits, values0 in local.items()}
        assert table == (commute_table if len(positions) == 2 else three_braid_table)
        braid_records.append({
            "step": step,
            "positions_1based": [position + 1 for position in positions],
            "before_letters_1based": before_letters,
            "after_letters_1based": [current[position] + 1 for position in positions],
            "local_pds_support_map": {
                "".join(map(str, bits)): "".join(map(str, table[bits]))
                for bits in sorted(table)
            },
            "outside_positions_unchanged": True,
            "cardinality_preserved": True,
        })
    assert tuple(current) == rotated_word

    old_vectors, f_vectors, target_vectors, target_images = apr_qpa_data()
    assert old_vectors == vectors and len(target_vectors) == 18
    assert f_vectors[SIMPLE_PROJECTIVE] == (0, 0, 0, 0, 0)
    module_map = {}
    for old, f_vector in enumerate(f_vectors):
        if old == SIMPLE_PROJECTIVE:
            continue
        candidates = [
            target for target, vector in enumerate(target_vectors)
            if vector == f_vector
        ]
        assert len(candidates) == 1
        module_map[old] = candidates[0]
    assert module_map == {
        0: 0, 1: 1, 2: 2, 3: 3, 5: 5, 6: 6, 7: 7, 8: 4,
        9: 9, 10: 10, 11: 11, 12: 12, 13: 13, 14: 14, 15: 15,
        16: 16, 17: 17,
    }
    exceptional = sorted(set(range(len(target_vectors))) - set(module_map.values()))
    assert exceptional == [8]
    exceptional_module = exceptional[0]
    assert target_vectors[exceptional_module] == (0, 0, 0, 0, 1)

    full = (1 << len(vectors)) - 1
    old_q_closed = {full ^ missing for missing in qmissing}
    boundary = {
        sum(1 << module_map[module] for module in range(len(vectors)) if kept & (1 << module))
        for kept in old_q_closed
        if not kept & (1 << SIMPLE_PROJECTIVE)
    }
    target_sub = closed_family(sub_rules(target_vectors, target_images))
    target_qmissing = missing_family(fac_rules(target_vectors, target_images))
    assert len(target_sub) == len(target_qmissing) == 1536
    sub_avoid_e = {
        kept for kept in target_sub
        if not kept & (1 << exceptional_module)
    }
    old_q_avoid_s = {
        kept for kept in old_q_closed
        if not kept & (1 << SIMPLE_PROJECTIVE)
    }
    assert old_q_closed == old_q_avoid_s | {
        kept | (1 << SIMPLE_PROJECTIVE) for kept in old_q_avoid_s
    }
    assert target_sub == sub_avoid_e | {
        kept | (1 << exceptional_module) for kept in sub_avoid_e
    }
    boundary_profile = rank_profile(boundary, len(target_vectors))
    sub_avoid_profile = rank_profile(sub_avoid_e, len(target_vectors))
    old_quotient_profile = rank_profile(old_q_closed, len(vectors))
    target_submodule_profile = rank_profile(target_sub, len(target_vectors))
    assert len(boundary) == len(sub_avoid_e) == 768
    assert len(boundary ^ sub_avoid_e) == 1440
    assert boundary_profile == sub_avoid_profile == BOUNDARY_PROFILE
    assert old_quotient_profile == target_submodule_profile
    witness = min(boundary ^ sub_avoid_e)
    assert witness == 10 and witness not in boundary and witness in sub_avoid_e

    coordinates = [module for module in range(len(target_vectors)) if module != exceptional_module]
    boundary_signatures = {
        coordinate: coordinate_rank_signature(boundary, coordinate, len(target_vectors))
        for coordinate in coordinates
    }
    sub_signatures = {
        coordinate: coordinate_rank_signature(sub_avoid_e, coordinate, len(target_vectors))
        for coordinate in coordinates
    }
    signature_candidates = {
        coordinate: [
            target for target in coordinates
            if boundary_signatures[coordinate] == sub_signatures[target]
        ]
        for coordinate in coordinates
    }
    no_signature_candidate = [
        coordinate for coordinate, candidates in signature_candidates.items()
        if not candidates
    ]
    assert no_signature_candidate

    target_order = tuple(module_map[module] for module in old_order[1:]) + (exceptional_module,)
    assert target_order == (3, 1, 2, 13, 0, 4, 10, 11, 17, 12, 15, 16, 14, 6, 7, 9, 5, 8)
    assert transport_family(rotated_supports, target_order) == target_qmissing
    reverse_word = tuple(reversed(rotated_word))
    reverse_order = tuple(reversed(target_order))
    reverse_supports = sorted_supports(reverse_word, rank, lengths)
    target_full = (1 << len(target_vectors)) - 1
    target_sub_missing = {target_full ^ kept for kept in target_sub}
    assert reverse_word == compact_word("232453452345123543")
    assert transport_family(reverse_supports, reverse_order) == target_sub_missing

    old_state_map = sorted_state_map(old_word, rank, lengths)
    new_state_map = sorted_state_map(rotated_word, rank, lengths)
    first_coordinate_elements = {
        element for element, support in old_state_map.items() if support & 1
    }
    braid_transported_half = {
        new_state_map[element] for element in first_coordinate_elements
    }
    transported_final_bit_count = sum(
        bool(mask & (1 << (len(rotated_word) - 1)))
        for mask in braid_transported_half
    )
    assert len(braid_transported_half) == 768
    assert transported_final_bit_count == 168

    reflection = right_simple(identity, old_word[0])
    target_roots = {
        target: act(reflection, old_roots[old])
        for old, target in module_map.items()
    }
    target_roots[exceptional_module] = simple_root(rank, old_word[0])
    target_simple_basis = []
    for vertex in range(rank):
        unit = tuple(int(coordinate == vertex) for coordinate in range(rank))
        target_simple_basis.append(target_roots[target_vectors.index(unit)])
    target_simple_basis = tuple(target_simple_basis)
    assert target_simple_basis == canonical_basis
    actual_target_roots = [
        transform(target_simple_basis, vector) for vector in target_vectors
    ]
    assert all(
        actual_target_roots[module] == target_roots[module]
        for module in range(len(target_vectors))
    )
    inversion_roots = []
    prefix = identity
    for simple in rotated_word:
        inversion_roots.append(act(prefix, simple_root(rank, simple)))
        prefix = right_simple(prefix, simple)
    assert [target_roots[module] for module in target_order] == inversion_roots

    command = "bash tools/uv-run python experiments/incidence-op/n5_apr_boundary_braid_certificate.py"
    payload = build_payload(
        source_bytes=source_bytes,
        row=row,
        command=command,
        vectors=vectors,
        edges=edges,
        apr_hom=apr_hom,
        apr_ndv=apr_ndv,
        qmissing=qmissing,
        embedding_records=embedding_records,
        old_order=old_order,
        old_word=old_word,
        alternate_word=alternate_word,
        rotated_word=rotated_word,
        old_first_half=old_first_half,
        new_last_half=new_last_half,
        braid_records=braid_records,
        target_vectors=target_vectors,
        f_vectors=f_vectors,
        module_map=module_map,
        exceptional_module=exceptional_module,
        target_order=target_order,
        reverse_word=reverse_word,
        canonical_basis=canonical_basis,
        target_simple_basis=target_simple_basis,
        target_roots=target_roots,
        boundary=boundary,
        sub_avoid_e=sub_avoid_e,
        boundary_profile=boundary_profile,
        old_quotient_profile=old_quotient_profile,
        target_submodule_profile=target_submodule_profile,
        signature_candidates=signature_candidates,
        no_signature_candidate=no_signature_candidate,
        witness=witness,
        braid_transported_half=braid_transported_half,
        transported_final_bit_count=transported_final_bit_count,
    )
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n")
    args.out_md.write_text(build_markdown(payload))
    print(json.dumps({
        "status": "PASS",
        "case": row["case"],
        "old_word": payload["hom_words"]["canonical_word_compact"],
        "target_word": payload["valid_apr_hurwitz_move"]["rotated_word_compact"],
        "boundary_statewise_symmetric_difference": len(boundary ^ sub_avoid_e),
        "graded_profiles_equal": boundary_profile == sub_avoid_profile,
        "output_json": str(args.out_json),
        "output_md": str(args.out_md),
    }, indent=2))


def build_payload(**data):
    word_string = lambda word: "".join(str(simple + 1) for simple in word)
    boundary = data["boundary"]
    sub_avoid_e = data["sub_avoid_e"]
    witness = data["witness"]
    target_vectors = data["target_vectors"]
    exceptional = data["exceptional_module"]
    return {
        "schema": "incidence-op.n5-apr-boundary-braid-certificate.v1",
        "date": "2026-07-12",
        "case": data["row"]["case"],
        "command": data["command"],
        "conventions": {
            "field": "GF(2)",
            "module_indices": "zero-based in this JSON",
            "simple_reflection_indices": "one-based in recorded words",
            "PDS": "lexicographically first reduced support for each Bruhat interval element",
            "subcategory_masks": "bit i means indecomposable module i is present",
            "deletion_masks": "bit i means indecomposable module i is absent",
        },
        "inputs": {
            "source": str(SOURCE.relative_to(ROOT)),
            "source_sha256": hashlib.sha256(data["source_bytes"]).hexdigest(),
            "script": str(Path(__file__).resolve().relative_to(ROOT)),
            "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        },
        "old_algebra": {
            "quiver_and_relations": CONFIG,
            "indecomposable_count": len(data["vectors"]),
            "dimension_vectors_qpa_order": data["vectors"],
            "nonidentity_Hom_pair_count": len(data["edges"]),
            "simple_projective_S_zero_based": SIMPLE_PROJECTIVE,
            "S_dimension_vector": data["vectors"][SIMPLE_PROJECTIVE],
            "Hom_TrD_S_to_projectives_dimensions": data["apr_hom"],
            "TrD_S_dimension_vector": data["apr_ndv"],
            "quotient_closed_count": len(data["qmissing"]),
        },
        "hom_words": {
            "embedding_audit": data["embedding_records"],
            "canonical_module_order_zero_based": data["old_order"],
            "canonical_word_1based": [simple + 1 for simple in data["old_word"]],
            "canonical_word_compact": word_string(data["old_word"]),
            "alternate_word_1based": [simple + 1 for simple in data["alternate_word"]],
            "alternate_word_compact": word_string(data["alternate_word"]),
            "pds_equals_quotient_deletions_statewise": True,
        },
        "valid_apr_hurwitz_move": {
            "factorization": "omega = s_i v = v s_j",
            "i_1based": data["old_word"][0] + 1,
            "j_1based": data["rotated_word"][-1] + 1,
            "root_test": "v(alpha_j)=alpha_i",
            "rotated_word_1based": [simple + 1 for simple in data["rotated_word"]],
            "rotated_word_compact": word_string(data["rotated_word"]),
            "same_Weyl_element": True,
            "literal_cyclic_PDS_full_symmetric_difference": 1488,
            "old_first_coordinate_half_count": len(data["old_first_half"]),
            "new_last_coordinate_half_count": len(data["new_last_half"]),
            "literal_cyclic_half_symmetric_difference": 888,
        },
        "braid_transport": {
            "relation_count": len(data["braid_records"]),
            "relations": data["braid_records"],
            "final_word_is_rotated_word": True,
            "local_maps_are_context_free_and_rank_preserving": True,
        },
        "apr_target": {
            "indecomposable_count": len(target_vectors),
            "dimension_vectors_qpa_order": target_vectors,
            "old_to_target_nonexceptional_module_map": {
                str(old): target for old, target in data["module_map"].items()
            },
            "exceptional_E_zero_based": exceptional,
            "E_dimension_vector": target_vectors[exceptional],
            "F_S_dimension_vector": data["f_vectors"][SIMPLE_PROJECTIVE],
            "hom_order_zero_based": data["target_order"],
            "hom_word_1based": [simple + 1 for simple in data["rotated_word"]],
            "hom_word_PDS_equals_quotient_deletions_statewise": True,
            "reverse_word_1based": [simple + 1 for simple in data["reverse_word"]],
            "reverse_word_PDS_equals_submodule_deletions_statewise": True,
            "old_vertex_simple_root_basis_epsilon": data["canonical_basis"],
            "new_vertex_simple_root_basis_epsilon": data["target_simple_basis"],
            "root_transform_nonexceptional": "root(FX)=s_1(root(X))",
            "exceptional_root": "root(E)=alpha_1",
            "roots_in_target_hom_order_epsilon": [
                data["target_roots"][module] for module in data["target_order"]
            ],
        },
        "boundary_vs_submodule_avoid_E": {
            "boundary_definition": (
                "old quotient-closed kept sets avoiding S, transported on nonexceptionals"
            ),
            "boundary_count": len(boundary),
            "target_submodule_closed_avoiding_E_count": len(sub_avoid_e),
            "statewise_symmetric_difference": len(boundary ^ sub_avoid_e),
            "intersection_count": len(boundary & sub_avoid_e),
            "witness_mask_decimal": witness,
            "witness_modules_zero_based": [
                module for module in range(len(target_vectors))
                if witness & (1 << module)
            ],
            "witness_in_boundary": witness in boundary,
            "witness_in_target_submodule_closed_avoiding_E": witness in sub_avoid_e,
            "common_rank_profile": data["boundary_profile"],
            "old_quotient_closed_rank_profile": data["old_quotient_profile"],
            "target_submodule_closed_rank_profile": data["target_submodule_profile"],
            "cross_algebra_rank_profiles_equal": True,
            "coordinate_signature_candidates": {
                str(coordinate): candidates
                for coordinate, candidates in data["signature_candidates"].items()
            },
            "coordinates_with_no_signature_candidate": data["no_signature_candidate"],
            "no_coordinate_permutation_can_identify_the_families": True,
            "old_first_coordinate_PDS_half_transport_count": len(
                data["braid_transported_half"]
            ),
            "transported_half_with_new_final_coordinate_count": data[
                "transported_final_bit_count"
            ],
        },
        "checks": {
            "all_assertions_passed": True,
            "statewise_boundary_identity": False,
            "graded_boundary_identity": True,
        },
    }


def build_markdown(payload):
    old = payload["old_algebra"]
    words = payload["hom_words"]
    move = payload["valid_apr_hurwitz_move"]
    target = payload["apr_target"]
    boundary = payload["boundary_vs_submodule_avoid_E"]
    profile = boundary["common_rank_profile"]
    terms = []
    for degree, coefficient in enumerate(profile):
        if not coefficient:
            continue
        if degree == 0:
            terms.append(str(coefficient))
        elif degree == 1:
            terms.append("q" if coefficient == 1 else f"{coefficient}q")
        else:
            terms.append(f"q^{degree}" if coefficient == 1 else f"{coefficient}q^{degree}")
    return f"""# Valid APR boundary and PDS braid certificate (five-point incidence algebra)

Date: 2026-07-12

## Run

- Script: `experiments/incidence-op/n5_apr_boundary_braid_certificate.py`
- Command: `{payload['command']}`
- Source: `data/incidence-op/finite_d_bruhat_interval_battery.json`
- Conventions: GF(2); module indices are zero-based in JSON; reflection letters are one-based; PDS means the lexicographically first reduced support for each Bruhat element.

## Certified output

For the incidence algebra of the poset with covers `01,02,03,04,13,23`, QPA finds {old['indecomposable_count']} indecomposables. The simple projective is module {old['simple_projective_S_zero_based']}, and

`dim Hom(TrD(S),P_i) = {tuple(old['Hom_TrD_S_to_projectives_dimensions'])}`, `dim TrD(S) = {tuple(old['TrD_S_dimension_vector'])}`.

Thus this is a valid APR step. In the canonical type-D5 root embedding:

- old word: `{words['canonical_word_compact']}`;
- old module order: `{tuple(words['canonical_module_order_zero_based'])}`;
- target word: `{move['rotated_word_compact']}`;
- target module order: `{tuple(target['hom_order_zero_based'])}`.

Writing the old word as `omega=s_1 v`, the unique simple root satisfying `v(alpha_j)=alpha_1` is `j=2`; hence `omega=v s_2`. The target roots satisfy `root(FX)=s_1 root(X)` off the exceptional object and `root(E)=alpha_1`.

The 16 recorded commutation/three-braid moves carry the old word to the target word. At each move, the PDS support changes only on the braid positions by the standard rank-preserving local map. Literal cyclic rotation of support bits fails: its symmetric difference from target PDS supports is {move['literal_cyclic_PDS_full_symmetric_difference']}.

The target Hom-word PDS supports equal quotient-closed deletion sets statewise. The reversed word `{''.join(map(str, target['reverse_word_1based']))}` in reversed module order equals submodule-closed deletion sets statewise.

## Boundary test

The proposed statewise identity is false:

- transported old quotient boundary avoiding `S`: {boundary['boundary_count']} sets;
- target submodule-closed sets avoiding `E`: {boundary['target_submodule_closed_avoiding_E_count']} sets;
- symmetric difference: {boundary['statewise_symmetric_difference']} (intersection {boundary['intersection_count']});
- witness mask {boundary['witness_mask_decimal']}, i.e. target modules `{set(boundary['witness_modules_zero_based'])}`, lies only in the submodule-closed family.

No coordinate permutation repairs the identity: some one-coordinate rank signatures on the boundary have no signature match in the submodule family.

The graded identity nevertheless holds exactly, with common profile

`{profile}`

and polynomial

`{' + '.join(terms)}`.

Since `S` is a free quotient coordinate on the old side and `E` is a free submodule coordinate on the target side, this also gives equality of the full old quotient-closed and target submodule-closed rank profiles for this APR step.

All assertions passed.
"""


if __name__ == "__main__":
    main()

"""Faithful relative AR-defect hypergraph over the FL1 battery (both sides, one algebra).

Builds, for each battery algebra A (and its opposite as an apparatus check), the
level-1 faithful structure on BOTH sides of the SAME algebra:

  Q-side: core K_Q = ind Fac(inj) via the canonical trace test Tr_I(y) = y;
          outsider defects D(y) = y / Tr_I(y); kill edges x -> y given by
          Tr_I(y) + Tr_x(y) = y (equivalently y in Gen(I + x)); minimal
          families of outsiders whose traces jointly cover the defect
          (the faithful relative defect hypergraph); addable = no out-edge.
  S-side: dual structure via rejects r_P(y) (joint kernels of maps to
          projectives), computed DIRECTLY on the same module list: kill
          x -> y iff r_P(y) cap r_x(y) = 0; hyperedges dually.

Conventions: right modules over GF(2); quotient closure = quotients of DIRECT
SUMS (trace test; never single-module quotient tests); f^1 = number of addable
outsiders = coefficient of q^(m+1) in the faithful profile.

Cross-checks built in and asserted:
  - trace-test core == closure-iteration core (Q-side);
  - kill-edge addability == closure-based relative singleton (both sides);
  - S-side aggregates of A == Q-side aggregates of A^op (vector-space duality);
  - Ringel level-0: |K_Q| == |K_S| on every algebra.

Transport data (for the level-1 duality hunt): tau = DTr, tau^- = TrD, and
SigmaTau x = CoKernel(InjectiveEnvelope(DTr x)) — Ringel's Dη = Στ, the
canonical same-algebra equivalence L/P -> K/Q at level 0 (torsionless note,
Corollary 4) — recorded for every eligible module and evaluated on cores and
outsiders.

Run (from repo root):
    bash tools/uv-run python experiments/faithful-coefficient/faithful_defect_hypergraph_qpa.py \
        --cases A3_zigzag ... --out-json data/faithful-coefficient/<name>.json
Merge partial runs and emit the markdown summary:
    bash tools/uv-run python experiments/faithful-coefficient/faithful_defect_hypergraph_qpa.py \
        --merge data/faithful-coefficient/a.json data/faithful-coefficient/b.json \
        --out-json data/faithful-coefficient/faithful_defect_hypergraph.json \
        --out-md results/faithful-coefficient/faithful_defect_hypergraph.md
"""
from __future__ import annotations

import argparse
import itertools
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from subcat.nonsb_op_test import (
    add_to_packed_basis,
    gap_program,
    iter_bits,
    op_cfg,
    pack_row,
    packed_basis,
)
from subcat.qpa_pipeline_lib import run_gap_program

REPO_ROOT = Path(__file__).resolve().parents[2]

# The nine FL1 battery algebras (identical to faithful_second_coefficient_qpa.py).
CASES: dict[str, dict] = {
    "A3_zigzag": {
        "vertices": ["1", "2", "3"],
        "arrows": [("a", "1", "2"), ("b", "3", "2")],
        "mono": [],
        "bi": [],
    },
    "D4_hereditary": {
        "vertices": ["0", "1", "2", "3"],
        "arrows": [("a", "0", "1"), ("b", "0", "2"), ("c", "0", "3")],
        "mono": [],
        "bi": [],
    },
    "comm_square": {
        "vertices": ["1", "2", "3", "4"],
        "arrows": [
            ("a", "1", "2"),
            ("b", "1", "3"),
            ("c", "2", "4"),
            ("d", "3", "4"),
        ],
        "mono": [],
        "bi": [(["a", "c"], ["b", "d"])],
    },
    "lollipop_r3": {
        "vertices": ["1", "2"],
        "arrows": [("a", "1", "2"), ("x", "2", "2")],
        "mono": [["a", "x"], ["x", "x", "x"]],
        "bi": [],
    },
    "loop_two_exits": {
        "vertices": ["0", "1", "2"],
        "arrows": [("x", "0", "0"), ("a", "0", "1"), ("b", "0", "2")],
        "mono": [["x", "x"], ["x", "a"], ["x", "b"]],
        "bi": [],
    },
    "star_tail": {
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ("a", "0", "1"),
            ("b", "0", "2"),
            ("c", "0", "3"),
            ("d", "1", "4"),
        ],
        "mono": [["a", "d"]],
        "bi": [],
    },
    "bowtie": {
        "vertices": ["1", "2", "3"],
        "arrows": [
            ("a1", "1", "3"),
            ("a2", "2", "3"),
            ("a3", "3", "1"),
            ("a4", "3", "2"),
        ],
        "mono": [["a1", "a4"], ["a2", "a3"], ["a3", "a1"], ["a4", "a2"]],
        "bi": [],
    },
    "string_cycle_beta_delta": {
        "vertices": ["1", "2", "3"],
        "arrows": [("alpha", "1", "2"), ("beta", "2", "3"), ("delta", "3", "2")],
        "mono": [["beta", "delta"]],
        "bi": [],
    },
    "Auslander_kx3": {
        "vertices": ["1", "2", "3"],
        "arrows": [
            ("a1", "1", "2"),
            ("b1", "2", "1"),
            ("a2", "2", "3"),
            ("b2", "3", "2"),
        ],
        "mono": [["a1", "b1"]],
        "bi": [(["b1", "a1"], ["a2", "b2"])],
    },
    # Extended scope (outside the original nine-case battery): fresh tau-orbit
    # structures for testing orbit-localized laws.
    "A4_linear": {
        "vertices": ["1", "2", "3", "4"],
        "arrows": [("a", "1", "2"), ("b", "2", "3"), ("c", "3", "4")],
        "mono": [],
        "bi": [],
    },
    "A5_linear": {
        "vertices": ["1", "2", "3", "4", "5"],
        "arrows": [
            ("a", "1", "2"),
            ("b", "2", "3"),
            ("c", "3", "4"),
            ("d", "4", "5"),
        ],
        "mono": [],
        "bi": [],
    },
    "A4_zigzag": {
        "vertices": ["1", "2", "3", "4"],
        "arrows": [("a", "1", "2"), ("b", "3", "2"), ("c", "3", "4")],
        "mono": [],
        "bi": [],
    },
    "nak_A4_rad2": {
        "vertices": ["1", "2", "3", "4"],
        "arrows": [("a", "1", "2"), ("b", "2", "3"), ("c", "3", "4")],
        "mono": [["a", "b"], ["b", "c"]],
        "bi": [],
    },
    "D5_hereditary": {
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ("a", "0", "1"),
            ("b", "0", "2"),
            ("c", "0", "3"),
            ("d", "1", "4"),
        ],
        "mono": [],
        "bi": [],
    },
    "crossing": {
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ("a", "1", "0"),
            ("b", "2", "0"),
            ("c", "0", "3"),
            ("d", "0", "4"),
        ],
        "mono": [["a", "d"], ["b", "c"]],
        "bi": [],
    },
    "res7_k2": {
        "vertices": ["1", "2"],
        "arrows": [("x", "1", "2"), ("y", "2", "1")],
        "mono": [["x", "y", "x"], ["y", "x", "y"]],
        "bi": [],
    },
    # OGR robustness scope (2026-07-11), identical to subcat.faithful_oracle.
    "nak_A5_rad3": {
        "vertices": ["1", "2", "3", "4", "5"],
        "arrows": [
            ("a", "1", "2"),
            ("b", "2", "3"),
            ("c", "3", "4"),
            ("d", "4", "5"),
        ],
        "mono": [["a", "b", "c"], ["b", "c", "d"]],
        "bi": [],
    },
    "comm_square_tail": {
        "vertices": ["1", "2", "3", "4", "5"],
        "arrows": [
            ("a", "1", "2"),
            ("b", "1", "3"),
            ("c", "2", "4"),
            ("d", "3", "4"),
            ("e", "4", "5"),
        ],
        "mono": [],
        "bi": [(["a", "c"], ["b", "d"])],
    },
    "crossing_tail": {
        "vertices": ["0", "1", "2", "3", "4", "5"],
        "arrows": [
            ("a", "1", "0"),
            ("b", "2", "0"),
            ("c", "0", "3"),
            ("d", "0", "4"),
            ("e", "3", "5"),
        ],
        "mono": [["a", "d"], ["b", "c"]],
        "bi": [],
    },
    "sb_cycle_pendant": {
        "vertices": ["1", "2", "3"],
        "arrows": [("x", "1", "2"), ("y", "2", "1"), ("a", "2", "3")],
        "mono": [["x", "y", "x"], ["y", "x", "y"], ["x", "a"]],
        "bi": [],
    },
    "comm_square_tail2": {
        "vertices": ["1", "2", "3", "4", "5", "6"],
        "arrows": [
            ("a", "1", "2"),
            ("b", "1", "3"),
            ("c", "2", "4"),
            ("d", "3", "4"),
            ("e", "4", "5"),
            ("f", "5", "6"),
        ],
        "mono": [],
        "bi": [(["a", "c"], ["b", "d"])],
    },
    "grid_2x3": {
        "vertices": ["11", "12", "13", "21", "22", "23"],
        "arrows": [
            ("r1", "11", "12"),
            ("r2", "12", "13"),
            ("s1", "21", "22"),
            ("s2", "22", "23"),
            ("c1", "11", "21"),
            ("c2", "12", "22"),
            ("c3", "13", "23"),
        ],
        "mono": [],
        "bi": [(["r1", "c2"], ["c1", "s1"]), (["r2", "c3"], ["c2", "s2"])],
    },
    "crossing_two_tails": {
        "vertices": ["0", "1", "2", "3", "4", "5", "6"],
        "arrows": [
            ("a", "1", "0"),
            ("b", "2", "0"),
            ("c", "0", "3"),
            ("d", "0", "4"),
            ("e", "3", "5"),
            ("f", "4", "6"),
        ],
        "mono": [["a", "d"], ["b", "c"]],
        "bi": [],
    },
}


ORACLE_EXTRA = r'''
injidx := Filtered([1..Length(mods)], i -> IsInjectiveModule(mods[i]));;
projidx := Filtered([1..Length(mods)], i -> IsProjectiveModule(mods[i]));;
Print("INJECTIVES ", JoinStringsWithSeparator(List(injidx, String), " "), "\n");
Print("PROJECTIVES ", JoinStringsWithSeparator(List(projidx, String), " "), "\n");
for i in [1..Length(mods)] do
  Print("MODULEMETA ", i, " ",
    JoinStringsWithSeparator(List(DimensionVector(mods[i]), String), ","), " ",
    JoinStringsWithSeparator(List(DimensionVector(TopOfModule(mods[i])), String), ","), " ",
    JoinStringsWithSeparator(List(DimensionVector(SocleOfModule(mods[i])), String), ","), "\n");
od;
emitrows := function(label, i, hom)
  local hm, src, dm, dz, offs, acc, k, t, c, vec;
  src := Source(hom);
  dm := DimensionVector(src);
  dz := DimensionVector(Range(hom));
  if Sum(dm) = 0 then return; fi;
  hm := MatricesOfPathAlgebraMatModuleHomomorphism(hom);
  offs := []; acc := 0;
  for k in [1..Length(dz)] do Add(offs, acc); acc := acc + dz[k]; od;
  for k in [1..Length(dm)] do
    if dm[k] > 0 then
      for t in [1..dm[k]] do
        vec := ListWithIdenticalEntries(acc, 0);
        if dz[k] > 0 then for c in [1..dz[k]] do
          vec[offs[k]+c] := IntFFE(hm[k][t][c]); od; fi;
        Print(label, " ", i, " ",
          JoinStringsWithSeparator(List(vec, String), " "), "\n");
      od;
    fi;
  od;
end;;
for i in [1..Length(mods)] do
  emitrows("RAD", i, RadicalOfModuleInclusion(mods[i]));
  emitrows("SOC", i, SocleOfModuleInclusion(mods[i]));
od;
findidx := function(N)
  local idx;
  idx := PositionProperty([1..Length(mods)],
    i -> DimensionVector(mods[i]) = DimensionVector(N)
      and IsomorphicModules(mods[i], N));
  if idx = fail then return 0; fi;
  return idx;
end;;
for j in [1..Length(mods)] do
  if not IsProjectiveModule(mods[j]) then
    t := DTr(mods[j]);
    Print("TAU ", j, " ", findidx(t), "\n");
    ck := CoKernel(InjectiveEnvelope(t));
    if Dimension(ck) = 0 then
      Print("STAU ", j, "\n");
    else
      Print("STAU ", j, " ", JoinStringsWithSeparator(
        List(DecomposeModule(ck), N -> String(findidx(N))), " "), "\n");
    fi;
  fi;
  if not IsInjectiveModule(mods[j]) then
    Print("TAUM ", j, " ", findidx(TrD(mods[j])), "\n");
  fi;
od;
for j in [1..Length(mods)] do
  if not IsProjectiveModule(mods[j]) then
    ass := AlmostSplitSequence(mods[j]);
    for pred in DecomposeModule(Range(ass[1])) do
      idx := PositionProperty([1..Length(mods)],
        i -> DimensionVector(mods[i]) = DimensionVector(pred)
          and IsomorphicModules(mods[i], pred));
      Print("ARARROW ", idx, " ", j, "\n");
    od;
  fi;
od;
'''


def oracle_program(config: dict) -> str:
    program = gap_program(config)
    marker = "\nQUIT;"
    if marker not in program:
        raise ValueError("unexpected nonsb QPA program terminator")
    return program.replace(marker, "\n" + ORACLE_EXTRA + marker)


def parse_oracle(output: str) -> dict:
    output = output.replace("\\\n", "")
    if "CAPPED" in output:
        raise RuntimeError("QPA indecomposable enumeration reached CAP")
    images: dict[tuple[int, int], list[list[int]]] = defaultdict(list)
    rad_rows: dict[int, list[list[int]]] = defaultdict(list)
    soc_rows: dict[int, list[list[int]]] = defaultdict(list)
    dimensions: list[int] = []
    injectives: list[int] = []
    projectives: list[int] = []
    metadata: dict[int, dict] = {}
    tau: dict[int, int] = {}
    tau_minus: dict[int, int] = {}
    sigma_tau: dict[int, list[int]] = {}
    ar_arrows: list[tuple[int, int]] = []
    for line in output.splitlines():
        parts = line.split()
        if not parts:
            continue
        key = parts[0]
        if key == "IMG":
            images[(int(parts[1]) - 1, int(parts[2]) - 1)].append(
                [int(v) for v in parts[3:]]
            )
        elif key == "DIMS":
            dimensions = [int(v) for v in parts[1:]]
        elif key == "INJECTIVES":
            injectives = [int(v) - 1 for v in parts[1:]]
        elif key == "PROJECTIVES":
            projectives = [int(v) - 1 for v in parts[1:]]
        elif key == "MODULEMETA":
            metadata[int(parts[1]) - 1] = {
                "dimension_vector": [int(v) for v in parts[2].split(",")],
                "top_vector": [int(v) for v in parts[3].split(",")],
                "socle_vector": [int(v) for v in parts[4].split(",")],
            }
        elif key == "RAD":
            rad_rows[int(parts[1]) - 1].append([int(v) for v in parts[2:]])
        elif key == "SOC":
            soc_rows[int(parts[1]) - 1].append([int(v) for v in parts[2:]])
        elif key == "TAU":
            index = int(parts[2])
            if index == 0:
                raise RuntimeError("TAU image not matched in module list")
            tau[int(parts[1]) - 1] = index - 1
        elif key == "TAUM":
            index = int(parts[2])
            if index == 0:
                raise RuntimeError("TAUM image not matched in module list")
            tau_minus[int(parts[1]) - 1] = index - 1
        elif key == "STAU":
            summands = [int(v) for v in parts[2:]]
            if any(v == 0 for v in summands):
                raise RuntimeError("STAU summand not matched in module list")
            sigma_tau[int(parts[1]) - 1] = [v - 1 for v in summands]
        elif key == "ARARROW":
            ar_arrows.append((int(parts[1]) - 1, int(parts[2]) - 1))
    if not dimensions or "NMOD" not in output:
        raise RuntimeError(f"QPA oracle failed: {output[-500:]}")
    return {
        "images": dict(images),
        "rad_rows": dict(rad_rows),
        "soc_rows": dict(soc_rows),
        "dimensions": dimensions,
        "injectives": injectives,
        "projectives": projectives,
        "metadata": metadata,
        "tau": tau,
        "tau_minus": tau_minus,
        "sigma_tau": sigma_tau,
        "ar_arrows": ar_arrows,
    }


def rank_packed(rows) -> int:
    return len(packed_basis(list(rows)))


def nullspace_packed(rows: list[int]) -> list[int]:
    """Basis of {v : xor of rows[r] over bits r of v == 0}; v packed over row indices."""
    basis: list[tuple[int, int]] = []
    kernel: list[int] = []
    for r, row in enumerate(rows):
        vec, trk = row, 1 << r
        for bvec, btrk in basis:
            cand = vec ^ bvec
            if cand < vec:
                vec, trk = cand, trk ^ btrk
        if vec:
            basis.append((vec, trk))
            basis.sort(key=lambda p: p[0], reverse=True)
        else:
            kernel.append(trk)
    return kernel


def graded_ranks(basis_rows: list[int], blocks: list[tuple[int, int]]) -> list[int]:
    """Per-vertex dimensions of a graded subspace given by a packed basis."""
    out = []
    for offset, dim in blocks:
        mask = ((1 << dim) - 1) << offset
        out.append(rank_packed([(row & mask) >> offset for row in basis_rows]))
    if sum(out) != len(packed_basis(list(basis_rows))):
        raise AssertionError("subspace is not vertex-graded; convention bug")
    return out


class Side:
    """One algebra's oracle data with both Q-side and S-side level-1 structure."""

    def __init__(self, oracle: dict):
        self.o = oracle
        self.n = len(oracle["dimensions"])
        self.dims = oracle["dimensions"]
        self.blocks: dict[int, list[tuple[int, int]]] = {}
        for index in range(self.n):
            dv = oracle["metadata"][index]["dimension_vector"]
            offs, acc = [], 0
            for d in dv:
                offs.append((acc, d))
                acc += d
            if acc != self.dims[index]:
                raise AssertionError("dimension vector inconsistent with DIMS")
            self.blocks[index] = offs
        self.packed: dict[tuple[int, int], list[int]] = {
            key: [pack_row(r) for r in rows] for key, rows in oracle["images"].items()
        }
        self.rad: dict[int, list[int]] = {
            i: packed_basis([pack_row(r) for r in rows])
            for i, rows in oracle["rad_rows"].items()
        }
        self.soc: dict[int, list[int]] = {
            i: packed_basis([pack_row(r) for r in rows])
            for i, rows in oracle["soc_rows"].items()
        }
        self.q = self._build_q()
        self.s = self._build_s()

    # ---------- shared helpers ----------

    def trace_rows(self, sources: list[int], y: int) -> list[int]:
        rows: list[int] = []
        for x in sources:
            rows.extend(self.packed.get((x, y), []))
        return rows

    def stack_rows(self, y: int, targets: list[int]) -> tuple[list[int], int]:
        """Rows (one per basis vector of y) of the joint map y -> all homs to
        targets, plus the exact total column width of the stacked matrix."""
        dim_y = self.dims[y]
        rows = [0] * dim_y
        offset = 0
        for z in targets:
            data = self.packed.get((y, z), [])
            if not data:
                continue
            if len(data) % dim_y:
                raise AssertionError("IMG row count not divisible by source dim")
            hom_count = len(data) // dim_y
            for h in range(hom_count):
                for r in range(dim_y):
                    rows[r] |= data[h * dim_y + r] << offset
                offset += self.dims[z]
        return rows, offset

    def q_closure(self, seed: int) -> int:
        by_source: dict[int, list[tuple[int, list[int]]]] = defaultdict(list)
        for (source, target), rows in self.packed.items():
            if rows:
                by_source[source].append((target, rows))
        closed = seed
        bases: list[list[int]] = [[] for _ in range(self.n)]

        def add_source(source: int) -> None:
            for target, rows in by_source.get(source, []):
                if len(bases[target]) == self.dims[target]:
                    continue
                for row in rows:
                    add_to_packed_basis(bases[target], row)
                    if len(bases[target]) == self.dims[target]:
                        break

        for source in iter_bits(closed):
            add_source(source)
        changed = True
        while changed:
            changed = False
            for target in range(self.n):
                bit = 1 << target
                if not closed & bit and len(bases[target]) == self.dims[target]:
                    closed |= bit
                    add_source(target)
                    changed = True
        return closed

    def s_closure(self, seed: int) -> int:
        closed = seed
        changed = True
        while changed:
            changed = False
            for target in range(self.n):
                bit = 1 << target
                if closed & bit:
                    continue
                members = [z for z in iter_bits(closed)]
                rows, _ = self.stack_rows(target, members)
                if rank_packed(rows) == self.dims[target]:
                    closed |= bit
                    changed = True
        return closed

    # ---------- Q side ----------

    def _build_q(self) -> dict:
        inj = self.o["injectives"]
        core = set()
        tr_core: dict[int, list[int]] = {}
        for y in range(self.n):
            basis = packed_basis(self.trace_rows(inj, y))
            tr_core[y] = basis
            if len(basis) == self.dims[y]:
                core.add(y)
        core_mask = sum(1 << y for y in core)
        closure_core = self.q_closure(sum(1 << i for i in inj))
        if closure_core != core_mask:
            raise AssertionError("trace-test core != closure core (Q-side)")
        outsiders = [y for y in range(self.n) if y not in core]
        kills: dict[int, set[int]] = {x: set() for x in outsiders}
        for y in outsiders:
            base = tr_core[y]
            for x in outsiders:
                if x == y:
                    continue
                rows = list(base) + self.packed.get((x, y), [])
                if rank_packed(rows) == self.dims[y]:
                    kills[x].add(y)
        addable = [x for x in outsiders if not kills[x]]
        cones = {
            x: self.q_closure(core_mask | (1 << x)).bit_count() - len(core)
            for x in outsiders
        }
        for x in outsiders:
            if (cones[x] == 1) != (not kills[x]):
                raise AssertionError("closure singleton != kill-free (Q-side)")
        detail = {}
        for y in outsiders:
            base = tr_core[y]
            rad = self.rad.get(y, [])
            top_dim = self.dims[y] - len(rad)
            t_core = rank_packed(list(base) + list(rad)) - len(rad)
            defect_graded = [
                dv - g
                for dv, g in zip(
                    self.o["metadata"][y]["dimension_vector"],
                    graded_ranks(base, self.blocks[y]),
                )
            ]
            covers = self._min_covers(
                y,
                base,
                {x: self.packed.get((x, y), []) for x in outsiders if x != y},
            )
            detail[y] = {
                "defect_dim": self.dims[y] - len(base),
                "defect_graded": defect_graded,
                "defect_top_dim": top_dim - t_core,
                "min_covers": covers,
            }
        return {
            "core": sorted(core),
            "outsiders": outsiders,
            "kills": kills,
            "addable": addable,
            "cones": cones,
            "detail": detail,
        }

    # ---------- S side ----------

    def _build_s(self) -> dict:
        proj = self.o["projectives"]
        core = set()
        p_stack: dict[int, tuple[list[int], int]] = {}
        for y in range(self.n):
            rows, width = self.stack_rows(y, proj)
            p_stack[y] = (rows, width)
            if rank_packed(rows) == self.dims[y]:
                core.add(y)
        core_mask = sum(1 << y for y in core)
        closure_core = self.s_closure(sum(1 << p for p in proj))
        if closure_core != core_mask:
            raise AssertionError("reject-test core != closure core (S-side)")
        outsiders = [y for y in range(self.n) if y not in core]

        def joint_rank(y: int, family: tuple[int, ...]) -> int:
            rows, offset = p_stack[y]
            rows = list(rows)
            for x in family:
                extra, ewidth = self.stack_rows(y, [x])
                for r in range(self.dims[y]):
                    rows[r] |= extra[r] << offset
                offset += ewidth
            return rank_packed(rows)

        kills: dict[int, set[int]] = {x: set() for x in outsiders}
        for y in outsiders:
            for x in outsiders:
                if x != y and joint_rank(y, (x,)) == self.dims[y]:
                    kills[x].add(y)
        addable = [x for x in outsiders if not kills[x]]
        cones = {
            x: self.s_closure(core_mask | (1 << x)).bit_count() - len(core)
            for x in outsiders
        }
        for x in outsiders:
            if (cones[x] == 1) != (not kills[x]):
                raise AssertionError("closure singleton != kill-free (S-side)")
        detail = {}
        for y in outsiders:
            base, _ = p_stack[y]
            base_rank = rank_packed(base)
            reject = nullspace_packed(base)
            # reject vectors are coefficient vectors in y's own coordinates
            soc = self.soc.get(y, [])
            reject_soc = (
                len(reject)
                + len(soc)
                - rank_packed(list(reject) + list(soc))
            )
            reject_graded = graded_ranks(reject, self.blocks[y])
            candidates = [
                x
                for x in outsiders
                if x != y and joint_rank(y, (x,)) > base_rank
            ]
            accepted: list[set[int]] = []
            for size in range(1, len(candidates) + 1):
                for combo in itertools.combinations(candidates, size):
                    combo_set = set(combo)
                    if any(acc <= combo_set for acc in accepted):
                        continue
                    if joint_rank(y, combo) == self.dims[y]:
                        accepted.append(combo_set)
            covers = sorted([sorted(a) for a in accepted], key=lambda c: (len(c), c))
            detail[y] = {
                "defect_dim": len(reject),
                "defect_graded": reject_graded,
                "defect_soc_dim": reject_soc,
                "min_covers": covers,
            }
        return {
            "core": sorted(core),
            "outsiders": outsiders,
            "kills": kills,
            "addable": addable,
            "cones": cones,
            "detail": detail,
        }

    # ---------- hypergraph enumeration ----------

    def _min_covers(
        self, y: int, base: list[int], contributions: dict[int, list[int]]
    ) -> list[list[int]]:
        base_rank = rank_packed(base)
        full = self.dims[y]
        candidates = [
            x
            for x, rows in contributions.items()
            if rows and rank_packed(list(base) + rows) > base_rank
        ]
        return self._enumerate_covers(
            full, base, {x: contributions[x] for x in candidates}
        )

    def _enumerate_covers(
        self, full: int, base: list[int], contributions: dict[int, list[int]]
    ) -> list[list[int]]:
        candidates = sorted(contributions)
        accepted: list[set[int]] = []
        for size in range(1, len(candidates) + 1):
            for combo in itertools.combinations(candidates, size):
                combo_set = set(combo)
                if any(acc <= combo_set for acc in accepted):
                    continue
                rows = list(base)
                for x in combo:
                    rows.extend(contributions[x])
                if rank_packed(rows) == full:
                    accepted.append(combo_set)
        return sorted([sorted(a) for a in accepted], key=lambda c: (len(c), c))


def side_summary(side: Side, which: str) -> dict:
    data = side.q if which == "q" else side.s
    detail = data["detail"]
    edges = sorted(
        (x + 1, y + 1) for x, ys in data["kills"].items() for y in ys
    )
    victims = sorted({y for _, ys in data["kills"].items() for y in ys})
    cover_sizes = sorted(
        tuple(len(c) for c in detail[y]["min_covers"]) for y in data["outsiders"]
    )
    return {
        "core_size": len(data["core"]),
        "core_indices": [i + 1 for i in data["core"]],
        "outsider_count": len(data["outsiders"]),
        "outsider_indices": [i + 1 for i in data["outsiders"]],
        "f1": len(data["addable"]),
        "addable_indices": [i + 1 for i in data["addable"]],
        "killer_count": len(data["outsiders"]) - len(data["addable"]),
        "kill_edges": [[x, y] for x, y in edges],
        "kill_edge_count": len(edges),
        "victim_count": len(victims),
        "victim_indices": [v + 1 for v in victims],
        "cone_size_multiset": sorted(data["cones"].values()),
        "defect_dim_multiset": sorted(
            detail[y]["defect_dim"] for y in data["outsiders"]
        ),
        "defect_top_dim_multiset": sorted(
            detail[y].get("defect_top_dim", detail[y].get("defect_soc_dim"))
            for y in data["outsiders"]
        ),
        "min_cover_size_profile": [list(t) for t in cover_sizes],
        "min_cover_total": sum(len(t) for t in cover_sizes),
        "outsider_detail": {
            str(y + 1): {
                "dimension_vector": side.o["metadata"][y]["dimension_vector"],
                "defect_dim": detail[y]["defect_dim"],
                "defect_graded": detail[y]["defect_graded"],
                "defect_top_or_soc_dim": detail[y].get(
                    "defect_top_dim", detail[y].get("defect_soc_dim")
                ),
                "addable": y in data["addable"],
                "kills": sorted(v + 1 for v in data["kills"][y]),
                "killed_by": sorted(
                    x + 1 for x, ys in data["kills"].items() if y in ys
                ),
                "cone_size": data["cones"][y],
                "min_covers": [[x + 1 for x in c] for c in detail[y]["min_covers"]],
            }
            for y in data["outsiders"]
        },
    }


def transport_report(side: Side) -> dict:
    """Evaluate tau / SigmaTau against cores and outsiders on one algebra."""
    q_core = set(side.q["core"])
    s_core = set(side.s["core"])
    inj = set(side.o["injectives"])
    proj = set(side.o["projectives"])
    x_q = set(side.q["outsiders"])
    x_s = set(side.s["outsiders"])
    stau = side.o["sigma_tau"]
    rows = []
    for x in sorted(x_s):
        image = stau.get(x)
        rows.append(
            {
                "x": x + 1,
                "stau": [i + 1 for i in image] if image is not None else None,
                "stau_noninj": [i + 1 for i in image if i not in inj]
                if image is not None
                else None,
                "stau_in_XQ": sorted(i + 1 for i in image if i in x_q)
                if image is not None
                else None,
                "x_S_addable": x in set(side.s["addable"]),
                "tau": side.o["tau"].get(x, -2) + 1,
            }
        )
    # Ringel level-0 check: on K_S minus projectives, the noninjective part of
    # SigmaTau should biject onto K_Q minus injectives.
    ringel_domain = sorted(s_core - proj)
    images = []
    ringel_ok = True
    for u in ringel_domain:
        image = stau.get(u)
        if image is None:
            ringel_ok = False
            continue
        noninj = [i for i in image if i not in inj]
        if len(noninj) != 1 or noninj[0] not in (q_core - inj):
            ringel_ok = False
        images.extend(noninj)
    if sorted(images) != sorted(q_core - inj) or len(set(images)) != len(images):
        ringel_ok = False
    return {
        "ringel_stau_bijection_on_cores": ringel_ok,
        "stau_core_domain": [u + 1 for u in ringel_domain],
        "stau_core_images_noninj": sorted(i + 1 for i in images),
        "outsider_rows": rows,
        "stau_XS_all_land_in_XQ": all(
            r["stau"] is not None and set(r["stau_in_XQ"] or []) == set(r["stau"] or [])
            for r in rows
        ),
        "stau_XS_singleton_count": sum(
            1 for r in rows if r["stau"] is not None and len(r["stau"]) == 1
        ),
    }


def run_case(name: str, config: dict, timeout: int) -> dict:
    def one(cfg: dict) -> Side:
        status, output = run_gap_program(oracle_program(cfg), timeout)
        oracle = parse_oracle(output)
        return Side(oracle)

    side_a = one(config)
    side_op = one(op_cfg(config))

    qa = side_summary(side_a, "q")
    sa = side_summary(side_a, "s")
    qo = side_summary(side_op, "q")
    so = side_summary(side_op, "s")

    # Apparatus checks: duality S(A) == Q(A^op) aggregates, and Ringel |K_Q|=|K_S|.
    duality_keys = [
        "core_size",
        "outsider_count",
        "f1",
        "killer_count",
        "kill_edge_count",
        "victim_count",
        "cone_size_multiset",
        "defect_dim_multiset",
        "defect_top_dim_multiset",
        "min_cover_size_profile",
    ]
    for key in duality_keys:
        if sa[key] != qo[key]:
            raise AssertionError(
                f"{name}: duality mismatch on {key}: S(A)={sa[key]} Q(op)={qo[key]}"
            )
        if qa[key] != so[key]:
            raise AssertionError(
                f"{name}: duality mismatch on {key}: Q(A)={qa[key]} S(op)={so[key]}"
            )
    if qa["core_size"] != sa["core_size"]:
        raise AssertionError(f"{name}: Ringel core sizes differ")

    comparisons = {
        "fl1_match": qa["f1"] == sa["f1"],
        "victim_count_match": qa["victim_count"] == sa["victim_count"],
        "kill_edge_count_match": qa["kill_edge_count"] == sa["kill_edge_count"],
        "defect_dim_multiset_match": qa["defect_dim_multiset"]
        == sa["defect_dim_multiset"],
        "defect_top_dim_multiset_match": qa["defect_top_dim_multiset"]
        == sa["defect_top_dim_multiset"],
        "cone_size_multiset_match": qa["cone_size_multiset"]
        == sa["cone_size_multiset"],
        "min_cover_size_profile_match": qa["min_cover_size_profile"]
        == sa["min_cover_size_profile"],
        "min_cover_total_match": qa["min_cover_total"] == sa["min_cover_total"],
    }

    def maps_payload(side: Side) -> dict:
        return {
            "injectives": [i + 1 for i in side.o["injectives"]],
            "projectives": [i + 1 for i in side.o["projectives"]],
            "tau": {str(j + 1): t + 1 for j, t in side.o["tau"].items()},
            "tau_minus": {str(j + 1): t + 1 for j, t in side.o["tau_minus"].items()},
            "sigma_tau": {
                str(j + 1): [t + 1 for t in ts]
                for j, ts in side.o["sigma_tau"].items()
            },
            "modules": {
                str(i + 1): side.o["metadata"][i] for i in range(side.n)
            },
            "ar_arrows": [[s + 1, t + 1] for s, t in side.o["ar_arrows"]],
        }

    return {
        "case": name,
        "config": config,
        "module_count": side_a.n,
        "Q_side": qa,
        "S_side": sa,
        "Q_side_op": qo,
        "S_side_op": so,
        "comparisons": comparisons,
        "transport": transport_report(side_a),
        "transport_op": transport_report(side_op),
        "maps": maps_payload(side_a),
        "maps_op": maps_payload(side_op),
    }


def render_md(payload: dict) -> str:
    lines = [
        "# Faithful relative AR-defect hypergraph: FL1 battery, both sides",
        "",
        f"Script: `experiments/faithful-coefficient/faithful_defect_hypergraph_qpa.py`",
        f"Date: {payload['created_at']}",
        f"Field: GF(2) (field-independence UNCHECKED). Right modules; quotient closure",
        "= quotients of direct sums via the canonical trace test Tr_I(y) (never",
        "single-module tests); S-side via joint-kernel rejects r_P(y), computed",
        "directly on the same module list and cross-checked against Q(A^op) duality.",
        "Scope: exactly the nine FL1 battery algebras and their opposites.",
        f"Command: `{payload['command']}`",
        "",
        "Kill edge x -> y means y in Gen(I + x) (Q-side) resp. y in Cogen(P + x)",
        "(S-side), x, y outsiders; addable = no out-edge; f^1 = #addable.",
        "Min covers of y = minimal families of outsiders whose traces (rejects)",
        "jointly cover the defect y/Tr_I(y) (resp. kill the reject r_P(y)).",
        "",
        "## Summary",
        "",
        "| case | n | m | #X | f1_Q/f1_S | edges Q/S | victims Q/S | covers Q/S | FL1 |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for row in payload["rows"]:
        qa, sa = row["Q_side"], row["S_side"]
        lines.append(
            f"| {row['case']} | {row['module_count']} | {qa['core_size']} "
            f"| {qa['outsider_count']} | {qa['f1']}/{sa['f1']} "
            f"| {qa['kill_edge_count']}/{sa['kill_edge_count']} "
            f"| {qa['victim_count']}/{sa['victim_count']} "
            f"| {qa['min_cover_total']}/{sa['min_cover_total']} "
            f"| {'MATCH' if row['comparisons']['fl1_match'] else '*** FAIL ***'} |"
        )
    lines.append("")
    lines.append("## Aggregate candidate invariants (Q vs S per case)")
    lines.append("")
    keys = [
        "fl1_match",
        "victim_count_match",
        "kill_edge_count_match",
        "defect_dim_multiset_match",
        "defect_top_dim_multiset_match",
        "cone_size_multiset_match",
        "min_cover_size_profile_match",
        "min_cover_total_match",
    ]
    lines.append("| case | " + " | ".join(k.replace("_match", "") for k in keys) + " |")
    lines.append("|---|" + "---|" * len(keys))
    for row in payload["rows"]:
        lines.append(
            f"| {row['case']} | "
            + " | ".join(
                ("yes" if row["comparisons"][k] else "NO") for k in keys
            )
            + " |"
        )
    lines.append("")
    lines.append("## SigmaTau transport (Ringel Dη = Στ), per algebra")
    lines.append("")
    lines.append(
        "| case | Ringel core bijection | Στ(X_S) all in X_Q | singleton Στ on X_S |"
    )
    lines.append("|---|---|---|---|")
    for row in payload["rows"]:
        tr = row["transport"]
        lines.append(
            f"| {row['case']} | {tr['ringel_stau_bijection_on_cores']} "
            f"| {tr['stau_XS_all_land_in_XQ']} "
            f"| {tr['stau_XS_singleton_count']}/{len(tr['outsider_rows'])} |"
        )
    lines.append("")
    lines.append("Full per-outsider details (defects, kill digraphs, minimal covers,")
    lines.append("Στ rows) are in the paired JSON.")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", nargs="*", choices=sorted(CASES), default=None)
    parser.add_argument("--timeout", type=int, default=580)
    parser.add_argument("--out-json", type=Path, required=True)
    parser.add_argument("--out-md", type=Path, default=None)
    parser.add_argument("--merge", nargs="*", type=Path, default=None)
    args = parser.parse_args()

    if args.merge:
        rows = []
        commands = []
        for path in args.merge:
            part = json.loads(path.read_text(encoding="utf-8"))
            rows.extend(part["rows"])
            commands.append(part["command"])
        order = list(CASES)
        rows.sort(key=lambda r: order.index(r["case"]))
        command = " && ".join(commands)
    else:
        names = args.cases if args.cases else list(CASES)
        command = "bash tools/uv-run python " + " ".join(sys.argv)
        rows = []
        for name in names:
            row = run_case(name, CASES[name], args.timeout)
            rows.append(row)
            qa, sa = row["Q_side"], row["S_side"]
            print(
                name,
                f"n={row['module_count']}",
                f"m={qa['core_size']}",
                f"f1={qa['f1']}/{sa['f1']}",
                f"edges={qa['kill_edge_count']}/{sa['kill_edge_count']}",
                f"victims={qa['victim_count']}/{sa['victim_count']}",
                f"fl1={'MATCH' if row['comparisons']['fl1_match'] else 'FAIL'}",
                flush=True,
            )

    payload = {
        "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "statement": (
            "Faithful relative AR-defect hypergraph data on both sides of each "
            "battery algebra: kill digraphs, defects, minimal covers, transports."
        ),
        "command": command,
        "summary": {
            "cases": len(rows),
            "fl1_failures": sum(not r["comparisons"]["fl1_match"] for r in rows),
        },
        "rows": rows,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"WROTE {args.out_json}")
    if args.out_md:
        args.out_md.parent.mkdir(parents=True, exist_ok=True)
        args.out_md.write_text(render_md(payload), encoding="utf-8")
        print(f"WROTE {args.out_md}")


if __name__ == "__main__":
    main()

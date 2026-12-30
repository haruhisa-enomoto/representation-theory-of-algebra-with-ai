"""QPA oracle for faithful-stratum computations (both sides, one algebra).

Promoted from `experiments/faithful-coefficient/faithful_defect_hypergraph_qpa.py`
(which keeps its own frozen copy as a certificate script) once a second
experiment needed the same oracle.

`oracle_program(config)` extends the `nonsb_op_test.gap_program` QPA run with:
INJECTIVES/PROJECTIVES index lines, MODULEMETA (dimension/top/socle vectors),
RAD/SOC inclusion rows in ambient vertex-blocked coordinates, TAU/TAUM
(DTr/TrD matched into the module list), STAU (SigmaTau via
CoKernel(InjectiveEnvelope(DTr))), and ARARROW mesh arrows.

`parse_oracle(output)` returns a dict of all parsed fields with 0-based
indices; see the field list in the return statement.

`FL1_CASES` is the shared case library: the nine FL1 battery algebras
(identical to `faithful_second_coefficient_qpa.py`) plus seven extended-scope
algebras added 2026-07-11 for tau-orbit diversity.

Conventions: right modules over GF(2); IMG rows per hom are emitted in
source-basis order (vertex-blocked), `len(rows)` = (#homs) x (dim source).
"""
from __future__ import annotations

from collections import defaultdict

from .nonsb_op_test import gap_program

FL1_CASES: dict[str, dict] = {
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
    # OGR robustness scope (2026-07-11): dangerous shapes for the orbit-graded
    # Ringel conjecture — thin cores, longer radicals, cycles with pendants.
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

FL1_BATTERY = [
    "A3_zigzag",
    "D4_hereditary",
    "comm_square",
    "lollipop_r3",
    "loop_two_exits",
    "star_tail",
    "bowtie",
    "string_cycle_beta_delta",
    "Auslander_kx3",
]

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


def tau_orbits(parsed: dict) -> list[list[int]]:
    """Tau-orbits (0-based) of the parsed module list: linear orbits listed
    from their projective end in tau^- order, cyclic orbits from their
    smallest member; sorted by smallest member."""
    n = len(parsed["dimensions"])
    tau_minus = parsed["tau_minus"]
    proj = set(parsed["projectives"])
    inj = set(parsed["injectives"])
    seen: set[int] = set()
    orbits: list[list[int]] = []
    for p in sorted(proj):
        if p in seen:
            continue
        seq = [p]
        cur = p
        while cur in tau_minus:
            cur = tau_minus[cur]
            seq.append(cur)
        orbits.append(seq)
        seen.update(seq)
    for i in range(n):
        if i in seen:
            continue
        if i in proj or i in inj:
            raise AssertionError("proj/inj module outside a boundary orbit")
        seq = [i]
        cur = i
        while cur in tau_minus and tau_minus[cur] != i:
            cur = tau_minus[cur]
            if cur in seq:
                raise AssertionError("tau^- walk re-enters a non-initial point")
            seq.append(cur)
        orbits.append(seq)
        seen.update(seq)
    return sorted(orbits, key=min)

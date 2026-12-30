"""Test (L1): tr_{D(A)}(A) = AeA over the closed stratum of all connected
Nakayama algebras with <= 4 simple modules and Loewy length <= 6
(all admissible sequences, linear and cyclic), over GF(2).

Reports any counterexample to U = AeA, and tabulates domdim, dim U,
dim AeA, dim Lambda = dim A - dim U.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qpa
import importlib.util
_spec = importlib.util.spec_from_file_location(
    "trace_ideal_calibration",
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "trace-ideal-calibration-python-qpa.py"))
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
trace_dimension = _mod.trace_dimension


def dims(quotient):
    projs = quotient.indecomposable_projectives()
    injs = quotient.indecomposable_injectives()
    Areg = qpa.MatrixModule.direct_sum(projs)
    DA = qpa.MatrixModule.direct_sum(injs)
    dd = Areg.dominant_dimension(10)
    dim_u = trace_dimension(DA, Areg)
    projinj = [P for P in projs if P.is_injective]
    if projinj:
        PI = qpa.MatrixModule.direct_sum(projinj)
        dim_aea = trace_dimension(PI, Areg)
    else:
        dim_aea = 0
    dim_a = int(str(quotient.dimension()))
    return dd, dim_a, dim_u, dim_aea


F = qpa.Field.prime(2)
count = 0
mismatches = []
rows = []
for n in range(1, 5):
    for height in range(2, 7):
        for seq in qpa.admissible_sequence_generator(n, height):
            count += 1
            res = qpa.nakayama_algebra(F, list(seq))
            if not res.is_valid:
                continue
            qa = res.algebra.algebra
            A = qa.quotient_algebra() if callable(qa.quotient_algebra) else qa.quotient_algebra
            if A is None:
                op = qa.original_path_algebra
                op = op() if callable(op) else op
                A = op.quotient([])
            dd, dim_a, dim_u, dim_aea = dims(A)
            selfinj = (dim_u == dim_a)
            rows.append((tuple(seq), str(dd), dim_a, dim_u, dim_aea))
            if dim_u != dim_aea:
                mismatches.append((tuple(seq), str(dd), dim_a, dim_u, dim_aea))

print(f"total Nakayama algebras tested: {count}")
print(f"U != AeA mismatches: {len(mismatches)}")
for m in mismatches:
    print("  MISMATCH", m)
print("\nsample rows (seq, domdim, dimA, dimU, dimAeA):")
for r in rows[:15]:
    print(" ", r)
nontrivial = [r for r in rows if r[3] != r[2] and str(r[1]) not in ("0",)]
print(f"\nnon-self-injective with domdim >= 1: {len(nontrivial)}")

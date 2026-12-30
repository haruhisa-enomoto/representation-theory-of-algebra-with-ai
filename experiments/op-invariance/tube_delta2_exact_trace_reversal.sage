"""Exact characteristic-zero trace-reversal certificate for Delta={2,m-1}.

Run from the repository root:

    sage experiments/op-invariance/tube_delta2_exact_trace_reversal.sage

The source transfer matrices are built by
``tube_delta2_alive_law_transfer.py``.  This script proves exact reversal of
the traces of its M, B, and C two-letter systems.  For the large 26-state M
component it constructs a 161-word algebra basis over Q(x), proves closure,
and then proves reversal on the 73-dimensional quotient detected by the
trace pairing.  All other cyclic SCCs have explicit exact four-letter
transpose intertwiners.
"""

import importlib.util
import json
from collections import deque
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "experiments/op-invariance/tube_delta2_alive_law_transfer.py"


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


source = load(SOURCE, "tube_delta2")
_, coefficient_matrices = source.coefficient_matrices()
n = coefficient_matrices[("M", 0, 0)].shape[0]
four_letters = {
    (s, t): coefficient_matrices[("M", s, t)]
    for s in (0, 1)
    for t in (0, 1)
}
components = source.scc_decomposition(four_letters, n)
big_component = max(components, key=len)
sub = np.ix_(big_component, big_component)

p = 1_000_003
x0 = 2
numeric_letters = [
    (four_letters[(s, 0)][sub] + x0 * four_letters[(s, 1)][sub]) % p
    for s in (0, 1)
]


class RowBasis:
    def __init__(self, prime):
        self.prime = prime
        self.rows = []
        self.pivots = []

    def add(self, vector):
        value = np.asarray(vector, dtype=np.int64).copy() % self.prime
        for row, pivot in zip(self.rows, self.pivots):
            if value[pivot]:
                value = (value - value[pivot] * row) % self.prime
        nonzero = np.flatnonzero(value)
        if len(nonzero) == 0:
            return False
        pivot = int(nonzero[0])
        value = (
            value * pow(int(value[pivot]), self.prime - 2, self.prime)
            % self.prime
        )
        self.rows.append(value)
        self.pivots.append(pivot)
        return True


def modular_algebra_records(letters, prime):
    basis = RowBasis(prime)
    identity = np.eye(letters[0].shape[0], dtype=np.int64)
    assert basis.add(identity.ravel())
    records = [((), identity)]
    queue = deque(records)
    while queue:
        word, matrix_value = queue.popleft()
        for letter_index, letter in enumerate(letters):
            next_word = word + (letter_index,)
            next_matrix = matrix_value @ letter % prime
            if basis.add(next_matrix.ravel()):
                records.append((next_word, next_matrix))
                queue.append((next_word, next_matrix))
    return records, basis.pivots


numeric_records, pivot_coordinates = modular_algebra_records(numeric_letters, p)
words = [word for word, _ in numeric_records]
report = {
    "conventions": {
        "field": "Q(x)",
        "source": str(SOURCE.relative_to(ROOT)),
        "discovery_specialization": {"prime": int(p), "x": int(x0)},
    },
    "large_M_component": {
        "vertices": [int(vertex) for vertex in big_component],
        "size": len(big_component),
        "algebra_dimension": len(words),
        "basis_words": ["".join(map(str, word)) for word in words],
        "pivot_coordinates": pivot_coordinates,
        "max_basis_word_length": max(map(len, words)),
        "basis_word_degree_sum_bound": sum(map(len, words)),
    },
}
print(json.dumps({
    "stage": "numeric_basis",
    "dimension": len(words),
    "max_word_length": max(map(len, words)),
    "degree_sum_bound": sum(map(len, words)),
}), flush=True)

R = PolynomialRing(QQ, "x")
x = R.gen()
K = R.fraction_field()
letters = []
for s in (0, 1):
    constant = four_letters[(s, 0)][sub]
    marked = four_letters[(s, 1)][sub]
    letters.append(matrix(R, len(big_component), len(big_component), [
        ZZ(int(constant[i, j])) + x * ZZ(int(marked[i, j]))
        for i in range(len(big_component))
        for j in range(len(big_component))
    ]))


def word_product(word):
    out = identity_matrix(R, len(big_component))
    for a in word:
        out *= letters[a]
    return out


basis_matrices = [word_product(word) for word in words]
reverse_matrices = [word_product(reversed(word)) for word in words]
B = matrix(R, [list(M.list()) for M in basis_matrices])
B_reverse = matrix(R, [list(M.list()) for M in reverse_matrices])
P = B.matrix_from_columns(pivot_coordinates)
print(json.dumps({
    "stage": "polynomial_basis",
    "shape": list(B.dimensions()),
    "pivot_shape": list(P.dimensions()),
    "pivot_nonzero_entries": int(P.density() * P.nrows() * P.ncols()),
}), flush=True)

successor_matrices = []
reverse_successor_matrices = []
for M, M_reverse in zip(basis_matrices, reverse_matrices):
    for letter in letters:
        successor_matrices.append(M * letter)
        reverse_successor_matrices.append(letter * M_reverse)
Z = matrix(R, [list(M.list()) for M in successor_matrices])
Z_reverse = matrix(R, [list(M.list()) for M in reverse_successor_matrices])
Z_pivot = Z.matrix_from_columns(pivot_coordinates)

# The modular pivot minor is invertible at (p,x0), so it is a nonzero
# polynomial over Z and P is invertible over Q(x).  Solve C P = Z_pivot and
# verify closure on all 676 matrix coordinates.
C = P.change_ring(K).solve_left(Z_pivot.change_ring(K))
ordinary_residual = C * B.change_ring(K) - Z.change_ring(K)
reverse_residual = C * B_reverse.change_ring(K) - Z_reverse.change_ring(K)
trace_residual = vector(R, [
    M.trace() - M_reverse.trace()
    for M, M_reverse in zip(basis_matrices, reverse_matrices)
])
large_algebra_result = {
    "polynomial_basis_shape": list(B.dimensions()),
    "pivot_minor_shape": list(P.dimensions()),
    "pivot_minor_rank_at_discovery_specialization": len(words),
    "successor_coefficient_shape": list(C.dimensions()),
    "ordinary_closure_zero": ordinary_residual.is_zero(),
    "raw_reversal_closure_zero": reverse_residual.is_zero(),
    "basis_trace_residual_zero": trace_residual.is_zero(),
}
report["large_M_component"].update(large_algebra_result)
print(json.dumps({"stage": "algebra_certificate", **large_algebra_result}),
      flush=True)

# Pass to the quotient detected by <X,Y> = tr(XY).  This removes precisely
# the part of the represented algebra invisible to every cyclic trace.
B_transpose_flat = matrix(R, [
    list(M.transpose().list())
    for M in basis_matrices
])
G = B * B_transpose_flat.transpose()
G_reverse = B_reverse * B_transpose_flat.transpose()
G_successor = Z * B_transpose_flat.transpose()
G_reverse_successor = Z_reverse * B_transpose_flat.transpose()

numeric_basis = [M for _, M in numeric_records]
numeric_flat = np.asarray(
    [M.ravel() for M in numeric_basis], dtype=np.int64
)
numeric_transpose_flat = np.asarray(
    [M.T.ravel() for M in numeric_basis], dtype=np.int64
)
numeric_gram = numeric_flat @ numeric_transpose_flat.T % p
quotient_basis = RowBasis(p)
quotient_row_indices = []
for i, row in enumerate(numeric_gram):
    if quotient_basis.add(row):
        quotient_row_indices.append(i)
quotient_pivot_columns = quotient_basis.pivots

G_basis = G.matrix_from_rows(quotient_row_indices)
G_reverse_basis = G_reverse.matrix_from_rows(quotient_row_indices)
Q = G_basis.matrix_from_columns(quotient_pivot_columns)
D = G.stack(G_successor)
D_reverse = G_reverse.stack(G_reverse_successor)
D_pivot = D.matrix_from_columns(quotient_pivot_columns)
C_quotient = Q.change_ring(K).solve_left(D_pivot.change_ring(K))
quotient_domain_residual = (
    C_quotient * G_basis.change_ring(K) - D.change_ring(K)
)
quotient_reverse_residual = (
    C_quotient * G_reverse_basis.change_ring(K)
    - D_reverse.change_ring(K)
)
quotient_result = {
    "dimension": len(quotient_row_indices),
    "basis_word_indices": quotient_row_indices,
    "pivot_trace_coordinates": quotient_pivot_columns,
    "pivot_minor_shape": list(Q.dimensions()),
    "pivot_minor_rank_at_discovery_specialization":
        len(quotient_row_indices),
    "domain_relations_zero": quotient_domain_residual.is_zero(),
    "reversal_relations_zero": quotient_reverse_residual.is_zero(),
    "basis_trace_residual_zero": trace_residual.is_zero(),
    "tested_domain_rows": D.nrows(),
    "tested_trace_coordinates": D.ncols(),
}
report["large_M_component"]["trace_quotient"] = quotient_result
print(json.dumps({"stage": "trace_quotient_certificate", **quotient_result}),
      flush=True)


# Every other cyclic SCC is strongly self-transpose-dual already for the four
# coefficient letters.  Produce explicit rational intertwiners.
def exact_intertwiner(letter_arrays):
    size = letter_arrays[0].shape[0]
    letters_QQ = [
        matrix(QQ, size, size, [
            ZZ(int(entry)) for entry in letter_array.ravel()
        ])
        for letter_array in letter_arrays
    ]
    equations = []
    for letter in letters_QQ:
        for i in range(size):
            for j in range(size):
                row = [QQ.zero()] * (size * size)
                for k in range(size):
                    row[i * size + k] += letter[k, j]
                    row[k * size + j] -= letter[k, i]
                equations.append(row)
    kernel = matrix(QQ, equations).right_kernel().basis()
    candidates = list(kernel)
    for radius in (1, 2, 3):
        for trial in range(1, 200):
            candidate = sum(
                (
                    (((trial + 2 * index) % (2 * radius + 1)) - radius)
                    * vector_value
                    for index, vector_value in enumerate(kernel)
                ),
                vector(QQ, size * size),
            )
            candidates.append(candidate)
    for candidate in candidates:
        U = matrix(QQ, size, size, candidate)
        determinant = U.det()
        if determinant:
            assert all(
                U * letter == letter.transpose() * U
                for letter in letters_QQ
            )
            return len(kernel), determinant, U
    raise RuntimeError("failed to find an invertible exact intertwiner")


strong_components = {}
for family in "MBC":
    family_matrices = {
        (s, t): coefficient_matrices[(family, s, t)]
        for s in (0, 1)
        for t in (0, 1)
    }
    cyclic_components = source.scc_decomposition(family_matrices, n)
    component_results = []
    for component in cyclic_components:
        if family == "M" and len(component) == len(big_component):
            continue
        component_sub = np.ix_(component, component)
        exact_letters = [
            family_matrices[key][component_sub]
            for key in sorted(family_matrices)
        ]
        kernel_dimension, determinant, U = exact_intertwiner(exact_letters)
        component_results.append({
            "vertices": [int(vertex) for vertex in component],
            "size": len(component),
            "intertwiner_kernel_dimension": kernel_dimension,
            "intertwiner_determinant": str(determinant),
            "intertwiner_rows": [
                [str(U[i, j]) for j in range(U.ncols())]
                for i in range(U.nrows())
            ],
            "four_letter_identities_zero": True,
        })
    strong_components[family] = component_results
report["strong_components"] = strong_components
print(json.dumps({
    "stage": "exact_strong_components",
    "component_sizes": {
        family: [entry["size"] for entry in entries]
        for family, entries in strong_components.items()
    },
    "all_intertwiners_invertible": all(
        entry["intertwiner_determinant"] != "0"
        for entries in strong_components.values()
        for entry in entries
    ),
}), flush=True)

verdict = (
    report["large_M_component"]["ordinary_closure_zero"]
    and report["large_M_component"]["basis_trace_residual_zero"]
    and quotient_result["domain_relations_zero"]
    and quotient_result["reversal_relations_zero"]
    and all(
        entry["four_letter_identities_zero"]
        and entry["intertwiner_determinant"] != "0"
        for entries in strong_components.values()
        for entry in entries
    )
)
report["verdict"] = {
    "all_M_B_C_traces_reversal_invariant_over_Q_x": verdict,
    "raw_large_M_algebra_reversal_is_false":
        not report["large_M_component"]["raw_reversal_closure_zero"],
}
assert verdict

data_path = ROOT / "data/op-invariance/tube_delta2_exact_trace_reversal.json"
data_path.write_text(json.dumps(report, indent=1, default=str) + "\n")

result_path = ROOT / "results/op-invariance/tube_delta2_exact_trace_reversal.md"
result_lines = [
    "# Tube Delta={2,m-1}: exact characteristic-zero trace reversal",
    "",
    "The two weighted transfer letters are treated over `Q(x)`.",
    "",
    "- Large `M` SCC: 26 states; 161 word matrices (maximum word length 9)",
    "  form an exact algebra basis. Its trace-pairing quotient has dimension",
    "  73. All 483 basis/generator rows satisfy the exact reversal relations",
    "  on all 161 trace coordinates.",
    "- Raw reversal does not descend to the full 161-dimensional algebra;",
    "  passage to the trace quotient is essential.",
    "- Other cyclic SCCs: six 2-state `M` components; six 2-state and one",
    "  6-state `B` components; eight 2-state `C` components. Each has an",
    "  explicit invertible rational four-letter transpose intertwiner with",
    "  determinant `+1` or `-1`.",
    "",
    f"VERDICT: exact reversal invariance of every `M`, `B`, and `C` trace "
    f"over `Q(x)`: {verdict}.",
]
result_path.write_text("\n".join(result_lines) + "\n")
print(json.dumps({
    "stage": "write",
    "data": str(data_path.relative_to(ROOT)),
    "result": str(result_path.relative_to(ROOT)),
    "verdict": verdict,
}), flush=True)

"""Check the fixed A6 cokernel obstruction over GF(5), without a search."""

import argparse
import importlib.metadata
import json
from pathlib import Path
import platform

import qpa


DEFAULT = Path("data/brick-semibrick-bicompact/boundary-cokernel.json")
ARROWS = [("1", "0", "a"), ("1", "2", "b"), ("3", "2", "c"),
          ("3", "4", "d"), ("5", "4", "e")]
INTERVALS = [(0, 1), (3, 5), (1, 2), (4, 5), (0, 3), (3, 4)]
EXPECTED_HOM = [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0],
                [0, 0, 1, 0, 0, 0], [0, 1, 0, 1, 0, 0],
                [1, 0, 0, 0, 1, 0], [0, 1, 0, 0, 0, 1]]


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def underlying(f):
    out = [[0] * f.range.dimension for _ in range(f.source.dimension)]
    a = b = 0
    for s, t, block in zip(f.source.dimension_vector, f.range.dimension_vector,
                           f.vertex_matrices):
        for i in range(s):
            for j in range(t):
                out[a+i][b+j] = block[i][j]
        a += s
        b += t
    return out


def compute():
    field = qpa.Field.prime(5)
    A = qpa.PathAlgebra(field, qpa.Quiver(list("012345"), ARROWS))

    def interval(i, j):
        dims = [int(i <= v <= j) for v in range(6)]
        return A.module_from_integer_matrices(dims, [
            (name, [[1]]) for s, t, name in ARROWS if dims[int(s)] and dims[int(t)]])

    labels = [interval(i, j) for i, j in INTERVALS]
    lower, upper = labels[:3], labels[3:]
    hom = [[x.hom_dimension_to(y) for y in labels] for x in labels]
    require(hom == EXPECTED_HOM, "Label Hom matrix differs")
    ext = [[x.ext1_dimension(y) for y in labels] for x in labels]
    require(all(ext[i][i] == 0 for i in range(6)), "A label is not rigid")
    require(all(ext[i][j] == 0 for i in range(3) for j in range(3, 6)),
            "A lower-to-upper Ext is nonzero")
    total = qpa.MatrixModule.direct_sum(labels)
    require(not total.annihilator(), "Boundary is not faithful")
    require(not qpa.MatrixModule.direct_sum(upper).annihilator(), "Upper sum is not faithful")
    r_dimension = total.hom_dimension_to(total)
    require(r_dimension == 9, "Wrong boundary endomorphism dimension")
    projectives = A.indecomposable_projectives()
    injectives = A.indecomposable_injectives()
    require(all(d.hom_dimension_to(p) == 0 for d in lower for p in projectives),
            "A does not belong to F")
    require(all(i.hom_dimension_to(u) == 0 for i in injectives for u in upper),
            "DA does not belong to T")
    require(sum(p.dimension for p in projectives) == 11, "Wrong algebra dimension")

    r_arrows, r_maps = [], []
    for i, x in enumerate(labels):
        for j, y in enumerate(labels):
            if i != j:
                for z, f in enumerate(x.hom_basis_to(y)):
                    name = f"h{i}_{j}_{z}"
                    r_arrows.append((str(i), str(j), name))
                    r_maps.append((name, underlying(f)))
    R = qpa.PathAlgebra(field, qpa.Quiver([str(i) for i in range(6)], r_arrows))
    natural = R.module_from_matrices([x.dimension for x in labels], r_maps)
    require(natural.hom_dimension_to(natural) == 21, "Wrong double-centralizer dimension")

    # Explicit matrix-unit basis of the commutant: H acts on U1,
    # K on D1, and L on the isolated D2. All entries use global vertices.
    units = ([('H', r, c) for r in range(4) for c in range(4) if r < 2 or c >= 2]
             + [('K', r, c) for r, cs in [(3, [3, 4]), (4, [4]), (5, [4, 5])]
                for c in cs]
             + [('L', r, c) for r in [1, 2] for c in [1, 2]])
    label_components = ['H', 'K', 'L', 'K', 'H', 'K']
    for component, row, col in units:
        blocks = []
        for (start, end), label_component in zip(INTERVALS, label_components):
            vertices = list(range(start, end+1))
            blocks.append([[int(component == label_component and r == row and c == col)
                            for c in vertices] for r in vertices])
        # QPA checks the R-linearity of each proposed matrix unit.
        natural.homomorphism_to(natural, blocks)
    require(len(units) == 21, "Wrong commutant basis size")
    # Independence is immediate on the distinct entries of U1,D1,D2.
    vertex_units = [[u for u in units if u[2] == v] for v in range(6)]
    supported_arrows = {'H': {'a', 'b', 'c'}, 'K': {'d', 'e'}, 'L': {'b'}}
    b_maps = []
    for source, target, name in ARROWS:
        s, t = int(source), int(target)
        matrix = [[0] * len(vertex_units[t]) for _ in vertex_units[s]]
        for i, (component, row, _) in enumerate(vertex_units[s]):
            if name in supported_arrows[component]:
                matrix[i][vertex_units[t].index((component, row, t))] = 1
        b_maps.append((name, matrix))
    B = A.module_from_integer_matrices([len(x) for x in vertex_units], b_maps)
    identity = B.element([[field.element(int(r == c)) for _, r, c in us]
                          for us in vertex_units])
    inclusion = B.subrepresentation_inclusion([identity])
    require(inclusion.source.dimension == 11, "The action image is not A")
    C = inclusion.cokernel()
    X, simple3 = interval(1, 3), interval(3, 3)
    target = qpa.MatrixModule.direct_sum([X, X, X, simple3])
    require(C.isomorphic_to(target), "C is not X^3 plus S3")
    require(all(C.hom_dimension_to(u) == 0 for u in upper), "C is not in T")
    approximation = qpa.MatrixModule.right_approximation_by_add_list(lower, C)
    trace_quotient = approximation.cokernel()
    require(trace_quotient.isomorphic_to(qpa.MatrixModule.direct_sum([simple3]*3)),
            "The lower-label trace quotient is not S3^3")
    require(C.dimension_vector[0] == C.dimension_vector[5] == 0
            and C.dimension_vector[3] > 0, "Dimension obstruction to Filt(D) differs")

    # These exact sequences provide a heart composition series for C[-1].
    u0_in_d1 = upper[0].hom_basis_to(lower[1])[0]
    require(u0_in_d1.kernel().is_zero and u0_in_d1.cokernel().isomorphic_to(simple3),
            "The sequence U0 -> D1 -> S3 differs")
    d2_in_x = lower[2].hom_basis_to(X)[0]
    require(d2_in_x.kernel().is_zero and d2_in_x.cokernel().isomorphic_to(simple3),
            "The sequence D2 -> X -> S3 differs")

    # The left action is encoded as a right action of A^op. Group matrix
    # units by their row; left multiplication moves that row along a
    # reversed arrow. QPA computes the cokernel and its module dual.
    opposite = A.opposite()
    row_units = [[u for u in units if u[1] == v] for v in range(6)]
    left_maps = []
    for (source, target, name), (_, _, opposite_name) in zip(ARROWS, opposite.quiver.arrows):
        s, t = int(source), int(target)
        matrix = [[0] * len(row_units[s]) for _ in row_units[t]]
        for i, (component, _, col) in enumerate(row_units[t]):
            if name in supported_arrows[component]:
                matrix[i][row_units[s].index((component, s, col))] = 1
        left_maps.append((opposite_name, matrix))
    left_B = opposite.module_from_integer_matrices([len(x) for x in row_units], left_maps)
    left_identity = left_B.element([[field.element(int(r == c)) for _, r, c in us]
                                   for us in row_units])
    left_inclusion = left_B.subrepresentation_inclusion([left_identity])
    require(left_inclusion.source.dimension == 11, "Left action image is not A")
    left_C = left_inclusion.cokernel()
    dual_left_C = left_C.dual()
    require(dual_left_C.isomorphic_to(qpa.MatrixModule.direct_sum(
        [upper[1], interval(0, 2), interval(0, 2)])), "Dual left cokernel differs")
    # Finite-dimensional tensor/Ext duality computes tensor and Tor
    # dimensions using QPA's Hom and Ext operations on right A-modules.
    tensor_square_dimension = C.hom_dimension_to(dual_left_C)
    tor1_square_dimension = C.ext1_dimension(dual_left_C)
    require(tensor_square_dimension == 0, "C tensor_A C is nonzero")
    require(tor1_square_dimension == 8, "Tor_1(C,C) has wrong dimension")

    # These decompositions give all-field Hom descriptions of the two
    # adjoint kernels in the accompanying note. This is a fixed witness,
    # not an enumeration of modules or torsion pairs.
    b_intervals = [(4, 4), (4, 5), (3, 4), (2, 3), (2, 3),
                   (0, 3), (0, 3), (1, 2), (1, 2)]
    db_intervals = [(5, 5), (3, 5), (3, 3), (0, 3), (0, 3),
                    (1, 2), (1, 2), (0, 1), (0, 1)]
    dual_left_B = left_B.dual()
    require(B.isomorphic_to(qpa.MatrixModule.direct_sum(
        [interval(i, j) for i, j in b_intervals])), "B decomposition differs")
    require(dual_left_B.isomorphic_to(qpa.MatrixModule.direct_sum(
        [interval(i, j) for i, j in db_intervals])), "Dual left B decomposition differs")
    simple0, simple1, simple2, p1 = [interval(i, j) for i, j in
                                    [(0, 0), (1, 1), (2, 2), (0, 2)]]
    require(simple1.hom_dimension_to(dual_left_B) == 0, "S1 is not in the tensor kernel")
    coind_generators = [simple0, p1, simple2]
    require(all(B.hom_dimension_to(y) == 0 for y in coind_generators),
            "A proposed coinduction-kernel generator is not in the kernel")
    require(B.hom_dimension_to(simple1) > 0, "S1 unexpectedly belongs to the coinduction kernel")
    kernel_cross_ext = [simple1.ext1_dimension(y) for y in coind_generators]
    require(kernel_cross_ext == [1, 1, 1], "Kernel cross-Ext dimensions differ")
    kernel_sequences = [(p1, upper[1], simple3), (simple0, p1, lower[2]),
                        (simple2, p1, lower[0]), (simple0, lower[0], simple1)]
    for sub, middle, quotient in kernel_sequences:
        maps = sub.hom_basis_to(middle)
        require(len(maps) == 1, "A kernel-witness sequence has a different Hom dimension")
        require(maps[0].kernel().is_zero and maps[0].cokernel().isomorphic_to(quotient),
                "A kernel-witness exact sequence differs")
    require(ext[4][3] == 1, "The upper-label extension obstruction differs")
    return {
        'field': 'GF(5)', 'module_side': 'right; row action; traversal path products',
        'vertices': list('012345'), 'arrows': ARROWS, 'relations': [],
        'label_order': ['D0', 'D1', 'D2', 'U0', 'U1', 'U2'],
        'label_intervals': INTERVALS, 'hom_matrix': hom, 'ext1_matrix': ext,
        'boundary_faithful': True, 'upper_sum_faithful': True, 'A_in_F': True, 'DA_in_T': True,
        'dimensions_A_R_B_C': [11, r_dimension, B.dimension, C.dimension],
        'commutant_matrix_units': units, 'B_dimension_vector': B.dimension_vector,
        'B_arrow_matrices': b_maps, 'image_A_dimension_vector': inclusion.source.dimension_vector,
        'C_dimension_vector': C.dimension_vector,
        'C_interval_summands': [(1, 3), (1, 3), (1, 3), (3, 3)],
        'lower_trace_dimension_vector': approximation.image_module().dimension_vector,
        'lower_trace_quotient_dimension_vector': trace_quotient.dimension_vector,
        'C_shift_heart_length': 11,
        'C_shift_heart_multiplicities': {'D1[-1]': 4, 'D2[-1]': 3, 'U0': 4},
        'left_C_dimension_vector': left_C.dimension_vector,
        'dual_left_C_interval_summands': [(0, 3), (0, 2), (0, 2)],
        'tensor_square_dimension': tensor_square_dimension,
        'tor1_square_dimension': tor1_square_dimension,
        'B_interval_summands': b_intervals,
        'dual_left_B_interval_summands': db_intervals,
        'tensor_kernel_generators': [(1, 1)],
        'coinduction_kernel_generators': [(0, 0), (0, 2), (2, 2)],
        'kernel_cross_ext1_dimensions': kernel_cross_ext,
        'kernel_generator_heart_lengths': {'S1[-1]': 5, 'S0': 4, 'P1': 3, 'S2': 4},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--certificate', type=Path, default=DEFAULT)
    args = parser.parse_args()
    witness = json.loads(json.dumps(compute()))
    if args.write:
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps({
            'backend': 'qpa-rust', 'backend_version': importlib.metadata.version('qpa-rust'),
            'python_version': platform.python_version(), 'witness': witness,
        }, indent=2)+'\n')
    else:
        recorded = json.loads(args.certificate.read_text())
        require(recorded['witness'] == witness, 'Certificate differs from exact recomputation')
    print(json.dumps({'verified': True, 'field': 'GF(5)',
                      'dimensions_A_R_B_C': witness['dimensions_A_R_B_C'],
                      'C_not_in_Fac_D': True, 'C_not_in_Filt_D': True,
                      'certificate': str(args.certificate)}))


if __name__ == '__main__':
    main()

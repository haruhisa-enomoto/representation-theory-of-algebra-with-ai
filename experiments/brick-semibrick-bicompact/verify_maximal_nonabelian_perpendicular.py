"""Certify one maximal semibrick with a nonabelian Hom--Ext perpendicular.

All algebra and module operations use QPA. Maximality is certified by the
tilting-completion and reject-filtration argument in the accompanying note;
this is not a census of modules or semibricks.
"""

import json
import platform
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


ARROWS = [
    ("0", "2", "a"), ("0", "4", "c"), ("1", "0", "u"),
    ("2", "0", "b"), ("3", "2", "v"), ("4", "0", "d"), ("5", "4", "w"),
]
INPUTS = {
    "T": {
        "dimension_vector": [4, 3, 2, 1, 2, 1],
        "a": [[1, 0], [0, 1], [0, 0], [0, 0]],
        "c": [[-1, 0], [0, 1], [0, 0], [0, 0]],
        "u": [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]],
        "b": [[0, 0, -1, 0], [0, 0, 0, 1]], "v": [[-1, -1]],
        "d": [[0, 0, -1, 0], [0, 0, 0, -1]], "w": [[0, -1]],
    },
    "B": {
        "dimension_vector": [3, 2, 2, 1, 2, 1],
        "a": [[1, 0], [0, 1], [0, 0]], "c": [[-1, 0], [0, 1], [0, 0]],
        "u": [[1, 0, 0], [0, 1, 0]], "b": [[0, 0, 0], [0, 0, 1]],
        "v": [[-1, -1]], "d": [[0, 0, 0], [0, 0, -1]], "w": [[0, -1]],
    },
    "C": {"dimension_vector": [0, 0, 1, 1, 0, 0], "v": [[1]]},
    "D": {"dimension_vector": [0, 0, 0, 0, 1, 1], "w": [[1]]},
    "U": {
        "dimension_vector": [2, 1, 2, 1, 1, 1],
        "a": [[1, 0], [0, 0]], "c": [[1], [0]], "u": [[1, 0]],
        "b": [[0, 1], [0, 1]], "v": [[0, 1]],
        "d": [[0, -1]], "w": [[-1]],
    },
    "V": {
        "dimension_vector": [2, 1, 1, 1, 2, 1],
        "a": [[1], [0]], "c": [[1, 0], [0, 0]], "u": [[1, 0]],
        "b": [[0, 1]], "v": [[-1]],
        "d": [[0, -1], [0, 1]], "w": [[0, 1]],
    },
}


def encode(module):
    return {
        "dimension_vector": module.dimension_vector,
        "arrow_matrices": [
            [[str(x) for x in row] for row in matrix]
            for matrix in module.arrow_matrices
        ],
    }


def verify(field, name):
    p = qpa.PathAlgebra(field, qpa.Quiver([str(i) for i in range(6)], ARROWS))
    a, c, u, b, v, d, w = [p.generator(arrow[2]) for arrow in ARROWS]
    A = p.quotient([a*b+c*d, b*a, b*c, d*a, d*c])
    modules = {
        key: A.module_from_integer_matrices(
            data["dimension_vector"],
            [(arrow[2], data[arrow[2]]) for arrow in ARROWS if arrow[2] in data],
        )
        for key, data in INPUTS.items()
    }
    T, B, C, D, U, V = (modules[key] for key in ("T", "B", "C", "D", "U", "V"))
    sigma = [B, C, D]
    P = A.indecomposable_projectives()
    S = A.simple_modules()[0]
    assert A.dimension() == "19"
    assert len(B.annihilator()) == len(T.annihilator()) == 0
    assert [[len(X.hom_basis_to(Y)) for Y in sigma] for X in sigma] == [
        [1, 0, 0], [0, 1, 0], [0, 0, 1]
    ]
    assert all(X.ext1(Y).dimension == 0 for X in sigma for Y in sigma)

    # T is partial tilting; its displayed radical quotient is B and its
    # kernel is a quotient of B. Thus Fac(T) is the torsion closure of B.
    assert T.projective_dimension(1) == 1 and T.ext1(T).dimension == 0
    radical_map = T.endomorphism_from_matrix(T.endomorphism_algebra().radical_basis_matrices[0])
    I = radical_map.image_module()
    assert radical_map.cokernel().isomorphic_to(B)
    assert any(f.is_surjective for f in B.hom_basis_to(I))

    # The cokernels of monic left add(T) approximations complete T to a
    # classical tilting module with the same generated torsion class.
    completion = [T]
    approximations = []
    for i, projective in enumerate(P):
        f = projective.minimal_left_add_approximation(T)
        assert f.is_injective
        E = f.cokernel()
        assert E.projective_dimension(1) in (0, 1)
        completion.append(E)
        approximations.append({
            "vertex": i, "target": encode(f.range), "cokernel": encode(E),
            "map_matrices": [[[str(x) for x in row] for row in m] for m in f.vertex_matrices],
        })

    # Every tau of a summand lies in Filt(Sub(sigma)). Rejecting by B
    # removes successive subobjects whose quotients embed in sums of B.
    expected_terminals = ["0", "0", "0", "C", "C", "D", "D"]
    rejection_records = []
    for label, M, expected in zip(["T"] + [f"E{i}" for i in range(6)], completion, expected_terminals):
        N = M.d_tr()
        chain = []
        while True:
            hom_dimension = len(N.hom_basis_to(B))
            chain.append({"module": encode(N), "Hom_to_B": hom_dimension})
            if hom_dimension == 0:
                break
            inclusion = N.reject_of(B)
            assert inclusion.is_injective
            assert inclusion.source.dimension < N.dimension
            N = inclusion.source
        if expected == "0":
            assert N.is_zero
        else:
            assert N.isomorphic_to(modules[expected])
        rejection_records.append({"summand": label, "chain": chain, "terminal": expected})

    def hom_ext(X):
        return [[len(s.hom_basis_to(X)), s.ext1(X).dimension] for s in sigma]

    assert C.first_syzygy().isomorphic_to(S) and D.first_syzygy().isomorphic_to(S)
    assert B.first_syzygy().isomorphic_to(qpa.MatrixModule.direct_sum([P[2], P[4], S]))
    assert hom_ext(S) == [[0, 1], [0, 1], [0, 1]]
    assert hom_ext(U) == hom_ext(V) == [[0, 0], [0, 0], [0, 0]]
    R = qpa.MatrixModule.direct_sum([U, V])
    inc_u, inc_v = R.direct_sum_inclusions()
    projection = R.direct_sum_projections()[0]
    soc_u, soc_v = S.hom_basis_to(U)[0], S.hom_basis_to(V)[0]
    assert soc_u.vertex_matrices[0] == soc_v.vertex_matrices[0] == [[field.element(0), field.element(1)]]
    j = soc_u.compose(inc_u).negate().add(soc_v.compose(inc_v))
    assert j.is_injective
    assert j.cokernel().isomorphic_to(qpa.MatrixModule.direct_sum(sigma))

    # Construct only the two reflected projectives used by the witness.
    reflected = []
    units = []
    extension_counts = []
    for i in (0, 1):
        X = P[i]
        unit = X.identity()
        assert all(len(s.hom_basis_to(X)) == 0 for s in sigma)
        counts = [s.ext1(X).dimension for s in sigma]
        assert counts == ([3, 1, 1] if i == 0 else [1, 1, 1])
        for s, count in zip(sigma, counts):
            for _ in range(count):
                ext = s.ext1(X)
                inclusion = ext.syzygy_inclusion.push_out_with(ext.basis[0])[0]
                assert inclusion.is_injective and inclusion.cokernel().isomorphic_to(s)
                unit = unit.compose(inclusion)
                X = inclusion.range
        assert hom_ext(X) == [[0, 0], [0, 0], [0, 0]]
        reflected.append(X)
        units.append(unit)
        extension_counts.append(counts)
    G0, G1 = reflected
    assert G0.dimension_vector == [11, 6, 8, 4, 8, 4]
    assert G1.dimension_vector == [5, 3, 4, 2, 4, 2]
    maps = G0.hom_basis_to(S)
    assert len(maps) == 1
    h = maps[0]
    assert h.is_surjective and not units[0].compose(h).is_zero
    f = h.compose(j).compose(projection)
    K = f.kernel()
    assert f.image_module().isomorphic_to(S)
    assert hom_ext(K) == [[0, 0], [0, 0], [0, 0]]
    assert projection.kernel().isomorphic_to(V) and not projection.is_injective

    return {
        "field": name,
        "semibrick_Hom_matrix": [[len(X.hom_basis_to(Y)) for Y in sigma] for X in sigma],
        "semibrick_Ext_matrix": [[X.ext1(Y).dimension for Y in sigma] for X in sigma],
        "tilting_approximations": approximations,
        "tau_reject_filtrations": rejection_records,
        "obstruction": {
            "Hom_Ext_sigma_S0": hom_ext(S), "Hom_Ext_sigma_U": hom_ext(U),
            "Hom_Ext_sigma_V": hom_ext(V), "reflection_S0": encode(R),
            "extension_counts_for_P0_P1": extension_counts,
            "G0": encode(G0), "G1": encode(G1), "kernel_f": encode(K),
            "Hom_Ext_sigma_kernel_f": hom_ext(K),
            "image_f_is_S0": True, "cokernel_j_is_sum_sigma": True,
            "coimage_comparison_kernel_is_V": True,
        },
    }


def main():
    certificate = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "/root", "engine": "QPA Rust port, Python binding",
        "qpa_rust_version": version("qpa-rust"), "python_version": platform.python_version(),
        "command": "uv run python experiments/brick-semibrick-bicompact/verify_maximal_nonabelian_perpendicular.py",
        "scope": "One fixed maximality certificate and obstruction over Q, F_2 and F_3. No module census.",
        "conventions": "right modules, row-vector actions, paths in traversal order",
        "algebra": {"vertices": [str(i) for i in range(6)], "arrows": ARROWS,
                    "relations": ["ab+cd", "ba", "bc", "da", "dc"]},
        "inputs": INPUTS,
        "results": [verify(field, name) for field, name in (
            (qpa.Field.rational(), "Q"), (qpa.Field.prime(2), "F_2"), (qpa.Field.prime(3), "F_3")
        )],
    }
    output = Path("data/brick-semibrick-bicompact/maximal-nonabelian-perpendicular.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(f"Verified maximality and the obstruction over Q, F_2, F_3; wrote {output}")


if __name__ == "__main__":
    main()

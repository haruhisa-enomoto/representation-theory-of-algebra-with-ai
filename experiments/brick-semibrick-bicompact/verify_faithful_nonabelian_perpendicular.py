"""Verify the fixed faithful-brick obstruction to abelian perpendiculars.

All algebra and module operations use the source-faithful QPA engine. This
verifies one displayed construction; it does not enumerate algebras or modules.
The accompanying proof supplies the arbitrary-characteristic assertion.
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
B_INPUT = {
    "dimension_vector": [3, 2, 2, 1, 2, 1],
    "a": [[1, 0], [0, 1], [0, 0]],
    "c": [[-1, 0], [0, 1], [0, 0]],
    "u": [[1, 0, 0], [0, 1, 0]],
    "b": [[0, 0, 0], [0, 0, 1]],
    "v": [[-1, -1]],
    "d": [[0, 0, 0], [0, 0, -1]],
    "w": [[0, -1]],
}
Y_INPUT = {
    "dimension_vector": [2, 1, 1, 0, 1, 1],
    "a": [[1], [0]], "c": [[1], [0]], "u": [[1, 0]],
    "b": [[0, 1]], "d": [[0, -1]], "w": [[-1]],
}
Z_INPUT = {
    "dimension_vector": [2, 1, 1, 1, 1, 0],
    "a": [[1], [0]], "c": [[1], [0]], "u": [[1, 0]],
    "b": [[0, 1]], "d": [[0, -1]], "v": [[-1]],
}


def verify(field, name):
    path_algebra = qpa.PathAlgebra(
        field, qpa.Quiver([str(i) for i in range(6)], ARROWS)
    )
    a, c, u, b, v, d, w = [path_algebra.generator(x[2]) for x in ARROWS]
    algebra = path_algebra.quotient([a*b+c*d, b*a, b*c, d*a, d*c])

    def module(data):
        return algebra.module_from_integer_matrices(
            data["dimension_vector"],
            [(arrow[2], data[arrow[2]]) for arrow in ARROWS if arrow[2] in data],
        )

    B, Y, Z = (module(data) for data in (B_INPUT, Y_INPUT, Z_INPUT))
    S = algebra.simple_modules()[0]
    projectives = algebra.indecomposable_projectives()
    R = qpa.MatrixModule.direct_sum([Y, Z])
    y_inclusion, z_inclusion = R.direct_sum_inclusions()
    projection, _ = R.direct_sum_projections()
    sy = S.hom_basis_to(Y)[0]
    sz = S.hom_basis_to(Z)[0]
    # The chosen socle bases have coordinate one at vertex 0.
    assert sy.vertex_matrices[0] == [[field.element(0), field.element(1)]]
    assert sz.vertex_matrices[0] == [[field.element(0), field.element(1)]]
    j = sy.compose(y_inclusion).negate().add(sz.compose(z_inclusion))

    # Each pushout removes one independent Ext class because B is rigid.
    # No decomposition or search for indecomposable modules is used.
    G = projectives[0]
    unit = G.identity()
    ext_dimensions = []
    for expected in (3, 2, 1):
        ext = B.ext1(G)
        assert ext.dimension == expected
        assert len(B.hom_basis_to(G)) == 0
        ext_dimensions.append(ext.dimension)
        pushout = ext.syzygy_inclusion.push_out_with(ext.basis[0])
        assert pushout is not None
        inclusion = pushout[0]
        assert inclusion.is_injective and inclusion.cokernel().isomorphic_to(B)
        unit = unit.compose(inclusion)
        G = inclusion.range
    assert B.ext1(G).dimension == 0
    h_basis = G.hom_basis_to(S)
    assert len(h_basis) == 1
    h = h_basis[0]
    f = h.compose(j).compose(projection)
    K = f.kernel()

    def hom_ext(X):
        return [len(B.hom_basis_to(X)), B.ext1(X).dimension]

    syzygy_model = qpa.MatrixModule.direct_sum([projectives[2], projectives[4], S])
    omega = B.first_syzygy()
    top_projection = projectives[0].top_projection()
    checks = {
        "algebra_dimension": algebra.dimension(),
        "B_annihilator_dimension": len(B.annihilator()),
        "B_end_dimension": B.endomorphism_algebra().dimension,
        "Ext_B_B": B.ext1(B).dimension,
        "syzygy_B_is_P2_plus_P4_plus_S0": omega.isomorphic_to(syzygy_model),
        "Hom_Ext_B_S0": hom_ext(S),
        "Hom_Ext_B_projectives": [hom_ext(P) for P in projectives],
        "all_syzygy_maps_to_P0_die_in_top": all(
            g.compose(top_projection).is_zero for g in omega.hom_basis_to(projectives[0])
        ),
        "Y_dimension_vector": Y.dimension_vector,
        "Z_dimension_vector": Z.dimension_vector,
        "Hom_Ext_B_Y": hom_ext(Y), "Hom_Ext_B_Z": hom_ext(Z),
        "j_injective": j.is_injective,
        "cokernel_j_is_B": j.cokernel().isomorphic_to(B),
        "extension_j_nonsplit": not j.is_split_monomorphism,
        "G_dimension_vector": G.dimension_vector,
        "Hom_Ext_B_G": hom_ext(G),
        "unit_P0_to_G_injective": unit.is_injective,
        "Hom_G_S0": len(h_basis),
        "h_surjective": h.is_surjective,
        "h_restricts_nontrivially_to_P0": not unit.compose(h).is_zero,
        "image_f_is_S0": f.image_module().isomorphic_to(S),
        "Hom_Ext_B_kernel_f": hom_ext(K),
        "coimage_comparison_kernel_is_Z": projection.kernel().isomorphic_to(Z),
        "coimage_comparison_not_monic": not projection.is_injective,
    }
    expected = {
        "algebra_dimension": "19", "B_annihilator_dimension": 0,
        "B_end_dimension": 1, "Ext_B_B": 0,
        "syzygy_B_is_P2_plus_P4_plus_S0": True,
        "Hom_Ext_B_S0": [0, 1],
        "Hom_Ext_B_projectives": [[0, 3], [0, 1], [0, 2], [0, 1], [0, 2], [0, 1]],
        "all_syzygy_maps_to_P0_die_in_top": True,
        "Y_dimension_vector": [2, 1, 1, 0, 1, 1],
        "Z_dimension_vector": [2, 1, 1, 1, 1, 0],
        "Hom_Ext_B_Y": [0, 0], "Hom_Ext_B_Z": [0, 0],
        "j_injective": True, "cokernel_j_is_B": True,
        "extension_j_nonsplit": True,
        "G_dimension_vector": [11, 6, 7, 3, 7, 3],
        "Hom_Ext_B_G": [0, 0], "unit_P0_to_G_injective": True,
        "Hom_G_S0": 1, "h_surjective": True,
        "h_restricts_nontrivially_to_P0": True,
        "image_f_is_S0": True, "Hom_Ext_B_kernel_f": [0, 0],
        "coimage_comparison_kernel_is_Z": True,
        "coimage_comparison_not_monic": True,
    }
    assert checks == expected, {"field": name, "actual": checks, "expected": expected}
    return {"field": name, "successive_Ext_dimensions": ext_dimensions, "checks": checks}


def main():
    certificate = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "/root", "engine": "QPA Rust port, Python binding",
        "qpa_rust_version": version("qpa-rust"), "python_version": platform.python_version(),
        "command": "uv run python experiments/brick-semibrick-bicompact/verify_faithful_nonabelian_perpendicular.py",
        "conventions": "right modules, row-vector actions, paths in traversal order",
        "scope": "One fixed algebra and displayed construction over Q, F_2 and F_3; no module census.",
        "algebra": {"vertices": [str(i) for i in range(6)], "arrows": ARROWS,
                    "relations": ["ab+cd", "ba", "bc", "da", "dc"]},
        "inputs": {"B": B_INPUT, "Y": Y_INPUT, "Z": Z_INPUT},
        "map_recipe": "R=Y+Z; j:S0->R is minus the Y socle inclusion plus the Z socle inclusion. Reflect P0 by three nonsplit pushouts of the first QPA Ext basis vector. For the unique Hom basis map h:G->S0, f is h followed by j and projection to Y. Its coimage comparison is R->Y, with kernel Z.",
        "results": [verify(qpa.Field.rational(), "Q"), verify(qpa.Field.prime(2), "F_2"),
                    verify(qpa.Field.prime(3), "F_3")],
    }
    output = Path("data/brick-semibrick-bicompact/faithful-nonabelian-perpendicular.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(f"Verified the fixed construction over Q, F_2, F_3; wrote {output}")


if __name__ == "__main__":
    main()

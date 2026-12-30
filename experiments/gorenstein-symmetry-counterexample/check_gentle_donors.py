"""Check two rational sink attachments and all projective corner sections for donor F."""

import hashlib
import itertools
import json
import platform
from importlib.metadata import version
from pathlib import Path

import numpy as np
import qpa
import sympy as sp


VERTICES = ("1", "2", "3", "t", "s", "l")
OUTPUT = Path(__file__).resolve().parents[2] / "data/gorenstein-symmetry-counterexample/gentle-donors.json"


def algebra(donor=None, with_source=False):
    """QPA right modules; path words follow the arrows from left to right."""
    vertices = list(VERTICES[:3])
    arrows = [("1", "2", "a"), ("1", "2", "b"), ("2", "3", "c"), ("2", "3", "d")]
    if donor is not None:
        assert donor in ("F", "3S3")
        vertices.extend(("t", "s"))
        t_arrows = ["g"] if donor == "F" else ["g0", "g1", "g2"]
        arrows.extend(("3", "t", name) for name in t_arrows)
        arrows.extend([("2", "s", "u"), ("3", "s", "w")])
    if with_source:
        vertices.append("l")
        arrows.append(("l", "1", "z"))
    path = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(vertices, arrows))
    p = path.generator
    relations = [p("a") * p("c"), p("b") * p("d")]
    if donor is not None:
        relations.extend(p("c") * p(g) for g in t_arrows)
        if donor == "3S3":
            relations.extend(p("d") * p(g) for g in t_arrows)
        relations.extend([p("a") * p("u"), p("c") * p("w"),
                          p("b") * p("u") - p("a") * p("d") * p("w")])
    if with_source:
        relations.extend([p("z") * p("a"), p("z") * p("b") * p("u")])
    return path.quotient(relations)


def path_module(base, first, second):
    count = len(base.simple_modules())
    return base.module_from_matrices([1, 1, 1] + [0] * (count - 3),
                                     [(first, [[1]]), (second, [[1]])])


def donor_q(base):
    count = len(base.simple_modules())
    return base.module_from_matrices([1, 2, 1] + [0] * (count - 3),
                                     [("a", [[1, 0]]), ("b", [[0, 1]]), ("d", [[1], [0]])])


def quotient_kernel(source, target):
    maps = source.hom_basis_to(target)
    assert len(maps) == 1 and maps[0].is_surjective
    return maps[0].kernel()


def ext_dimensions(source, target, global_dimension):
    groups = [source.hom_dimension_to(target)]
    syzygy = source
    for degree in range(1, global_dimension + 1):
        groups.append(syzygy.ext1_dimension(target))
        if degree < global_dimension:
            syzygy = syzygy.nth_syzygy(1)
    return groups


def check_serre_shift_two(source, target):
    assert source.projective_dimension(2) == 2
    resolution = source.projective_resolution()
    first = resolution.differential(1).nakayama()
    second = resolution.differential(2).nakayama()
    assert first.cokernel().is_zero and second.compose(first).is_zero
    assert first.kernel().dimension_vector == second.image_module().dimension_vector
    assert second.kernel().isomorphic_to(target)


def check_old_base():
    base = algebra()
    simples = base.simple_modules()
    assert [m.projective_dimension(2) for m in simples] == [2, 1, 0]
    f = path_module(base, "a", "d")
    v = path_module(base, "b", "c")
    q = donor_q(base)
    kernel = quotient_kernel(base.indecomposable_projectives()[0], q)
    assert kernel.isomorphic_to(simples[2]) and quotient_kernel(q, f).isomorphic_to(simples[1])
    groups = {s: {t: ext_dimensions(x, y, 2) for t, y in (("F", f), ("V", v), ("S3", simples[2]))}
              for s, x in (("F", f), ("V", v))}
    assert groups["F"] == {"F": [1, 0, 0], "V": [0, 0, 1], "S3": [0, 0, 1]}
    assert groups["V"] == {"F": [0, 0, 1], "V": [1, 0, 0], "S3": [0, 0, 1]}
    assert ext_dimensions(q, v, 2) == [0, 0, 0]
    check_serre_shift_two(f, v)
    check_serre_shift_two(v, f)
    return {"ext_dimensions_0_to_2": groups, "Q_to_V": [0, 0, 0],
            "serre_shift_two_targets": {"F": "V", "V": "F"}}


def check_generation(simples, projectives, injectives, k, v):
    s1, s2, s3, ht, hs, terminal = simples
    assert injectives[5].isomorphic_to(terminal)
    assert quotient_kernel(injectives[0], terminal).isomorphic_to(s1)
    old_injective3 = quotient_kernel(injectives[2], terminal)
    inclusion, = v.hom_basis_to(old_injective3)
    assert inclusion.is_injective and quotient_kernel(inclusion.cokernel(), s1).isomorphic_to(s2)
    branch = quotient_kernel(v, s1)
    assert quotient_kernel(branch, s2).isomorphic_to(s3)
    assert quotient_kernel(k, s2).isomorphic_to(hs)
    assert quotient_kernel(projectives[2], s3).isomorphic_to(qpa.MatrixModule.direct_sum([ht, hs]))


def check_attachment(donor):
    base = algebra(donor, with_source=True)
    simples = base.simple_modules()
    projectives = base.indecomposable_projectives()
    injectives = base.indecomposable_injectives()
    assert int(base.dimension()) == 22
    simple_pd = [module.projective_dimension(4) for module in simples]
    assert simple_pd == [3, 2, 1, 0, 0, 4]
    f = path_module(base, "a", "d")
    v = path_module(base, "b", "c")
    ht, hs, terminal = simples[3:]
    if donor == "F":
        t_module = f
    else:
        t_module = qpa.MatrixModule.direct_sum([simples[2]] * 3)
    inclusion, = ht.hom_basis_to(injectives[3])
    assert inclusion.is_injective and inclusion.cokernel().isomorphic_to(t_module)
    assert quotient_kernel(injectives[4], donor_q(base)).isomorphic_to(hs)
    assert quotient_kernel(projectives[5], terminal).isomorphic_to(v)
    k = quotient_kernel(injectives[4], f)
    assert k.dimension_vector == [0, 1, 0, 0, 1, 0]
    extensions = k.ext1(v)
    assert extensions.dimension == 1
    inclusion, _ = extensions.syzygy_inclusion.push_out_with(extensions.basis[0])
    z = inclusion.range
    assert inclusion.is_injective and inclusion.cokernel().isomorphic_to(k)
    assert z.dimension_vector == [1, 2, 1, 0, 1, 0]
    groups = {"I_s_to_V": ext_dimensions(injectives[4], v, 4),
              "Z_to_P_l": ext_dimensions(z, projectives[5], 4),
              "Z_to_V": ext_dimensions(z, v, 4),
              "F_to_V": ext_dimensions(f, v, 4)}
    assert groups == {"I_s_to_V": [0]*5, "Z_to_P_l": [0]*5,
                      "Z_to_V": [0]*5, "F_to_V": [0, 0, 1, 0, 0]}
    cartan = sp.Matrix.hstack(*(sp.Matrix(p.dimension_vector) for p in projectives))
    assert cartan == sp.Matrix(base.cartan_matrix()).T
    outer_dimension = 2*(int(base.dimension()) + 3**2 + 1 + 3*sum(k.dimension_vector)
                         + sum(projectives[5].dimension_vector))
    assert outer_dimension == 84
    record = {"base_dimension": 22, "twist_dimension": outer_dimension,
              "projective_cartan_columns": cartan.tolist(), "simple_projective_dimensions": simple_pd,
              "I_t": injectives[3].dimension_vector, "I_s": injectives[4].dimension_vector,
              "P_l": projectives[5].dimension_vector, "K": k.dimension_vector,
              "Z": z.dimension_vector, "K_ext1_V": extensions.dimension,
              "ext_dimensions_0_to_4": groups}
    if donor == "F":
        check_generation(simples, projectives, injectives, k, v)
        two_sinks = algebra(donor)
        check_serre_shift_two(two_sinks.indecomposable_injectives()[3], path_module(two_sinks, "b", "c"))
        record["two_sink_serre_shift_two_target_of_I_t"] = "V"
        record["generation_sequences_checked"] = True
    else:
        one_sink = cartan[:4, :4]
        serre = one_sink.T * one_sink.inv()
        x = sp.symbols("x")
        assert serre.charpoly(x).as_expr().expand() == ((x+1)**2*(x**2+7*x+1)).expand()
        point = sp.Matrix([1, 1, 1, 0])
        orbit = [list(serre**n*point) for n in range(3)]
        assert orbit == [[1, 1, 1, 0], [1, 1, -8, -3], [-17, -17, 55, 21]]
        record["one_sink_serre_orbit_start"] = orbit
        record["one_sink_serre_polynomial_descending"] = serre.charpoly().all_coeffs()
    return record


def corner_census(attachment):
    cartan = sp.Matrix(attachment["projective_cartan_columns"])
    assert cartan.det() == 1
    euler = cartan.inv().T
    identity = sp.eye(6)
    k, z = (sp.Matrix(attachment[name]) for name in ("K", "Z"))
    v = z - k
    corners = {}
    survivors = {}
    for size in range(6):
        for old in itertools.combinations(range(5), size):
            corner = list(old) + [5]
            p = cartan[:, corner]
            c = cartan[corner, corner]
            assert abs(c.det()) == 1
            core = cartan*euler - p*c.inv().T*identity[corner, :] - k*z.T*euler
            weight = p*c.inv().T*c
            if size == 0:
                orbit = [list(core**n*k) for n in range(7)]
                assert orbit[4] == [1, 2, 1, 0, 0, 0]
                assert sp.Matrix(orbit[5]) == -sp.Matrix(orbit[4]) and orbit[6] == orbit[4]
            assignments = np.array(list(itertools.product(range(6), repeat=len(corner))))
            core_array = np.array(core, dtype=np.int64)
            weight_array = np.array(weight, dtype=np.int64)
            euler_array = np.array(euler, dtype=np.int64)
            assembly_bound = (int(np.abs(core_array).max()) + len(corner)
                              * int(np.abs(weight_array).max()) * int(np.abs(euler_array).max()))
            assert 6*assembly_bound < 2**63
            actions = core_array - weight_array @ euler_array[assignments]
            # The bound on the infinity norm at each power certifies exact signed-64-bit products.
            tests = np.array(k.row_join(v).row_join(p), dtype=np.int64)
            norm = int(np.abs(actions).sum(axis=2).max())
            bound = max(1, norm)**6 * max(1, int(np.abs(tests).max()))
            assert bound < 2**63
            state = tests
            for _ in range(6):
                state = actions @ state
            selected = np.flatnonzero(~np.any(state, axis=(1, 2)))
            kernel_tests = np.eye(6, dtype=np.int64)[:, assignments[selected]].transpose(1, 0, 2)
            for _ in range(6):
                kernel_tests = actions[selected] @ kernel_tests
            passing = selected[~np.any(kernel_tests, axis=(1, 2))]
            label = "".join(VERTICES[j] for j in corner)
            corners[label] = {"assignments": len(assignments), "integer_bound": bound,
                              "passing": ["".join(VERTICES[i] for i in assignments[j]) for j in passing]}
            if len(passing):
                survivors[label] = len(passing)
    total = sum(row["assignments"] for row in corners.values())
    assert total == 100842 and len(corners) == 32
    assert survivors == {"13tl": 2, "13sl": 2, "123sl": 9, "13tsl": 7, "123tsl": 53}
    return {"vertices": VERTICES, "corner_count": len(corners), "assignment_count": total,
            "passing_assignments": sum(survivors.values()), "single_corner_split_fiber_orbit_of_K": orbit,
            "corners": corners}


def main():
    old = check_old_base()
    donors = {name: check_attachment(name) for name in ("3S3", "F")}
    census = corner_census(donors["F"])
    certificate = {
        "field": "Q", "module_convention": "QPA right rows over the opposite of the left algebra",
        "path_product_order": "travel order", "python": platform.python_version(),
        "qpa_rust": version("qpa-rust"), "sympy": sp.__version__, "numpy": np.__version__,
        "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "old_base": old, "donors": donors, "F_donor_sections": census,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(certificate, indent=2, default=int) + "\n")
    print(OUTPUT)


if __name__ == "__main__":
    main()

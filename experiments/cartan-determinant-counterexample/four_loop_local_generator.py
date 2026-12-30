"""QPA certificate for relative projective covers in the commutative four-loop example."""
from importlib.metadata import version
from itertools import combinations_with_replacement
import json

import qpa
from sympy import Matrix


def local_algebra():
    variables = [f"x{i}" for i in range(4)]
    quiver = qpa.Quiver(["z"], [("z", "z", x) for x in variables])
    path_algebra = qpa.PathAlgebra(qpa.Field.prime(2), quiver)
    x = [path_algebra.generator(name) for name in variables]
    relations = [x[i]*x[j] - x[j]*x[i] for i in range(4) for j in range(i+1, 4)]
    for i in range(4):
        neighbor, cube = x[(i+1) % 4], x[(i+2) % 4]
        relations.append(x[i]*neighbor - cube*cube*cube)
    relations.extend([x[0]*x[2], x[1]*x[3]])
    # Commutativity gives all quartic words from their sorted monomials.
    relations.extend(x[i]*x[j]*x[k]*x[l] for i, j, k, l in combinations_with_replacement(range(4), 4))
    return path_algebra.quotient(relations)


def truncation(regular, power):
    inclusion = regular.radical_inclusion()
    for _ in range(1, power):
        inclusion = inclusion.source.radical_inclusion().compose(inclusion)
    return inclusion.cokernel()


def length_two(algebra, active):
    return algebra.module_from_integer_matrices(
        [2], [(f"x{i}", [[0, 1], [0, 0]]) for i in active]
    )


def hom(source, target):
    dimension = source.hom_dimension_to(target)
    assert dimension is not None
    return dimension


def epimorphism(source, target):
    return next(mapping for mapping in source.hom_basis_to(target) if mapping.is_surjective)


def map_profile(sources, mapping):
    assert mapping.is_surjective and mapping.is_right_minimal
    kernel = mapping.kernel()
    source_homs = [hom(module, mapping.source) for module in sources]
    kernel_homs = [hom(module, kernel) for module in sources]
    target_homs = [hom(module, mapping.range) for module in sources]
    # The kernel of postcomposition by mapping is Hom(module,ker(mapping)).
    ranks = [total - null for total, null in zip(source_homs, kernel_homs, strict=True)]
    return {"surjective": True, "right_minimal": True,
            "kernel_layers": kernel.radical_series(), "source_Hom": source_homs,
            "kernel_Hom": kernel_homs, "target_Hom": target_homs, "image_Hom": ranks}


def main():
    algebra = local_algebra()
    simple, = algebra.simple_modules()
    regular, = algebra.indecomposable_projectives()
    t2, t3 = [truncation(regular, d) for d in (2, 3)]
    l1, l2 = [length_two(algebra, active) for active in ((0, 1), (2, 3))]
    modules = [t2, t3, regular, l1, l2]
    assert regular.radical_series() == [[1], [4], [4], [4]]
    assert [module.dimension for module in modules] == [5, 9, 13, 2, 2]
    assert all(module.top().dimension == 1 for module in modules)
    assert not l1.isomorphic_to(l2)
    matrix = [[hom(source, target) for target in modules] for source in modules]
    assert matrix == [[5, 8, 8, 2, 2], [5, 9, 12, 2, 2], [5, 9, 13, 2, 2],
                      [4, 4, 4, 2, 1], [4, 4, 4, 1, 2]]
    determinant = int(Matrix(matrix).det())
    assert determinant == -1

    pair = qpa.MatrixModule.direct_sum([l1, l2])
    components = [projection.compose(epimorphism(module, simple))
                  for projection, module in zip(pair.direct_sum_projections(), (l1, l2), strict=True)]
    onto_simple = components[0].add(components[1])
    kernel = onto_simple.kernel()
    expected_kernel = algebra.module_from_integer_matrices(
        [3], [(f"x{i}", [[0, int(i < 2), int(i >= 2)], [0, 0, 0], [0, 0, 0]])
              for i in range(4)]
    )
    assert kernel.isomorphic_to(expected_kernel)
    profiles = {"L1+L2_to_k": map_profile(modules, onto_simple),
                "T2_to_K": map_profile(modules, epimorphism(t2, kernel))}
    first, second = profiles.values()
    assert first["kernel_layers"] == [[1], [2]]
    assert second["kernel_layers"] == [[2]]
    assert first["image_Hom"] == first["target_Hom"] == [1, 1, 1, 1, 1]
    assert second["image_Hom"] == second["target_Hom"] == [3, 3, 3, 2, 2]
    for i, length_two_module in enumerate((l1, l2)):
        cover = epimorphism(t2, length_two_module)
        profile = map_profile(modules, cover)
        diagonal = length_two_module.hom_basis_to(t2)
        assert all(h.compose(cover).top().is_zero for h in diagonal)
        profile["diagonal_image_annihilates_top"] = True
        assert profile["kernel_layers"] == [[3]]
        expected = profile["target_Hom"].copy()
        expected[i+3] -= 1
        assert profile["image_Hom"] == expected
        profiles[f"T2_to_L{i+1}"] = profile

    result = {"field": "GF(2)", "engine": f"qpa-rust {version('qpa-rust')}",
              "module_convention": "QPA right modules, row actions; Z commutative",
              "generator_order": ["T2", "T3", "T4=Z", "L1", "L2"],
              "regular_radical_layers": regular.radical_series(), "hom_source_rows": matrix,
              "hom_determinant": determinant,
              "K_top_generator_images": ["r1", "r1", "r2", "r2"],
              "maps": profiles}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

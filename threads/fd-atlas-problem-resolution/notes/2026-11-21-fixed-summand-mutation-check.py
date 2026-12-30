"""Exact five-projective mutation and simple Ext checks over the prime field of order five."""
import qpa


def test_single_vertex_mutations(algebra):
    vertices = list(algebra.quiver.vertices)
    simples = algebra.simple_modules()
    for moving in (1, 2, 3, 4):
        v = vertices[moving]
        omega = simples[moving].nth_syzygy(3)
        values = []
        heart = []
        for index, w in enumerate(vertices):
            if w == v:
                heart.append(simples[index])
                continue
            names = [name for source, target, name in algebra.quiver.arrows
                     if source == w and target == v]
            if names:
                dims = [0] * len(vertices)
                dims[index], dims[moving] = 1, len(names)
                matrices = [(name, [[int(i == j) for j in range(len(names))]])
                            for i, name in enumerate(names)]
                target = algebra.module_from_integer_matrices(dims, matrices)
            else:
                target = simples[index]
            heart.append(target)
            values.append(int(omega.ext1_dimension(target)))
        expected = [0, 23, 0, 0] if moving == 2 else [0, 0, 0, 0]
        assert values == expected
        print("Degree-five Ext from moved vertex", v, values, flush=True)
        if moving == 2:
            source = heart[1]
            outgoing = [int(source.ext1_dimension(heart[j])) if j != moving
                        else int(source.first_syzygy().ext1_dimension(heart[j]))
                        for j in range(len(vertices))]
            second_right = [int(source.first_syzygy().ext1_dimension(heart[j]))
                            for j in (0, 3, 4)]
            assert second_right == [27, 54, 135]
            print("Next right approximation at 2 (vertices 1,4,5)", second_right, flush=True)
            assert outgoing == [0, 0, 28, 0, 0]
            print("Outgoing arrows at vertex 2 after left mutation at 3", outgoing, flush=True)
        if moving < 3:
            continue
        ext4 = int(heart[2].nth_syzygy(3).ext1_dimension(heart[1]))
        assert ext4 == 23
        print("Nonzero Ext^4 from vertex 3 to vertex 2", v, ext4, flush=True)


def check_retained_projectives(algebra):
    from sympy import Matrix

    simples = algebra.simple_modules()
    proj = algebra.indecomposable_projectives()
    inj = algebra.indecomposable_injectives()
    omitted = {"v2", "v3"}
    assert [(a, b) for a, b, _ in algebra.quiver.arrows
            if a in omitted and b in omitted] == [("v3", "v2")] * 3

    def ext(source, target, degree):
        if degree == 0:
            return int(source.hom_dimension_to(target))
        if degree == 1:
            return int(source.ext1_dimension(target))
        return int(source.nth_syzygy(degree - 1).ext1_dimension(target))

    for j in range(5):
        assert all(ext(simples[1], proj[j], degree) == 0 for degree in (0, 1, 2))
        assert all(ext(inj[j], simples[2], degree) == 0 for degree in (0, 1))
        assert all(ext(inj[j], simples[1], degree) == 0 for degree in (0, 1))
    assert [ext(q, simples[2], 2) for q in inj] == [0, 1, 0, 9, 18]
    assert (ext(simples[1], proj[2], 3), ext(simples[1], proj[0], 3),
            ext(simples[1], proj[3], 3), ext(simples[1], proj[4], 3)) == (188, 0, 18, 9)
    assert ext(simples[1], simples[2], 3) == ext(simples[1], simples[1], 2) == 0

    betti = [[ext(inj[3], simples[i], degree) for i in (1, 2)] for degree in range(5)]
    bass = [[ext(simples[i], proj[3], degree) for i in (1, 2)] for degree in range(5)]
    assert betti == [[0, 0], [0, 0], [0, 9], [24, 0], [0, 0]]
    assert bass == [[0, 0], [0, 0], [0, 0], [18, 0], [0, 6]]
    print("Omitted Betti/Bass numbers by degree", betti, bass, flush=True)

    cartan = Matrix([p.dimension_vector for p in proj]).T
    euler = cartan.inv().T
    serre = cartan.T * cartan.inv()
    low = Matrix([0, 3, 8, 0, 0])
    high = Matrix([0, 1, 3, 0, 0])
    p4 = cartan.col(3)
    low_test = ((serre ** 2 * p4).T * euler * low)[0]
    high_test = (high.T * euler * serre.inv() * p4)[0]
    assert (low_test, high_test) == (-3, 6)
    print("Boundary Euler pairings", low_test, high_test, flush=True)


def main():
    field = qpa.Field.prime(5)
    names = ["x", "y", "z"]
    parent = qpa.PathAlgebra(field, qpa.Quiver(["v"], [("v", "v", n) for n in names]))
    arrows = [parent.generator(n) for n in names]
    relations = [a*b for i, a in enumerate(arrows) for j, b in enumerate(arrows) if i != j]
    relations += [a*a - arrows[0]*arrows[0] for a in arrows[1:]]
    algebra = parent.quotient(relations)
    assert int(algebra.dimension()) == 5

    def pencil(bottom, images):
        size = bottom+1
        actions = []
        for arrow, row in zip(names, images):
            matrix = [[0]*size for _ in range(size)]
            matrix[0][1:] = row
            actions.append((arrow, matrix))
        return algebra.module_from_integer_matrices([size], actions)

    x = pencil(1, [[0], [0], [1]])
    y = pencil(2, [[1, 0], [0, 1], [0, 0]])
    regular = algebra.indecomposable_projectives()[0]
    simple = algebra.simple_modules()[0]
    radical = regular.radical_inclusion().source
    generators = [regular, simple, radical, x, y]
    hom = [[int(u.hom_dimension_to(v)) for v in generators] for u in generators]
    result = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(generators)
    assert not result.relations_may_be_incomplete
    end = result.quotient_algebra
    dimension = sum(map(sum, hom))
    assert int(end.dimension()) == dimension
    degree = end.global_dimension_bounded(5)
    print("Cartan matrix", hom, "dimension", dimension, "global dimension", degree, flush=True)
    assert (dimension, degree) == (61, "3")
    alternating = [regular, radical, radical.first_syzygy(), x, y]
    neighbor = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(alternating)
    assert not neighbor.relations_may_be_incomplete
    end_neighbor = neighbor.quotient_algebra
    neighbor_degree = end_neighbor.global_dimension_bounded(5)
    assert (int(end_neighbor.dimension()), neighbor_degree) == (153, "4")
    print("Alternating vertex step 1:", end_neighbor.dimension(), neighbor_degree, flush=True)
    test_single_vertex_mutations(end_neighbor)
    check_retained_projectives(end_neighbor)
    moved = [regular] + [u.first_syzygy() for u in generators[1:]]
    print("First syzygy seed, summand dimensions:", [m.dimension_vector for m in moved], flush=True)
    dimension2 = sum(int(u.hom_dimension_to(v)) for u in moved for v in moved)
    assert dimension2 == 141
    second = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(moved)
    assert not second.relations_may_be_incomplete
    end2 = second.quotient_algebra
    assert int(end2.dimension()) == dimension2
    degree2 = end2.global_dimension_bounded(5)
    assert degree2 == degree
    print("First derived representative dimension:", dimension2, "global dimension:", degree2)


if __name__ == "__main__":
    main()

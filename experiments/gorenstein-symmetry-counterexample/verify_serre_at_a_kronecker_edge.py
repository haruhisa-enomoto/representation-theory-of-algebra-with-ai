"""Check the double centralizer in the positive-shift Kronecker example over Q."""

from importlib.metadata import version

import qpa


def kronecker(arrow_count):
    arrows = [("top", "bottom", f"w{i}") for i in range(arrow_count)]
    return qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(["top", "bottom"], arrows))


def main():
    base = kronecker(3)
    identity = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    diagonal = [[1, 0, 0], [0, 2, 0], [0, 0, 3]]
    cycle = [[0, 1, 0], [0, 0, 1], [1, 0, 0]]
    top = base.module_from_integer_matrices(
        [3, 3], [("w0", identity), ("w1", diagonal), ("w2", cycle)]
    )
    bottom = top.d_tr()
    maps = top.hom_basis_to(bottom)
    if bottom.dimension_vector != [15, 6] or len(maps) != 10:
        raise ValueError("The translate or the arrow space has an unexpected size.")

    edge = kronecker(len(maps))
    summands = []
    for vertex in range(2):
        size = [top.dimension_vector[vertex], bottom.dimension_vector[vertex]]
        actions = [(f"w{i}", f.vertex_matrices[vertex]) for i, f in enumerate(maps)]
        summands.append(edge.module_from_matrices(size, actions))

    hom_dimensions = [[u.hom_dimension_to(v) for v in summands] for u in summands]
    if hom_dimensions != [[1, 3], [0, 1]]:
        raise ValueError(f"The edge endomorphisms have dimensions {hom_dimensions}.")
    print(f"qpa-rust {version('qpa-rust')}, Q, right modules with arrow action on rows")
    print("Edge dimension vectors", [u.dimension_vector for u in summands])
    print("Hom dimensions in source-target order", hom_dimensions)


if __name__ == "__main__":
    main()

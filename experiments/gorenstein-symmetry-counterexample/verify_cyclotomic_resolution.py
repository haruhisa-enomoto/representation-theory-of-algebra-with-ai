"""Exact rational resolutions for the six arms ending at one common sink."""

from importlib.metadata import version
import json

import qpa


def presentation():
    vertices = ["1", "2"]
    arrows = [("1", "2", "a"), *[("2", "1", n) for n in ("b", "g", "d")]]
    first_arrows = set()
    arms = []
    for start, lengths in (("1", (2, 3, 4)), ("2", (1, 2, 3))):
        for tier, length in enumerate(lengths):
            name = f"e{start}{tier}"
            internal = [f"{name}v{j}" for j in range(1, length)]
            vertices.extend(internal)
            sequence = [start, *internal, "f"]
            for j, (source, target) in enumerate(zip(sequence, sequence[1:])):
                arrow = f"{name}a{j}"
                arrows.append((source, target, arrow))
                if j == 0:
                    first_arrows.add(arrow)
            arms.append((start, length, tier))
    vertices.append("f")
    quiver = qpa.Quiver(vertices, arrows)
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    old = {"a", "b", "g", "d"}
    zeros = [
        path.element(quiver.path([first, second]))
        for _, target, first in arrows
        for source, _, second in arrows
        if source == target and not (first in old and second in first_arrows)
    ]
    return path.quotient(zeros), vertices, arms


def main():
    algebra, vertices, arms = presentation()
    dimension = int(algebra.dimension())
    assert dimension == 43, dimension
    left = algebra.opposite()
    injectives = left.indecomposable_injectives()
    summaries = {}
    for name, injective in zip(vertices, injectives, strict=True):
        if name == "2":
            continue  # Its restriction is the old infinite-projective-dimension injective.
        module = injective
        betti = []
        for degree in range(6):
            top = module.top().dimension_vector
            betti.append(
                {vertex: n for vertex, n in zip(vertices, top, strict=True) if n}
            )
            if module.is_projective:
                break
            module = module.first_syzygy()
        assert module.is_projective, name
        summaries[name] = {"pd": degree, "betti": betti}
    assert summaries["f"]["pd"] == 4
    for old in ["1", "2"]:
        degrees = [
            degree for degree, term in enumerate(summaries["f"]["betti"]) if old in term
        ]
        assert degrees == ([2, 3, 4] if old == "1" else [1, 2, 3]), degrees
    print(
        json.dumps(
            {
                "field": "Q",
                "qpa-rust": version("qpa-rust"),
                "dimension": dimension,
                "vertices": vertices,
                "arms_start_length_degree_index": arms,
                "left_injectives_of_finite_pd": summaries,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

"""Build a normalized triangular Schurian algebra from its edge and triangle masks."""

from collections import defaultdict
from itertools import combinations

import qpa


def table_algebra(field, n, edge_mask, triangle_mask):
    """Use lexicographic pairs/triples of 0,...,n−1, with all surviving products normalized to 1."""
    pair_list = list(combinations(range(n), 2))
    triple_list = list(combinations(range(n), 3))
    if not 0 <= edge_mask < 1 << len(pair_list) or not 0 <= triangle_mask < 1 << len(triple_list):
        raise ValueError("Mask outside the declared vertex range")
    lines = {pair for i, pair in enumerate(pair_list) if (edge_mask >> i) & 1}
    faces = {triple for i, triple in enumerate(triple_list) if (triangle_mask >> i) & 1}
    if any(not set(combinations(face, 2)) <= lines for face in faces):
        raise ValueError("A product has an absent constituent line")
    for a, b, c, d in combinations(range(n), 4):
        left = (a,b,c) in faces and (a,c,d) in faces
        right = (b,c,d) in faces and (a,b,d) in faces
        if left != right:
            raise ValueError("Nonassociative product table")
    arrows = sorted(lines - {(a,c) for a,_,c in faces})
    names = {(a,b): f"x{a}_{b}" for a,b in arrows}
    quiver = qpa.Quiver([str(i) for i in range(n)], [(str(a), str(b), names[a,b]) for a,b in arrows])
    paths = qpa.PathAlgebra(field, quiver)
    nonzero_paths = defaultdict(list)
    relations = []
    for size in range(2, n + 1):
        for vertices in combinations(range(n), size):
            steps = list(zip(vertices, vertices[1:]))
            if any(step not in names for step in steps):
                continue
            word = paths.generator(names[steps[0]])
            for step in steps[1:]:
                word = word * paths.generator(names[step])
            if any((vertices[0],vertices[k-1],vertices[k]) not in faces for k in range(2,size)):
                relations.append(word)
            else:
                nonzero_paths[vertices[0], vertices[-1]].append(word)
    for words in nonzero_paths.values():
        relations.extend(word - words[0] for word in words[1:])
    algebra = paths.quotient(relations)
    if int(algebra.dimension()) != n + len(lines):
        raise ValueError("Quiver relations did not recover the tabulated algebra dimension")
    return algebra

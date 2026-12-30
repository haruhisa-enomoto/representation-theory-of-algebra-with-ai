"""Wide-subcategory combinatorics from a complete finite Hom/torsion catalog.

The caller certifies the representation-finite algebra and its indecomposable
list. Covers are triples (lower torsion index, upper torsion index, brick index).
No algebra or module operations are implemented here.
"""


def wide_lattice_from_torsion(hom, torsion_classes, covers):
    size = len(hom)
    if any(len(row) != size for row in hom):
        raise ValueError("Hom matrix must be square")
    lower = [[] for _ in torsion_classes]
    labels = [[] for _ in torsion_classes]
    for a, b, label in covers:
        lower[b].append(a)
        labels[b].append(label)

    def members(mask):
        return [i for i in range(size) if mask & (1 << i)]

    wide = []
    for i, torsion in enumerate(torsion_classes):
        meet = torsion
        for j in lower[i]:
            meet &= torsion_classes[j]
        mask = sum(1 << x for x in members(torsion)
                   if all(hom[y][x] == 0 for y in members(meet)))
        wide.append({"mask": mask, "rank": len(lower[i]),
                     "simples": sorted(labels[i])})
    if len({w["mask"] for w in wide}) != len(wide):
        raise ValueError("Wide hearts are not distinct; check the finite catalog")
    return wide

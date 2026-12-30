"""Prime-field module certificates for complete representation-finite g-fans.

QPA verifies the saved modules and their AR closure, Hom spaces, DTr, and
projective presentations. The finite clique reconstruction is combinatorial.
"""

from itertools import combinations

from lib.ar_knitting_qpa import _knitting_neighbors, isomorphism_class_index
from lib.g_fan_geometry import normalize


def encode_g_fan(result, arrows):
    """arrows contains (zero-based source, target, name) in QPA's arrow order."""
    modules=[]
    for module in result.modules:
        dims=module.dimension_vector
        matrices=[(name,[[x.representative for x in row] for row in matrix])
                  for (i,j,name),matrix in zip(arrows,module.arrow_matrices) if dims[i] and dims[j]]
        modules.append({"dimension_vector":dims,"arrow_matrices":matrices})
    return {"modules":modules,"tau_hom_dimensions":result.tau_hom_dimensions,
            "rigid_module_indices":result.rigid_module_indices,"module_g_vectors":result.module_g_vectors,
            "rays":result.fan[0],"maximal_cones":result.fan[1]}


def ray_module_witnesses(certificate, ray_indices=None):
    """Extract module input records for the requested non-projective-shift rays."""
    rays = tuple(map(tuple, certificate["rays"]))
    rank = len(rays[0])
    negative = {tuple(-int(i == j) for j in range(rank)) for i in range(rank)}
    by_vector = {tuple(certificate["module_g_vectors"][i]): certificate["modules"][i]
                 for i in certificate["rigid_module_indices"]}
    assert len(by_vector) == len(certificate["rigid_module_indices"])
    return {i: by_vector[rays[i]] for i in (range(len(rays)) if ray_indices is None else ray_indices)
            if rays[i] not in negative}


def verify_g_fan(algebra, certificate):
    """Verify the saved finite AR catalog, then reconstruct its complete fan."""
    modules=[algebra.module_from_integer_matrices(r["dimension_vector"],[(name,matrix) for name,matrix in r["arrow_matrices"]])
             for r in certificate["modules"]]
    n=len(algebra.simple_modules())
    for i,m in enumerate(modules):
        assert m.is_indecomposable is True
        assert isomorphism_class_index(modules[:i],m) is None
    for m in [*algebra.simple_modules(),*algebra.indecomposable_projectives()]:
        assert isomorphism_class_index(modules,m) is not None
    for m in modules:
        for neighbour in _knitting_neighbors(m):
            assert isomorphism_class_index(modules,neighbour) is not None
    tau=[m.d_tr() for m in modules]
    hom=[[len(m.hom_basis_to(t) or []) for t in tau] for m in modules]
    vectors=[[a-b for a,b in zip(m.top().dimension_vector,m.first_syzygy().top().dimension_vector)] for m in modules]
    rigid=[i for i in range(len(modules)) if hom[i][i]==0]
    assert hom==certificate["tau_hom_dimensions"]
    assert vectors==certificate["module_g_vectors"]
    assert rigid==certificate["rigid_module_indices"]
    r=len(rigid)
    rays=[tuple(vectors[i]) for i in rigid]+[tuple(-int(i==j) for j in range(n)) for i in range(n)]
    faces=[]
    for c in combinations(range(len(rays)),n):
        valid=True
        for i,j in combinations(c,2):
            if j<r:
                valid &= hom[rigid[i]][rigid[j]]==hom[rigid[j]][rigid[i]]==0
            elif i<r:
                valid &= modules[rigid[i]].dimension_vector[j-r]==0
        if valid:
            faces.append([rays[i] for i in c])
    fan=normalize(rays,faces)
    assert fan==(tuple(map(tuple,certificate["rays"])),tuple(map(tuple,certificate["maximal_cones"])))
    return fan

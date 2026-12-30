"""Finite torsion and completion combinatorics from a complete Hom table.

Callers supply all indecomposable modules and identify the bricks using QPA.
This module performs only finite-set operations, not algebra/module operations.
"""


def _bits(mask):
    while mask:
        bit=mask&-mask
        yield bit.bit_length()-1
        mask-=bit


def first_pairwise_nonface(facets):
    """Find a clique not contained in any supplied facet, or exhaust the search."""
    facets=[set(f) for f in facets]
    vertices=set().union(*facets) if facets else set()
    containing={i:set() for i in vertices}
    adjacency={i:set() for i in vertices}
    for k,facet in enumerate(facets):
        for i in facet:
            containing[i].add(k)
            adjacency[i].update(facet-{i})
    def search(clique,candidates,possible):
        for i in sorted(candidates):
            remaining=possible&containing[i]
            extended=clique+[i]
            if not remaining:
                return extended
            found=search(extended,{j for j in candidates&adjacency[i] if j>i},remaining)
            if found:
                return found
        return None
    return search([],vertices,set(range(len(facets))))


def finite_completion_from_hom(hom,bricks,rank):
    """Recover torsion classes, labelled covers, collections and a first failure.

    Assumes `hom` lists all indecomposables of a representation-finite algebra;
    bricks are their indices and rank is the number of simples. Facets use i
    for an unshifted brick and i+N for its shift. Scope is exactly the input.
    """
    N=len(hom)
    if any(len(row)!=N for row in hom):
        raise ValueError('The Hom table must be square')
    bricks=set(bricks)
    if not bricks<=set(range(N)):
        raise ValueError('Brick index outside the module list')
    full=(1<<N)-1
    rows=[sum(1<<j for j in range(N) if hom[i][j]) for i in range(N)]
    def closure(T):
        forbidden=0
        for i in _bits(T):forbidden|=rows[i]
        F=full^forbidden
        return sum(1<<i for i in range(N) if rows[i]&F==0)
    classes=[0];seen={0};covers={}
    for T in classes:
        candidates=sorted({closure(T|(1<<i)) for i in _bits(full^T)},key=int.bit_count)
        minimal=[]
        for C in candidates:
            if not any(D&C==D for D in minimal):minimal.append(C)
        outgoing=[]
        for C in minimal:
            labels=[i for i in _bits(C^T) if i in bricks
                    and all(not hom[j][i] for j in _bits(T))]
            if len(labels)!=1:
                raise ValueError(f'Cover has {len(labels)} brick labels')
            outgoing.append((C,labels[0]))
            if C not in seen:seen.add(C);classes.append(C)
        covers[T]=outgoing
    incoming={T:[] for T in classes}
    for T,outgoing in covers.items():
        for C,label in outgoing:incoming[C].append(label)
    facets=[sorted(incoming[T]+[label+N for C,label in covers[T]]) for T in classes]
    if any(len(F)!=rank for F in facets):
        raise ValueError('Collection cardinality disagrees with algebra rank')
    if set().union(*(set(F) for F in facets))!=bricks|{i+N for i in bricks}:
        raise ValueError('Not all signed bricks occur')
    return {'torsion_classes':classes,'covers':covers,'facets':facets,
            'failure':first_pairwise_nonface(facets)}

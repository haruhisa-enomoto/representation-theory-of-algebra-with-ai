# Conditional all-source extension for the odd W-only CN branch

Constructing author: `/root/fresh_candidates`, 2026-09-27.
This is a direct application of the authored CD wall interface to a new
branch. It is conditional on the original core bounds listed below;
their construction remains with `/root/homological_candidates`.

Let h be the rightmost occupied ordinary column. Suppose a_h is selected,
b_h is free, every ordinary vertex to the right is free, and the fork has
C1 selected with D1,C2,D2 free. In the odd W-only application L-h is odd,
but the following extension does not require any parity assumption.

Write F=Hom_R(M,−), and assume the two bounds

```
pd F(b_h)≤3,  pd F(D2)≤2.
```

Then every original ordinary or fork source v strictly right of h has
pd F(v)≤3.

Indeed, put T=M⊕b_h⊕D2. Column h is fully selected for add(T), and its
right fork is CD. The full-wall interface authored in
`papers/dfi-cd-wall-interface.md` applies to every physical source right
of the wall, including free fork impulses. It gives a right add(T)
approximation with

```
K_v∈add(C1,D2),
T_v∈add(a_h,b_h,C1,D2).
```

For the newly selected source D2 the trivial approximation has these
properties. The supplied interface explicitly retains selected kernels:
the ordinary wall produces no negative coordinate because both of its
τ-mates are selected, and no term passes left of the wall. Thus the
displayed kernel inclusion is a statement about the actual physical
approximation kernel, not only its unselected part.

Since M∈add(T), applying F yields an exact sequence

```
0 -> F(K_v) -> F(T_v) -> F(v) -> 0.
```

The right approximation property gives surjectivity after F, even if the
underlying module map is not surjective. The selected summands a_h,C1
give projective F-modules. The assumed bounds therefore imply

```
pd F(K_v)≤2, pd F(T_v)≤3,
pd F(v)≤max(pd F(T_v),pd F(K_v)+1)≤3.
```

This settles the arbitrary-source extension once the original odd-branch
core bound and D2 bound are supplied. It does not prove those bounds or
claim that the cyclic vertices of an auxiliary CC unfolding can be
discarded. In particular it does not independently establish the odd
W-only branch or the full DFI conjecture.

The CD interface has constructing-author provenance
`/root/paper_candidates`, SHA256
`e4197a31734e2b442b53aab10119cce9c1382711ee3f28eb120b5575d17c96a2`.
No independent audit or numerical certificate is involved. No canonical
file, manuscript, or data output was changed.

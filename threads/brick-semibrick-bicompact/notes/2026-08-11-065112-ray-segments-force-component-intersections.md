# Equal-component ray endpoints force a singular segment graded

Date: 2026-08-11T06:51:12+09:00
Agent: codex

## Result

Assume that `k` is algebraically closed.  Let `(T,F)` be bicompact and fix
an alternating dependency graph as in claim 13.  Consider a finite directed
segment

```text
B_0 -> C_0 -> B_1 -> ... -> C_(r-1) -> B_r              (1)
```

whose endpoint bricks have the same dimension vector and belong to one
irreducible component of that representation variety.

For the arrow `B_i->C_i`, write `R_i` for the direct sum of the unused
relative `T`-simple filtration factors of the upper-label quotient.  For
`C_i->B_(i+1)`, write `S_i` for the direct sum of the unused relative
`F`-simple factors of the lower-label kernel.  Put

```text
X = direct-sum_i U_(B_i)  direct-sum  direct-sum_i S_i in F,
Y = direct-sum_i D_(C_i)  direct-sum  direct-sum_i R_i in T.              (2)
```

Then `X` and `Y` have the same dimension vector.  They degenerate,
respectively, to

```text
G_0 = H direct-sum B_0,                 
G_r = H direct-sum B_r,                                  (3)
```

where `H` is the direct sum of all common selected and unused factors along
the segment.  At least one of `G_0,G_r` is a nonregular point of its
representation variety and hence has nonzero self-`Ext^2`.  Consequently
some ordered pair of relative-simple factors occurring on the finite
segment or its attached branches has nonzero `Ext^2`.

It follows that **every** bicompact non-functorially-finite torsion pair over
an algebraically closed field has a finite dependency witness supporting a
nonzero second extension: a cycle witness as in claim 47, or a finite
segment of a cycle-free infinite ray as above.

## The two almost-common gradeds

The label sequences and chosen filtrations give

```text
[U_(B_i)] = [B_i]+[C_i]+[R_i],
[D_(C_i)] = [C_i]+[B_(i+1)]+[S_i].                       (4)
```

Thus the factors in the split degeneration of `X` are

```text
B_0,...,B_(r-1), C_0,...,C_(r-1), all R_i, all S_i,
```

whereas those for `Y` replace `B_0` by `B_r`.  This proves (3).  Equality
of the endpoint dimension vectors also proves that `X` and `Y` have the
same dimension vector.  As in claim 47, degeneration to the associated
graded follows by scaling each extension cocycle to zero.

## Component bridge

Let `Z` be an irreducible component of `rep(A,dimvec B_0)` containing both
`B_0` and `B_r`.  Direct sum with the fixed module `H` defines a morphism

```text
Z -> rep(A,dimvec X),                   M |-> H direct-sum M.              (5)
```

Its image has irreducible closure, so it is contained in an irreducible
component `W`.  Both `G_0` and `G_r` lie in `W`.

Choose irreducible components `Z_F` and `Z_T` containing `X` and `Y`,
respectively.  Since irreducible components are invariant under base change
and closed, the degenerations give

```text
G_0 in Z_F intersect W,                 G_r in Z_T intersect W.           (6)
```

Asai's component-separation proposition for bicompact torsion pairs implies
`Z_F!=Z_T`, because `X in F` and `Y in T` are nonzero.  Therefore `W` cannot
equal both of them.  If `W!=Z_F`, then `G_0` lies on two distinct
components; if `W=Z_F`, then `W!=Z_T` and `G_r` lies on two distinct
components.  At least one point in (3) is consequently nonregular.

Ardizzoni--Galluzzi--Vaccarino, *A new family of algebras whose
representation schemes are smooth*, arXiv:1307.4304v3, Theorem 3.4 (source
lines 330--346), prove that `Ext^2_A(M,M)=0` implies regularity at `M`.
The fixed-dimension-vector transfer is explained in claim 47.  Taking the
contrapositive and using additivity of Ext on the direct sums (3) produces
the asserted pair of relative-simple factors.

## Passage from an infinite ray to a finite segment

Suppose the dependency graph has no directed cycle but has an infinite ray.
Its `B`-vertices are all distinct.  Claim 12 bounds their dimension vectors,
and each fixed-dimension representation variety has only finitely many
irreducible components.  Infinitely many `B`-vertices therefore have one
fixed dimension vector and can be assigned to one common irreducible
component.  Any two of them, in their ray order, cut out a segment satisfying
the hypotheses above.  There are such segments arbitrarily far out on the
ray.

By the global criterion of claim 13, every dependency graph of a bicompact
counterexample has a directed cycle or an infinite ray.  Claim 47 handles
the first case, and the preceding paragraph handles a cycle-free instance
of the second.  This proves the global finite-witness assertion.

## Consequences and limitation

The infinite-ray escape is no longer free of finite obstructions.  Equal
dimension and component recurrence close a finite segment through an
auxiliary direct-sum component, forcing a singularity at one of its two
almost-common gradeds.  What remains is homological rather than
combinatorial: use the canonical label exact sequences to identify and kill
the resulting specific `Ext^2(P,Q)`, or show that its supporting minimal
relation generates a new boundary family.

The theorem does not claim that `G_0` and `G_r` coincide, nor that `X` and
`Y` lie on the same component.  Those stronger assertions would already
contradict component separation.  It proves exactly the alternative which
is forced: at least one endpoint graded lies at a component intersection.

## Canonical implications

- A cycle-free infinite dependency ray contains finite segments whose two
  endpoint gradeds are joined by an irreducible direct-sum family.
- At least one graded on every such selected segment is nonregular and has
  nonzero self-`Ext^2`.
- Thus every bicompact counterexample over an algebraically closed field has
  a finite dependency support carrying a nonzero second extension between
  relative simples, whether its graph obstruction is a cycle or a ray.

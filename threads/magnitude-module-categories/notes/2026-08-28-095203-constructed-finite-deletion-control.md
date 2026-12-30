# Constructed finite deletion control

Date: 2026-08-28T09:52:03+09:00
Agent: Codex (GPT-5.6)

## Status and purpose

Proof/refactor, `proved/agent`.  This note replaces the abstract assertion
that every finite set satisfying a short list of containment properties is a
deletion-control set.  The proof needs only one explicitly constructed finite
witness and its finite supersets.  Keeping the construction in the interface
removes both support-closure gaps found in the cycle-11 manuscript audit.

No manuscript or Lean file is changed here.

## 1. Setup

Let `C` be an admissible locally representation-finite category, let `x` be
an object, and put `C'=C/(x)`.  Regard `mod C'` as the full exact subcategory
of `mod C` consisting of the modules vanishing at `x`.  Its inclusion has a
left adjoint `L`, the maximal `C'`-quotient, and a right adjoint `R`, the
maximal `C'`-submodule.  Put

```text
H_x={X in ind(mod C) | X(x) is nonzero}.
```

This set is finite.  Source and sink maps in `mod C'` are obtained by applying
`L` or `R` to the corresponding maps in `mod C` and then taking the minimal
version.  Consequently such a map can change only when an indecomposable term
of its ambient version belongs to `H_x`.  A projectivity flag can change only
among the indecomposable summands of `L(P)` with `P` an indecomposable
projective in `H_x`.

For an indecomposable module, a *term* of its source or sink map means an
indecomposable summand of the domain or codomain.

## 2. The constructed witness

Define the finite structural locus `A_x` to contain:

1. every member of `H_x`;
2. every surviving indecomposable endpoint whose ambient source or sink map
   has a term in `H_x`; and
3. every indecomposable summand of `L(P)` for an indecomposable projective
   `P` in `H_x`.

Let `T_x` be `A_x` together with all indecomposable terms of the source and
sink maps of members of `A_x`, both in `mod C` and, for surviving members, in
`mod C'`.  Thus the new adjoint-image summands are included before any
factorization closure is taken.  Finally set

```text
W_x=T_x union {Y indecomposable |
      Hom_C(Y,T) is nonzero or Hom_C(T,Y) is nonzero for some T in T_x}.
```

All three sets are finite.  Indeed, local representation-finiteness makes
`H_x` finite and gives a finite two-sided Hom-neighbourhood of every finite
indecomposable set.  Only finitely many source and sink maps contain a member
of `H_x`, each has finitely many terms, and the adjoint images have finite
length.  The same Hom-neighbourhood argument then makes `W_x` finite.

The last enlargement contains every factorization witness actually needed.
If a morphism between two terms in `T_x` factors as

```text
T -> Y -> T'
```

with both factors nonzero and `Y` indecomposable, then `Y` admits a nonzero
morphism to or from a member of `T_x`, hence belongs to `W_x`.

## 3. Finite-control lemma

**Lemma.** There is a finite set `W_x`, constructed as above and containing
`H_x`, such that every finite convex full subcategory `Lambda` of `C` which
contains `x` and the supports of all modules in `W_x` satisfies

```text
Delta_x(C)=sigma(Lambda)-sigma(Lambda/(x)).
```

Here

```text
rho_C(X)=2-indeg_C(X)  if X is nonprojective,
rho_C(X)=  -indeg_C(X) if X is projective,

Delta_x(C)=sum_X (rho_C(X)-rho_C'(X)),
```

where `rho_C'` is extended by zero on modules nonzero at `x`.

**Proof.** The ambient density difference is supported on `A_x`.  Modules in
`H_x` disappear.  For a surviving module, its indegree can change only when
its source or sink data have an ambient term in `H_x`, and a projectivity flag
can change only through one of the quotients in item 3 of the construction.

Fix `Lambda` as in the statement.  Extension by zero identifies `mod Lambda`
fully faithfully and exactly with the `C`-modules supported in `Lambda`.  All
old and new terms needed for the local comparison lie in `T_x`.  Moreover,
irreducibility cannot be created by passage to `Lambda`: if a morphism with a
term in `T_x` factors nontrivially in `mod C`, an indecomposable middle object
of such a factorization lies in `W_x`, is supported in `Lambda`, and gives the
same factorization in `mod Lambda`.  Full faithfulness gives the converse.
Thus the relevant source and sink maps, their minimal versions, their
irreducible components, and their multiplicities agree in `C` and `Lambda`,
and likewise after deleting `x`.

The finite-side density difference has no additional support.  If a source or
sink map in `mod Lambda` changes after deleting `x`, one of its terms belongs
to `H_x`.  A nonzero component joining that term to the indecomposable endpoint
is irreducible already in `mod C`: otherwise an indecomposable factorization
middle object would lie in `W_x`, hence in `mod Lambda`, contradicting
irreducibility there.  The endpoint therefore belongs to `A_x`.

Projectivity gives no extra case.  Suppose an indecomposable projective `P` of
`mod Lambda` lies in `H_x` and its maximal `Lambda/(x)`-quotient produces a
new projective after deletion.  If `P` were nonprojective in `mod C`, its
ambient sink map would be among the maps recorded for `A_x`; all its terms lie
in `T_x` and are supported in `Lambda`, so that sink map would remain right
almost split in `mod Lambda`, a contradiction.  Hence `P` is projective in
`mod C`, and its maximal quotient is the same `L(P)` already recorded in item
3 of `A_x`.  Conversely, a controlled nonprojective retains its recorded sink
map and a controlled ambient projective remains projective after restriction.
Thus the projectivity flags agree and every finite-side projectivity change is
already in `A_x`.

It follows that the two density differences agree on `A_x` and both vanish
off `A_x`.  Summing the finite-side difference and using the finite density
formula gives the displayed identity.  QED

If `W_x'` is any finite superset of the constructed witness, the same
conclusion holds for every `Lambda` containing the supports of `W_x'`, simply
because such a `Lambda` also contains the original `W_x`.  No converse and no
intrinsic list of properties for arbitrary sets is needed.

## 4. Uniformity through intermediate orbit deletions

The constructed form makes uniformity shorter.  Work in an ambient locally
representation-finite category `C`, fix `y`, and define

```text
U_0(y)={X | X(y) is nonzero},
U_(i+1)(y)=U_i(y) union {Y | Hom_C(Y,U_i(y)) is nonzero
                              or Hom_C(U_i(y),Y) is nonzero}.
```

Every `U_i(y)` is finite.  Let `C_S=C/(S)` be any intermediate deletion with
`y` not in `S`, viewed as a full exact module subcategory of `mod C`.  Apply
the construction above to deletion of `y` from `C_S`.

Its structural locus lies in `U_1(y)`: a surviving endpoint affected by an
`H_y`-term is joined to that term by a nonzero component, and every new
projective summand admits a nonzero quotient map from such a term.  Every old
or relative source/sink term of a structural module is joined to its endpoint
by a nonzero component, so the term set lies in `U_2(y)`.  Hom spaces in the
intermediate full subcategory are the ambient Hom spaces.  Hence the
constructed witness lies in `U_3(y)`.

Thus the single fixed finite set `U_3(y)` is a permissible enlargement of the
constructed witness at every intermediate stage.  Earlier deletions may
discard modules or alter which adjoint summands occur, but they cannot create
control data outside `U_3(y)`.  There is no need to classify the finitely many
stage patterns or to prove that a union satisfies an abstract control-set
predicate.

## 5. Regression against the two consumers

### Local directed deletion

The finite-control lemma supplies a finite convex `Lambda` realizing
`Delta_x(C)` as its primitive-deletion surplus difference.  The finite
directed deletion theorem therefore gives nonnegativity and its equality
clause.  Equivalently, the stronger direct local proof already recorded in
the thread can be applied without introducing `Lambda`; the constructed
witness then serves only to certify finiteness.  In either presentation every
member of `H_x` lies in the witness, so the equality conclusion applies to all
indecomposables nonzero at `x`.

### Covering uniformity and the average

For the universal cover, use `U_3(x)` as the uniform package and translate it
equivariantly.  Its two-sided Hom-neighbourhood is finite, so residual
finiteness supplies a finite-index normal subgroup whose distinct translates
of `U_3(x)` are disjoint and admit no nonzero morphisms between them.  At each
successive orbit deletion, the stage-specific constructed witness lies in the
appropriate translate of `U_3(x)`.  The separation therefore preserves all
affected vertices, source and sink terms, adjoint-image summands,
factorizations, arrow multiplicities, meshes, and projectivity flags under
push-down.  The local density change downstairs is exactly the corresponding
single-lift change upstairs.  Endpoint scaling and telescoping give the
existing finite covering average.

The refactor changes neither the average nor its equality clause.  It only
replaces an unsupported universal control-set assertion by the witness that
the proof and the covering construction already use.

## Why the property-list repairs were not retained

Adding the full Hom-neighbourhood of `H_x` repairs the first support gap but
does not, with the old wording, enlarge the factorization clause beyond the
terms attached to the ambient density support.  Widening the old source/sink
clause from that support to `H_x` records the AR-neighbours of `H_x`, but does
not by itself state the complete old and relative source/sink data of every
affected endpoint.  Either repair therefore requires another closure clause
or another argument.

The constructed sets `A_x`, `T_x`, and `W_x` state the three actual layers:
affected vertices, their old and new structural terms, and the factorization
guard.  This is both shorter logically and closer to the objects a
formalization must build.

## Evidence and canonical implications

This refactors the construction and covering proof in
[`2026-08-22-145332-finite-deletion-control-covering-average.md`](2026-08-22-145332-finite-deletion-control-covering-average.md)
and the local-density formulation in
[`2026-08-26-104221-direct-count-and-local-directed-deletion.md`](2026-08-26-104221-direct-count-and-local-directed-deletion.md).
The B2 scope corrections are recorded in
`2026-08-27-224753-independent-cycle11-mathematical-audit.md`.

- Claim 20 keeps its exact local covering average and `proved/agent` status.
- Claim 21 and its dependency cone are unchanged.
- The pre-paper interface should use the constructed-witness lemma and should
  not restore an arbitrary control-set property list.

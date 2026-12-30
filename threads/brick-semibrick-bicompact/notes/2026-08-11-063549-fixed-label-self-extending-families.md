# Infinite relative simples concentrate in one self-extending boundary family

Date: 2026-08-11T06:35:49+09:00
Agent: codex

## Result

Let `k` be algebraically closed, let `A` be a finite-dimensional
`k`-algebra which is not strictly wild, and let `(T,F)` be a bicompact
torsion pair in `mod A`.

If `simp(F)` is infinite, then there are an upper brick label `U`, a fixed
dimension vector `e`, and infinitely many pairwise nonisomorphic bricks
`B_i in simp(F)` fitting into exact sequences

```text
0 -> B_i -> U -> Q_i -> 0,             Q_i in T,             (1)
```

such that

```text
dimvec(B_i)=e,
Hom_A(B_i,B_j)=0=Ext^1_A(B_i,B_j)      for i!=j,
Ext^1_A(B_i,B_i)!=0                    for every i.           (2)
```

The embeddings in (1) form an infinite subset of the quiver Grassmannian
`Gr_e(U)` whose closure has a positive-dimensional irreducible component
containing a dense infinite subfamily.  Thus the Ext-one quiver on the
displayed dense subfamily has a loop at every vertex and no arrow between
distinct vertices.

Dually, if `simp(T)` is infinite, there are a lower brick label `D`, a
fixed dimension vector `d`, and infinitely many pairwise nonisomorphic
bricks `C_i in simp(T)` fitting into

```text
0 -> K_i -> D -> C_i -> 0,             K_i in F,              (3)
```

with `dimvec(C_i)=d`, pairwise Hom- and Ext-one orthogonality off the
diagonal, and `Ext^1_A(C_i,C_i)!=0` for every `i`.  The quotient points in
the corresponding quiver Grassmannian again have a positive-dimensional
irreducible closure.

## Proof

Suppose first that `simp(F)` is infinite.  Claim 12 gives an infinite
semibrick of relative `F`-simples of one fixed dimension vector, and every
one of its members embeds into one of the finitely many upper labels.
Pigeonholing therefore gives a fixed upper label `U` and embeddings
`B_i -> U` for infinitely many members of this semibrick.

Mousavand--Paquette prove that, over a non-strictly-wild algebra, every
infinite semibrick has an infinite subsemibrick which is pairwise
Ext-one-orthogonal; see *Brick infinite algebras admit infinitely many
non-tau-rigid bricks*, arXiv:2606.27063v1, the proposition labelled
`lem:thin`, source lines 291--349.  Replace the family by this subfamily.

For a fixed dimension vector there are only finitely many isomorphism
classes of rigid modules.  This is the lemma labelled `lem:rigid-finite` in
the same source, lines 225--231; it follows from Voigt's lemma and the
finiteness of the irreducible components of the representation variety.
Deleting those finitely many isomorphism classes makes every remaining
`B_i` self-extending.  Deleting at most one further member ensures that
`B_i -> U` is proper.  Since an upper label is minimal extending for `T`,
every proper quotient of `U` belongs to `T`; hence (1) holds.  The Hom
vanishing comes from the semibrick property, and the Ext statements are
exactly the two thinning steps above.

Choose one embedding for each `B_i`.  These give distinct closed points of
the projective finite-type variety `Gr_e(U)`: equal submodules would be
isomorphic.  A zero-dimensional finite-type variety over an algebraically
closed field has only finitely many closed points, so the closure of this
infinite set has a positive-dimensional irreducible component.  After
restricting to a component and a subfamily, the selected points are dense
there.  This proves the geometric assertion without making any claim that
all points of the component remain relative simple.

The dual proof starts with the fixed-dimension semibrick in `simp(T)` from
claim 12 and pigeonholes the finitely many lower labels which map onto its
members.  A proper quotient `D -> C_i` has kernel in `F` because every
proper submodule of a lower label belongs to `F`.  Ext thinning, deletion of
the finitely many rigid isomorphism classes, and the quotient-Grassmannian
argument prove (3).

## Exact-sequence incidence

The common frame supplies additional maps which may be useful in attacking
Asai's conjecture.  Write `b_i:B_i->U` and `q_i:U->Q_i`.  For `i!=j`,

```text
q_i b_j != 0.                                             (4)
```

Indeed, if `q_i b_j=0`, then `b_j` factors through `B_i`, contrary to
`Hom_A(B_j,B_i)=0`.  Moreover no nonzero map `U->B_j` can exist: nonzero
maps between relative `F`-simples are monomorphisms, while `B_j` is a
proper submodule of `U`.  Applying `Hom_A(-,B_j)` to (1) consequently gives

```text
Ext^1_A(Q_i,B_j) isomorphic to Ext^1_A(U,B_j)              (i!=j),
k = End_A(B_i) embeds into Ext^1_A(Q_i,B_i).               (5)
```

The dual family has the corresponding complete off-diagonal incidence:
if `K_i->D` is the kernel in (3), then the restriction `K_i->C_j` of
`D->C_j` is nonzero for `i!=j`; otherwise `D->C_j` would factor through
`C_i`, contradicting `Hom_A(C_i,C_j)=0`.

These identities do not by themselves contradict functorial finiteness.
They isolate the missing two-sided input: one must use the finite opposite
boundary to constrain the complementary modules `Q_i` or `K_i`, rather than
merely the homogeneous family of relative simples.

## Canonical implications

- Outside the strictly wild case, every infinite-relative-simple branch of
  a bicompact torsion pair contains a fixed-label, fixed-dimension family
  whose distinct members are Hom--Ext-one orthogonal and whose individual
  members all self-extend.
- The family is geometrically positive-dimensional and its complementary
  quotients or kernels all lie in the opposite half of the torsion pair.
- A proof of Asai's conjecture in this branch must exploit those
  complementary modules or the finite opposite boundary; the self-extending
  family alone is not an obstruction to functorial finiteness.

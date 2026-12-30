# The boundary injection from rejection and one Ext connecting map

Date: 2026-08-22T14:37:23+09:00
Agent: Codex (GPT-5)

## Result

Let `A` be a basic representation-finite representation-directed algebra
over an algebraically closed field, let `E` be simple, and put

```text
J=AeA,                 B=A/J,                 Q=(A-mod)/[B-mod].
```

For a new almost-split sequence in `B-mod`,

```text
0 -> M -> U -> N -> 0,                                      (1)
```

put

```text
p=tau_A^-(M),                  q=tau_A(N).
```

Then `(q,p)` is the injective--projective pair obtained from Iyama's
rejection ladder in `Q`.  The following direct boundary lemma holds.

### Boundary lemma

- If `Hom_A(p,E) != 0`, there is a new irreducible arrow `Z -> N` in
  `B-mod` for which `Hom_A(tau_A^-(Z),E) != 0`.
- If `Hom_A(p,E) = 0`, there is a new irreducible arrow `M -> Z` in
  `B-mod`.

The first assertion includes the side preservation needed to keep the two
collections of selected arrows disjoint.  Consequently, assigning an
incoming arrow to the first kind of mesh and an outgoing arrow to the second
kind gives an injection

```text
{new B-meshes} -> {new B-arrows}.                           (2)
```

In particular, if `r_E` and `c_E` denote the new-mesh and new-arrow counts,
then `c_E>=r_E`.

This proof uses neither the Ringel--Vossieck hammock classification nor
Scheuer's canonical sides or one-point-extension formula.  Its mechanism is
Iyama's: obtain the relative mesh by applying the rejection adjoint to a
minimal ambient mesh, use the Nakayama pairing only to identify the two
endpoint evaluations, and transport a nonzero endpoint evaluation through a
short exact sequence.

## 1. The two endpoint evaluations are complementary

Iyama's `mod_sp` realization identifies `Q` with the category of subspace
representations of a finite poset.  If `p_s` is a projective boundary object,
its paired injective `q_s` represents the complementary evaluation:

```text
Hom_Q(p_s,X)=X_s,              Hom_Q(X,q_s)=D(X/X_s).       (3)
```

The object `E` has one-dimensional total space.  Hence, for the pair `(q,p)`
belonging to (1),

```text
Hom_Q(p,E) != 0       iff       Hom_Q(E,q) = 0.             (4)
```

Maps on either side cannot factor through a `B`-module, because there are no
nonzero maps from `E` to a `B`-module or from a `B`-module to `E`.  Thus (4)
is equally an assertion about `Hom_A`.

Call (1) *plus* when the left side of (4) is nonzero and *minus* otherwise.

## 2. The rejective sink calculation

We record the part of Iyama's rejection construction used below.  Let

```text
0 -> q -> V -> N -> 0                                    (5)
```

be the ambient almost-split sequence.  The inclusion `B-mod -> A-mod` has
right adjoint

```text
R(X)={x in X | xJ=0},
```

the maximal `B`-submodule.  Applying the right adjoint to the sink map in
(5) gives the minimal right almost-split map in `B-mod`:

```text
R(V) -> N.                                                (6)
```

Here is the proof mechanism, rather than a black-box use of the statement.
Every nonretraction `T -> N` with `T` a `B`-module factors through the
ambient sink; adjunction forces its lift `T -> V` through `R(V)`, so (6) is
right almost split.  Iyama's minimal-projective-resolution construction for
a rejective subcategory removes precisely the split zero complexes before
restriction.  In the present idempotent case its restricted complex is

```text
R(q) -> R(V) -> N,
```

and the semisimplicity calculation in the proof makes it minimal.  Thus its
indecomposable middle summands, with multiplicity, are exactly the relative
irreducible predecessors of `N`.  Ambient `B`-summands give the inherited
arrows, while summands contributed by `R(Y)` below give the new arrows.

For (5), composition multiplicity at `E` is additive.  Since
`[q:E]=1` and `[N:E]=0`, its middle term has the form

```text
V=V_0 direct-sum Y,             V_0 in B-mod,             (7)
```

where `Y` is the unique middle summand containing `E` and `[Y:E]=1`.
Consequently

```text
R(V)=V_0 direct-sum R(Y),                               (8)
```

and every indecomposable summand of `R(Y)` supplies a new irreducible
occurrence ending at `N`.

This is the small specialization of Iyama II, Lemma 6.3.1, that is needed in
the proof.  The important point is its construction from the minimal ambient
resolution; no classification of the boundary poset is involved.

## 3. Plus meshes: the connecting-map argument

Assume (1) is plus.  By (4), `Hom_A(E,q)=0`.  Apply `Hom_A(E,-)` to (5).
Since `Hom_A(E,V_0)=Hom_A(E,N)=0`, exactness and (7) give

```text
Hom_A(E,Y)=0.                                             (9)
```

Put

```text
R=R(Y),                       T=Y/R.                      (10)
```

First, `R` is nonzero.  The socle of the nonzero finite-length module `Y` is
nonzero; by (9) none of its simple summands is `E`, so every such summand is
a `B`-module and lies in `R`.

Second, `T` is nonzero and has `E` in its socle.  Indeed, `[Y:E]=1` whereas
`R` is a `B`-module, so `[T:E]=1`.  Moreover `R(T)=0`.  If `W` were a
nonzero `B`-submodule of `T`, its inverse image in `Y` would be an extension
of `W` by `R`.  The category `B-mod` is extension closed: if the ends of an
extension are killed by the idempotent ideal `J`, then
`XJ=XJ^2=(XJ)J=0`.  The inverse image would therefore be a `B`-submodule of
`Y` properly containing the maximal one `R`, a contradiction.  Every simple
submodule of `T` is consequently `E`, and

```text
Hom_A(E,T) != 0.                                         (11)
```

Now apply `Hom_A(E,-)` to

```text
0 -> R -> Y -> T -> 0.
```

Equation (9) makes the connecting map injective:

```text
0 != Hom_A(E,T) -> Ext_A^1(E,R).                         (12)
```

Write `R=direct-sum_i Z_i`.  Some indecomposable summand `Z` therefore
satisfies `Ext_A^1(E,Z)!=0`.  By (8) and the rejective sink calculation it
gives a new irreducible arrow

```text
Z -> N.                                                   (13)
```

The Auslander--Reiten formula gives

```text
D Ext_A^1(E,Z)
   = stable-Hom_A(tau_A^-(Z),E).                          (14)
```

Thus `p_Z=tau_A^-(Z)` exists and `Hom_A(p_Z,E)!=0`: the source marker of
(13) is plus.  Notice that (12), not a general assertion such as
`Hom_A(q,E)!=0`, is what transports the side.  The latter assertion is false
in some directed examples.

## 4. Minus meshes and injectivity

If (1) is minus, (4) gives `Hom_A(E,q)!=0`.  Apply the plus argument to the
dual mesh in `A^op`.  Its projective marker is `Dq`, and

```text
Hom_(A^op)(Dq,DE)=D Hom_A(E,q) != 0.
```

The resulting new arrow in `B^op-mod`, after dualizing back, is a new arrow

```text
M -> Z.                                                   (15)
```

Choose (13) for every plus mesh and (15) for every minus mesh.  Different
plus meshes have different targets, and different minus meshes have
different sources.  An arrow chosen in (13) starts at a module whose unique
projective boundary marker is plus by (14), while an arrow chosen in (15)
starts at the source `M` whose marker `p=tau_A^-(M)` is minus.  Therefore an
arrow cannot occur in both collections.  This proves the injection (2).

## 5. Relation to Iyama's ladder proof

Iyama's ladder argument repeatedly compares minimal projective resolutions
of radical layers; nonzero terminal data survive because a class killed at
the next resolution would already lie in the preceding radical layer.  In
the present one-dimensional boundary situation that iteration collapses to
the single connecting map (12).  The quotient `T=Y/R(Y)` is the terminal
boundary layer, and `Ext^1(E,R(Y))` is its first transported layer.  This is
why the argument proves the needed statement without first formulating a
general terminal-transport theorem.

The exact 373-deletion diagnostic in the preceding exploratory note found
the stronger cover-graph pattern, but only the consequence proved here is
needed: a plus mesh has a new incoming arrow with a plus source marker, and
the dual assertion holds for a minus mesh.

## Canonical implications

- The directed boundary inequality `c_E>=r_E` has an Iyama/rejection proof
  independent of Scheuer's canonical decomposition and the
  one-point-extension formula.
- The unresolved terminal-transport lemma in
  `2026-08-22-134031-iyama-rejection-cover-graph.md` is superseded for the
  magnitude proof by the connecting-map argument (12).
- The complete short proof can now avoid Ringel--Vossieck hammock theory in
  both the intrinsic and boundary terms.  Only the generic rejective
  minimal-resolution construction is used at the boundary.

# Minimal numerical overlap and the closed-point boundary obstruction

Date: 2026-08-10T19:13:53+09:00
Agent: codex

## Result 1: a minimal overlap is two-way Hom-orthogonal

Let `(T,F)` be a torsion pair in `mod A` which is not numerically disjoint.
Choose a nonzero class `d` of minimum total composition length for which there
are `X in T` and `Y in F` with `[X]=[Y]=d`.  Then

```text
Hom_A(X,Y)=0=Hom_A(Y,X).
```

The first equality is part of the definition of a torsion pair.  For the
second, suppose that `f:Y -> X` is nonzero.  Since `F` is submodule-closed and
`T` is factor-closed,

```text
K=ker(f) in F,                 C=coker(f) in T.
```

The equality `[X]=[Y]` gives `[K]=[C]`.  Neither `K` nor `C` is zero: if one
were zero, equality of the classes would make both zero and `f` an
isomorphism, contradicting `T intersect F=0`.  Thus `(C,K)` is a nonzero
numerical overlap of smaller total length, a contradiction.

Now assume that the base field is algebraically closed and `T` is bicompact.
Let `Z_T` and `Z_F` be irreducible components of `rep(A,d)` containing `X`
and `Y`, respectively.  Asai's component proposition says that one component
cannot meet both `T` and `F`, so `Z_T != Z_F`; see
`references/items/arxiv/2604.04505v1/source/bicompact_tors1_arXiv1.tex`,
lines 1093--1121.  Upper semicontinuity of Hom dimensions then shows that

```text
{(X',Y') in Z_T x Z_F |
 Hom_A(X',Y')=0=Hom_A(Y',X')}
```

is a nonempty open, hence dense, subset of the irreducible product
`Z_T x Z_F`.  Consequently a bicompact counterexample cannot merely contain
an accidental equal-dimension pair: it must have two distinct irreducible
components which are generically Hom-orthogonal in both directions.

## Result 2: the sparse QPA candidate has an infinite closed-point boundary

The corrected bounded search over `GF(2)` considered the quiver

```text
1 --a,c--> 2 --b,d--> 3
```

and the algebra

```text
A = GF(2)Q / (ab, ad+cb).
```

At total module length at most five, the unique candidate for this relation
space had lower semibrick

```text
D = {S_2, W},
W: dimension (1,1,1),  A_W=B_W=0, C_W=D_W=1,
```

and two visible upper bricks of dimension `(1,2,1)`.  The same four labels
survived unchanged through length six.  This is not stabilization.

Put `T=T(D)` and `F=T^perp=D^perp`.  Write a right `A`-module as
`(V_1,V_2,V_3; A,C,B,D)`, using row-vector matrices, so that

```text
AB=0,                         AD+CB=0.
```

Directly unwinding maps from `S_2` and `W` gives

```text
X in F
iff
(B,D): V_2 -> V_3 direct-sum V_3 is injective
and
(A,CB): V_1 -> V_2 direct-sum V_3 is injective.              (1)
```

Let `p(t)` be a monic irreducible polynomial over `GF(2)`, of degree `m`,
and let `L` be its companion matrix.  Define `U_p` by

```text
dim U_p = (m,2m,m),
A_p = [I 0],                  C_p = [0 I],
B_p = [0; I],                 D_p = [I; L].                   (2)
```

The relations hold, since `A_p B_p=0` and
`A_p D_p=C_p B_p=I` in characteristic two.  Condition (1) also shows
`U_p in F`.

### Every `U_p` is an upper-cover brick

Let `f:U_p -> X` be a morphism with `X in F`, and write its vertex maps as
`f_1,f_2,f_3`.  The arrow compatibilities give

```text
f_2 = [f_1 A; f_1 C],         f_3=f_1 CB,
L f_3=f_1 CD.                                                   (3)
```

If `v f_1=0`, equations (3), the relations, and the two injectivities in (1)
give `(vL)f_1=0`.  Thus `ker(f_1)` is `L`-invariant.  Irreducibility of `p`
forces `ker(f_1)` to be zero or all of `GF(2)^m`.  If `f` is nonzero, the
kernel is the zero subspace.  The same equations and (1) then show
successively that `f_3` and
`f_2` are injective.  Hence every nonzero map `U_p -> X` with `X in F` is a
monomorphism.

If such an `f` is a monomorphism, its cokernel again satisfies (1).  For the
first condition, use that `(B_p,D_p):GF(2)^{2m}->GF(2)^m direct-sum
GF(2)^m` is an isomorphism.  For the second, if `xA` lies in `im(f_2)`, then
`AB=0` forces its second block coefficient to vanish; subtracting the
corresponding element of `im(f_1)` leaves an element in
`ker A intersect ker(CB)=0`.

It follows that `U_p` is torsion-free almost torsion.  Indeed, a proper
quotient of `U_p` not in `T` would have a nonzero torsion-free quotient and
would produce a nonmonic nonzero map from `U_p` to an object of `F`.
Moreover, the cokernel of every embedding `U_p -> X` with `X in F` remains
in `F`.  These are conditions (AT1)--(AT2) of
`references/items/arxiv/2205.11883v2/source/Simples_in_a_cotilting_heart_final.tex`,
lines 489--500, in the equivalent form at lines 527--543.  Equivalently,
`U_p` is a minimal extending module for `T`, so it labels an upper cover.

For two companions `L` and `M`, a morphism `U_L -> U_M` is exactly an
intertwiner `H` satisfying `LH=HM`.  Therefore

```text
End_A(U_p) = GF(2)[L] = GF(2)[t]/(p),
Hom_A(U_p,U_q)=0 for p != q.
```

Thus the `U_p`, indexed by all monic irreducible polynomials over `GF(2)`,
form an infinite semibrick of upper-cover labels.  The two length-four labels
seen initially are only the degree-one closed points; the first hidden label
has dimension `(2,4,2)` and comes from `t^2+t+1`.  Hence `T` is not
cocompact, and the bounded candidate is not a counterexample to Asai's
conjecture.

## Computational check and scope

The diagnostic used the source-faithful QPA Python binding `qpa` 0.1.0 over
`GF(2)`, with right modules and the row-vector convention above.  Commands:

```text
QPA_DERIVE_UPPER=1 QPA_PRINT_CANDIDATES=1 uv run python \
  .research-scratch/brick-semibrick-bicompact/2026-08-10-minimal-pair/search_canonical_pairs.py \
  5 3 3 2 2 6,1

QPA_DERIVE_UPPER=1 QPA_PRINT_CANDIDATES=1 uv run python \
  .research-scratch/brick-semibrick-bicompact/2026-08-10-minimal-pair/search_canonical_pairs.py \
  6 3 3 2 2 6,1

uv run python \
  .research-scratch/brick-semibrick-bicompact/2026-08-10-minimal-pair/verify_closed_point_family.py
```

The first two censuses contained respectively 35 and 56 indecomposables.  The
direct check returned dimensions `(1,2,1),(1,2,1),(2,4,2)`, endomorphism-space
dimensions `1,1,2`, pairwise cross-Hom zero, lower-to-upper Hom and Ext-one
zero, injective dimension one for all three displayed upper modules, and
self-Ext-one dimensions `1,1,2`.  The universal conclusion above is supplied
by the companion-matrix argument, not by the bounded census.

## Canonical implications

- Numerical nondisjointness has a canonical minimal witness which is
  Hom-orthogonal in both directions; for bicompact pairs over an algebraically
  closed field it upgrades to generically two-way Hom-orthogonal distinct
  components.
- A finite-field search must close parameter families under closed points of
  all degrees.  Stability across consecutive small length bounds does not
  certify a finite canonical boundary.
- The next geometric proof target is precise: show that any generically
  two-way Hom-orthogonal equal-dimension component pair forced by a bicompact
  numerical overlap produces an infinite family of simple objects in one of
  the two canonical boundary wide categories.

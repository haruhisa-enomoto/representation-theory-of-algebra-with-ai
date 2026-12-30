# The DIJ brick is a relative simple integrally dual to its g-vector

Date: 2026-08-11T02:15:19+09:00
Agent: codex

## Result

Let `A` be a finite-dimensional algebra over an algebraically closed field,
let `T` be an indecomposable tau-rigid module of projective dimension at most
one, and put

```text
E=End_A(T),        J=rad E,        R=JT,        B=T/R.
```

Then the canonical sequence

```text
0 -> R -> T --p--> B -> 0                                      (1)
```

has the following additional properties.

```text
R in Fac(T),                 Ext^1_A(T,R)=0,
Hom_A(T,B)=k,                Ext^1_A(T,B)=0.                    (2)
```

The morphism `p` is a minimal right `add(T)`-approximation of `B`.  If
`g_T` is the g-vector of `T` and `b_T=dimvec B`, then

```text
g_T dot b_T = 1.                                                (3)
```

Thus the brick is an exact integral dual to the ray that produces it.  This
does not give a lower bound on its dimension relative to `T`.

In the minimum-rank construction of claim 33, the endomorphism can be chosen
more symmetrically.  There is a minimum-rank nonzero `f in J` such that

```text
Jf=0=fJ.                                                        (4)
```

Consequently, for `I=im f`,

```text
I is a brick contained in R and in {x in T | Jx=0},
B -->> I,
```

and `f^2=0`.  There are exactly two alternatives.

1. If `B -> I` is an isomorphism, then a copy of `B` occurs as a submodule
   of the radical layer `R`.
2. If `B -> I` is proper, then `Hom_A(I,B)=0` and

   ```text
   T(I) subset T(B) intersect ^perp B,
   ```

   the unique lower cover of the completely join-irreducible torsion class
   `T(B)=Fac(T)`.

Now assume that `A` is a minimal counterexample to Enomoto's conjecture as
in claim 33.  Write `d_T=dimvec T=C_A g_T`.  Along every sufficiently large
tail,

```text
0 <= b_T <= d_T                                                   (5)
```

coordinatewise.  Passing to a subsequence and normalizing by
`G_T=||g_T||_1` gives limits

```text
gamma = lim g_T/G_T,
beta  = lim b_T/G_T,
rho   = lim (d_T-b_T)/G_T
```

with

```text
||gamma||_1=1,              C_A gamma=beta+rho,
beta,rho >= 0,
gamma dot beta=0,           gamma^t C_A gamma >= epsilon,
gamma dot rho=gamma^t C_A gamma > 0.                            (6)
```

Hence the normalized brick quotient is asymptotically orthogonal to the
g-vector, but it may converge to zero.  The positive Cartan value is stored
entirely in the radical part `rho`.

## Proof

Demonet--Iyama--Jasso observe that

```text
R=JT=sum_(h in J) h(T)
```

belongs to `Fac(T)`.  Tau-rigidity gives
`Ext^1_A(T,Fac(T))=0`, hence `Ext^1_A(T,R)=0`.  Applying
`Hom_A(T,-)` to (1) gives

```text
0 -> Hom_A(T,R) -> E -> Hom_A(T,B) -> 0.                        (7)
```

After composing with the inclusion `R -> T`, the first term in (7) is
exactly `J`: every map into `R` is a nonunit endomorphism of the
indecomposable `T`, while every element of `J` has image in `R`.  Therefore
`Hom_A(T,B)=E/J=k`.  Also `B` is in `Fac(T)`, so tau-rigidity gives
`Ext^1_A(T,B)=0`.

Equation (7) says that every map from `T` to `B` factors through `p`, and the
same is true for finite sums of `T`.  If `pe=p` for `e in E`, then
`1-e in J`; hence `e` is a unit.  Thus `p` is a minimal right
`add(T)`-approximation.

For a projective-dimension-one module, its minimal projective resolution
gives the Euler identity

```text
g_T dot dimvec X
  = dim Hom_A(T,X) - dim Ext^1_A(T,X).
```

Taking `X=B` and using (2) proves (3).

For (4), begin with a nonzero endomorphism of minimum rank.  In the
nondivision tail of claim 33 it belongs to `J`.  Multiply it successively on
the right by radical elements for as long as the product stays nonzero.
Nilpotence of `J` makes the process stop, and minimum rank says every nonzero
intermediate product still has minimum rank.  The last product is annihilated
on the right by `J`.  Repeat on the left.  Left multiplication preserves
right annihilation, so the final minimum-rank map satisfies (4).

The relation `fJ=0` says that `f` kills `JT=R`, hence it factors epically
through `B`.  The relation `Jf=0` puts its image in the `E`-socle of `T`, and
`f in J` puts that image inside `R`.  Claim 33 proves that `I` is a brick and
that `f^2=0`.  If `B -> I` is proper, a nonzero map `I -> B` would make the
composite a nonzero endomorphism of the brick `B`; it would therefore be an
isomorphism and force the epimorphism `B -> I` to be an isomorphism.  Hence
`Hom_A(I,B)=0`.  Since `^perp B` is a torsion class, it contains `T(I)`.
Ringel's completely-join-irreducible correspondence identifies
`T(B) intersect ^perp B` as the unique lower cover of `T(B)`.

Finally, (5) is the exact sequence (1).  Since
`d_T/G_T=C_A(g_T/G_T)`, all three normalized vector sequences are bounded.
Compactness gives a convergent subsequence.  Equations `d_T=C_Ag_T`, (3),
and the quadratic lower bound of claim 33 give (6) after division by `G_T`
or `G_T^2`, as appropriate, and passage to the limit.  Nothing in this
argument excludes `beta=0`.

The exact source inputs are:

- Demonet--Iyama--Jasso, *tau-tilting finite algebras, bricks and
  g-vectors*, arXiv:1503.00285v6, source lines 1054--1085;
- Ringel, *The brick chain filtration*, arXiv:2411.18427v4, source lines
  422--447 and 960--966.

## Canonical implications

- The DIJ quotient in a minimal Enomoto counterexample satisfies the
  exact c-vector pairing `g_T dot dimvec(B_T)=1` and is the relative-simple
  target of a minimal right `add(T)`-approximation.
- Minimum-rank contraction can be performed in the two-sided socle of the
  local centralizer.  Its image is simultaneously a brick quotient of
  `B_T` and a brick submodule of the radical layer of `T`.
- The strict contraction branch enters the unique lower cover of
  `T(B_T)`; the isomorphism branch forces the brick itself to recur in
  the radical layer.
- A counterexample has the normalized Cartan configuration (6), with the
  important possibility `beta=0`.  Any argument preventing both contraction
  alternatives along an infinite tail remains a route to Enomoto's
  conjecture.

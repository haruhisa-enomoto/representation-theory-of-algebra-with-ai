# Why the matched Weyl-localization controllers do not give a bicompact counterexample

Date: 2026-09-08T08:35:22+09:00
Agent: codex
Status: proved/agent

## The construction test

A possible Asai counterexample would be supplied by finite modules M,N
with Hom(M,N)=0 and

```
{X in mod A : Hom(M,X)=0=Hom(X,N)} = 0,
```

provided the resulting torsion class is not functorially finite.
These two displayed conditions ensure bicompactness. Indeed, put
F=M^perp and T=T(M). Then N lies in F. Every nonzero X in F has a
nonzero map X -> N. Its image is a submodule of N and its kernel is
again in F. Induction on length proves F=Filt(Sub N)=F(N).
Thus (T,F) is the required bicompact torsion pair.

This suggests using the relation xy-yx=1, which rules out nonzero
finite-dimensional representations in characteristic zero by taking
traces. Neeman–Ranicki–Schofield give a finite-dimensional algebra
whose localization realizes the Weyl algebra. However, taking the
injection and surjection controllers from the same projective maps
forces a tau-rigidity alternative and cannot refute Asai.

## General matched-presentation obstruction

Let sigma:P_1 -> P_0 be a map between finite projective right A-modules.
Let nu denote the Nakayama equivalence from finite projectives to finite
injectives, and set

```
M=coker(sigma),       N=ker(nu sigma).
```

The two vanishing conditions Hom(M,X)=0 and Hom(X,N)=0 say exactly that
Hom(sigma,X) is injective and surjective, respectively. The latter follows
by dualizing Hom(sigma,X) with the projective-injective Nakayama duality.
Their common zero class is therefore the finite-dimensional sigma-local
module category.

If Hom(M,N)=0, then M is tau-rigid. To see this, remove contractible
summands from the two-term projective complex sigma. It is isomorphic to
a minimal projective presentation of M together with a projective summand
Q in degree -1. Accordingly N is isomorphic to tau M plus nu Q.
Thus Hom(M,tau M)=0. Standard tau-tilting theory gives that Fac M is
an extension-closed, functorially finite torsion class, hence
T(M)=Fac M. If the common finite zero class also vanishes, the preceding
criterion gives a functorially finite bicompact pair, not a counterexample.

Checked source: Adachi–Iyama–Reiten, *tau-tilting theory*,
arXiv:1210.1036v4, `source/TAUTILTING5.tex`, the minimal-presentation
criterion at lines 1803–1812, together with its support-tau-tilting/
functorially-finite torsion-class correspondence. The same argument
applies to a finite list of maps by taking their direct sum.

## Explicit overlap in the Weyl example

Neeman–Ranicki–Schofield, *Representations of algebras as universal
localizations*, arXiv:math/0205034v2, `source/arxiv-source.tex`, lines
660–667, use the quiver

```
1 --e1,x1--> 2 --e2,y2--> 3 --e3,x3--> 4
```

with relations, in traversal order,

```
x1 e2 e3 - e1 e2 x3 = 0,
x1 y2 e3 - e1 y2 x3 - e1 e2 e3 = 0.
```

Inverting e1,e2,e3 gives M_4 of the first Weyl algebra. All nonzero
localized modules are infinite-dimensional in characteristic zero.

For each selected arrow ei:i -> i+1 define

```
Mi=coker(P_(i+1) -> P_i),
Ni=ker(I_(i+1) -> I_i),
```

using the maps induced by ei. Put M=direct-sum Mi and N=direct-sum Ni.
Then M^perp consists of representations where each ei is injective;
^perp N consists of those where each ei is surjective. Their intersection
has no nonzero finite objects, as expected.

Nevertheless Hom(Mi,Ni) is nonzero for every i. Let Li be the thin module
supported at vertices i,i+1, with ei acting as zero and its parallel
arrow acting as the identity. It satisfies all relations. There is a
surjection Mi -> Li and an injection Li -> Ni. The latter is the
injective-envelope embedding into I_(i+1), whose composite to I_i is
zero because ei acts as zero. Their composite is a nonzero map Mi -> Ni.

The obvious correction by removing the M-torsion part of N collapses
N completely. In fact Ni belongs to T(M). To prove this, let X in M^perp
and h:Ni -> X. At vertex i, ei acts as zero on Ni, while ei acts
injectively on X, forcing h_i=0. The parallel arrow from i to i+1
acts surjectively onto the one-dimensional (Ni)_(i+1), so h_(i+1)=0.
Ni has zero components beyond i+1. Injectivity of the earlier selected
arrows on X then forces all remaining h_j=0, working backwards.
Thus Hom(Ni,X)=0 for every X in M^perp, proving Ni in T(M).

Consequently the torsion-free quotient of N is zero. Replacing N by
that quotient destroys the finite-zero-class property: S_4 lies in M^perp
and gives a nonzero finite common-zero object for (M,0).

## Scope and next discriminator

The direct Weyl controller construction and this natural torsion correction
are closed negatively. The general obstruction applies whenever both
controllers come from the same two-term projective presentation. It does
not exclude an encoding with genuinely different controllers, for which
Hom(M,N)=0 must be established independently while a trace obstruction
still rules out all finite common-zero objects.

No computation was required. The argument does not refute Asai and does
not give a positive solution. Characteristic zero is used only for the
Weyl trace obstruction; the explicit cross-Hom witnesses and the matched-
presentation exclusion hold over every field.

## Canonical implications

A finite-point-free localization alone is insufficient for the Asai
counterexample route. Matched injection/surjection controllers force
presilting as soon as their cross-Hom vanishes; the explicit standard Weyl
encoding puts its entire proposed right controller on the wrong side of
the torsion pair. Any continuation must change that structural feature.

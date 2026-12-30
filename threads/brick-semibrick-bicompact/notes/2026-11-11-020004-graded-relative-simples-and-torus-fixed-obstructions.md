# Graded relative simples and torus-fixed obstructions to Asai

Date: 2026-11-11T02:00:04+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Let A be a finite-dimensional split basic algebra over an algebraically
closed field k of arbitrary characteristic. Fix a Z-grading of A with
the primitive idempotents e_i in degree zero; the grading need not be
positive. All modules below are finite-dimensional right modules.

Let (T,F) be a bicompact torsion pair, D its finite lower canonical
semibrick and U its finite upper canonical semibrick. Thus T=T(D),
F=F(U), and the simples of H=F[1]*T are D and U[1]. Length in H is
allowed to be infinite. We use the acyclicity and connected-family
results of Claims 168 and 169 at their recorded evidence levels.

## Results

1. Every member of D and U is gradable. Choose compatible gradings on
   these modules. Every graded object of T has a filtration by graded
   relative T-simple modules; dually every graded object of F has one
   by graded relative F-simple modules. Here relative simplicity is
   in the ordinary, ungraded category.
2. If the underlying isomorphism classes of gradable relative simples
   on either side form a finite set, then T is functorially finite.
3. Consequently it suffices that the chosen lower labels have only
   finitely many homogeneous quotient isomorphism classes, or that the
   chosen upper labels have only finitely many homogeneous submodule
   isomorphism classes. In particular it suffices that every lower
   label, or every upper label, satisfies

       dim_k (D_j)_r e_i <= 1 for all i,r,

   respectively the same condition for U_j. Only one boundary needs
   this multiplicity condition.
4. If T is not functorially finite, then for every such grading of A
   both relative-simple collections contain an infinite semibrick of
   gradable modules of infinite H-length (shifted by [1] on the F side).
   After choosing grading shifts, one can take the semibrick to have
   one fixed graded dimension vector. For some lower label and some
   upper label, a quiver Grassmannian has a positive-dimensional
   connected component of its grading-torus fixed locus on which all
   the corresponding quotients, respectively shifted submodules,
   have infinite H-length.

This is a graded extension of the finite-relative-simple criterion,
not a proof of the unrestricted Asai conjecture. There is no claim that
an arbitrary algebra admits a grading satisfying result 3.

## Gradability of the boundary labels

By Claim 97, canonical labels of a bicompact pair have open orbits in
their reduced representation varieties. Amiot--Oppermann prove that
an open-orbit finite-dimensional module over a finitely generated
Z-graded algebra is gradable. Their hypotheses allow every algebraically
closed field and arbitrary integer degrees. It follows that every D_j
and U_j can be graded for the fixed grading of A.

Checked source: C. Amiot and S. Oppermann, *The image of the derived
category in the cluster category*,
[arXiv:1010.1129v1](https://arxiv.org/abs/1010.1129v1),
`source/arxiv-source.tex`, line 264 for the field convention,
lines 443--474 for Theorem `theorem.param-ungr`, and lines 480--489
for Corollary `corollary.open-image`. Open orbit is the needed hypothesis;
vanishing of self-Ext is not assumed here.

## A minimum-rank homogeneous component

Let X,Y be graded finite modules and f:X->Y an ungraded A-linear map.
It has a finite decomposition f=sum_d f_d into homogeneous A-linear
maps. If d_0 is the smallest degree with f_(d_0)!=0, then

    rank f_(d_0) <= rank f.                         (1)

To see this, let rho_X(t),rho_Y(t) act on degree r by t^r. For t!=0,

    t^(-d_0) rho_Y(t) f rho_X(t)^(-1)
       = sum_d t^(d-d_0) f_d

has the same rank as f. The right side extends regularly to t=0, with
value f_(d_0), and rank cannot increase under specialization. Each f_d
is A-linear because the action of each homogeneous element respects
the degree decomposition. No action-preserving interpretation of rho_X
or rho_Y alone is required for (1).

Now let 0!=X be graded and belong to T. Choose a nonzero T-submodule
J of X of minimum ordinary dimension. It is relative T-simple. Some
D_j has a nonzero map to J: an object of Filt Fac D has a nonzero
bottom submodule in Fac D. The image is in T, hence equals J by
minimality. Compose this surjection with J->X and take its lowest-degree
nonzero component. Its image is a nonzero homogeneous T-submodule of X
of dimension at most dim J, by (1); minimality makes the dimension equal.
The image is therefore relative T-simple in the ungraded category.
Quotient X by it and continue. Ordinary dimension decreases, producing
the asserted graded relative-simple filtration.

Dually, take a nonzero F-quotient Q of minimum dimension of a graded
Y in F. This is relative F-simple and embeds in some U_j. Applying
(1) to the resulting map Y->U_j gives a homogeneous image in F, of
dimension at most dim Q. Minimality makes it a graded relative F-simple
quotient of Y. Its kernel is graded and in F. Iteration gives the dual
filtration. This proves the filtration part of result 1.

## Dependency rays can be chosen homogeneous

Let X be a gradable relative T-simple module, with a chosen grading.
A nonzero map D_j->X is surjective: its image is a nonzero T-submodule.
Every homogeneous component is again A-linear, so any nonzero component
is also surjective. Thus X, after a grading shift, is a homogeneous
quotient D_j/K. The kernel is graded and belongs to F. In H,

    0 -> D_j -> X -> K[1] -> 0                    (2)

is exact. If X has infinite H-length, so does K[1]. By the graded
filtration just established, some graded relative F-simple factor Y
of K has Y[1] of infinite length. It is a proper H-subquotient of X.

A graded relative F-simple Y similarly admits a homogeneous embedding
Y->U_l. Its quotient is graded and in T, and

    0 -> U_l/Y -> Y[1] -> U_l[1] -> 0             (3)

is exact in H. If Y[1] has infinite length, the graded relative T-simple
filtration of U_l/Y has an infinite-length factor X'. This gives the
next proper H-subquotient.

Consequently any graded infinite-length relative simple starts an infinite
dependency ray all of whose vertices remain gradable. Claim 168 excludes
isomorphic repetitions even when the chosen gradings differ. If either
gradable relative-simple collection is finite up to underlying isomorphism,
such a ray is impossible. The graded filtrations then show that every
graded T-module, and every shift of a graded F-module, has finite H-length.

## Degenerating an arbitrary quotient to a homogeneous one

For a chosen graded lower label D_j and any A-submodule K, define
K_t=rho_(D_j)(t)K for t!=0. These remain A-submodules: for homogeneous
a, rho(t) intertwines its action with multiplication by the scalar
t^(deg a). The resulting orbit map into the projective quiver
Grassmannian of D_j extends to t=0, and its limit K_0 is homogeneous.
Equivalently this is the initial submodule for the grading filtration.

Pulling back the universal quotient gives a family over A^1, all of whose
fibres are in T, with fibre D_j/K at t=1 and graded fibre D_j/K_0 at t=0.
By Claim 169 their finite-length status in H is the same. Therefore,
if all graded T-modules have finite H-length, every quotient of every
lower label does as well. Every relative T-simple is such a quotient.
The dependency argument now rules out every infinite-length object of H,
and H is a length heart. Equivalently T is functorially finite.

This proves result 2. The same argument also shows that if H is not a
length heart, some homogeneous quotient of a lower label has infinite
H-length. Its graded relative-simple filtration starts a homogeneous
infinite dependency ray as above.

## Finite fixed loci and the counterexample restriction

A homogeneous quotient of a label is determined by a homogeneous
submodule. If every vertex-degree space of a lower label is at most
one-dimensional, a homogeneous submodule is a direct sum of a subset
of its nonzero vertex-degree spaces. Only finitely many subsets exist;
the module-action conditions can only remove choices. Hence there are
finitely many homogeneous quotients. The upper-label statement is dual.
Together with result 2 this proves result 3, including the more general
isomorphism-class formulation.

Suppose now that T is not functorially finite. The homogeneous ray gives
infinitely many pairwise nonisomorphic gradable relative simples on
each side, all of infinite H-length. Every such T-simple can, after
shifting its grading, be realized as a homogeneous quotient of one of
the fixed graded D_j; every F-simple can be realized as a homogeneous
submodule of one of the fixed U_l. There are finitely many possible
graded dimension vectors for these quotients and submodules. Pigeonhole
therefore gives an infinite set with a single graded dimension vector.
For relative T-simples of equal ordinary dimension, every nonzero map
is surjective and hence an isomorphism. The dual assertion holds on F.
The selected pairwise nonisomorphic sets are thus semibricks even in the
ungraded category, proving the semibrick assertion of result 4.

The homogeneous kernels on the T side are infinitely many distinct
points of a grading-torus fixed locus in a quiver Grassmannian. That
fixed locus is projective and has finitely many connected components.
One component contains infinitely many of these points and has positive
dimension. The universal quotient is a connected family in T, so Claim
169 makes every quotient on that component have infinite H-length.
The same reasoning applies to homogeneous submodules of an upper label.
This proves the final assertion of result 4.

## Canonical implications

An Asai counterexample cannot hide all of its infinite dependency inside
modules that fail to lift to a chosen Z-grading. For every grading it
already has infinite, bounded, gradable semibricks on both relative-simple
sides, with positive-dimensional fixed loci on the label Grassmannians.

In particular Asai holds for an algebra admitting a Z-grading for which
there are only finitely many graded brick isomorphism classes of each
fixed graded dimension vector. To apply this sufficient condition, it is
enough to know finiteness for the bounded graded supports of the boundary
labels, not for every support. A general algebra need not satisfy it;
the trivial grading merely recovers the ungraded obstruction.

The result supplies a geometric version of the finite-relative-simple
argument. It neither establishes the uniform witness bound of Claim 170
nor resolves a full network target.

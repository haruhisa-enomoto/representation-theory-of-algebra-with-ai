# Simultaneous realization of all slopes for an E-finite algebra

Date: 2026-12-29T15:04:02+09:00
Agent: OpenAI Codex, campaign lead
Status: proved/agent. No independent audit or owner check.

Work over ℂ with a basic finite-dimensional algebra B and integral
projective vectors g,r with every r_i positive. For an ordinary
nonzero module X use slope μ(X)=g[X]/r[X], with semistability
requiring all nonzero submodules to have at most that slope.

## Result

Suppose B is E-finite. On one smooth elliptic curve C there is
a bundle E of projective B-modules of multiplicities r and simple
top degrees −g such that

    H(X)=𝓗om_B(E,X⊗O_C)

preserves semistability for **all** modules at once. In particular
H is exact and faithful, with rank r[X] and degree g[X], and
carries Harder–Narasimhan filtrations to Harder–Narasimhan
filtrations. For each stable X of slope a/b in reduced form with
b>0, H(X) is a direct sum of r[X]/b pairwise nonisomorphic stable
bundles of rank b and degree a. Distinct stable modules at the
same slope have disjoint sets of summands. These conclusions
hold for general C and for a nonempty open condition on E in
the sense of [families with coherent derived tops](2026-12-29-145239-irreducibility-for-coherent-derived-tops-and-transfer-across-elliptic-transforms.md).

The construction uses the [classical interval argument](2026-12-29-145239-realizing-the-rational-slopes-of-a-classical-interval-on-one-elliptic-curve.md).
The duplicated algebra used below need not itself be E-finite.

## Embedding a unit interval

First take the slopes in [0,1). For a rational s=a/b in [0,1]
as above write w_s=b g−a r. Allow zero weights and arbitrary
two-term silting completions on the weak torsion side, including
ones which are not tilting. Let D denote complex linear duality.
Use the algebra

    A = [ B    0 ]
        [ DB   B ].

A left module consists of a pair (V,W) with a map DB⊗_B V→W.
We refer to the components as upper and lower. The lower copy
of B-mod consists of (0,W). Write i for this embedding.
The upper projectives J_j=(B e_j,DB e_j) with the canonical
map are injective. Indeed each is the dual of the corresponding
right lower projective. They generate all upper components and
are projective-injective. A lower projective iP embeds into a
sum J(P) of these J_j, by embedding P into sums of copies of DB.
We choose such embeddings additively on projective summands.

For a complex U=(P→Q) of B-projectives in degrees −1,0 take
the A-module U' with resolution

    0 → iP → iQ ⊕ J(P) → U' → 0,

using the given differential and the chosen embedding. If U is
two-term silting then U' together with all J_j is a classical
tilting generator. To see the self-extension vanishing, a map
from iP to U' lifts to iQ⊕J(P). Its component into J(P) extends
over the displayed monomorphism by injectivity. The other
component is a sum of a postcomposition and a precomposition of
the differential, by presilting of U. The former extends over
the middle term. In the cokernel, the latter is represented by
a map into J(P) with the opposite sign and so also extends.
Mixed extensions vanish by projectivity and injectivity.
Generation follows since the complexes iU belong to the thick
closure by the resolution and killing the J(P) summands by a
triangle. Hence this closure contains all lower projectives
and all J_j. This also proves the analogous presilting assertion
for summands and finite sums.

Choose an integer h, the same at all upper vertices, sufficiently
large. Use projective vectors

    G=(h 1,g),            R=(1,r),         W_s=b G−a R

on A, where 1 denotes the all-ones vector. For any w_s take
the open two-term presentation X_s, as a sum of summands of
the basic silting complex U_s on the weak torsion side. Choose
it minimal. Its negative term has multiplicities bounded
componentwise by b(|g_i|+r_i) by sign coherence. Thus its J(P)
has multiplicities bounded by a fixed constant times b. For h
large enough the module of the lifted presentation X_s' with
additional copies of all J_j has class W_s and is presilting.
The additional multiplicities at all upper vertices are strictly
positive. Hence every W_s is covered and nonzero.

The lifted completion U_s' together with all J_j is on the
weak torsion side. In fact its right Hom-perpendicular on
modules consists of the iY for Y in the weak torsion class's
right perpendicular F_s over B. This follows by first testing
the J_j, then using

    Hom_A(U_s',iY) = Hom_B(H⁰U_s,Y).

Here F_s consists of the modules on which every nonzero submodule
has strictly negative w_s-value. The numerical strict negative
test at W_s gives exactly iF_s. Indeed any module with a nonzero
upper component receives a nonzero map from some J_j.
Every quotient of J_j with nonzero upper component has strictly
positive W_s-value for all s, by choosing h larger than
1+max_i(|g_i|+r_i) times a sufficiently large bound on the
dimensions of the J_j. Any nonzero quotient of J_j has nonzero
upper component because J_j is generated there. The image of
that map supplies a submodule violating strict negativity.
The remaining modules are tested by w_s. Thus the two torsion
pairs agree, as required.

## Codimension checks

We verify directly the three uses of brick counts in
[the interval construction](2026-12-29-145239-realizing-the-rational-slopes-of-a-classical-interval-on-one-elliptic-curve.md). By [Claim 9](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md)
the bricks of B are finite through each dimension bound.

* In the original A-category, a smallest nonzero quotient in
  the strict negative class at W_s is a brick in iF_s.
  Therefore the codimension-two argument for condition (1)
  applies.
* On changing hearts at α≤γ the new torsion-free class is the
  intersection of the old weak torsion class at α with iF_γ.
  Again all its bricks are lower modules, so the same argument
  applies.
* In the non-surjection argument at α<γ<β with γ the mediant,
  take the maximal proper submodule in the weak torsion class
  at γ, containing the image of the unsuccessful map. Write Y
  for the quotient. It is a brick with no proper nonzero
  submodule in that torsion class, and belongs to the weak
  torsion class at β. For a lower Y the original count applies.
  Otherwise a nonzero image of some J_j in Y is a torsion
  submodule at γ, hence equals Y. In particular all the
  remaining Y have bounded dimension, independently of h and
  of the three fractions. They can vary in a family of bounded
  dimension c, for example the finite union of the appropriate
  quotient Grassmannians of the J_j.

  Choose h so large that for every nonzero quotient Y of a J_j
  we have W_α[Y]≥c+1 for every α in the unit interval. This is
  possible by the positive upper component and the bound already
  used. For each fixed Y the incidence estimate in the interval
  proof is W_α[Y]+1. Allowing Y to vary costs at most c by the
  dimension theorem applied to the family of quotients and the
  maps to them. More explicitly one can stratify by dimension
  vector so the dimensions of Hom from the two endpoint modules
  to Y are constant, by the same tilting and torsion tests as
  in that estimate. The condition on the kernel of the chosen
  epimorphism is open by the tilting test. The resulting
  codimension is at least two.

These are the only uses of the finiteness assumption there.
In particular no assertion about discreteness of upper bricks
in A is needed.

## Returning to B

The finite set of stable slopes in [0,1) for B can now be used
as the list in the interval argument. Finiteness follows from
[Claim 41](2026-11-26-211514-bilateral-accumulation-of-stable-slopes-at-every-missing-real-weight.md)
or the finite cover of the rational plane. Each B-semistable
or stable object at one of these slopes is semistable or stable,
respectively, at W_s upon applying i, because every subobject
is lower. Consequently the resulting bundle E_A works on
these objects. Take E=B⊗_A E_A for the quotient A→B at the
lower vertices. It is of projective type r and its top degrees
are −g. Adjunction identifies its evaluation functor with
evaluation by E_A on lower modules.

On each fixed general curve the conditions we need on E are
nonempty open conditions. One may impose them on just the
finitely many stable modules at the selected slopes. Indeed the
stable objects at a covered weight are among the finitely many
simples of its weak tilt. Semistability of all other objects
there follows by extensions. For openness on a stable test X,
apply the curve equivalence for that slope to the dual of
H(X), shifting to put its skyscrapers in degree zero. The test
is that the transform be a sheaf of finite length with reduced
support, disjoint across the chosen objects of that slope.
It is open by the coherent-top argument for a single vertex,
and the skyscraper calculation in the interval construction
gives this test at the witness. Equivalently the inverse
transforms of these skyscrapers, after duality, are the stable
summands described there.

For an integer k repeat the argument with g−k r. Twisting E
by O(k o) at the origin o adds kr to its top degrees and
subtracts k from the slopes of its evaluation bundles, giving
the desired test for [k,k+1) on the original class of bundles.
All slopes of stable modules lie between the least and greatest
simple slopes, by the numerical definition. Intersect the
finitely many conditions on the curve and then on bundles by
irreducibility. This proves the result.

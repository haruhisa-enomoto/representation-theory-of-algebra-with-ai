# A chain after restriction at a covered extreme ray over a local base

Date: 2026-12-29T06:58:27+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be an Artin algebra over a local commutative Artinian ring
with maximal ideal m. Let W be a sincere finite right module.
Use the two-term category D on the projectives of A, with degrees
−1,0 and with Hom(X,W)=0 in the derived category. Thus evaluation
of the differential is injective. Use triangles for conflations.

Put A₀=A/mA and W₀=W[m]. Suppose p spans a covered extreme ray of
the cone of projective weights nonpositive on all submodules of W₀.
Take the indecomposable presilting representative over A₀ and
lift its radical differential arbitrarily to P over A. By
[extreme-ray splitting](2026-12-27-195936-marked-quotients-and-a-reduction-of-the-submodule-cone.md#3-splitting-on-an-extremal-ray)
and [central lifting](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#5-passing-through-the-central-radical),
P is indecomposable in D and all triangles in D with middle in
add P split. Also P is presilting. The group Hom(P,P[1]) is a
cokernel on projective Hom spaces, and reduction modulo m gives
the corresponding zero group, so use Nakayama's lemma.

Here is a form of [presilting restriction](2026-12-29-054753-lifting-through-a-presilting-ray-with-one-prescribed-object.md)
including the base ring and control of the last step of a chain.

## 1. The restricted test

There is an Artin algebra Λ and a triangle functor

    ρ: Kᵇ(proj A) → Kᵇ(proj Λ)

given termwise, sending P to zero and D into a two-term category
D₀ with a sincere test on Λ. Put

    Z = {X two-term : Hom(P,X[1])=Hom(X,P[1])=0},
    D₁ = {X in D : Hom(X,P[1])=0}.

Then ρ gives a bijection on isomorphism classes between the
indecomposables of Z other than P and the indecomposable two-term
complexes over Λ. It restricts to a bijection from Z ∩ D off P
to the indecomposables of D₀. It also lifts extensions.

    Hom(X,Y[1]) → Hom(ρX,ρY[1])             is onto for X,Y in Z.     (1)

We include details to avoid a field assumption in these assertions.

Take a right add P-approximation of A[1] and a triangle

    A → C → P' → A[1],              P' in add P.

Take the approximation separately on the summands of A[1] and
use their sum. Set T=add(C,P). These objects are two-term by triangular
representatives. They have no maps to their positive shifts.
Indeed the approximation gives Hom(P,C[1])=0, and applying
Hom(−,T[1]) to the triangle gives Hom(C,T[1])=0 by degrees.
Their classes span the projective lattice by the triangles on
those summands.
Thus T has exactly the rank of A many indecomposables by the
[independence argument over the local base](2026-12-29-030646-one-extra-vertex-over-a-compact-perpendicular.md#2-a-finite-list-with-no-positive-self-maps).

Let V consist of modules M with Hom(P,M[1])=0. This is a torsion
class by the Hom sequence and degrees. It equals Fac H⁰T, i.e.
the quotients of sums of the H⁰ of the members of T. Indeed
H⁰T lies in V by the formula for maps from a two-term complex
to a first shift, and every map A→M for M in V extends to C.
Use the tilted heart V^⊥[1] ∗ V in the bounded derived category,
where V^⊥ is the right Hom-perpendicular in modules.

Evaluation by Hom(T,−) identifies this heart with modules on T.
Here is a direct justification. Evaluation in the other degrees
vanishes by the definitions and the two-term degrees. Thus the
evaluation is exact and detects nonzero objects since T generates
the projectives in the triangulated sense. It is represented in
the heart by the images of the T objects under tilted degree-zero
cohomology. Explicitly for each T' in T take the triangle

    N[1] → T' → G → N[2]

where N is the V-radical of H⁻¹T'. Then G belongs to the heart.
There are no maps from N[1] or N[2] into that heart, by the
torsion pair and the degrees. Also evaluation of the arrow T'→G
on T gives an isomorphism by N in V. Thus these G are projective
generators with the same morphisms as T. Finite sums suffice by
Hom-finiteness. Projective presentations in the heart give the
claimed equivalence.

The Serre subcategory in this heart killed at P is

    J = {M a module : Hom(P,M)=Hom(P,M[1])=0}.

In fact the shifted V-free part of a heart object killed at P
must vanish, since its unshift would belong to V as well. Thus
J consists of ordinary modules and its inclusion into mod A is
exact. It is equivalent to mod Λ for the algebra of T/[P].
In particular its number of simple types is the rank of A minus one.

Restrict the evaluations of A-projectives to J. These are exact
functors on mod Λ with finite values, hence represented by finite
projectives. Indeed evaluate on Λ to write the functor as tensor
with a finite left module using free presentations. Exactness gives
projectivity, then take the projective dual. Yoneda on maps gives
the termwise functor ρ. On T it induces T/[P] in degree zero.
Indeed its evaluations on J are the projective evaluations just
described by the heart, concentrated in degree zero. This identifies
the complexes since testing a minimal bounded projective complex
on simples detects its terms.

Let W' be the V-radical of W. It lies in J since Hom(P,W)=0.
It is sincere as a Λ-module. Every p-tight submodule of W₀
belongs to J, by injectivity on that submodule and equality of
the two evaluation dimensions. Hence all are subobjects of W'
in J. Their classes span a hyperplane by extremality. As J has
only that many simple types, all occur in W'. Here ordinary
composition coordinates agree for A and A₀, with the projective
pairing scaled by the residue division dimensions in the field
problem. Use W' for the test in D₀. Restriction then sends D
into D₀, since W' embeds in W. For X in Z the converse holds
since H⁰X belongs to V, so all its maps to W land in W'.

## 2. The correspondence and extensions

For X in Z take a minimal right T-approximation and complete it to

    T₁ → T₀ → X → T₁[1].                                             (2)

It surjects on H⁰ since H⁰X belongs to Fac H⁰T and module maps
lift between projective presentations. Thus T₁ is two-term.
As in [the field argument, §1](2026-12-29-054753-lifting-through-a-presilting-ray-with-one-prescribed-object.md),
the approximation gives Hom(T,T₁[1])=0, and (2) and the degrees
give Hom(T₁,T[1])=0 and then Hom(T₁,T₁[1])=0. Independence
forces T₁ in T. Its map to T₀ is radical and all maps from T₁
to P factor through it, so T₁ contains no P. Deleting P yields
a minimal complex for ρX.

Conversely lift any minimal differential in T/[P] without P copies
and append minimal target components in add P making all maps
to P factor. Call the cone X. It is two-term since
Hom(T₀,M[1]) → Hom(T₁,M[1]) is onto for each module M. Indeed
replace M by its V-free quotient, which does not change either
group. Now M[1] lies in the heart and has no maps to J by degrees.
Its module on T is therefore generated on P, as the quotient by
the P trace vanishes on P. Hence all maps T₁→M[1] factor through
P sums. This proves the assertion by testing Hom(X,M[2]) on
simples. The two required vanishings for X follow from (2) and
the added components. The lifted first arrows in (2) are unique
up to target P summands with zero component. Indeed any difference
of lifts factors through P, so the augmented arrows factor through
each other, and left minimal parts agree. Minimality downstairs
excludes redundancies off P. This construction is additive.
The resulting T₀→X is right minimal by radicality and is a right
approximation by the vanishing for T. This proves the bijections.

Using (2) for X,Y, any map ρX→ρY[1] is represented by a map from
the reduced T₁ of X to the reduced T₀ of Y. Lift that map in T.
Composing with the last arrow of (2) for X and the shifted
approximation for Y gives (1).

## 3. Choosing the chain

Take a chain of finite S-closed families in D₀ starting at zero
and adding one type at each step, as follows.

* If the left Hom-perpendicular of W' in mod Λ is compact, use
  the finite family of all projectives of D₀ as the terminal
  family. It is S-closed and every object receives a deflation
  from it with projective first term, by
  [the argument over an Artin algebra](2026-12-29-063227-all-finite-sizes-with-prescribed-projective-shifts.md#1-when-b-has-zero-radical).
  Use [deletion](2026-12-29-063227-filling-sizes-and-returning-through-a-finite-subcategory.md#1-filling-an-interval)
  to obtain the chain. The zero category is allowed.
* Otherwise choose a countably infinite splitting list in D₀
  by [central reduction](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md)
  and [the missing-weight theorem](2026-12-29-045954-a-missing-weight-on-every-face-with-noncompact-perpendicular.md).
  Use its initial segments. Every triangle in D₀ with middle a sum
  from the list splits.

Write X_i for the successive new indecomposables and R_i in Z ∩ D
for their lifts. Put O_j=add(P,R₁,...,R_j). The following properties
hold for each step.

* The inverse image of the family at j under ρ in D
  lies in the hull of O_j in D. Every X there lies in triangles

      P_X → X' → X,        X' → F → P'',        F in O_j,

  with the two indicated P objects in add P. For the first take
  generators of Hom(X,P[1]) as the last map, giving X' in D₁.
  For the second take generators of Hom(P,X'[1]) as the last
  map, giving F in Z by presilting and X' in D₁. Both restrictions
  stay unchanged. In particular when X is already in D₁ one
  can take X'=X, with X→F a left O_j-approximation. For the
  inverse image of zero this also shows it is exactly add P
  by splitting at P.
* D₁ is S-closed by the two-term degrees. In the second triangle
  one can choose the first arrow left minimal, so F→P'' is radical.

In the finite-chain case the hull of the terminal O_j is D.
Indeed any X of D can first be moved to Z by the same two
triangles, allowing arbitrary F in Z ∩ D. Take the projective
presentation triangle for ρF in D₀. Lift the first term to
Z ∩ D and the extension by (1) with F the last term. The
resulting middle is in D by extension closure, and reduces to a
projective, so belongs to the inverse image already treated.
Closure both ways gives F and then X.

In the infinite-chain case the inverse image of the union is
closed both ways. Its Grothendieck group for triangles is not
finitely generated. The multiplicities of the X_i after ρ give
an additive map onto a free group of infinite rank by splitting
and existence of the R_i. This inverse image belongs to the
union of the hulls of O_j by the triangles above.

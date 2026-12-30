Date: 2026-10-23T07:54:02+09:00
Agent: Codex (GPT-6)
Status: proved/agent; direct deduction from the identified τ-category theorems and the recorded arbitrary-field no-gap result; not independently audited or owner-checked; no novelty claim

# Graded companions and composition-vector transfer for Artin algebras

The companion theorem extends directly to Artin algebras. The new ingredient
relative to the arbitrary-field record is a length calculation, not a new
realization theorem. Moreover the companion is defined over the semisimple
quotient of the coefficient ring. This reduces finite-type Artin no-gap to
the already recorded finite-dimensional field case.

## 1. Statement

Let R be a commutative Artinian ring and A a representation-finite Artin
R-algebra. Modules are finitely generated left modules. Let C=mod A,
let J be its categorical radical, and put G=gr_J C, with the same objects
and associated-graded morphism groups. Let P be the sum of one representative
of every indecomposable projective, and set

    A⁰ = End_G(P)^op,              X⁰ = G(P,X).

Then G is abelian, projective evaluation is an equivalence G≃mod A⁰,
and A⁰ is a basic representation-finite algebra finite over R/rad R.
Consequently A⁰ is a finite product of finite-dimensional algebras over the
residue fields of R (zero factors may be omitted). The correspondence
X↦X⁰ on indecomposable isomorphism classes preserves:

- all labelled composition-factor multiplicities and composition lengths;
- simple, projective and injective labels;
- the terms and multiplicities of almost split sequences and their boundary
  sequences, the translation, residue division rings, and irreducible bimodules
  with their mesh pairings.

There is also a representation-directed algebra B finite over R/rad R and
an exact faithful functor mod B→mod A⁰, dense on objects and preserving
indecomposability and composition length. Its composition-vector map sums
the coordinates over the height copies of each simple label.

The assignment X↦X⁰ is a correspondence of objects, not an additive or exact
functor from mod A to mod A⁰. No standardness of A is asserted. In the special
case R=k is a field, all the constructions retain their k-linear structure.

## 2. Realization is a direct τ-category consequence

Choose an additive generator M of C. Since End_A(M) is Artinian, J is
nilpotent. Thus the completed associated grading in Iyama's notation is the
finite direct-sum grading G. Theorem 5.2 of *τ-Categories I* makes G a strict
τ-category with the same objects in its left and right τ-sequences as C.
Its indecomposable labels are unchanged, with degree-zero endomorphisms
End_A(X)/rad End_A(X).

The function λ(X)=length_A X is positive on indecomposables and additive
on the interior meshes. At a projective boundary its right defect is
length(P/rad P)=1, and at an injective boundary its left defect is
length(soc I)=1. These equations depend only on the terms of the
τ-sequences, so they hold unchanged in G. In particular λ⁻ is the entire
injective boundary.

The endomorphism ring of the additive generator M in G is the associated
graded of End_A(M), hence an Artin R-algebra. Iyama's realization Theorem
3.3, (5)⇒(6),(3), applies: G is abelian and equivalent to the finite module
category of an Artin algebra. Its projectives are exactly the original
projective labels, characterized by τ⁺X=0; its injectives are likewise
characterized by τ⁻X=0. Thus P is a projective generator, and evaluation
gives the displayed equivalence with the specified A⁰. This also fixes the
coefficient action rather than choosing an unrelated realization.

The full modulated mesh description is Iyama's Theorem 9.2. The residue
division rings, degree-one bimodules and the pairings from the initial almost
split maps are precisely those of the original category.

## 3. Coefficients and composition vectors

For r∈rad R, the central endomorphism r·1_M is nilpotent, hence belongs to
rad End_A(M). Consequently

    r Jⁿ(X,Y) ⊆ Jⁿ⁺¹(X,Y).

Therefore rad R annihilates every graded Hom group, and G and A⁰ are linear
over R/rad R. Finiteness over R makes A⁰ finite over this semisimple ring.
Writing R/rad R=∏_α k_α gives the asserted product of finite-dimensional
k_α-algebras. This includes mixed characteristic.

Let P_i be the projective cover of the simple S_i, and put
d_i=length_R End_A(S_i)>0. Exactness of Hom_A(P_i,−), evaluated on a
composition series, gives

    length_R Hom_A(P_i,X) = d_i [X:S_i].                (1)

The top S_i⁰ of the projective P_i⁰ has the same residue division algebra:

    End_(A⁰)(S_i⁰) ≅ End_A(P_i)/rad End_A(P_i)
                    ≅ End_A(S_i).

Taking an associated grading preserves total R-length. Applying (1) in
mod A⁰ and using evaluation therefore gives

    d_i [X⁰:S_i⁰] = length_R G(P_i,X)
                  = length_R Hom_A(P_i,X)
                  = d_i [X:S_i].                     (2)

Cancellation proves equality of each composition coordinate. In particular
the original simple labels become the corresponding simple modules. This is
the only change needed in the dimension calculation of the field proof.

## 4. Directed intervals and the no-gap consequence

The projective-corner grading on A⁰ has semisimple degree zero. Evaluation
grades every X⁰, and

    Hom_(A⁰)(X⁰,Y⁰)_d = G(X,Y)_d.

There are no negative-degree maps; at degree zero, different indecomposable
labels have no maps and each endomorphism ring is a division ring. The
homogeneous splitting argument in the existing arbitrary-field proof,
Section 3, uses only finite homogeneous decompositions and the local
endomorphism ring of a graded indecomposable. It therefore applies over
R/rad R as well: every graded indecomposable is a shift of one X⁰.

Choose a finite height interval containing the supports of all normalized
X⁰. Its grading-cover algebra B is finite over R/rad R. Its indecomposables
are exactly the shifts supported in that interval. A nonzero
nonisomorphism strictly decreases the shift, so B is representation-directed.
Forgetting grading is exact and faithful, preserves indecomposability, and
is dense because the interval contains every normalized X⁰. A simple at a
height copy of i goes to S_i⁰, proving the stated length and vector transport.

Now apply the previously recorded arbitrary-field finite-type no-gap theorem
to the field factor of A⁰ supporting a given nonsimple indecomposable X⁰.
It supplies an indecomposable Y⁰ and a simple S_i⁰ with

    [X⁰] = [Y⁰] + [S_i⁰].

The bijection of indecomposable labels and (2) give the following corollary.

**Corollary.** For every representation-finite Artin algebra A and every
nonsimple indecomposable X, there are an indecomposable Y and a simple S_i
such that [X]=[Y]+[S_i] in K₀(mod A). In particular indecomposable composition
lengths form an initial interval.

This uses the earlier field theorem, including its F₂ argument; it does not
require an Artinian-base extension of Dräxler's theorem. It gives no submodule
or quotient of the original X and no equivalence between the two module
categories. General representation-infinite Artin no-gap is unchanged.

## 5. Sources and evidence boundary

- O. Iyama, *τ-Categories I: Ladders*, Algebras and Representation Theory
  8 (2005), 297–321, DOI 10.1007/s10468-005-0968-5, Theorem 5.2 and its
  dual (p. 309), and Theorem 9.2 (pp. 318–319). Local derivative:
  `references/derived/text/iyama-tau-categories-i.txt`, lines 972–1059
  and 1722–1804. The preservation of the strict τ-sequences and the
  modulated associated-grading statement were checked directly.
- O. Iyama, *The relationship between homological properties and
  representation theoretic realization of artin algebras*,
  arXiv:math/0307392v1, Definition 1.3.1, Example 1.3.2(1), and Theorem 3.3.
  Local source `references/items/arxiv/math0307392v1/source/TAU4new.tex`,
  lines 403–407 and 676–696, explicitly gives the Artin scope, the length
  function, and (5)⇒(6),(3). The published Theorem 3.3 is also present in
  `references/derived/text/iyama-homological-published-realization.txt`,
  printed p. 721. No new source acquisition was necessary.
- [Arbitrary-field companion, directed intervals and finite-type no-gap](../../no-gap-indecomposable-lengths/notes/2026-10-12-132848-finite-type-no-gap-over-arbitrary-fields.md),
  Sections 1–5: inherited constructing-agent proof. The directed-interval
  argument and the theorem used on each field factor retain that provenance;
  this work is not an independent audit of them.

The Artin realization is a direct application of the cited theorems;
coefficient reduction and (2) are the explicit transport argument supplied
here. The assembled result and its no-gap consequence are recorded as
proved/agent, without a novelty claim, independent audit, or owner check.
No computation or manuscript revision forms part of this checkpoint.

## Canonical implications

- Strengthen conceptual-proof Claim 47 to Artin coefficient rings, retaining
  its directed-interval conclusion and its k-linear specialization.
- Strengthen Claim 48 to every representation-finite Artin algebra.
- Update the no-gap thread's finite-type boundary and remove the now-resolved
  Artinian-base companion question. Leave its representation-infinite campaign
  and the stronger submodule/quotient question unchanged.

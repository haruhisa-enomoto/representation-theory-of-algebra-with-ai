# Derived magnitude: formula check and presentation decision

Date: 2026-10-02T18:32:30+09:00
Agent: Codex (Astra, high)
Status: bounded literature/formula check; present D/E as a question, shelve A.
Later progress: [D4 resolution and explicit D5/E6 hereditary-value examples](2026-10-02-192228-d4-extremum-and-nonhereditary-d5-e6-equality.md).
The proposed D4 global-dimension-three test below is now ruled out;
the genuinely higher-global-dimension witness is in D5.


Assumed background: finite-dimensional algebras, derived equivalences and
Auslander-Reiten quivers. This follows the
[initial dossier](2026-10-02-182207-hereditary-magnitude-as-a-derived-upper-bound.md).
The frozen manuscript and existing claim statuses are unchanged.

## Decision and exact question

**Present for discussion, with the type-A case removed from research scope.**
The checked formulas and primary sources settle A by a standard corollary,
but do not settle D or E. No counterexample was found in this bounded check.
This is not a claim of exhaustive novelty or a new theorem.

Let k be an algebraically closed field of arbitrary characteristic. Fix a
connected, simply laced Dynkin diagram Delta of type D_n (n >= 4), E_6,
E_7 or E_8, and an orientation Q. For every finite-dimensional k-algebra B
with a k-linear triangle equivalence

    D^b(mod B) equivalent to D^b(mod kQ),

does chi(mod B) <= h_Delta - 1 hold? All modules are finite-dimensional
right modules. Magnitude means 1^t H_B^{-1}1 with H_B the full
indecomposable Hom-dimension matrix. Morita equivalence permits B to be
basic. The equivalence forces connectedness and exactly n = |Delta_0|
simple modules. It also forces finite global dimension.

The ordinary Coxeter number, the order of a Coxeter element of the finite
Weyl group, is intended: h(A_n)=n+1, h(D_n)=2n-2 and
h(E_6),h(E_7),h(E_8)=12,18,30. Neither a Coxeter polynomial coefficient
nor a dual or affine convention is intended.

Equivalently, the question concerns module hearts transported along these
derived equivalences, or endomorphism algebras of tilting complexes in
D^b(mod kQ). Happel's Theorem 5.12 identifies this class with iterated
tilted algebras of type Delta. It includes all iterated tilts in that
sense; it is strictly more than the classical tilting modules of one
fixed hereditary algebra.

Do not silently replace this class by all bounded hearts. A bounded heart
can be equivalent as an abelian category to mod C without its realization
D^b(mod C) -> D^b(mod kQ) being an equivalence. Such a heart is outside
the stated question unless this extra property is established.
There are infinitely many embedded hearts already by shifting one heart;
counting hearts is not a bound on the magnitude of an individual heart.

## Finiteness and the exact counting reduction

Write N_0 = |Phi_+(Delta)| = n h_Delta / 2. Every indecomposable of the
hereditary derived category is X[j] for an indecomposable kQ-module X.
A heart cannot contain X[r] and X[s] with r < s, since
Hom(X[r], X[s][r-s]) contains the identity of X, contradicting the
vanishing of negative Hom between heart objects. Hence any transported
module heart has at most N_0 indecomposables. In particular B is
representation-finite, with N_B <= N_0, and magnitude is defined.
This argument does not assert equality of indecomposable counts.

Let a_B be the total number of arrows, with multiplicities, in the
intrinsic AR quiver of mod B. The BHK formula is

    chi(mod B) = 2 N_B - a_B - n.

For H=kQ it gives a_H = (n-1)(h_Delta-1). Put r=N_0-N_B >= 0.
Then the proposed inequality is EXACTLY EQUIVALENT to

    a_H - a_B <= 2 r,

or a_B >= 2 N_B - n - h_Delta + 1. This is an equivalent-strength
reformulation, not a proof or a weaker sufficient condition.

The missing fact is control of the change in irreducible morphisms and
meshes. A full embedding of categories does not preserve irreducibility:
a factorization can use an intermediate object outside the subcategory.
One therefore cannot merely delete r vertices and their incident arrows
from a hereditary AR quiver. Happel's mesh description of the derived
category supplies ambient morphisms, not the missing intrinsic-arrow
inequality.

The general BHK bound chi <= N_B (or chi <= N_B-l_B with l_B arrows into
projectives) does not reach the desired bound. Already for outward D4,
N_H=12 and l_H=3, giving only chi(H)<=9 instead of 5. The root bound
N_B<=12 does not repair this. No upper bound follows by combining the
two numerical statements alone.

## What the existing literature and manuscript do establish

1. BHK, *Magnitude of module categories*, arXiv:2607.07555v1:
   Lemma 1.9 gives the AR formula; Proposition 2.4 gives the generic
   upper bound; Theorem 3.5 gives chi=n for representation-finite special
   biserial algebras; Theorem 4.3 gives chi(kQ)=h-1; Remark 4.5 gives a
   tilted D4 example of magnitude 4, proving non-invariance under tilting.
   Local TeX labels and locators:
   `lem:MagARQuiver` 381-386, `prop:UpperBoundT` 650-676,
   `thm:SpecialBiserial` 791-800, `thm:Dynkin` 952-970,
   `rem:tilting` 995-1001.

2. Happel, *On the derived category of a finite-dimensional algebra*,
   Comment. Math. Helv. 62 (1987), 339-389,
   [DOI](https://doi.org/10.1007/BF02564452):
   Lemma 4.1 gives the shift description; Proposition 4.6 identifies the
   indecomposable category with the mesh category of ZQ;
   Theorem 5.12, p.358, gives the equivalence with iterated tilted
   algebras; Corollary 7.6 gives representation-directedness in the
   representation-finite piecewise hereditary case.
   The article assumes k algebraically closed throughout, with no
   characteristic-zero restriction.
   Local extraction:
   `references/derived/text/happel-derived-category-fda-full.txt`,
   604-612, 774-788, 938-952, 1307-1312.
   Theorem 5.12 was also visually checked on PDF page 20.

3. Assem-Happel, *Generalized tilted algebras of type A_n*,
   Comm. Algebra 9(20) (1981), 2101-2125: the main classification
   on p.2102 gives precisely the gentle tree algebras.
   The bound-quiver conditions were visually checked on PDF page 2,
   including the zero-relation diagrams.
   Local extraction:
   `references/derived/text/assem-happel-generalized-tilted-An.txt`,
   pp.2101-2103. Modern terminology is also stated in
   Black-Gordon-Maresca, arXiv:2608.08222v1, local main.tex 433-455.
   Together with Happel 5.12 and BHK 3.5 this proves
   chi(mod B)=n=h(A_n)-1 for ALL B derived equivalent to type A_n.
   Thus type A is a standard corollary, not an open test case.

4. The user's manuscript `paper/magnitude-conjecture/main.tex`,
   checked blob `a4c2b5b788a0f607285e6d14edbd2e4830c7021a`,
   states the lower bound chi>=n and its equality characterization.
   Even granting its statements, they do not imply the proposed
   upper bound. Its primitive-deletion inequality compares
   sigma(A/AeA)<=sigma(A), where sigma=chi-rank; it concerns a Serre
   quotient with fewer simples. Derived equivalence preserves rank
   and does not identify mod B as such a quotient of mod kQ.
   The graded interval construction proves a lower bound as well.
   Checked main.tex 95-155, 1875-1900, 2047-2064 and the
   interval-algebra argument in the introduction. This is a scope
   check, not an independent audit or a manuscript edit.

Focused public searches for the magnitude upper bound and Dynkin
iterated-tilt AR-arrow comparisons found no further implication.
Searches about arrows in the *tilting quiver* concern a different quiver
and do not answer the question. No exhaustive forward-citation audit is
claimed. The defensible conclusion is that the proposed D/E inequality
survives THIS formula/literature check, not that the entire literature
has been ruled out.

## Exact examples and honest field scope

Two characteristic-independent literature examples already give the
surprising contrast, over any algebraically closed k:

    H = kQ for Q of type D4:                         chi(mod H) = 5.
    C = k(1 -> 2 -> 3 -> 4)/(the length-three path): chi(mod C) = 4.

BHK Remark 4.5 identifies C as tilted of type D4; C is Nakayama and
BHK Corollary 3.6 gives 4. These values require no inference from GF(5).

The earlier experiment executed ONLY over GF(5). For one outward D4
orientation it computed 20 basic classical tilting modules, 17 with
magnitude 5 and three with magnitude 4. It did not examine all iterated
tilts or prove characteristic independence.

There is, however, a justified extension to the algebraic closure of
GF(5): Hom and Ext^1 commute with field extension for finite-dimensional
quiver representations. Each of the 12 computed indecomposables has
endomorphism algebra GF(5), so after extension its endomorphism algebra
is the new field and it stays indecomposable. Their distinct dimension
vectors remain distinct, and Gabriel's 12-root count shows they exhaust
the algebraically closed D4 category. Thus the same Hom/Ext matrices,
20 rigid four-element subsets and tilted-heart magnitudes apply over
the algebraic closure of GF(5). This is a standard base-change deduction
from the recorded exact data, not a second computation or evidence in
other characteristics. The A3 control admits the same six-root argument.

The signed-cross-term example is therefore valid in characteristic 5:
chi(T)=2, chi(F)=1, but the cross correction is -1 and the heart has
magnitude 4. Nonnegative Ext dimensions do not imply nonnegative
inverse-Hom weights. The selected D4 heart loses one indecomposable
and one magnitude unit, whereas the A3 control loses one indecomposable
and no magnitude unit. Object counts alone do not determine the change.
In the arrow formula these give respectively
(r,a_H-a_B)=(1,1) and (1,2).

## User-ready presentation and smallest next step

Magnitude changes under derived equivalence, yet its hereditary value is
the Coxeter number minus one. Could that value be the maximum among all
module categories with the same Dynkin derived category? Type A already
has equality everywhere; D and E are the substantive question. The
values 5 and 4 in the same D4 derived class show why invariance is the
wrong explanation. Counting objects or assuming a positive Ext
correction also fails. What remains is a comparison of AR arrows and
meshes when the module heart changes.

If the owner selects this question, the smallest new discriminating test
is ONE explicit D4 tilting complex whose endomorphism algebra has global
dimension at least three. This guarantees the test leaves the classical
tilted class (which has global dimension at most two). Compute its
intrinsic AR data and inspect how maps factor through the omitted
derived objects, targeting a_H-a_B<=2r. A value above 5 would refute the
question; a value at most 5 would be only one more example, but the
factorization analysis could decide whether the proposed mesh comparison
has a usable mechanism. Do not interpret a positive test as a proof.

No such next test was run in this cycle. No model change, publication,
push, schedule, manuscript modification or independent audit was made.
Operational blockers: none. Decision: present the precise D/E question
and its obstruction to the user; shelve A as known.

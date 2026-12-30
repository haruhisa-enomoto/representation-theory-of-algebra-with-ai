# A connected counterexample to the Rickard-Lemma conjecture

Date: 2026-09-27T11:12:30+09:00
Agent: /root
Status: proved/agent; independently audited by /root/homological_candidates;
not owner-checked

## Exact conclusion

For every field k there are connected, small, Hom-finite, idempotent-complete
k-linear additive categories X,Y with equivalent bounded homotopy categories
K^b(X) and K^b(Y), but no triangle equivalence

```text
D^b(mod_infinity-X) -> D^b(mod_infinity-Y)
```

that restricts to an equivalence K^b(X)->K^b(Y).

Here a right module is a contravariant additive functor to abelian groups;
scalar endomorphisms give compatible k-vector-space structures. The category
mod_infinity consists of modules admitting a projective resolution whose
terms are finitely generated. Such a resolution may be infinite. The
canonical perfect subcategory consists of objects represented by bounded
complexes of finitely generated projectives, and is identified with K^b of
the underlying idempotent-complete additive category.

This is a full refutation of the separately labelled **Rickard-Lemma
conjecture**, Conjecture 6.22 in Julia Sauter, *Tilting Theory in exact
categories*, [arXiv:2208.06381v1](https://arxiv.org/abs/2208.06381v1).
The exact conjecture is in `source/Sauter-TiltExact.tex`, lines 1728--1730;
the mod_infinity definition is at lines 690--704. The conjecture asserts
existence of an equivalence with the stated restriction, not merely an
abstract equivalence of bounded derived categories. Our proof rules out
every equivalence having that restriction. It does not assert that the two
bounded derived categories are intrinsically inequivalent.

## Categories and projective modules

Let H be the free k-linear path category of the ascending ray

```text
0 -> 1 -> 2 -> 3 -> ... .
```

Thus H(i,j)=k if i<=j, and H(i,j)=0 otherwise. The distinguished path
bases compose by concatenation. Let R be the k-linear category of the
descending ray with all length-two paths zero:

```text
0 <- 1 <- 2 <- 3 <- ... ,     consecutive arrows compose to zero.
```

Equivalently, R(i,j)=k for i=j or i=j+1, and is zero otherwise.
Take X and Y to be small skeletons of the additive idempotent completions
of H and R. Finite sums and idempotent splittings preserve Hom-finiteness;
the vertex objects remain the indecomposable types and their nonzero arrows
connect the categories. Neither category has a finite additive generator.

Completion does not alter the module categories. Every additive functor
extends over finite sums and idempotents, and the vertex representables
identify the completed categories with finitely generated projective modules.

Write P_i=H(-,i), with simple top L_i. Since right modules are
contravariant, P_i is k at each vertex 0,...,i, zero elsewhere, with identity
maps along its support. Hence P_0=L_0 and, for i>=1,

```text
0 -> P_(i-1) -> P_i -> L_i -> 0                    (1)
```

is exact. On the R side write Q_i=R(-,i), with simple top S_i. The module
Q_i is supported on {i,i+1}, with identity arrow map from i to i+1, and

```text
0 -> S_(i+1) -> Q_i -> S_i -> 0                    (2)
```

is exact for every i>=0. In particular every representable on both sides
is finite-dimensional.

## Equivalence of the perfect categories

Applying Hom(-,L_j) to (1) gives

```text
Ext_H^p(L_i,L_j)=k if p=0 and i=j,
                k if p=1 and j=i-1,
                0 otherwise,
```

where the second alternative is absent for i=0. Negative derived Hom
between modules is zero. With the cohomological shift convention
H^q(Z[r])=H^(q+r)(Z), set U_i=L_i[-i]. Then

```text
Hom(U_i,U_j[m]) = Ext_H^(m+i-j)(L_i,L_j).
```

All these groups vanish for m!=0. For m=0 they are k on the diagonal
and when j=i-1. The composite of two nonidentity adjacent maps vanishes
because it lies in Ext_H^2. Thus the full category on the U_i is exactly
R, including composition.

Each U_i is compact in D(Mod-H), by the finite representable resolution
(1). Their thick closure contains all L_i and then, inductively by (1),
all P_i. Since Hom(P_i,Z[m])=H^m(Z)(i), the P_i compactly generate
D(Mod-H). Therefore the U_i are a compact tilting set.

The tilting-set derived Morita theorem gives

```text
D(Mod-R) ≃ D(Mod-H),
```

taking Q_i to U_i. The precise primary input is Keller,
*On differential graded categories*,
[arXiv:math/0601185v5](https://arxiv.org/abs/math/0601185v5),
`source/arxiv-source.tex`, lines 1047--1062, theorem `thm:Rickard`.
Its hypotheses are the compact generation, all-degree orthogonality and
endomorphism-category identification just verified. Restriction to compact
objects yields

```text
K^b(Y) ≃ K^b(X).                                  (3)
```

The categories are idempotent complete, so these are the ordinary perfect
categories, with no additional completion required. Inverting (3) gives
the exact premise of Sauter's conjecture.

## The two categories mod_infinity

On both sides mod_infinity is precisely the category of right modules with
finite total k-dimension. Such a module automatically has finite support.

Indeed, every finitely generated module is a quotient of a finite sum of
representables, so is finite-dimensional. Conversely, choose a finite basis
of a finite-dimensional module at its finitely many nonzero vertices.
Yoneda supplies an epimorphism from a finite sum of representables. Its
kernel is again finite-dimensional, so the construction may be repeated
indefinitely. This gives a resolution with finitely generated projective
terms, proving membership in mod_infinity.

These are abelian length categories with enough finitely generated
projectives. Kernels, cokernels and extensions remain finite-dimensional.
All the resolutions used here occur inside these abelian categories, so
there is no ambiguity between their intrinsic Ext and the Ext computed in
all modules.

## Why the required extension is impossible

Every simple L_i has projective dimension at most one by (1). Finite
extensions preserve this bound, so every object of mod_infinity-H has
projective dimension at most one. Its projective resolution can be chosen
with finitely generated terms: the kernel of a finite projective epimorphism
is finite-dimensional and projective. Finite cohomology filtrations now
give

```text
D^b(mod_infinity-X) = K^b(X)                       (4)
```

as full subcategories up to isomorphism under the canonical inclusion.

In contrast, S_0 lies in mod_infinity-R and has the infinite projective
resolution

```text
... -> Q_2 -> Q_1 -> Q_0 -> S_0 -> 0.              (5)
```

Its successive syzygies are S_1,S_2,.... Applying Hom(-,S_j) to (5)
gives a single nonzero vector space in degree j, because
Hom(Q_i,S_j)=S_j(i). Consequently

```text
Ext_R^j(S_0,S_j)=k for every j>=0.                 (6)
```

This proves that S_0 is not perfect, including in the intrinsic bounded
derived category of mod_infinity-R. A fixed bounded projective complex
has Hom into all degree-zero modules vanishing above one fixed positive
shift; (6) contradicts this for any proposed perfect representative of S_0.
Thus K^b(Y) is a proper subcategory of D^b(mod_infinity-Y).

Suppose an equivalence as required by the conjecture existed. By (4), every
object in its source is already perfect. The required restriction would
therefore force the entire image into K^b(Y). It could not be essentially
surjective, since S_0 is not in that subcategory. This contradiction,
together with (3), proves the conjecture false.

The obstruction does not depend on which equivalence K^b(X)->K^b(Y) is
chosen. It excludes every bounded-derived equivalence with the requested
restriction, as the existential formulation requires.

## Relation to the previous result and known theorems

The categories here are the opposites of the categories in the
[Strong Rickard counterexample](2026-09-27-110205-connected-counterexample-to-strong-rickard.md).
The new argument concerns finite modules and a proper perfect subcategory.
The earlier construction had finite projective dimension for every
finite-support module on its radical-square-zero side and did not establish
this obstruction. The two separately labelled conjectures therefore have
distinct recorded refutations.

The categories in this note are coherent, connected and Hom-finite, and
every representable is finite-dimensional. The failure comes from infinite
resolutions migrating along the ray, not from a noncoherent functor
category. It is a small-additive-category result, not a counterexample for
a pair of individual finite-dimensional algebras.

Asadollahi--Hafezi--Vahed, *Derived equivalences of functor categories*,
[arXiv:1505.04522v1](https://arxiv.org/abs/1505.04522v1),
`source/arxiv-source.tex`, lines 467--472, require their entire tilting set
to lie in a single fixed degree interval, condition (P3). Sauter's proposed
approach at lines 1732--1734 invokes that condition. Our U_i have cohomology
in degree i, so satisfy no such uniform bound, even after replacing them
by quasi-isomorphic representatives. They remain valid compact tilting
generators for the unbounded theorem and satisfy every printed hypothesis
of the separate Rickard-Lemma conjecture.

## Eligibility, literature and independent audit

The internal settled index and current records were searched again for
Rickard-Lemma, `RicLem`, the source identifier and Sauter's name. The earlier
Strong Rickard closure expressly did not resolve this conjecture; no prior
closure or exclusion was found.

The same-day [source and forward-citation audit](2026-09-27-110205-connected-counterexample-to-strong-rickard.md#source-comparison-and-eligibility-audit)
remains current. Both Semantic Scholar and OpenAlex completed, returning
five deduplicated citing works whose available current sources were
screened without finding a resolution of either conjecture. The exact
published Grevstad artifact was inaccessible, although its latest arXiv
version was checked. The official arXiv entry lists only Sauter's v1.
Fresh focused searches for Rickard-Lemma and Conjecture 6.22 found the
original source and the author's
[later chapter](https://www.math.uni-bielefeld.de/~jsauter/Ch7-TiltingTheoryExactCats.pdf),
which repeats the same statement as Conjecture 7.22, without locating a
prior settlement. Publication novelty is not certified by these searches.

The lead proposed the opposite-ray construction and the perfect-subcategory
obstruction. /root/paper_candidates separately developed and checked the
proof, including the identification of both mod_infinity categories.
/root/homological_candidates independently audited all variance and shift
conventions, composition, compact generation, coherence, infinite-resolution
membership, and the existential scope of the failed extension. Its verdict
was a complete proof with no unresolved mathematical gap. The lead read and
reconciled those returns against the source statement.

This is an all-degree symbolic proof. No finite computational search or
data file is a dependency. The evidence is proved/agent with an independent
audit, not proved/owner-checked.

## Canonical implications

- Claim 185 records the refutation of Sauter's Rickard-Lemma conjecture.
- Add this separate conjecture to the settled-conjecture selection index.
- The owner's second September 27 free-pivot campaign reaches its exact
  goal at proved/agent level.
- The previously established finite-generator exact comparisons and
  classical finite-dimensional-algebra conjecture statuses are unchanged.

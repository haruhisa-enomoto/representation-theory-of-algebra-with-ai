# A connected nonsplit counterexample to the ideq-tilting conjecture

Date: 2026-09-27T11:24:27+09:00
Agent: /root
Status: proved/agent; independently audited by /root/homological_candidates
and /root/fresh_candidates; not owner-checked

## Exact conclusion and source

Over every field k, there is an essentially small, Hom-finite,
idempotent-complete, connected exact category E of global dimension 1
with non-split conflations such that:

- E satisfies condition (c) of Sauter's Conjecture 6.25: for some
  idempotent-complete additive category C there is a triangle equivalence
  D^b(E) -> D^b(mod_infinity-C) restricting to an equivalence from
  Thick_D(P_E^{<infinity}) to K^b(C).
- Its projective subcategory B is 0-tilting, but the canonical derived
  tilting functor D^b(E) -> D^b(mod_infinity-B) is not essentially
  surjective. Thus condition (b) of the conjecture is false.

Here P_E^{<infinity} denotes the objects of finite intrinsic projective
dimension in E. For an additive category A, mod_infinity-A means right
modules admitting a projective resolution with finitely generated terms;
the resolution can be infinite. Modules are contravariant additive
functors to abelian groups, with the k-vector-space structure supplied by
scalar endomorphisms. Write K^b(A) for the perfect subcategory under Yoneda
when A is idempotent complete.

The precise target is the separately labelled Conjecture 6.25 in Julia
Sauter, *Tilting Theory in exact categories*,
[arXiv:2208.06381v1](https://arxiv.org/abs/2208.06381v1),
`source/Sauter-TiltExact.tex`, lines 1762--1769. It assumes the existence
of at least one n-tilting subcategory and asserts equivalence of:

```text
(a) some n-tilting subcategory is ideq;
(b) every m-tilting subcategory is ideq, for every m>=0;
(c) the bounded-derived equivalence and restriction specified above.
```

The word ideq requires the particular derived tilting functor to be a
triangle equivalence (lines 1438--1440). Abstract equivalence to another
functor category does not suffice. Our example refutes (c)=>(b), which
settles the full stated equivalence negatively. No assertion about (a)
is needed for this refutation.

## The ray categories and their tilting set

Let H be the k-linear path category of the ascending ray, and let R be
the descending ray with every path of length two set to zero:

```text
H: 0 -> 1 -> 2 -> 3 -> ... , with no relations;
R: 0 <- 1 <- 2 <- 3 <- ... , with consecutive composites zero.
```

Thus H(i,j)=k for i<=j and zero otherwise, while R(i,j)=k for i=j
or i=j+1 and zero otherwise. Put P_i=H(-,i), Q_i=R(-,i), and denote
the vertex simples by L_i and S_i respectively. Contravariance gives
the exact sequences

```text
0 -> P_(i-1) -> P_i -> L_i -> 0       (i>=1),   P_0=L_0;
0 -> S_(i+1) -> Q_i -> S_i -> 0       (i>=0).                 (1)
```

In particular P_i has finite support {0,...,i}, and Q_i has support
{i,i+1}. All these representables are finite-dimensional.

Applying Hom(-,L_j) to the first sequence gives

```text
Ext_H^p(L_i,L_j)=k for p=0, i=j,
                k for p=1, j=i-1,
                0 otherwise.
```

Use cohomological shifts H^q(Z[r])=H^(q+r)(Z), and put U_i=L_i[-i].
Then Hom(U_i,U_j[m])=Ext_H^(m+i-j)(L_i,L_j). These groups vanish
for m!=0; in degree zero they are k exactly for i=j or i=j+1.
Two nonidentity adjacent morphisms compose to zero, since their composite
lies in Ext_H^2. Consequently the full category on the U_i is R.
Each U_i is compact, by (1), and their thick closure contains all P_i
by induction. The representables compactly generate D(Mod-H), since
Hom(P_i,Z[m])=H^m(Z)(i). Thus the U_i form a compact tilting set.

We will also need a finite factor. Let D be the k-linear path category
on the single arrow a->b, and write V_d=D(-,d), d in {a,b}.
The tensor category H tensor D has objects (i,d) and morphisms
H(i,j) tensor_k D(d,e), with the usual composition. The objects
U_i tensor_k V_d form a compact tilting set in D(Mod-(H tensor D)).
Indeed bounded finitely generated projective representatives of U_i
give, compatibly with composition,

```text
Hom(U_i tensor V_d, U_j tensor V_e[m])
  = Hom(U_i,U_j[m]) tensor_k D(d,e).
```

This follows already on Hom complexes because V_d and V_e are
projective and concentrated in degree zero. It gives all-degree
orthogonality and the degree-zero category R tensor D. Generation
follows by tensoring the finite filtrations of P_i by the L_j with
V_d: all representables P_i tensor V_d are in the thick closure.

Keller's tilting-set derived Morita theorem therefore gives

```text
D(Mod-(R tensor D)) ≃ D(Mod-(H tensor D)),
K^b(addKar(R tensor D)) ≃ K^b(addKar(H tensor D)).            (2)
```

Here addKar means the additive idempotent completion. Completion does
not change module categories, and K^b of an idempotent-complete additive
category is the compact subcategory. The primary theorem is Keller,
*On differential graded categories*,
[arXiv:math/0601185v5](https://arxiv.org/abs/math/0601185v5),
`source/arxiv-source.tex`, lines 1047--1062, `thm:Rickard`.
Compact generation, the endomorphism category, and the all-degree
vanishing hypotheses were verified above. No uniform bound on the
degrees of all U_i is required by that theorem.

## A connected exact category of global dimension one

Let Y=addKar(R), realized as the finitely generated projective right
R-modules, and let E=Mor(Y). An object of E is a morphism f:P->Q
in Y; morphisms in E are commutative squares. Give E the exact
structure of componentwise split short exact sequences.

This is an exact structure: inside the abelian morphism category of
Mod-R, E is extension-closed, because an extension of projectives at
either component splits. Its inherited short exact sequences are
precisely the componentwise split ones. Idempotents split componentwise,
and Hom spaces are subspaces of finite-dimensional sums of Hom spaces
in Y. Thus E is essentially small, Hom-finite, and idempotent complete;
choose a small skeleton when needed.

For P in Y set J(P)=(P --id--> P) and K(P)=(0->P). Both are
projective: maps from them to f identify respectively with maps from
P to the source and target of f. Componentwise split deflations are
surjective on these Hom spaces.

For any f:P->Q there is a conflation

```text
0 -> K(P) -> J(P) direct_sum K(Q) -> (P --f--> Q) -> 0.       (3)
```

The last map has source component id_P and target component (f,id_Q).
The first map has target component p |-> (p,-f(p)). Both component
sequences split. Thus E has enough projectives, its projective category is

```text
B = add{J(P), K(P) : P in Y},
```

and every object has projective dimension at most one. This list contains
all projectives: the deflation (3) splits if its target is projective.

For P!=0 the conflation

```text
0 -> K(P) -> J(P) -> (P->0) -> 0                            (4)
```

does not split. A square from (P->0) to J(P) has zero source component,
so cannot section the displayed deflation. Hence E has a non-split
exact structure and intrinsic global dimension exactly one.

Direct calculation of commutative squares gives

```text
Hom(J(P),J(Q)) = Hom_Y(P,Q),
Hom(K(P),K(Q)) = Hom_Y(P,Q),
Hom(K(P),J(Q)) = Hom_Y(P,Q),
Hom(J(P),K(Q)) = 0.
```

With a corresponding to K and b to J, these identifications respect
composition and give B≃addKar(R tensor D). The graph of nonzero
morphisms between its vertex projectives is connected. Every nonzero
object of E receives a nonzero map from a projective by (3), so E is
connected as well. In particular the non-split exact structure has not
been obtained by adjoining an unrelated direct-product factor.

## Verification of condition (c)

Resolution (3) implies that the canonical functor gives an equivalence

```text
K^b(B) ≃ D^b(E).                                           (5)
```

Full faithfulness follows from projectivity, and essential surjectivity
from the length-one resolutions, or their bounded totalizations for
bounded complexes.

Let C=addKar(H tensor D). For each of H tensor D and R tensor D,
mod_infinity is exactly the abelian category of finite-total-dimensional
right modules. Every representable is finite-dimensional, so a module
with a finitely generated projective epimorphism is finite-dimensional.
Conversely a finite-dimensional module has finite support; bases at its
nonzero vertices give an epimorphism from a finite sum of representables.
The kernel is again finite-dimensional. Repeating gives a resolution
with finitely generated terms. Kernels, cokernels and extensions stay
in this category, which has enough such projectives. Its intrinsic Ext
can therefore be computed by these resolutions.

The simples over H tensor D are L_i tensor l_d, where l_d is the
simple D-module at d. For example this follows by restricting any finite
support to a finite initial segment of the ray: the resulting finite
algebra has semisimple quotient a product of copies of k indexed by
(i,d). Each L_i and l_d has a projective resolution of length at most
one. Tensoring those resolutions and totalizing gives a resolution of
L_i tensor l_d of length at most two by finitely generated projectives.
Every finite-dimensional module has finite length, so the same bound
holds for all of mod_infinity-C. It follows that

```text
D^b(mod_infinity-C) = K^b(C)                                (6)
```

up to the canonical identification. Combining (2), (5) and (6) gives

```text
D^b(E) ≃ K^b(B) ≃ K^b(C) ≃ D^b(mod_infinity-C).              (7)
```

Every object of E has finite projective dimension by (3), so
P_E^{<infinity}=E and Thick_D(P_E^{<infinity})=D^b(E).
By (6) its image under (7) is exactly K^b(C). This verifies every
clause of condition (c), with the allowed alternative category S=C.

## Failure of condition (b)

The projective subcategory B is 0-tilting in Sauter's definition:
B is self-orthogonal, B^perp=E has enough projectives exactly B,
and Cores_0(E)=E. These are (T1), (T2) and the n=0 condition in
source lines 892--904.

Its tilting functor is restricted Yoneda. Using (5), the induced derived
functor identifies with the usual fully faithful perfect inclusion

```text
K^b(B) -> D^b(mod_infinity-B).                              (8)
```

We exhibit an object outside its image. Fix V=V_a=D(-,a), so
End_D(V)=k, and put M_j=S_j tensor V. These modules are finite-dimensional
and belong to mod_infinity-(R tensor D), hence to mod_infinity-B.
Tensoring the second family of sequences in (1) with V gives an exact
projective resolution

```text
... -> Q_2 tensor V -> Q_1 tensor V -> Q_0 tensor V
    -> M_0 -> 0.                                           (9)
```

Its terms are representable projectives over R tensor D. Moreover

```text
Hom(Q_i tensor V, M_j)
  = Hom_R(Q_i,S_j) tensor End_D(V)
  = k if i=j, and 0 otherwise.
```

Applying Hom(-,M_j) to (9) leaves exactly one nonzero vector space,
in degree j. Thus

```text
Ext_B^j(M_0,M_j)=k for every j>=0.                           (10)
```

This proves M_0 nonperfect in the intrinsic bounded derived category
of mod_infinity-B. A fixed bounded projective complex has zero Hom
to all degree-zero modules shifted by sufficiently large positive
integers, uniformly in the module; (10) rules out such a representative.
Consequently (8) is not essentially surjective. B is a 0-tilting
subcategory which is not ideq, so condition (b) fails. Together with
(7), this refutes Conjecture 6.25 over every field.

## Scope, eligibility and independent audit

The construction strengthens the split-exact version E=Y by replacing
it with a connected morphism category whose exact structure is non-split.
It uses the same ray tilting set as the preceding
[Rickard-Lemma counterexample](2026-09-27-111230-connected-counterexample-to-rickard-lemma.md),
but verifies a different conjecture, including its tilting and exact-category
hypotheses. The proof does not invoke either refuted conjecture as a theorem.
The categories have infinitely many indecomposable projectives; this is
a result in the conjecture's printed general exact-category scope, with
no claimed counterexample for individual finite-dimensional algebras.

Sauter's enough-projectives Theorem 6.14, `ideqWep` at lines 1575--1582,
proves the equivalence of the present (a) and (b), together with a
condition using the actual projective category of E. It does not assert
the present condition (c) with arbitrary S. Therefore our example is
consistent with that established theorem. The negative conclusion uses
only the explicit verification (c) true, (b) false.

Fresh searches of the settled index and relevant ledgers, claim catalogs
and notes for Sauter, 6.25, ideq and the distinctive statement found no
prior closure or exclusion of this target. The preceding same-day
[source and citation audit](2026-09-27-110205-connected-counterexample-to-strong-rickard.md#source-comparison-and-eligibility-audit)
remains current: Semantic Scholar and OpenAlex both completed, with five
deduplicated citing works screened in their available latest sources.
No settlement of this conjecture was located. The exact published Grevstad
artifact was inaccessible, although its latest arXiv version was checked.
Focused searches for this new target located the original source and the
author's [later chapter](https://www.math.uni-bielefeld.de/~jsauter/Ch7-TiltingTheoryExactCats.pdf),
which repeats the assertion as Conjecture 7.25. This is not a certification
of publication novelty.

/root/paper_candidates proposed the split example and the non-split
morphism-category strengthening and supplied the complete proof. The
underlying ray tilting set was developed with /root in the preceding
campaign. /root/homological_candidates and /root/fresh_candidates
independently checked the projective-arrow orientation, componentwise
split resolution, tensor tilting set, compact generation, finite-module
identification, infinite Ext witness and exact source formulation.
The lead audited these arguments and integrated the proof. The audits
found no unresolved mathematical gap. Evidence remains proved/agent,
not owner-checked.

This is a symbolic all-degree proof. No computation or data file is a
load-bearing dependency.

## Canonical implications

- Claim 186 records the refutation of Sauter's Conjecture 6.25.
- The settled-conjecture index excludes this exact target from reselection.
- The third September 27 campaign reaches its exact goal at proved/agent
  level. Classical finite-dimensional-algebra conjectures retain their
  separately recorded status.

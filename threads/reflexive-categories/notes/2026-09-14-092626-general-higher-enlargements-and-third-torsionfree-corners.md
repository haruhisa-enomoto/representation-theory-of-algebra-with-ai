# General higher common enlargements and third-torsionfree corners

Date: 2026-09-14T09:26:26+09:00
Agent: /root
Status: proved/agent

## Scope and conventions

The owner rejects restriction to abelian T₃ categories and authorizes the
general minimum problem. This note proves common finite enlargements for
all the higher completions and an exact homological test for a natural
T₃ corner equivalence. It does not prove existence of a least algebra
representative in general, and supplies no counterexample to that existence.

Algebras and modules are finite-dimensional over any field k; modules
are right modules unless a side is specified. Endomorphism rings multiply
by composition. Equivalences are k-linear and additive. No abelianness,
extension-closure, Auslander condition, or finite additive type is assumed.
For p,q≥0 write

Ψ_{p,q}(A)={X∈ref A : Ext_A^i(X,A)=0 for 1≤i≤p,
                         Ext_{Aᵒᵖ}^j(X*,A)=0 for 1≤j≤q}.

Thus Tₙ(A)=Ψ_{0,n−2}(A) for n≥2. The higher completion and Ext
comparison are proved in the
[higher-completion note](2026-09-14-081316-higher-reflexive-completions-and-finite-maxima.md).

## Common enlargements preserve the higher category

**Theorem 1.** Suppose F:Ψ_{p,q}(A)≃Ψ_{p,q}(B). Choose
X∈Ψ_{p,q}(A) with F(X)≅B, and put Y=F(A). Then

Γ=End_A(A⊕X)≅End_B(Y⊕B),                                  (1)

and the natural Hom functors induce equivalences

Ψ_{p,q}(A)≃Ψ_{p,q}(Γ)≃Ψ_{p,q}(B).                         (2)

In particular any two Tₙ-equivalent algebras have a common finite
Tₙ-preserving enlargement, even when their common category has infinitely
many indecomposables.

**Proof.** Full faithfulness of F gives (1). The unrestricted reflexive
enlargement theorem gives functors

H_A:ref A≃ref Γ,    H_B:ref B≃ref Γ.

On Ψ_{p,q}(A), the Hom identifications from F give H_A≅H_B F.
Let e and f denote the projections of A⊕X onto its two displayed
summands. Under (1), these also correspond to Y and B, respectively.
We have e+f=1; repetitions among isomorphic summands cause no problem.

The category add(A⊕X) lies in Ψ_{p,q}(A). The Ext comparison lemma
therefore identifies Ext over Γ to each right or left projective
corresponding to A with the relevant Ext over A, through degrees p
on the right and q on the left. Similarly add(Y⊕B)⊆Ψ_{p,q}(B)
gives the comparisons to the projectives corresponding to B.

For Z∈Ψ_{p,q}(A), both sets of Ext groups vanish: use Z over A and
FZ over B. The target projectives corresponding to e and f together
generate all projectives over Γ, on both sides. Thus H_A Z belongs
to Ψ_{p,q}(Γ).

Conversely, if W∈Ψ_{p,q}(Γ), reflexive enlargement writes W≅H_A Z
for Z∈ref A. The comparisons to the projectives corresponding to A
give all required Ext vanishings for Z. Hence Z∈Ψ_{p,q}(A). This
proves (2). ∎

The common enlargement preserves the category because both summands
come from representatives of the same completed category. Arbitrary
enlargement by an object of Tₙ(A) still need not preserve Tₙ(A).
The theorem supplies a two-step operational characterization if the
operations are finite enlargements that actually preserve Ψ_{p,q};
it does not remove the need for a preservation test.

## A general natural-corner criterion for T₃

Fix a basic algebra Γ, primitive orthogonal idempotents e₁,...,eᵣ,
and corresponding right and left simples S_i and L_i. Put

K(Γ)={i : Ext^d_Γ(S_i,Γ)≠0 or Ext^d_{Γᵒᵖ}(L_i,Γ)≠0
                         for some d∈{0,1}}.

For a vertex set T write e=e_T and B=eΓe. Define a directed graph on
the vertices by putting an arrow

j→i  if Ext²_{Γᵒᵖ}(L_i,Γe_j)≠0.                          (3)

A set is closed in this graph if it contains every endpoint reachable
from its vertices. Loops impose no extra requirement. Also define the
finite family of nonempty vertex sets

W(Γ)={supp Ext¹_{Γᵒᵖ}(U,Γ) : U∈ref(Γᵒᵖ),
                                  Ext¹_{Γᵒᵖ}(U,Γ)≠0}.    (4)

Here Ext¹_{Γᵒᵖ}(U,Γ) is a right Γ-module and supp W={j:We_j≠0}.
Although (4) ranges over possibly infinitely many modules, its distinct
supports form a finite family. This observation alone is not an effective
algorithm for computing that family.

**Theorem 2.** Restriction (−)e gives an equivalence
T₃(Γ)≃T₃(B) if and only if:

1. K(Γ)⊆T;
2. T is closed in the graph (3);
3. T meets every set in W(Γ).

For sets satisfying condition 1, condition 2 alone is equivalent to
restriction sending every object of T₃(Γ) into T₃(B). Under conditions
1 and 2, condition 3 is exactly what excludes additional objects.
Every group in these tests is computed over Γ, not over its corner B.

### The degree-two calculation

Condition 1 is the already established natural reflexive corner criterion.
Assume it for now. On left modules let

K_e(U)=eU,     H(V)=Hom_{Bᵒᵖ}(eΓ,V).

Then K_e is exact, H is its fully faithful right adjoint, and
H(B)≅Γe. Let N=Γe and take an injective envelope

0→N→I→C→0.

For every module Q supported outside T, Hom(Q,N)=Ext¹(Q,N)=0,
since N is a summand of the left regular Γ-module and condition 1
holds. Thus the socle of I is supported in T. Each indecomposable
summand of I is consequently a retained injective; its restriction
is injective over B and its adjunction unit is an isomorphism.

Moreover Hom(Q,C)=0, by the long exact sequence. Applying K_e and
then H gives

0→N→I→H(eC)→R¹H(B)→0.

The map C→H(eC) is the adjunction unit and is injective. Hence

R¹H(B)=0
  ⇔ C→H(eC) is an isomorphism
  ⇔ Ext¹_{Γᵒᵖ}(Q,C)=0 for all Q supported outside T
  ⇔ Ext²_{Γᵒᵖ}(Q,N)=0 for all such Q.                    (5)

The middle equivalence uses the
[localization lemma](2026-09-13-174422-minimal-reflexive-representative.md#one-sided-localization-lemma).
Composition series reduce the last condition to the omitted simples.
Since N=⊕_{j∈T}Γe_j, this is exactly condition 2. Finally

R¹H(B)=Ext¹_{Bᵒᵖ}(eΓ,B).                                (6)

The dual of the reflexive right B-module Γe is eΓ. Thus (6) vanishes
exactly when Γe∈T₃(B).

### Ext comparison and detection of extra objects

Under conditions 1 and 2, (5)–(6) give, for every left Γ-module U,

Ext¹_{Γᵒᵖ}(U,Γe)≅Ext¹_{Bᵒᵖ}(eU,B).                    (7)

For example, apply Hom into an injective resolution of B and then H.
The terms remain injective because K_e is exact; R¹H(B)=0 makes
the initial segment an injective resolution of H(B)=Γe through the
degree required for (7). Adjunction identifies the Hom complexes.
Equivalently, apply the Ext comparison lemma to the projectives over Γ,
whose restrictions have Ext¹ into B equal to zero by (6).

If Z∈ref Γ, natural reflexive corner equivalence identifies
(Ze)*_B≅eZ*. Therefore (7) gives

Ze∈T₃(B)
  ⇔ Ext¹_{Γᵒᵖ}(Z*,Γe)=0
  ⇔ Ext¹_{Γᵒᵖ}(Z*,Γ)e=0.                                (8)

In contrast, Z∈T₃(Γ) means Ext¹_{Γᵒᵖ}(Z*,Γ)=0. Duality is
essentially surjective onto ref(Γᵒᵖ), so equality of these two
conditions for every Z is exactly condition 3. It also follows from
(8) that condition 2 ensures all existing objects are retained.

For necessity, a natural T₃ corner equivalence takes Γ to Γe∈ref B
and identifies Γ with End_B(Γe). The reflexive enlargement criterion
therefore gives condition 1. Since Γ is projective, Γe∈T₃(B), so
(5)–(6) imply condition 2. Formula (8) then proves necessity of
condition 3. This completes the proof of Theorem 2. ∎

## Consequences for the intersection problem

The sets containing K(Γ) and closed under (3) form a finite distributive
lattice: both unions and intersections are again such sets. Among these,
the sets passing the T₃ test are exactly those meeting every member of
W(Γ). In particular passing sets are closed under unions. Their
intersection can fail only at this final support-detection condition.

This replaces the earlier partial intersection argument by a finite
simple-Ext test for the entire object-retention requirement. It does not
show that the support-detection requirement survives intersections.

There is an explicit description of the vertices forced into every
passing set. For a vertex v, let Pred(v) be the vertices from which v
is reachable in (3), including v itself. Define

F(Γ)={v : K(Γ)∩Pred(v)≠∅,
             or W⊆Pred(v) for some W∈W(Γ)}.               (9)

**Corollary 3.** F(Γ) is the intersection of all natural passing corner
sets. Such sets have a least member exactly when F(Γ) meets every
W∈W(Γ); in that case the least member is F(Γ).

**Proof.** The largest graph-closed set avoiding v is
V\Pred(v), where V is the full vertex set. If this set either misses
K(Γ) or fails to meet some W, no smaller set avoiding v can pass.
Otherwise it passes by Theorem 2. This proves (9). The set F(Γ)
contains K(Γ) and is graph-closed: if v reaches w, then
Pred(v)⊆Pred(w). Theorem 2 proves the last assertion. ∎

When ref Γ has finite additive type, (4) can be calculated from its
indecomposables; sums do not change the test. It is enough to keep the
inclusion-minimal nonempty supports. Thus the theorem gives a finite
procedure using module operations over Γ and a directed graph, with
no computations over the different corner algebras. In general the
effective determination of (4) remains a separate difficulty.

For orientation, the seven-dimensional algebra in the
[degree-truncation note](2026-09-13-181451-degree-truncations-and-cover-minima.md#degree-2-does-not-give-3-torsionfree-equivalence)
has K(Γ)={1,2}. Omitting vertex 3 passes the degree-two condition,
but the displayed reflexive left module L₁ has
Ext¹_{Γᵒᵖ}(L₁,Γ)≅S₃. Its support {3} violates condition 3.
The present criterion detects exactly why that corner introduces an
additional T₃ object.

## What is still needed for a minimum theorem or counterexample

The common enlargement theorem reduces comparison of any two algebra
representatives to natural corners in a single finite algebra. No
assumption that the completed category itself has finite additive type
is needed for this pairwise reduction.

The universal assertion that F(Γ) meets every member of W(Γ) is not
proved here. Nor has an algebra violating it been exhibited. Theorems 2
and 3 isolate this remaining issue as a restriction on the possible
Ext¹-support families relative to the simple-Ext² graph.

If F(Γ) passes for every finite-dimensional Γ, this would prove a
unique least basic algebra in every T₃-equivalence class, including
infinite additive type. Indeed, choose a representative A with the
smallest number of simples and compare it with any B using Theorem 1.
Take the basic algebra of the common enlargement and the induced basic
A and B corner sets. In this Γ, the least passing set is contained in both
the A and B corner sets. Its corner D is T₃-equivalent to A and
has no more simples; minimality forces its inclusion in the basic A
corner to be equality. Hence A is a passing corner of B, up to Morita
equivalence. Applying this to two smallest representatives proves their
basic algebras isomorphic. The intermediate restriction functors preserve
T₃ because their composites with the equivalences from Γ do.

There is a further distinction if such a violation is eventually found.
Failure of a least naturally embedded corner does not by itself prove
nonexistence of a least unpointed Morita class. Distinct inclusion-minimal
passing sets can have isomorphic corner algebras, and equivalences may
move the associated objects. An unpointed counterexample must also rule
out those identifications and any abstract common smaller representative.

Every nonempty equivalence class of finite-dimensional algebras has
representatives with the smallest number of simples, just by the
well-ordering of the positive integers. This needs no finiteness of T₃.
The unresolved minimum question concerns a unique least representative,
not the existence of an algebra attaining that integer minimum.

## Canonical implications

Common finite preserving enlargements are now proved for all Ψ_{p,q},
including every Tₙ. For T₃, natural corner preservation has the exact
three-part test in Theorem 2; the object-retention part is a finite
simple-Ext² closure condition. The support-detection step, and hence the
general minimum question, remains open. The abelian case is not the
scope of this attack. No claim of a counterexample or general uniqueness
is made.

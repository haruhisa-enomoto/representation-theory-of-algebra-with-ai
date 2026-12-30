# Persistent Hom relations on kernels of relative approximations

Date: 2026-12-16T10:11:42+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let (C,V) be a complete hereditary pair over an Artin algebra A with
basic core T. Write l for length over the Artin base and D for Artin duality. Put

    h = (|T|−s(A))/2.

Let H in C be any finite module with A in add H. Let D_H consist of
the kernels of right add H-approximations H₀→Y of objects Y of C.
We allow redundant summands. Equivalently X in C belongs to D_H if
both of the following hold.

* Every map X→T factors through add H.
* Any nonzero element of Ext¹_A(H,X) stays nonzero after pushout
  along some map X→H.

We show that if h>0, then the Hom matrices on D_H have the following
property. Prescribe finitely many ambient modules to test and finitely
many indecomposables to avoid. There is a finite set B₀ of allowed
indecomposables of D_H such that **every** finite set B of allowed
indecomposables of D_H containing B₀ has a rational space of rows c
of dimension at least h satisfying

    Σ_{X in B} c_X [X] = 0 in ℚ ⊗ K₀(C),
    u_c(Y) := Σ_{X in B} c_X l Hom_A(X,Y) = 0

for every Y in B and every prescribed test. In particular a cofinal
family of nonsingular finite Hom matrices within this class, even
after deleting a prescribed finite set, proves |T|≤s(A).

Two consequences when h>0 use the sum G of the minimal special C-precovers
of the simples.

1. In [the matrix image restriction](2026-12-16-093323-syzygy-images-in-the-radical-of-the-core.md)
   enlarge the source to the nonprojective part of Ω(G⊕T). Then
   infinitely many indecomposable images can be required to be first
   syzygies of objects of C and the matrix target can be A. In
   particular they embed into sums of rad A. There is a version
   for every H, with images taken after applying Hom(H,−).
2. For H=A⊕G, there must be infinitely many indecomposables X outside
   add H with all of Ext¹(G,X) detected by maps X→H in the second
   test above. Even the composites ΩG→X→H in the infinite radical
   of C suffice for this detection outside a fixed finite set. Thus
   it suffices for |T|≤s(A) that every map in rad_C^∞(ΩG,H) extend
   over the projective cover of G.

## Relative injective tests

Call a short exact sequence in C proper here if Hom_A(H,−) preserves
its exactness. Choose a projective presentation P₁→P₀→H and put
M=ker(νP₁→νP₀), where ν denotes the Nakayama functor. Use a special
precover C(M)→M and let

    I = T ⊕ C(M).

A short exact sequence X→Y→Z in C is proper exactly when every map X→I
extends to Y. In fact properness is injectivity of
Ext¹(H,X)→Ext¹(H,Y). Its dual is the surjectivity of maps into M
modulo those through injectives, by

    D Ext¹_A(H,X) ≅ Hom_A(X,M) / [inj A](X,M).

This is the dual of the elementary computation at the end of
[the relative extension test](2026-12-16-065356-extensions-and-support-of-hom-relations.md).
Maps through injectives already extend. Lifting maps to the special
precover is possible from every C-object. If a composite to M extends,
lift that extension on Y, then correct its restriction on X by a map
to the kernel of the precover. This correction extends over Y by
orthogonality to Z. Maps to T extend in every such sequence.

Every X in C has a proper embedding into a sum of I with cokernel
in C. Combine a relative injective embedding into add T with maps
generating Hom(X,I). The cokernel is in C by extension closure, and
the extension criterion gives properness. It follows that

    D_H = { X in C : Hom(X,I) = [add H](X,I) }.                 (1)

Indeed the sequence defining a kernel in D_H is proper. Conversely,
factor the indicated embedding through some H₀ in add H. On adding
a left add H-approximation of X to the first map we obtain an
embedding X→H₁ extending all maps to I and H, with H₁ in add H.
Its cokernel belongs to C. For example, append
the embedding into the sum of I as an extra component. The new
cokernel is an extension of the former I-cokernel by H₁, and also
the direct sum of the cokernel in question with that sum of I by
factorization. Thus X→H₁ is proper and its cokernel map is a right
add H-approximation.

For such a kernel the two tests in the statement follow from the
embedding into add H. Conversely take a left add H-approximation
X→H₁. The first test makes the relative injective embedding into
add T factor through it, so it is monic with cokernel in C by the
same argument. The second test makes it proper. This proves the
equivalence and also shows D_H is summand closed.

## Elimination on finite sets

Fix a right add H-approximation p:H₀→I and denote its kernel by K.
For X in C use the contravariant functor

    W(X) = Hom(X,I) / [add H](X,I).

Thus W(K)=0 and W is a subfunctor of Ext¹(−,K) by the connecting
map of p. The latter inclusion uses the approximation property.

Begin as in [the relative extension test](2026-12-16-065356-extensions-and-support-of-hom-relations.md),
using all of C. Include the indecomposable summands of T and K,
the special precovers of the prescribed tests and the finitely many
tests needed to exclude the avoided vertices. For any finite enlargement
impose the class equation and vanishing of u_c on that whole list.
These equations imply the prescribed vanishings and exclusions, and
leave dimension at least h by the starting-list argument there.

We give the modification of the elimination argument that applies to
W. Keep active the vertices with W nonzero. At each stage take a
vertex X whose W(X) has a nonzero submodule S_X annihilated by pullback
along every radical map into X from the active vertices. Use the full common
kernel for S_X. This is possible by nilpotence of the radical of the
endomorphism ring of the active sum. Represent generators of S_X by
a map f:X→I^a. Take the pullback E of p^a along f, with kernel
sequence

    0 → K^a → E → X → 0.

We claim

    W(E) ≅ W(X)/S_X.                                          (2)

Indeed any map E→I restricts on K^a to a map extending to H₀^a
by properness of the sequence for p. Subtract this extension along
E→H₀^a. The remainder descends to X, proving surjectivity on W.
All components of f die on E. In the other direction all radical maps
used in defining S_X lift to E, so the kernel on W lies in S_X.
This proves (2).

Add the summands of E to the list, activate those with W nonzero
and remove X from activity. As in the cited argument, all the
chosen lifts of radical maps jointly separate W(E) by (2), also
after projection to each summand. Every new active summand has
strictly smaller W-length than X. Consequently all maps from new
active summands to X pull its chosen extension back to zero.
For a previously removed vertex, compose such maps with the
projected lifts and use the same joint separation and induction.
Hence no removed vertex returns. This is a finite process by the
strict length decrease and finite branching.

Eliminating row coefficients in removal order now gives zero at
each removed X. Indeed applying Hom to its kernel sequence gives

    u_c(E) = a u_c(K) + u_c(X) − c_X l(End(X)/rad End(X)),

since the extension is killed on all remaining sources and on
radical endomorphisms of X, and survives on units. These identities
still hold after adjoining **any** further finite list in D_H because
W vanishes there. Take B₀ to be the allowed D_H-vertices of the
finished list. For each B as in the statement adjoin it, then discard
the zero row coordinates. This proves the assertion.

## Generators for the same kernels

Put Γ=End_A(H)^op and write F=Hom_A(H,−). We first give details
on the use of approximations over Γ. We can assume A is a direct
summand of H by adding A, which changes Γ only up to Morita
equivalence. Restriction to the idempotent for this summand is an
exact functor R with RF equal to the identity up to natural isomorphism.
Its right adjoint is F by the tensor–Hom adjunction. In particular F
is fully faithful.

The image F C is resolving. It contains the projectives and is summand
closed. For a short exact sequence of Γ-modules with ends in F C
apply FR and compare by the unit. The bottom sequence is left exact
and the comparison is an isomorphism on both ends, hence also in
the middle. Extension closure of C now applies. For an epimorphism
in F C apply R and use preservation of kernels by F. The inherited
short exact sequences correspond precisely to the proper ones.

Here F C is also contravariantly finite. To see this directly, fix
a Γ-module N and consider Hom_Γ(F(−),N) on mod A. Use the start of an
injective resolution of N to express this functor as the kernel of
a map between functors D Hom_A(Hᵢ,−) with Hᵢ in add H. Each of these
has a presentation by representables, by dualizing Hom on a projective
presentation of Hᵢ. Such a kernel is generated by a representable.
Indeed for a map of functors with presentations lift the map on the
degree-zero representables to a map a of their representing objects
using Yoneda. If b is the relation map in the target presentation,
the representable of ker(a,−b) surjects onto the functor kernel.
Precompose this generating map with a C-precover of the representing
object. Yoneda on C yields the required F C-approximation of N.
Thus the usual complete pair for F C is available. Its injectives
up to additive closure are F I by the proper embedding argument.

For each simple Γ-module take a minimal special precover in F C.
Write their sum as F Q₀, put Q=Q₀⊕I, and choose an exact sequence

    0 → M → H₂ → Q → 0

corresponding to the projective cover of F Q, so H₂ is in add H
and the sequence is proper. Let L be M with all add H summands
removed. Apply [claim 79](2026-12-16-065356-extensions-and-support-of-hom-relations.md)
in the original C with target M and pullback class add(H⊕M).
For h>0 this gives infinitely many indecomposable X outside add H
passing its test. The rows in that claim can also be taken on these
objects.

For such X any f:X→Q factors through add H if f a does so for each
a:M→X. Indeed the pullback of the cover sequence along f is killed
on pulling back from H and M, so splits by the test. For maps to I
the condition on a is automatic since M is in D_H. Consequently
X is in D_H too. For maps to Q₀ the same detection holds after
applying F, with factorization through projectives. By the argument
of [claim 80](2026-12-16-093323-syzygy-images-in-the-radical-of-the-core.md)
this implies F X is generated by F L. Explicitly, any simple quotient
killing the images of F L would lift to F Q₀. On F L this lift factors
through the kernel of the special precover of that simple, hence
through a projective since F L is a first syzygy in F C. Detection
makes the simple quotient factor through a projective, impossible
for the indecomposable nonprojective F X.

Thus F X is the image of a matrix from F L to Γ, by generation
and the inclusion of X into H₁ with H₁ in add H. Its entries can
be taken in the infinite radical of F C after discarding finitely
many X. Indeed the maps L→X are in any prescribed finite radical
power outside a finite set, by the left almost split argument in
claim 80. Use stabilization on (L,H) and full faithfulness. Moreover
F X embeds in a sum of radicals of projectives, since each component
to an indecomposable projective misses its top. Taking H=A gives
the first application, using I=T with the minimal presentation of A.
For the same X one can compose the surjection from copies of L with
a relative injective embedding into sums of T to get the other
matrix target as well.

## The extension classes seen in the infinite radical

Now take H=A⊕G. For every X supplied above, every nonzero class of
Ext¹(G,X) is detected by pushout to H by the second test for D_H.
Represent the class by a map ΩG→X using the projective cover of G.
The pushed-out class is represented by its composite ΩG→X→H.
Outside a fixed finite set these composites belong to rad_C^∞(ΩG,H)
by the same stabilization argument. If every map in this last
space extends over the projective cover, the detection statement
gives Ext¹(G,X)=0. This forces X in V by the filtration generator
property of G, leaving only the finitely many core summands.

## Canonical implications

The obstruction can be sought inside a subcategory of kernels for
an arbitrary finite choice of H, and their Hom matrices remain
singular under all sufficiently large finite enlargements inside
that subcategory. Neither finiteness nor a cofinal nonsingularity
result for those matrices is established in general.

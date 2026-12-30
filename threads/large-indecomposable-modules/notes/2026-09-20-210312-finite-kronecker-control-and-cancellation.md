# From finite Kronecker control to the full large embedding

Date: 2026-09-20T21:03:12+09:00
Agent: GPT-6
Status: proved/agent; checked by the developing agent, without independent audit or owner checking.

Let K be the Kronecker algebra over any field k, and let A be finite-dimensional.
Let D be the full subcategory of T=(V,W;a,b) with zero joint kernel, and let
C consist of those with a(V)+b(V)=W. Put S_-=(0,k). All modules are left
modules, and direct sums are algebraic. Let D_fin,C_fin be their finite parts.
Exactness means exactness for sequences whose three terms belong to D.
A representation embedding preserves indecomposable objects and reflects
isomorphism classes; it is not required to be full.
Suppose F_fin:D_fin→mod A is a faithful exact k-linear representation
embedding. Suppose on C_fin the induced Hom maps have k-linear retractions
ρ compatible with composition and identities, and the kernel ideal has
I^n=0 for one fixed n. Then its filtered-colimit extension F:D→Mod A is a
faithful exact representation embedding, preserves sums, filtered colimits and every infinite
dimension, and has the same split Hom retractions and exponent n on C.

## Extension

Every D object is a filtered union of finite D submodules, and C objects
have a cofinal system of finite C submodules (V0,aV0+bV0). Finite K-modules
are finitely presented; hence D=Ind(D_fin), C=Ind(C_fin) in the ambient
module category. The extension F commutes with filtered colimits. Finite
additivity then gives arbitrary sums.

For a short exact sequence in D, take a finite submodule of its middle
term, its intersection with the kernel, and its image in the quotient.
All are in D_fin. Applying F_fin and taking filtered colimits proves
exactness. For faithfulness, suppose F(f)=0. Restrict f to a finite U and
factor its image through a finite V in the target. Since F_fin(U) is finitely
presented, the resulting zero map into colim F_fin(V) is zero at a later
finite stage. Faithfulness of F_fin then forces f|U=0. Thus f=0.

This uses colimits, not injectivity of F_fin on all submodule inclusions.
Exactness on the inherited exact category D does not imply the latter.

For X=colim U and Y=colim V in C, the finite presentation of both U and
F_fin(U) identifies their Hom spaces with lim_U colim_V of the corresponding
finite Hom spaces. The compatible ρ therefore extend, split by F. One can
check composition by factoring successive restrictions through finite stages.
If f is in the extended kernel, a representative φ:F_fin(U)→F_fin(V)
has ρ(φ)=0: its image in Y is zero and V→Y is a monomorphism.
Any n composable kernel maps vanish after restriction to a finite stage,
using successive finite factorizations and I^n=0. Hence the same exponent
holds on C. Idempotents and inverse maps give indecomposability and
isomorphism reflection on C.

## Fixed finite summands

Let P be any nonzero finite-dimensional A-module, with (rad End(P))^ell=0
for an integer ell≥1, and
let U_P be the full class of modules having no indecomposable direct summand
isomorphic to an indecomposable summand of P. The ideal on U_P consisting
of maps factoring through Add(P) has power ell+1 zero. Add(P) means direct
summands of arbitrary sums of copies of P.

Indeed every P→X→P, X∈U_P, is in rad End(P). Decompose P into finitely
many indecomposables. A nonradical matrix entry would be an isomorphism
between isomorphic summands, splitting such a summand off X. Maps between
arbitrary sums of P are column finite because P is finitely generated.
A product of ell+1 factorizations has ell middle matrices of radical
entries, so is zero. This proof includes sums of factorizations, since
finitely many factor modules can be combined into one sum of P.

The bound is sharp: A=k[t]/(t^(ell+1)), P=A/(t^ell), X=A. X has no P
summand. The ideal of endomorphisms of X factoring through Add(P) is tA:
every such map has image in ann_X(t^ell)=tA, and multiplication by t factors
through P. Its ell-th power is nonzero, whereas its (ell+1)-st power is zero.

## Cancellation and dimension

Put P=F_fin(S_-). Finite embedding makes P nonzero indecomposable. For
T0∈C, F(T0)=colim F_fin(U0) has no P summand: any split inclusion of the
finitely presented P factors through a finite stage and would split P off
F_fin(U0), contradicting finite Krull–Schmidt and the finite embedding.

Every T∈D splits T0⊕S_-^(I) with T0∈C. Given an isomorphism
X⊕P^(I)→Y⊕P^(J), X=F(T0),Y=F(U0), and its inverse, write the blocks
[a b;c d] and [a' b';c' d']. Then a'a=1-b'c and aa'=1-bc'. The fixed-summand
lemma makes the corrections nilpotent, hence a is invertible. Zero cases
are included: an identity in a nilpotent ideal forces the module to be zero.
Reflection on C recovers T0≅U0. Schur elimination gives P^(I)≅P^(J),
and positive finite dim P gives |I|=|J|. This proves reflection on all D;
indecomposables in D are already covered by C and S_-.

Finally kK and all submodules of sums of kK belong to D. A free presentation
in D gives dim F(T)≤d dim T, d=dim F_fin(kK). Faithfulness gives
W=Hom_K(S_-,T)↪Hom_A(P,F(T)), hence dim W≤(dim P)dim F(T). Joint
injectivity gives dim V≤2 dim W. Thus dim T=dim W for infinite T and the
two inequalities give dim F(T)=dim T.

## Tests to keep explicit

The Hom retractions are required only on C_fin; C is not submodule-closed
but the displayed cofinal systems suffice. Factorizations through finite
stages need not be unique, but two representatives agree at a later stage;
ρ and the monomorphisms of the source system give independence. Neither
F_fin(inclusions) nor the structure maps F_fin(U)→F(X) need be monic.
No infinite Krull–Schmidt theorem, locality of End(T0), or tensor-flatness
claim is used. The finite P is finitely presented over finite-dimensional A.

## Relation to the full proof and earlier control

The [short full proof](2026-09-20-210312-large-embedding-by-finite-control-and-one-relator-covers.md) verifies these finite hypotheses
for the selected Bongartz constructions, over algebraically closed fields,
using either a covering calculation or the finite socle quotient. The
abstract statement here is over any field. It does not infer uniform Hom
control from the bare finite representation-embedding property.

The [earlier transfer note](2026-09-20-194020-finite-nilpotent-control-extends-to-arbitrary-modules.md)
treats functors on an entire finite module category, with Hom control on
that entire category. Here the source is D, control is needed only on C,
and the target colimit maps need not be monomorphisms. The fixed-finite-summand
argument permits cancellation of arbitrary simple multiplicities without
an infinite Krull–Schmidt theorem. The
[assessment](2026-09-20-210312-embedding-simplification-results-and-alternatives.md) supplies a concrete example of the
non-monic transition maps and records the alternative finite winding proof.

## Canonical implications

Claim 13 records the independently reusable fixed-finite-summand ideal and
its sharp exponent over any field. Claim 14 records the extension criterion
on D under uniform finite Hom control on C. They give new proofs and a
reusable mechanism; no universal extension assertion for arbitrary finite
representation embeddings or independent audit is claimed.

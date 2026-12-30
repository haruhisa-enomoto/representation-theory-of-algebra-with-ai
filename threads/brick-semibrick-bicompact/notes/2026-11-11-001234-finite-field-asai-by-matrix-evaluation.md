# Asai over fields algebraic over finite fields

Date: 2026-11-11T00:12:34+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

## Statement and provenance

Every bicompact torsion class over a finite-dimensional algebra over a
field algebraic over a finite field is functorially finite. More generally,
this holds for every finite-dimensional K-algebra of the form
K tensor_k A_0, where k is algebraic over a finite field and A_0 is
finite-dimensional over k. No restriction is imposed on the number of
simples or on the representation type.

The input is Claude Fable 5.2's
[open-morphism and dependency argument](2026-11-11-000112-open-mono-epi-loci-and-acyclic-dependency.md),
Sections 1 and 2. Its proof of isomorphism from a monomorphism and an
epimorphism used an infinite field. The matrix evaluation below removes
that hypothesis, so dependency graphs are acyclic over every field.
Bounded relative simples then finish the finite-field case. The algebraic
descent and fixed-algebra scalar-extension steps give the stated scope.
The earlier argument is used at its recorded proved/agent level; this
note is new proof development, not an independent audit of that argument.

Write H = F[1] * T for the HRS heart of a bicompact torsion pair (T,F)
in finite-dimensional left A-modules. It differs by a shift from the
catalog's convention. By Claim 74, H is Hom-finite, has finitely many
simple objects, and every nonzero object has a simple subobject and a
simple quotient.

## A categorical lemma over every field

Let C be a k-linear Hom-finite abelian category with finitely many simple
objects up to isomorphism, such that every nonzero object has a simple
subobject and a simple quotient. If C has both a monomorphism f:X -> Y
and an epimorphism g:X -> Y, then X and Y are isomorphic.

For a simple object S, a map h:X -> Y is monic precisely when all maps
Hom(S,h) are injective. It is epic precisely when all maps Hom(h,S) are
injective. This follows by detecting a nonzero kernel with a simple
subobject and a nonzero cokernel with a simple quotient.

Consider h(t)=f+t g. In the matrix of Hom(S,h(t)), choose a full-column
minor p_S(t) that is nonzero at t=0; it exists because f is monic.
For Hom(h(t),S), choose a full-column minor q_S(t) whose leading
coefficient is a nonzero full-column minor for Hom(g,S); it exists
because g is epic. A map from a zero-dimensional domain contributes the
minor 1. There are finitely many S, so

    P(t) = product_S p_S(t) q_S(t)

is a nonzero polynomial. There is a finite extension L/k and alpha in L
with P(alpha) != 0. For infinite k, one can take L=k. For finite k,
choose a finite extension with more elements than deg P.

Put d=[L:k], choose a k-basis of L, and let T_alpha be the d-by-d matrix
of multiplication by alpha. Form in C the morphism

    H_alpha = f tensor I_d + g tensor T_alpha : X^d -> Y^d.

Here the tensor notation means the matrix of morphisms between finite
direct sums; no scalar extension of C is being assumed. Under
Hom(S,X^d)=Hom(S,X) tensor_k L, the induced map is the L-linear map
Hom(S,f)+alpha Hom(S,g), which is injective since p_S(alpha) != 0.
Under the contravariant Hom functor, the matrix is transposed on the
L factor. The transpose represents the dual action on L^*. This
k[t]-module is isomorphic to L with t acting by alpha: choose a nonzero
k-linear lambda:L -> k and use the nondegenerate pairing
(a,b) -> lambda(ab). Thus q_S(alpha) != 0 likewise makes
Hom(H_alpha,S) injective. Detection by simples proves that H_alpha is
both monic and epic, hence an isomorphism.

A Hom-finite abelian category is Krull--Schmidt: idempotents split and
endomorphism algebras are finite-dimensional. Cancellation in
X^d isomorphic to Y^d gives X isomorphic to Y. This proves the lemma
over arbitrary k. In particular, the possible failure of two nonempty
open sets to have a common k-point over a finite field is harmless here.

## No proper self-subquotients and no dependency cycles

The categorical lemma gives the rest of the constructing agent's
argument without a field restriction. For completeness, if
M' subset M subset E and M/M' is isomorphic to E, then M -> E is
monic and M -> M/M' -> E is epic. Hence M is isomorphic to E. A monic
or epic endomorphism of an object with finite-dimensional endomorphism
algebra is invertible: its minimal polynomial cannot have zero constant
term, since cancellation would give a polynomial of smaller degree.
It follows that M=E and M'=0.

Every dependency arrow is a proper subquotient in H. Indeed, if X is
relative T-simple, then X=S/K for a lower canonical label S and K in F.
The sequence

    0 -> S -> X -> K[1] -> 0

is exact in H. Relative F-simple factors of K therefore give proper
subquotients of X in H. Dually, a relative F-simple Y embeds in an upper
label U, and

    0 -> U/Y -> Y[1] -> U[1] -> 0

is exact in H. Relative T-simple factors of U/Y are proper subquotients
of Y[1]. These are the dependency arrows. Their composition cannot
return to an isomorphic object by the preceding paragraph.

If H is not a length category, a relative simple of infinite H-length
exists: every object is an extension of an object of T by an object of
F[1], and the ordinary relative-simple filtrations of those modules are
finite and give filtrations in H. At every infinite-length relative
simple, the displayed exact sequence supplies a next relative simple
of infinite length. Thus a non-length H produces an infinite dependency
ray, with pairwise nonisomorphic vertices on each side. Consequently,
finiteness of either relative-simple collection implies functorial
finiteness, over every field.

## Finite fields and their algebraic extensions

Over a finite field, a fixed finite-dimensional algebra has only finitely
many module structures on vector spaces of bounded dimension. Every
relative T-simple is a quotient of a lower canonical label, and every
relative F-simple is a submodule of an upper canonical label (Claim 81).
Both label sets are finite. Both relative-simple collections are therefore
finite. The preceding section proves Asai's conjecture for every algebra
over a finite field.

Now let k be algebraic over a finite field and let (T_A(M),F_A(N)) be
bicompact. The multiplication table of A and the action matrices of M,N
are defined over one finite subfield k_0 of k. Write their models as
A_0,M_0,N_0. They form a bicompact pair over k_0. To see this, use the
common-orthogonal criterion from
[the finite-detection note](2026-09-08-105138-bounded-generators-and-finite-bicompact-detection.md):
given Hom(M_0,N_0)=0, the generated classes are a torsion pair exactly
when no nonzero finite X_0 satisfies

    Hom(M_0,X_0)=0=Hom(X_0,N_0).

Such an X_0 would extend to a nonzero module with both vanishings over k,
contradicting the given torsion pair. Hom base change also gives
Hom(M_0,N_0)=0. Thus the finite-field theorem applies to the descended
pair. The algebraic scalar-extension theorem, Claim 88, identifies its
extension with the original pair and preserves functorial finiteness.

## Further scalar extensions of these algebras

Suppose A=K tensor_k A_0, with k algebraic over a finite field and A_0
finite-dimensional. Embed an algebraic closure of k into an algebraic
closure of K. Asai holds for (A_0)_{kbar} by the preceding section.
Claim 90, fixed-algebra invariance under algebraically closed field
extensions, gives Asai for A_{Kbar}. Claim 88 reflects functorial
finiteness back to K for every bicompact pair over A.

This last step uses Claim 90 at its recorded proved/agent status. The
finite-field and algebraic-extension results do not depend on Claim 90.

## Scope and the remaining specialization problem

This does not prove Asai over arbitrary positive-characteristic fields:
an algebra with transcendental structure constants need not have a model
over a field algebraic over a finite field. Nor does it settle
characteristic zero. Claim 90 explicitly fixes the algebra; it cannot
be used to replace its structure constants or change characteristic.

The relevant unresolved step is whether a bicompact non-functorially-finite
pair can be specialized together with its algebra to a finite field while
preserving both properties. The fixed-algebra proof of finite detection
uses open product projections. When the algebra varies, the analogous
projection is a fiber product of relative representation schemes and is
not automatically flat or open. No such specialization is asserted here.

## Canonical implications

- Claim 168 extends to every field. Claim 83 records Asai over every field
  algebraic over a finite field and for scalar extensions of algebras
  defined over such fields.
- The finite-field exclusion in the constructing note is unnecessary;
  its original proof and provenance are preserved.
- The old unbranched-cycle entry is strictly subsumed by Claim 168 and
  removed; the new field theorem occupies its former slot 83, so other
  catalog numbers are unchanged. Claim 84 retains only its nonvacuous
  infinite-ray conclusions. Historical notes keep their original numbering.
- The general Asai conjecture and the network campaign remain open.

Dependencies: Claims 74 and 81; the constructing agent's dependency
argument; Claim 88 for algebraic scalar extension; Claim 90 only for the
last, arbitrary-extension corollary.

# A four-cell zero-class object in the two-plus-two mixed-degree base

Date: 2026-10-10T03:53:51+09:00
Agent: /root/regular_ext_construction
Status: proved/agent, not independently audited or owner-checked.
This is a finite coefficient and extension interface, not a periodic
functor or a GSC counterexample. No computation or data file is used.

## 1. The actual object

Use the formal enhanced category C with exceptional objects E,F and
only nonidentity maps

    Hom⁰(E,F)=A=k²,       Hom¹(E,F)=B=k².

It is the explicit derived model of the ordinary A10 in canonical
claim51. Products of two nonidentity maps are zero because none are
composable. Choose a basis α₁,α₂ of B and a nonzero a in A. Define

    Y_i=(E direct_sum F,d=α_i),
    a:Y₁->Y₂,
    Z=Cone(a),

where the middle map has only its E->F component a. It is closed.
The four cells of Z are E,F,E[1],F[1]. Its three radical differential
entries are α₂:E->F, α₁:E[1]->F[1], and a:E[1]->F, with the usual
cone signs. All compositions vanish. The graph is connected and
[Z]=0 in K0(C).

The two halves are different. In particular this is not identified
with a nilpotent endomorphism cone on a single Y; that earlier family
was excluded by the residue-field Jordan-block argument.

## 2. A strict formal ten-dimensional endomorphism model

Write End_dg(Z)=U direct_sum R, where U is the product of the two
graded2-by2 scalar matrix algebras on the two E and two F copies,
and R consists of all original E->F arrow matrices. Then R²=0 and
the differential is [d_Z,-], zero on R and mapping U into R.

The cochain dimensions are

    degree        -1      0      1      2
    U              2      4      2      0
    R              2      6      6      2
    End(Z)         4     10      8      2.

The differential U^-1->R⁰ has rank2. The two scalar cross-half maps
produce independent terms using α₁,α₂, and the a terms cause no new
kernel. The map U⁰->R¹ has rank3: its scalar constraints are the
incidence equations of the connected three-edge graph. The map
U¹->R² has rank2 because its two coordinates multiply the independent
vectors α₁,α₂. These statements are unaffected by the cone sign
convention, and remain valid over every field.

Consequently the only cycles in U are the scalar identity in degree0.
Choose vector-space complements in R to the differential images. The
identity and these radical representatives span a strict dg subalgebra
with zero differential, and its inclusion is a quasi-isomorphism.
Thus there is an actual formal model

    Λ_Z=k direct_sum V,       V²=0,
    dim V^-1=2, dim V⁰=4, dim V¹=3.

Its total dimension is10. The degree-zero end ring is k direct_sum V⁰,
which is local, so Z is a nonzero indecomposable. This proof retains
the actual differential and identifies a strict quasi-isomorphic
subalgebra; it is not an inference from the cohomology dimensions alone.

## 3. A minimal zero-class subcategory

The formal-local theorem of claim42 gives

    thick(Z)=Perf(Λ_Z),

and every nonzero object of this category generates it. Every nonzero
outgoing exact functor from it is conservative.

Its intrinsic regular class [Λ_Z] is nonzero: the augmentation module
k defines the Euler functional

    P |-> χ RHom_(Λ_Z)(P,k),

which takes value1 on Λ_Z. In fact its intrinsic K0 is Z, using finite
minimal graded-free models and lifting homotopy idempotents through
the square-zero radical. Its map to the ambient K0(C) is zero, since
the generator Z has ambient class zero.

This subcategory is proper in C. For example its K0 image is zero,
whereas [E] and [F] are nonzero independent classes. The coefficient
is not smooth: if it were, its fully faithful inclusion into the
smooth proper category C would be admissible, making its nonzero
intrinsic K0 inject into K0(C), a contradiction. Thus it is not a
smooth phantom projector already supplied by this construction.

## 4. What a periodic extension must do

Suppose H:C->C is a perfect-kernel endofunctor and H^p(Z)=Z[t]. Then
H^p[-t] restricts to a nonzero conservative endofunctor of Perf(Λ_Z)
fixing its regular generator. Local minimality alone does not exclude
such a restriction, and no such exclusion is asserted here.

However H cannot have its whole image inside thick(Z) if H(Z)=Z[t]
(and the same applies to H^p if a higher power fixes Z). Such a
factorization C->Perf(Λ_Z)->C would send the zero ambient class of Z
to zero intrinsic class. A shift of its regular generator has nonzero
intrinsic class, which is impossible. Thus a periodic extension must
retain projective-image objects outside this minimal zero-class
subcategory, even though its action on Z closes inside it.

This is the concrete new interface: four source cells, a strict
ten-dimensional coefficient with all multiplication specified, and
an explicit obstruction to realizing the return merely by a functor
whose image is confined to that coefficient. It does not supply an
actual periodic extension.

## 5. Coordination with the actual-adjunction strand

The adjoint construction agent separately studied compact orthogonals
of this exact Z. Its reported object-level criterion says that an
ambient X belongs to Z's right orthogonal precisely when the actions
of both α_i on its two vertex complexes are quasi-isomorphisms.
Its [complete orthogonal argument](2026-10-10-035351-graded-kronecker-orthogonality-and-adjunction-symmetry.md) supplies a finite nonzero example, so vanishing of the
whole compact orthogonal must not be inferred from this note. Its
full argument and its later adjunction consequences belong to that
agent's separate record, not to a new audit here.

No statement here settles arbitrary zero-K0 functors on the full mixed
category or produces one asymmetric eventual adjunction test.

## Canonical implications

The mixed2+2 base has an explicit zero-class indecomposable with a formal ten-dimensional local coefficient and a nonzero compact right orthogonal. Its full-base periodic extension remains open and cannot have its whole image confined to its own thick subcategory.

# Counting epimorphisms with monomorphic adjoint over a finite field

Date: 2026-12-13T03:10:57+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional basic algebra over k=𝔽_q. We use finite
left modules, without requiring splitness. Write M for a set of
representatives of the nonzero indecomposables. For X in M let d_X be the
k-dimension of its endomorphism division ring, and u_X=q^{d_X}−1. All
matrix identities on M below are modulo q−1. Infinite products of
matrices are not used, and every sum in a matrix product will be finite.

## Statement

Let F be a k-linear endofunctor with k-linear right adjoint G. Put

    B(F)_{XY} = #{ f:FX→Y epic with adjoint X→GY monic } / u_X.

These are integers. The resulting matrix has finite support in each
row and in each column, is additive in F, and satisfies

    B(id)=1,               B(F) B(F')=B(F' F).                      (1)

In particular, choose a semisimple section S⊂A of A/rad A. Set

    K(X)=ker(A⊗_S X→X),    B=B(K),         R=C−1,

where C has the composition columns of the indecomposable projectives
and 1 in matrix notation is the identity. Let W be the finite subset of
M consisting of the modules with both simple top and simple socle.

If gldim A=g<∞, then for every m≥g, m≥1, the matrix B^m is supported on
rows with simple socle and columns with simple top. With z an indeterminate,

    det(1+z (B^m)[W,W]) = det(1+z R^m)        mod q−1.               (2)

For q≥4 one may take any odd prime ℓ dividing q−1, if there is one,
and any power m of ℓ with m≥g. Then at z=1 the left side modulo ℓ is
det C. In particular this works over every 𝔽_{2^a} with a≥2. For any finite
field the sign may first be transported to the cubic extension by
[Claim 3](../CLAIMS.md#3-finite-field-cartan-signs-stabilize-after-quadratic-extension),
where the new unit group has order (q−1)(q²+q+1), with odd
factor q²+q+1>1. These sign computations concern the indicated
residue classes, without claiming positivity of the result.

In B itself the numerator counts ordinary extensions 0→Y→E→X→0 with a specified
S-linear section, up to isomorphisms fixing X,Y and the section. The
section must generate E as an A-module and its image must contain no
nonzero A-submodule.

## Normalization and factorization

Use the [finite-field image count](../../cartan-determinant-counterexample/notes/2026-12-03-082641-counting-rational-images-of-maps-and-the-cartan-sign.md)
with

    H_{XY}=dim_k Hom(X,Y)/d_X,     P_{XY}=#Epi(X,Y)/u_X,
    T_{XY}=#{ submodules of Y isomorphic to X }.

As there, lift the endomorphism residue field to a unital subfield
of End(X). It acts freely by precomposition on nonzero maps after
omitting zero from the field. This applies as well to B(F) by
adjunction, and proves the asserted integrality. The matrices P and T
are lower and upper unitriangular respectively in order of increasing
k-dimension, with P row finite and T column finite. These properties
hold also for their respective inverses. The ordinary count gives H=P T.

We claim more generally

    H(F)_{XY}=dim_k Hom(FX,Y)/d_X,           H(F)=P B(F) T.           (3)

To see this, take a nonzero f:FX→Y and form X' by dividing X by the
kernel of the adjoint, and Y' by taking the image of f in Y.
The resulting map FX'→Y' is epic with monic adjoint. In fact f factors
through FX' by adjunction, and F preserves epimorphisms. Its resulting
image is still Y'. The adjoint of the corestriction to Y' is monic
because its composite into GY is monic. Conversely any such middle
map preceded by F applied to an epimorphism out of X and followed by
a monomorphism into Y gives exactly these reductions, since G
preserves monomorphisms.

For fixed isomorphism types X',Y' write L(X',Y') for the cardinality
of the middle maps. The contribution to the number of nonzero f
divided by u_X is

    (#Epi(X,X')/u_X) · (L(X',Y')/|Aut X'|) · T_{Y',Y}.

The middle quotient is integral by freeness on the monic adjoint.
If X' decomposes into two nonzero summands, scaling just the first
summand acts freely on the source-scalar orbits of the epimorphisms
X→X'. Indeed the unchanged component forces the source scalar to be
one, and then so is the other scalar. This term vanishes modulo q−1.
If X' is indecomposable and Y' decomposes, the same argument gives
q−1 dividing L(X',Y')/u_{X'}, using the nonzero components of the
middle epimorphism and the division subfield for X'. Passing from
u_{X'} to |Aut X'| in the denominator only divides by a power of q.
This leaves exactly the contributions in (3), since
|Aut X'|/u_{X'} is one modulo q−1 and the nonzero-map count divided
by u_X reduces to H(F)_{XY}.

If G_* is the column matrix of multiplicities of indecomposables under
G and F^r has (X,Z)-entry [FX:Z]_{⊕} d_Z/d_X using direct-summand
multiplicities, then

    H(F)=H G_* = F^r H,
    B(F)=T G_* T⁻¹ = P⁻¹ F^r P.                                      (4)

The weighted entries of F^r are integers. On the multiplicity space
Hom(FX,Z) modulo radical maps the lifted field of X acts, and its
k-dimension is [FX:Z]_{⊕} d_Z. The equalities follow by adjunction
and additivity, then by triangular inversion. All products through
(4) are defined since one can act from the left with row-finite
matrices and from the right with column-finite matrices. Formula (4)
gives both finiteness assertions and (1).

## The syzygy and its adjoint

Put J=rad A. The section S exists by separability over the finite
field. K has exact right adjoint

    G(Y)=coker(Y→Hom_S(A,Y)),     y ↦ (a ↦ ay).

As an S-module, KX is J⊗_S X via a⊗x ↦ a⊗x−1⊗ax. A map to Y is
specified by an S-linear map on J⊗_S X, written a⊗x ↦ h(a,x), with

    h(ab,x)=a h(b,x)+h(a,bx),     h(S,X)=0,

extended from J by zero on S. In G(Y) choose representatives of the
functions vanishing on 1, by subtracting a ↦ ay. The action of b
on such a function l is a ↦ l(ab)−a l(b). The same identity exactly
expresses A-linearity of x ↦ h(−,x) into G(Y). This proves adjunction.
The extension with specified S-splitting has underlying Y⊕X, with
action a(y,x)=(ay+h(a,x),ax). The epimorphism condition is
h(J,X)=Y as a span, equivalent to generation by the section.
The kernel of the adjoint is the largest submodule contained in the
chosen copy of X. This proves the extension description.

Induction from S gives a projective module and coinduction an injective
module. Thus K^m sends every module to a projective and G^m to an
injective for m≥g by dimension shifting. In (4) the rows of B^m
are supported on nonzero submodules of indecomposable injectives by the first
expression, and its columns on quotients of indecomposable projectives
by the second. These are the claimed support conditions, in particular
a finite set on both sides over the finite field.

## Determinants

For a matrix of finite support one computes det(1+z M) by restricting to
any finite principal block containing that support. In the expansion
by principal minors of B^m only subsets of W can contribute nontrivially.
By (4) the determinant also equals that for (G^m)_* restricted to
the indecomposable injectives. Indeed write (G^m)_*=U V using the
inclusion U of the injective labels, and V the multiplicity rows.
Then B^m=(T U)(V T⁻¹). Restrict to a finite set containing the support
of T U and of B^m and apply det(1+z L M)=det(1+z M L). The product
in the other order is V U. No limit of finite principal determinants
is needed.

Write D for the diagonal matrix of k-dimensions of the simple
endomorphism fields. The composition matrix of the indecomposable
injectives is D⁻¹ Cᵀ D, by counting maps from projectives into
injectives. On an input of composition column v, restriction to S
keeps exactly these multiplicities, so the composition column of G
is (D⁻¹ Cᵀ D−1)v. The same matrix acts on the injective basis since
G preserves injectives and the change of basis commutes with this
matrix. The injective matrix is invertible over the rationals, indeed
unimodular, by finite global dimension. This proves (2).

For odd ℓ dividing q−1 the power rule over 𝔽_ℓ gives
det(1+R^m)=det(1+R)^m=det C for m a power of ℓ.

The sign extraction also works if one knows only which closed walks
in the support of B can occur. More precisely, fix ℓ as above and
let D₀ be a finite set containing every vertex lying on a closed
walk of positive length in the directed graph B mod ℓ. Then

    det C = det(1+B[D₀,D₀])   mod ℓ.

Indeed in the principal-minor expansion of det(1+B^m) each term
expands into a union of closed walks with all steps in B. Thus it
is unchanged by first restricting B to D₀, using row finiteness and
taking the expansion on a block containing both D₀ and W. Apply
the power rule to this finite block of B. In particular acyclicity
would suffice for positivity. Finiteness of D₀ is not needed for
(2) and has not been proved in general.

## Canonical implications

This gives a congruence for the sign via a power of an extension
count, with only a finite principal determinant needed even in
infinite representation type. It does not force either sign in
general.

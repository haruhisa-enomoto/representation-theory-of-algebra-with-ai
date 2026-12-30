# Reverse extensions and mixed canonical modules

Date: 2026-10-28T08:56:00+09:00
Agent: /root
Status: proved/agent, with the rational evaluation kernel and finite
calibration verified-computationally. Not independently audited or
owner-checked; novelty is unassessed.

The preceding obstruction required an indecomposable restriction to
the coefficient ring. Here the restriction is allowed to be a direct
sum of arbitrary multiplicities of the existing inputs and canonical
modules. The resulting two-layer actions still have explicit first
self-extensions. This is an obstruction to these module changes, not
to all modules over the canonical covers.

## 1. Reverse extensions for a square-zero action

Let A be a commutative k-algebra, I an A-module, and T=A⋉I.
Let X=U⊕V as an A-module, with I acting by an A-linear map

    α:I⊗_A U→V,

and acting by zero on V. Define

    K=ker(U→Hom_A(I,V)),       W=coker α.                 (1)

The first map sends u to the function i↦α(i⊗u). There is a
k-linear injection

    Hom_A(I⊗_A W,K) ↪ Ext_T¹(X,X).                       (2)

For β in the left side, compose with I⊗V→I⊗W and K→U.
This gives reverse operators β_i:V→U. The original operators
α_i:U→V satisfy

    α_iβ_j=0,       β_iα_j=0                            (3)

for all i,j∈I, by the definitions of K and W. Over the dual
numbers k[η]/η², act on X⊗k[η]/η² using α_i+ηβ_i and keep
the A-action constant. These are T-operators: (3) verifies the
square-zero relations, and A-linearity verifies the mixed products.
The resulting sequence 0→X→X_β→X→0 splits over A.

If its T-class were zero, an A-linear splitting would express β_i
as a commutator of an A-endomorphism of U⊕V with α_i. Every
such commutator has zero V→U block, whereas β_i consists entirely
of that block. Thus every β_i would be zero. Since I⊗V→I⊗W
is surjective and K→U is injective, β=0. This proves (2).

In particular, when A is finite-dimensional local and I,K,W are
nonzero finite modules, the left side of (2) is nonzero. More
quantitatively, writing μ_A for the number of minimal generators,

    dim_k Ext_T¹(X,X)
      ≥ μ_A(I) μ_A(W) dim_k soc_A(K).                    (4)

Indeed maps from the top of I⊗W into soc K form a subspace of
the left side of (2). No characteristic assumption is used.

For an inflated A-module Y, the same block calculation gives

    Ext_T¹(Y,Y)
      ≅ Ext_A¹(Y,Y) ⊕ Hom_A(I⊗_A Y,Y).                  (5)

Restriction and inflation split off the first summand. The second
consists of the extensions split over A. Thus every nonzero finite
inflated module over A⋉I is nonrigid when A is finite-dimensional
local and I is nonzero finite. This strengthens the zero-ideal-action
case of claim 87 in that scope.

## 2. An injective upper layer

Now let A be finite-dimensional commutative local with residue field
k, let D=Hom_k(−,k), and put T=A⋉DA. Every A-linear action

    α:DA⊗_A U→(DA)^p                                   (6)

is induced by a unique A-linear map

    φ:U→A^p,                                           (7)

because End_A(DA)=A. In coordinates, α(d⊗u)=d·φ(u).
The modules in (1) satisfy

    K=ker φ,       W≅D ker(φ*:A^p→U*),                 (8)

where U*=Hom_A(U,A). For K, use faithfulness of DA. For W,
dualize (6), whose dual map is exactly φ*.

Let C_U be the kernel of the ordinary evaluation U→U**.
If U has no free direct summand, every component U→A of φ has
image in m_A. Otherwise a surjection U→A would split. Therefore

    C_U⊂K,       (soc A)^p⊂ker φ*.                       (9)

The second inclusion follows because soc A annihilates every
component of φ(U). Write t=dim_k soc A. Dualizing the inclusion
in (9) gives a surjection W→k^{tp}, so μ_A(W)≥tp. Since
μ_A(DA)=t, (4) yields the uniform bound

    dim_k Ext_T¹(U⊕(DA)^p,U⊕(DA)^p)
      ≥ t² p dim_k soc_A(C_U).                          (10)

The T-action in (10) is any action of the form (6), including zero.

More generally, if C_U≠0, every module of the form (6) is nonrigid,
even when U has free summands. To prove this, split U=A^a⊕U₀
with U₀ having no free summand. A unit entry in the free block of
φ can be eliminated by domain and codomain automorphisms. It
splits off one identity A→A from (7), hence one free T-summand
from X. Repeat until the remaining map has image in m_A A^{p'}.
Its lower layer has the same nonzero evaluation kernel C_U.
If p'>0, the proof of (9)–(10) applies to that remaining map.
If p'=0, the remaining nonzero module is inflated, and (5) applies.
Thus no choice of φ or extra free lower-layer summands removes
first self-Ext. This includes p=0.

Equivalently: every non-torsionless lower layer U is excluded from
this entire construction with an injective upper layer. The result
does not classify arbitrary actions on the same underlying A-module.

## 3. Evaluation kernels in the current coefficient construction

Use B,N=N(1/6859), R and L_q from claims 82 and 86. The
[exact rational certificate](../../../results/commutative-auslander-reiten/canonical-mixed-reverse-extensions.md)
establishes

    dim_k N*=20,       C_N=m_B²N,       dim_k C_N=3,
    g₁C_N=g₂C_N=H₄C_N=0.                               (11)

The three-dimensional kernel is annihilated by m_B. These data
extend from Q to every characteristic-zero field.

Evaluation kernels agree under a finite free commutative Frobenius
extension B→R. In fact choose a Frobenius functional λ:R→B.
Adjunction identifies Hom_R(M,R) with Hom_B(M,B) by f↦λf.
If x belongs to the B-evaluation kernel, then

    λ(rf(x))=0

for every r∈R and every R-linear f:M→R, since the left side
is the value at x of a B-linear functional. Nondegeneracy of the
Frobenius pairing gives f(x)=0. The reverse inclusion follows
directly from the adjunction. Hence C_R(M)=C_B(M).

Apply this to (L_q)_B=N^{12q}. The normal form and (11) show
that the R-action on its evaluation kernel is

    C_{L_q}≅U_JS^{3q},                                 (12)

inflated from G=R/m_B R, where U_JS=coker [[u,w],[z,v]].
Indeed the C-parameter restricts to identity, the J,K-parameters
restrict to zero, and b acts by zero. The fiber module has dimension
12 and socle dimension two, also checked in the certificate.
Consequently

    dim_k C_{L_q}=36q,       dim_k soc_R C_{L_q}=6q.       (13)

The Frobenius extension has type(R)=type(B)=3. Since L_q is
indecomposable and nonfree, its direct powers have no free summand.
For every a,p,q≥1 and every canonical action of the form

    DR⊗_R L_q^a → (DR)^p,

equation (10) therefore gives

    dim_k Ext_{R⋉DR}¹(X,X) ≥ 54apq,
    X_R=L_q^a⊕(DR)^p.                                  (14)

Adding arbitrary free R-summands to the lower layer cannot produce
rigidity, by the elimination argument in Section 2. There is no
bound on q, a, p or the action matrix. These conclusions do not
assume that the canonical action vanishes.

## 4. Turning on a reverse action between two indecomposables

The reverse perturbations in Section 1 integrate: α+sβ defines
a T-action for every s∈k, since both same-direction products and
the mixed products (3) vanish. Nontriviality of a first-order class
alone would not exclude rigidity at a nonzero parameter.

There is a separate obstruction when U,V are nonisomorphic
absolutely indecomposable A-modules and char k=0. Any square-zero
I-action on U⊕V having zero diagonal blocks and nonzero blocks
in both directions is nonrigid.

Suppose it were rigid and extend k to its algebraic closure.
The derivation scaling I and fixing A would have a connection
Z∈End_A(U⊕V). Generalized eigenspaces of Z are A-direct summands,
and every I-operator maps the λ-space into the (λ+1)-space.
There are at most two such nonzero summands, by Krull–Schmidt.
There cannot be just one, since then ad Z is nilpotent and cannot
have an eigenvector of eigenvalue one. Thus the image of I must
lie in one proper A-direct summand S of U⊕V.

Such an S is isomorphic to U or V. If S≅U, its projection to
U is an isomorphism: composing an inclusion and retraction shows
that the U-component is invertible modulo rad End_A(U), because
the term factoring through the nonisomorphic indecomposable V
is radical. Hence S∩V=0. Similarly S≅V implies S∩U=0.
But the two nonzero off-diagonal actions put both a nonzero pure
U-vector and a nonzero pure V-vector in IM. This is impossible.

Thus merely turning on the reverse blocks between these two
indecomposable summands does not evade first self-Ext. The argument
does not cover arbitrary multiplicities or additional summand types.

## 5. Exact finite calibration

The certificate also constructs T=B⋉DB and a nonzero action on
X=N⊕DB. It chooses a maximal-rank map among the native basis
of Hom_B(N,B); this map has rank six. The resulting module has
dimension 28 and first self-Ext dimension 275. For this action,
dim K=14, dim soc K=9, and W≅k³, giving an 81-dimensional
space of reverse extensions in (2).

One explicit reverse extension has dimensions 28→56→28 and
is checked to be exact. Its Hom dimensions are

    dim End_T(X)=99,
    dim Hom_T(X,X_β)=196<198.

Its connecting image therefore has dimension two. The module with
the same reverse action turned on at s=1 has first self-Ext
dimension 271. These finite dimensions are not extrapolated to
other inputs; (10) and (14) use the proofs above.

## Canonical implications

Add claim 88 for mixed canonical actions and the two-indecomposable
bidirectional obstruction. Strengthen the finite Artinian
square-zero case of claim 87 using (5). The current ladders remain
valid regular-orthogonal inputs, but adding injective upper layers,
arbitrary action matrices and free lower layers in this construction
cannot repair them. More general mixed actions, more summand types
or nonsplit covers remain unresolved. No ARC counterexample or
universal proof has been obtained.

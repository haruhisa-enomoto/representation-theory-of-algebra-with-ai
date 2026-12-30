# Canonical-module engineering: filtered deformations and square-zero thickenings

Date: 2026-10-27T11:17:19+09:00
Agent: /root/canonical_engineering


All new proofs below are `proved/agent`, without independent audit or owner
checking. The finite gauge rank has the exact scope stated below. This is not
an ARC resolution.

## 1. A finite family whose non-Gorenstein condition is automatic

Let A=k⊕V⊕W⊕S be a standard graded Artinian algebra, with these summands in
degrees 0,1,2,3, and assume soc A=S. Write μ:Sym²V→W and
ν:V⊗W→S for multiplication. For an arbitrary symmetric bilinear map
φ:Sym²V→S, keep all products of A except

    x *_φ y = μ(x,y)+φ(x,y)              (x,y∈V).

The result A_φ is a commutative associative algebra. In any triple product of
elements of V, the φ term is annihilated by the third factor, so associativity
reduces to that of A. All other associativity conditions are unchanged or
zero. The vector space is constant, so this is a finite free algebra over
the polynomial coordinate ring of Hom(Sym²V,S).

Every fiber has m²=W⊕S and m³=S. Indeed, μ is onto, ν is onto, and triple
products are unchanged; subtracting the resulting S components recovers W
from products of V elements. Every fiber has socle precisely S: a socle
element's V component annihilates V in degree 2 and hence vanishes because A
is standard graded with no degree-1 socle; then its W component vanishes by
the degree-2 socle condition. Therefore D A_φ is a semidualizing nonfree module
with fixed top dimension dim S whenever dim S>1. All self-Ext conditions are
automatic, and regular-target Ext is the only remaining ARC condition.

For BM's A48 the family has 342 parameters because dim V=18, dim S=2.
It was a concrete candidate for the [generic-point construction criterion](2026-10-27-111719-generic-families-and-vanishing.md). The calculation below closes this entire family.

## 2. The exact gauge map

Define

    G: Hom(V,W)⊕Hom(W,S) → Hom(Sym²V,S),
    G(u,v)(x,y)=ν(x,u(y))+ν(y,u(x))−v(μ(x,y)).

If φ=G(u,v), then the linear map F:A_φ→A given by

    F(1)=1,  F(x)=x+u(x),  F(w)=w+v(w),  F(s)=s

is an algebra isomorphism. It is invertible because it induces the identity
on the associated graded vector space. For x,y∈V,

    F(x *_φ y)=μ(x,y)+v(μ(x,y))+φ(x,y)
              =μ(x,y)+ν(x,u(y))+ν(y,u(x))
              =F(x)F(y).

The last equality uses W²=0. Products involving W or S are also preserved,
because WS=VS=S²=W²=0, and the extra terms in F(x)F(w) vanish. Thus
surjectivity of G trivializes all φ exactly, not just to first order.

Every commutative local k-algebra T with gr_m T≅A occurs in this family:
choose k-linear lifts of V,W,S compatible with the specified graded
isomorphism. The only possible correction to graded multiplication is in
V·V, and takes values in m³=S, since m⁴=0. Consequently, if G is onto, every
such T is isomorphic to A. This is the usual meaning of being canonically
graded for this fixed associated graded algebra.

## 3. Exact BM48 computation

The self-contained certificate is

    data/commutative-auslander-reiten/bm48-socle-gauge.json

SHA-256:

    c76a61130aa12b0b0a61dff3cf04c7d0d7fb52fc8e765da928559456a5cf89cd

It contains the 297 source relations, the ordered 48-word quotient basis,
the entire rational multiplication table, and all 540 rows of G as sparse
integer vectors of length 342. It also records domain/target coordinate
labels, source hash, and qpa-rust version. No original paper file is needed
for verification.

Run from the repository root:

    uv run python experiments/commutative-auslander-reiten/bm48_socle_gauge.py
    uv run python experiments/commutative-auslander-reiten/bm48_socle_gauge.py --verify data/commutative-auslander-reiten/bm48-socle-gauge.json

Generation and verification use qpa-rust 0.2.1. All quotient-algebra products,
radical/socle computations, and ranks use native QPA. Rank is computed as the
image dimension of a map k^540→k^342 over the one-vertex, no-arrow algebra.
No replacement module-category code is used.

Verified data:

    dim A=48; Hilbert function=(1,18,27,2); socle dimension=2;
    G has shape 540×342 and rank 342 over F_101.

Every coefficient in the rational multiplication table is integral. The
full table reduces coefficientwise to the QPA quotient table over F_101,
with exactly the same basis. Thus G is an integer matrix whose reduction
has full column rank. Some 342×342 minor is nonzero modulo 101, hence is
nonzero over Q. This proves rank 342 over Q and over every characteristic-0
extension field. The certificate verifies rank itself; it does not record a
particular choice of nonzero minor.

Consequently every commutative local Q-algebra with associated graded ring
isomorphic to the BM rational A48 is isomorphic to A48. The same statement
holds over F_101 and its extensions. This is not a claim about all rings with
the same Hilbert function: their graded multiplications may differ.

There is also an open-family consequence. In the finite-type space of graded
algebras with the specified dimensions, the entries of G depend polynomially
on μ and ν, and surjectivity is open. Therefore an irreducible family of
filtered algebras with this fixed Hilbert function passing through BM48 has
canonically graded generic fiber. This observation uses a chosen compatible
filtration/basis and the corresponding locally closed multiplication space;
it does not silently assert that an arbitrary flat deformation preserves the
Hilbert function.

The certificate stores the full gauge matrix and verifies its rank; no large
matrix section is needed for regeneration.

## 4. Dual-number thickenings cannot lengthen a canonical Ext window

Let S be a finite-dimensional commutative local k-algebra with an element z
such that

    z²=0,   Ann_S(z)=zS,   A=S/zS.

Equivalently, S is free as a k[z]/(z²)-module with the indicated quotient.
This permits nonsplit, genuinely nongraded deformations; no A-algebra section
and no Frobenius extension A→S are assumed. Put ω_S=DS and ω_A=DA, and

    E_S^i=Ext_S^i(ω_S,S),  E_A^i=Ext_A^i(ω_A,A).

There is a long exact sequence

    ...→E_A^{i-1}→E_A^i→E_S^i→E_A^i→E_A^{i+1}→... .

Proof: the periodic complex with every differential multiplication by z is
an S-free resolution of A. Duality over k shows that multiplication by z on
ω_S also has image equal to kernel. Thus Tor_i^S(ω_S,A)=0 for i>0. Moreover,

    ω_S/zω_S ≅ D(zS) ≅ DA=ω_A.

Indeed, dualizing 0→zS→S→A→0 identifies zω_S with D A, and quotienting gives
D(zS); multiplication by z identifies A with zS. If P→ω_S is an S-free
resolution, then A⊗_S P is an A-free resolution of ω_A. Hence

    Ext_S^i(ω_S,A)≅E_A^i.

Apply Hom_S(P,−) to 0→A→S→A→0, whose first map sends a lift a to za.
The resulting cohomology sequence is the displayed sequence.

In particular, if n≥2 and

    E_A^1=...=E_A^{n−1}=0,   E_A^n≠0,

then

    E_S^1=...=E_S^{n−1}=0,   E_A^n injects into E_S^n.

Thus such a thickening preserves the first nonzero canonical Ext degree
whenever that degree is at least two. If E_A^1=0, then all positive E_S^i
vanish if and only if all positive E_A^i vanish. One implication follows
immediately from the sequence; for the other use induction starting at
E_A^1=0. The n=1 injection is not asserted because the preceding Hom term
can be nonzero.

This closes attempts to improve BM48's canonical Ext window by a flat
dual-number thickening with the same quotient. It is stronger than the
Frobenius tensor-product obstruction. It does not address deformations that
change the quotient algebra or destroy the exact-zero-divisor structure.

## 5. Semidualizing lifting and a conditional idealization transfer

There remains a useful general interface, not an achieved witness. If R is
a finite flat commutative k[[t]]-algebra with special fiber A, then a
semidualizing A-module C lifts uniquely up to isomorphism to a t-flat module
over R, still semidualizing. The source quoted in
arXiv:1202.0071v3/source/arxiv-source.tex, lines 560–572, states the
Auslander–Ding–Solberg lifting and uniqueness criteria using Ext² and Ext¹;
the semidualizing version is at lines 2305–2325. Both vanish for C. This is
a formal-family statement, not by itself a finite-type parameterization.
Generic nonfreeness must still be separately controlled.

For any finite-dimensional commutative A and semidualizing C, let C'=DC.
Dualizing Hom_A(P,C), for a free resolution P→C, proves

    C⊗_A^L C'≅DA.

Also C' is semidualizing by finite-dimensional duality. Set S=A⋉C. The
canonical module DS is isomorphic to S⊗_A C': as A-modules the latter is
C'⊕(C⊗C')=C'⊕DA, with C acting by the evaluation pairing. Since
Tor_A^{>0}(C,C')=0, induction of a free resolution of C' gives

    Ext_S^i(DS,S)≅Ext_A^i(C',A⊕C)       (i≥0).

The second target summand is dual to Tor_i^A(C',C'). Thus this construction
would produce a canonical ARC counterexample if C' were nonfree with both
Ext_A^{>0}(C',A)=0 and Tor_A^{>0}(C',C')=0. However C' is already
self-orthogonal, so the first condition already asks for a semidualizing ARC
witness, and the second is an additional condition. The transfer alone
does not solve the missing step, and the known JS cross-Tor pair does not
satisfy these semidualizing hypotheses.

## Remaining engineering direction

The canonical module removes the self-Ext constraint completely, but BM48
does not supply an easy deformation shortcut. A worthwhile next family must
leave the fixed associated-graded stratum and the fixed-quotient dual-number
thickening class. For the generic-point strategy, graded-ring variation that preserves a
nonfree canonical module remains subject to the [graded Euler bounds](2026-10-27-111719-graded-euler-bounds.md). No all-degree candidate is produced here.

## Canonical implications

The filtered BM48 deformation family and its fixed-quotient exact dual-number
thickenings do not provide a canonical-module counterexample by lengthening
its existing Ext window. The certificate manifest is in
[the computation record](../../../results/commutative-auslander-reiten/bm48-socle-gauge.md).

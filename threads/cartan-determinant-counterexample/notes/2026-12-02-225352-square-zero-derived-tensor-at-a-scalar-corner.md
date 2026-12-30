# A square-zero derived tensor product at a scalar corner

Date: 2026-12-02T22:53:52+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let R be a basic finite-dimensional algebra over any field, of global
dimension at most three. If R has three simples and at least one
diagonal corner is a division ring, then det C(R)=1. The multiplicities
at the other two vertices and the Loewy length are unrestricted. More
generally, keeping a semisimple corner and deleting exactly two vertices
preserves the Cartan sign. We prove this by allowing the multiplication
through the retained corner to have a kernel. That kernel has projective
dimension at most one over the ordinary quotient on both sides, and its
derived tensor square over the quotient vanishes.

## The quotient and the kernel

Let B=eRe be nonzero, H=R/ReR, and I=ReR. The argument applies whenever
B has finite global dimension and

    Torᵢᴮ(Re,eR)=0 for i>0,     pd(Re_B)≤1,     pd(_B eR)≤1.       (1)

In particular B may be semisimple. Define T=Re⊗_B eR and K=ker(T→I)
for the multiplication map. Both eK and Ke vanish since multiplication
is an isomorphism after applying e on either side. This makes K an
H-bimodule. On the left T has a resolution of length at most one by
summands of sums of Re, by inducing a B-projective resolution of eR
and using (1). On the right there is a corresponding resolution by
summands of sums of eR. From the sequences K→T→I and I→R→H and
gldim R≤3 we obtain pd_R K≤1 on both sides: pd_R I≤2, and T has
projective dimension at most one.

For any left H-module N, tensoring the right projective resolution of
T with N gives the zero complex since eN=0. Hence T⊗ᴸ_R N=0. The
two short exact sequences now give

    H⊗_R N=N,     Tor₁ᴿ(H,N)=0,
    Torᵢᴿ(H,N)≅Torᵢ₋₂ᴿ(K,N) for i≥2.                              (2)

Indeed I⊗_R N=0 as a quotient of T⊗_R N, and the long exact sequences
shift the positive degrees. The same conclusions hold on the other side.
Taking N=K and using its left R-projective dimension first yields
H⊗ᴸ_R K≃K and then K⊗ᴸ_R K=0. Applying H⊗_R to its length-one
R-projective resolution gives pd_H K≤1. Similarly pd(K_H)≤1. Finally

    K⊗ᴸ_H K ≃ K⊗ᴸ_H (H⊗ᴸ_R K) ≃ K⊗ᴸ_R K = 0.                       (3)

These arguments work for bimodule complexes by forgetting one action
to check whether a canonical morphism is a quasi-isomorphism.

The quotient H itself has finite global dimension, with gldim H≤7.
By (2) and its right-hand version H⊗ᴸ_R H has homology H in degree
zero and K in degree two, and zero elsewhere. Over H-bimodules there
is a triangle, in homological shifts,

    K[2] → H⊗ᴸ_R H → H → K[3].

For a finite left H-module N put P=H⊗ᴸ_R N, represented by a complex
of H-projectives in degrees 0 through 3. Tensoring the triangle on
the right by N over H gives K⊗ᴸ_H N[2]→P→N→. Applying K⊗ᴸ_H to this
triangle and using (3) identifies K⊗ᴸ_H N with K⊗ᴸ_H P. Each term of
the latter complex has H-projective dimension at most one. It has a
projective representative in degrees 0 through 4, as follows by filtering
P by its terms. Taking the cone in the first triangle therefore gives
a projective representative of N through degree 7.

## Cartan determinant and rank two

For any basic algebra use the length Cartan convention. If Dᵢ is the
simple residue division ring at i, a bimodule X has matrix [X] with
entry dimₖ(eᵢXeⱼ)/dimₖ Dᵢ, whenever these are bimodule corners over
the algebra in question. These entries count left composition factors.
In the quotient the residue division rings at retained quotient vertices
are unchanged. Put C=C(H) and P=[K]. For each column K eⱼ take a
minimal left H-projective presentation of length at most one, and write
A for the matrix of signed projective multiplicities. Then

    P=C A,      P A=0.

The second equality takes Euler characteristics after tensoring on the
left by K, using (3). The Schur complement of C(B) in C(R) is C−P.
Indeed the matrix of the ordinary tensor T on the non-e vertices
is the product of the two cross matrices with C(B)⁻¹ between them.
This follows by a finite B-projective resolution and (1): alternating
projective multiplicities of eReⱼ are C(B)⁻¹ times its composition
column, and tensoring with Re replaces each projective by its old
projective. Subtracting [T] thus subtracts [I]+[K] from the non-e
block of C(R). Since C is invertible, A²=0. Hence

    det C(R)=det C(B) det C(H),
    (C−P)⁻¹=C⁻¹+C⁻¹ P C⁻¹.                                         (4)

Suppose H has exactly two simples. If the two signs for R and B differ,
then det C=−1 by (4), so both diagonal entries of C⁻¹ are strictly
negative. We claim that both diagonal entries of the correction C⁻¹ P C⁻¹
are nonpositive. This is immediate for K=0. Otherwise A²=0 in rank
two implies rank A=rank P=1, so P=u vᵗ with u,v nonzero nonnegative
rational columns. Write J=rad H. The tensor of the right top K/KJ
and left top K/JK over H/J is a quotient of K⊗_H K, hence zero.
These two nonzero semisimple modules have disjoint supports, since
over a division ring two nonzero one-sided vector spaces have nonzero
tensor product. With only two vertices each support is a singleton.

Write a for the vertex of the left top. Outside row a, the entries of
the projective coefficient matrix A=(C⁻¹u)vᵗ are nonpositive since all
left projective covers are supported at a and all other coefficients are
subtracted first syzygies. Thus C⁻¹u is nonpositive off a and is positive
at a, since C(C⁻¹u)=u is nonnegative and nonzero. Dually vᵗC⁻¹ is
nonpositive off the other vertex and positive there. To see the
normalization on the right, put Δ=diag(dimₖ Dᵢ). Right projective
presentations, stacked as rows, give ΔP=B'ΔC, where B' is the signed
matrix of right projectives. Thus PC⁻¹=Δ⁻¹B'Δ has its signs unchanged.
The products of corresponding entries of C⁻¹u and vᵗC⁻¹ are nonpositive,
proving the claim. By (4) both selected diagonal entries of C(R)⁻¹
are strictly negative.

For any simple Sᵢ, let b₀,b₁,b₂,b₃ denote the multiplicities of
its own projective cover in its minimal R-resolution. Then b₀=1 and

    1−b₁+b₂ ≥ 1.                                                       (5)

Indeed pass to the local quotient O=R/R(1−eᵢ)R. Tensoring the
resolution with O leaves a sequence O^{b₂}→O^{b₁}→O→Sᵢ→0 exact
from O^{b₁} onwards. The degree-one Tor vanishes because the defining
idempotent ideal tensored with Sᵢ vanishes, being a quotient of a sum
of right modules (1−eᵢ)R. Taking lengths proves (5). Thus negativity
of (C(R)⁻¹)ᵢᵢ forces b₃>0. Both omitted simples consequently have
nonzero self-Ext³.

This is impossible for a finite-global-dimension corner B. In the
subcategory of Dᵇ(R) with cohomology supported on the omitted pair,
the two-column maximum test applies to the ordinary finite-length heart:
each diagonal would attain the column maximum three. Concretely the
cone X of Re⊗ᴸ_B eReᵢ→Reᵢ lies in that subcategory and has Hom to
shifts of its simples only in degree zero, nontrivially at its own
simple. Its top cohomology degree is zero by taking a simple quotient.
At bottom degree l≤0, take a simple subobject S of Hˡ(X). The map
Hom(X,S[3−l])→Ext³_R(S,S) is onto by truncation and the vanishing of
all degrees above three, contradicting the defining Hom property.
This finishes the proof. It also gives the three-simple assertion by
taking e at the division corner. Neither the no-loop theorem nor a
splitting of the residue division rings over k is needed.

## Connective differential graded version

The same square-zero argument applies to any proper connective
differential graded algebra Q with homology H in degree zero and K
in degree one only. Assume H is basic finite dimensional, and the
simple right and left H-modules have Tor over Q concentrated in
degrees at most three for every pair. This bound holds for every pair
of finite H-modules by composition filtrations. Use a nonnegative
homological model of Q, and inflate discrete H-modules along Q→H.
The triangle K[1]→Q→H→ of Q-bimodules replaces the two short exact
sequences above. Indeed the positive truncation of Q has a single
homology bimodule K, with action factoring through H, hence represents
K[1] over Qᵉ. Tensoring on either side with any discrete H-module
gives (2) with Q in place of R, since the derived tensor of connective
modules over a connective algebra is connective.

Formula (2) bounds Tor over Q from K against any discrete module in
degrees ≤1, on both sides. It gives H⊗ᴸ_Q K≃K≃K⊗ᴸ_Q H, and gives
K⊗ᴸ_H K=0 as in (3). Moreover Tor over H from K against a simple
agrees with Tor over Q, so K has H-projective dimension ≤1 on both
sides. The quotient bound gldim H≤7 follows as before. In that proof
P=H⊗ᴸ_Q N has an H-projective representative in degrees 0 through 3:
its derived reduction against the right simple top is the Tor over Q
against N and vanishes outside that interval. These groups are finite
in each degree by the connective projective-cover construction for
proper Q (iteratively cover H₀ of the connective fiber). A minimal
projective model over the ordinary algebra H therefore gives the stated
bound. We conclude in all ranks that the Peirce Euler determinant of
Q, normalized by the left residue dimensions, equals det C(H).

In rank two this determinant is one. To repeat the rank-two contradiction,
use the simples of H in the standard heart of D_fd(Q). They have no
positive Hom above degree three: field duality identifies Ext against
a left simple with the dual of Tor against the dual right simple.
In place of (5), take the minimal Q-projective cell resolution of a
simple. Its projective counts equal the simple Tor multiplicities,
and its alternating count column is the corresponding column of
(C−P)⁻¹. In a connective cover tower the generators at step r give
copies of indecomposable summands of Q shifted by r, with multiplicities
detected by reduction against the top; the Tor bound terminates the
tower after step three. After extension to H each cell becomes the
matched ordinary projective. Its minimal differential in adjacent
degrees is radical (equivalently the complex reduces to zero
differentials on the simple top). Its homology in degrees zero and one
is the simple and zero respectively by (2). Tensor the resulting
partial presentation over H with its single-vertex local quotient O.
Degree one remains exact because Tor₁ᴴ(O,Sᵢ)=0. The length argument
again proves (5). Thus both diagonal Ext³ must be nonzero if the
Euler determinant is negative. The indecomposable summand of Q indexed
by either vertex supplies the object X with Hom to the simples only
in degree zero; here idempotent splitting is in the perfect category.
The same bottom cohomology argument gives the contradiction.

## A principal-minor test without a Tor hypothesis on the corner

Let R be basic of global dimension at most three. For any proper finite-global-dimension corner eRe, at least one omitted vertex i satisfies (C(R)⁻¹)ᵢᵢ≥1. Indeed (5) would otherwise give nonzero self-Ext³ at every omitted simple. The same bottom-cohomology argument works for any nonempty number of omitted vertices, using X from any one of them. It needs only finite global dimension of the corner to keep X bounded. The result includes e=0 by taking X to be a projective. In particular every negative R of global dimension three has an (n−1)-vertex principal Cartan minor strictly negative, by the cofactor formula. In the three-simple case at least one pair i,j then satisfies Cᵢⱼ Cⱼᵢ>Cᵢᵢ Cⱼⱼ.

If precisely two vertices are omitted and det C(R) and det C(eRe) have opposite signs, the Schur complement at e has negative determinant. Its inverse consists of the corresponding entries of C(R)⁻¹, one diagonal of which is positive by the test. Hence the other diagonal of the Schur complement itself is strictly negative. This conclusion applies even when the crossing modules have long resolutions over eRe.

In the connective dg setting, allow arbitrary finite homology amplitude and retain the simple Tor bound three. The partial-presentation proof of (5) only needs Tor₁^Q(H,S)=0, which holds for any connective Q: the fiber of Q→H is concentrated in strictly positive homological degrees. Using a summand of Q as X again gives at least one positive diagonal in the inverse signed Euler matrix. Consequently a two-simple such algebra with nonnegative signed Euler diagonal entries has determinant one. A negative unit in arbitrary homology amplitude would require a strictly negative Euler diagonal.

## Consequences for constructions

At global dimension three a split basic three-simple counterexample
must have every diagonal Cartan entry at least two, in arbitrary Loewy
length. This also holds for nonsplit basic algebras in the
composition-multiplicity convention. With any number of vertices,
a negative example having a semisimple corner gives an ordinary
negative quotient of smaller rank and global dimension ≤7. For
two-stage dg realization, a change of Cartan sign from its ordinary
degree-zero algebra requires some nonzero simple Tor above degree three.

Related arguments include the [Ext test for two-vertex deletions](2026-12-02-221831-ext-degrees-at-a-two-vertex-deletion.md)
and the [positive determinant at Tor dimension two](2026-11-19-135149-derived-tor-dimension-two-forces-positive-euler-determinant.md).

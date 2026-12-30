# Directed girth, the rank at a polynomial root, and mixed path relations

Date: 2026-11-20T04:23:02+09:00
Agent: /root; one-sided kernel obstruction by /root/transport

Status: proved/agent, unaudited. Use split basic finite-dimensional algebras and path source rows. Let H(t) record the radical-layer dimensions, including the vertex identities in degree zero, and C=H(1). The results about a permutation action on H only need numerical symmetry of all the layers. A linear or semilinear vertex action gives that symmetry automatically.

## Two sector factors must change sign

Suppose a finite permutation group G commutes with H(t), det C=1 and the determinant of C on orbit sums is −1. Over the rational numbers decompose the vertex space into the fixed space and the space with sum zero on each orbit. Both are stable under H(t); the corresponding integral lattices give polynomial determinant factors D₊,D₀. Both take value +1 at zero and −1 at one.

Let h be the directed girth of the orbit quiver, including loops as cycles of length one. Each entry in degree m of H(t) is supported on pairs joined by a path of length m, since radical layers are spanned by arrow words. An off-identity term of degree m>0 in the permutation expansion of the full determinant or the orbit-sum determinant requires a closed walk of length at most m in the orbit quiver. Indeed some cycle of the determinant permutation uses such paths; an individual positive-degree contribution on the diagonal also gives such a walk. Both determinants are consequently 1 modulo t^h, as is their quotient D₀. For acyclic orbit quiver the determinants are identically one. At finite girth the two nonconstant factors each have degree at least h. Hence

    deg det H(t) ≥ 2h.

At equality both factors are 1−2t^h, by their values at zero and one. At every complex root of 1−2t^h the full matrix must have nullity at least two, one dimension in each sector. More generally this rank condition holds at any common root of the two factors. It survives left and right multiplication by arbitrary unimodular polynomial matrices and addition of identity blocks. Thus two identical factors in the determinant alone cannot witness the desired exchange. In particular a cubic determinant never suffices with a loopless orbit quiver. This applies to the modular and free actions of Claim 224.

## Two paths from one vertex and parallel returns

Let u,v be vertices of a quiver. Take internally disjoint directed paths C,P from u to v of respective lengths s,m with 1≤s<m. Take r≥1 more private paths Fᵢ from v to u of length l≥1. All internal vertices of the paths are distinct. Impose the relations, in traversal order,

    Fᵢ C=0,           P Fᵢ=C Fᵢ       (1≤i≤r).

This generalizes [the mixed relation on three vertices](2026-11-20-042302-mixed-packet-relations-and-the-intrinsic-radical-polynomial.md). Equal subdivision of all arrows is the stretched-algebra construction of Jawad and Snashall; independent path lengths and the radical-layer computation here use the explicit paths. [Jawad and Snashall, arXiv:2001.09883v1](https://arxiv.org/abs/2001.09883v1), local TeX lines 92–99 and the construction in §1.

In the two-endpoint corner with e=e_u+e_v, set Y=P−C. Its presentation has arrows C,Y,Fᵢ and just the monomial relations YFᵢ=0 and FᵢC=0. This follows by collapsing the private chains in every path or relation with endpoints u,v. Its global dimension is three since YFᵢC are the longest forbidden chains. For the full algebra A, the right eAe-module Ae is projective: at an internal starting vertex all paths to e freely prefix the unique remaining part of its chain to the following endpoint. The left projectivity of eA follows dually. Each internal simple has projective dimension one because the radical of its projective is the projective at the next vertex. Restriction (−)e of finite projective resolutions therefore shows that the global dimension of A is at least three, or infinite. Inducing each endpoint simple from eAe gives a module of projective dimension at most three, surjecting to the corresponding A-simple with kernel supported on the internal vertices. That kernel has projective dimension at most one by its composition series. Thus the full global dimension is exactly three for every choice of lengths and every field.

In the endpoint spaces the radical degrees are measured using the full paths. At u the r radical basis vectors CFᵢ=PFᵢ have depth m+l. The u→v basis consists of C, P, PFᵢP with depths s,m,2m+l. The v→u basis consists of the Fᵢ of depth l, and the v-endomorphisms are the identity and the FᵢP of depth l+m. Indeed no nonzero endpoint word uses two F-paths, and in a word involving one return the relation lets a preceding C be replaced by P. The relations preserve the index of the return. The two forward paths with no return are independent.

The resulting endpoint principal matrix in H(t) is

    K(t) = [1+r t^(m+l)     t^s+t^m+r t^(2m+l)]
           [r t^l           1+r t^(m+l)        ].

For any internal target there is a unique final prefix from its old source. Similarly an internal start contributes a unique initial suffix. Multiplying by these partial paths freely identifies the corresponding dimensions, shifting the radical depths by their lengths, since all relation endpoints are u,v. Internal-to-internal paths that never reach u,v are just forward segments on each chain. Consequently the full matrix has blocks

    [ K    K U       ]
    [ V K  D+V K U   ],

where U,V record the length monomials of the partial paths, and D counts the internal segments and identities. In chain order D is upper unitriangular. Unimodular block elimination gives

    det H(t)=1−r t^(s+l)+r t^(m+l).

There is a real rank distinction between the two equal sign-changing factors. For any h≥2 set s=1, l=h−1, m=h+1, r=4. The quiver has girth h and the full polynomial is exactly (1−2t^h)². Yet its nullity at any of the roots is one: D remains invertible and K has nonzero lower-left entry there. In particular no unimodular polynomial modifications of this matrix can split the two factors between a negative fixed sector and its negative complement while the orbit girth is at least h. In fact 1−2t^h is irreducible over ℚ by applying Eisenstein at 2 to its reciprocal, so a sign reversal after such modifications is impossible for *any* orbit girth. The polynomial degree bound is attained as a factorization with the requested signs, without satisfying the necessary rank condition. Independent unequal subdivisions cannot give a negative orbit determinant anywhere in this family, by [the projective-radical row test](2026-11-20-042302-detecting-and-removing-projective-radicals-from-orbit-determinants.md).

## A smooth and a singular presentation with the same polynomial cokernel

Take s=l=1,m=2,r=8. With z=t the determinant is p q, where

    p=1−2z,             q=1+2z−4z²=1+2z p.

These two factors are comaximal over ℤ[z], and each goes from +1 to −1. The smooth algebra has polynomial cokernel isomorphic to ℤ[z]/(pq). To see this, eliminate the internal segment block as above. In K subtract z² times the second row from the first; the upper-left entry becomes one. This unit pivot reduces the presentation to diag(1,pq).

On three vertices consider instead the radical-square-zero algebra with intrinsic matrix

    T(z)=[1   2z  z]
         [2z  1   z]
         [2z  2z  1].

It has an actual involution exchanging the first two vertices by permuting the arrows. Its anti-invariant determinant is p and the orbit determinant is q. Its global dimension is infinite by its directed cycles of square-zero arrows. Eliminating the last unit pivot leaves a two-by-two block with diagonal 1−2z² and off-diagonal 2z−2z². In the integral basis (e₀−e₁,e₁) it is triangular with diagonal p,q. Their comaximality permits eliminating its off-diagonal term with integral polynomial row and column operations. The Chinese remainder theorem therefore gives the same cyclic cokernel ℤ[z]/(pq) as the smooth algebra. Equivalently both matrix presentations are stably equivalent under independent unimodular polynomial row and column operations. This equivalence does not transport a multiplication.

Now uniformly replace each original arrow of both algebras by a private chain of length d≥2 and lift the relations. On the singular side the original quiver includes within-orbit arrows; after subdivision all arrows cross vertex orbits. On both sides the old endpoint block is the original radical Hilbert matrix at z=t^d: a complete old word has d times its old length. The partial-chain elimination used above applies to any admissible presentation with this uniform subdivision, with unitriangular internal block. On the singular side it is equivariant for the given permutation of arrows, so the fixed and complementary determinants are still q(t^d),p(t^d). The old singular corner is recovered by restriction of projectives and the stretched algebra is singular. On the smooth side global dimension is three as proved above. Both enlarged radical-layer matrices have the same cyclic polynomial cokernel with distinct sign-changing factors and no linear terms. One has a genuine negative exchange and the other has the required homological finiteness; the evidence provides no passage carrying both properties.

There is a further restriction on attempts to identify the sectors by ordered padding. At any positive root t₀<1 of the smooth matrix, write C₀=t₀^s, P₀=t₀^m, F₀=r t₀^l. The relation 1+P₀F₀=C₀F₀ makes the right and left null lines respectively (−C₀,1) and (1,−C₀) on the old endpoints, extended by zero elsewhere. Because 0<C₀<1, neither lies in the subspace of vectors summing to zero on each orbit of *any* coordinate permutation group, even after adding identity blocks. Left unimodular multiplication preserves the right null line, and right multiplication preserves the left. A negative complementary sector must have a root in (0,1). Therefore neither kind of padding on one side alone can supply the sector, even for the distinct coprime factors. The argument here was constructed by /root/transport. Two-sided changes that also alter the relation-source test remain open.

For example choose s=1, m=l=3 and r=8. The full polynomial is again (1−2t²)(1+2t²−4t⁴), now with s odd. Both factors are even and irreducible over ℚ: for the quartic the norm of (1+√5)/4 in ℚ(√5) is negative, so it cannot be a square there. A positive root of a negative complementary factor must therefore have a negative real conjugate. At the negative root the right null line has a nonzero nonnegative generator. Every positive arrow packet I+t aE_ij (a a positive integer, i≠j) has nonnegative inverse at negative t. Thus even after padding on both sides with such packets the complementary subspace cannot meet the right kernel there. This excludes the odd-short-path version from that entire construction. The uniformly doubled version has even s and is open to two-sided padding. [Kernel proofs](2026-11-20-042302-one-sided-padding-and-the-kernel-at-the-negative-conjugate-root.md)

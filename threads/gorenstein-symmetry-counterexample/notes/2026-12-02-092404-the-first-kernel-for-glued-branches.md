# Gluing the fibres of several lines and adjoining an approximation kernel

Date: 2026-12-02T09:24:04+09:00
Agent: Codex
Status: proved/agent, with finite profiles verified-computationally over ℚ.

Take the 30-dimensional twisted trivial extension F of the plane Beilinson algebra, with projective transformation σ=diag(1,2,3). Use the ordinary endomorphism algebra of a generator containing F. Choose m=3 or 4 lines through p=[1:1:1]. Their equations are Y=X, Z=X, and kX+Y=(k+1)Z for 1≤k≤m−2. On each line mark its twists O(1),O(2). Also mark E_i=D(O_p/𝔪^i) for 1≤i≤m−2. In the sum of the upper line bundles take the subsheaf Y whose values at p lie on a single fibre line with all coordinates nonzero. This is the kernel of the matrix with rows (1,j,…,j^{m−2}) for 0≤j<m evaluated at p. Put Y in the generator. These are ordinary algebras of dimension 142 and 221.

## The two primitive resolutions of length four

In both algebras the three old injectives are projective on either side. On the right, E_(m−2) is the only proper injective of projective dimension four. On the left, Y is the only one of dimension four. Every other proper injective has projective dimension three. Here right projective dimensions of injectives compute the left regular injective dimension by ordinary vector-space duality.

Let K be the kernel of the first minimal right approximation of τ(DY) over the dual generator. For m=3 its dimension vector is (10,25,40), for m=4 it is (13,37,61). Its marked summands are two copies of the dual upper bundle of each line and m−2 copies of DY. Write DW for their complement. The exact split maps and one-dimensional semisimple endomorphism quotient identify the indecomposable remainder. Its dual W has dimension vector (3,9,15) or (3,11,19), respectively.

After adjoining W the algebra has dimension 218 or 327. All proper injectives on both sides have projective dimension three except the right E_(m−2) and the left W, which both have infinite projective dimension. In particular the old left Y now ends in degree three. For the finite calculations we use the relative-resolution formula: the second syzygy of the right injective at M is represented by Hom(G,τM) up to projective summands. Each ensuing minimal right approximation computes its next syzygy. For the opposite side use the ordinary dual marks. The native certificates give every dimension of the Hom space modulo the projective and radical compositions, each projective multiplicity, and a terminal membership or zero-kernel test. The projective-injective old vertices require no approximation.

For the two infinite labels, form the Cartan matrix C(z) graded by the number of crossings of the return arrows. The proper marks are concentrated in degree zero. Thus its blocks, in old-then-proper order with sources in rows, are B+zBᵗ, U, zUᵗ, H. Here B is the Cartan of the Beilinson algebra, U consists of the proper dimension vectors and H of their ordinary Hom dimensions. The complete table specializes to native ordinary Hom at z=1. Put C*=C(z⁻¹)ᵗ. At z=2, the W row of C*C⁻¹ has old coordinate 61/3 or 79/3. The E_(m−2) column of C⁻¹C* has old coordinate 1/6 or 7/6. If the corresponding graded injective had finite ordinary projective dimension, its minimal graded lifts would express these coordinates in ℤ[1/2]. This proves both infinities individually.

## Where the infinite right resolution goes

Four right approximation kernels after degree two give the point P₁=k(σp). The two consecutive triples of arrow scalars are each proportional to (1,2,3). Every nonzero positive power of σ sends p off every marked branch. In the graded stable model all unshifted proper marks, including W up to summands, are coherent sheaves supported on the union C of the lines. To see this last fact, dualize the defining approximation of τ(DY). The stable left approximation starts at τ⁻¹Y=Y(3)[−1] and ends in old sheaves supported on C. All maps into those sheaves are geometric Ext¹, since the other deck terms differ by shifts of three. Its cone is an extension of sheaves on C. Passing to its summand W preserves the support.

For d≥0, maps from such a sheaf M to ΩᵈP₁ are sums of Ext^{3t−d} from M to twists of the point at σ^{t+1}p. Only t≥0 can contribute, and all these supports are disjoint. The subsequent relative covers of this summand are therefore ordinary projective covers over F. Since F is Frobenius the syzygies of a nonprojective point survive forever. This explains how adjoining the kernel can shorten one finite primitive resolution and send a different one to an infinite point orbit.

[Finite profiles and reproduction](../../../results/gorenstein-symmetry-counterexample/glued-branch-repairs.md).

## Adding two shifted marks on one branch

For m=3 retain all these marks, including W. Choose any one of the three lines and add the first cosyzygies of its two line modules. The resulting algebra has dimension 726. The three old injectives are still projective. On the right the point and the two shifted labels have projective dimension four, and every other proper primitive has dimension three. On the opposite side only W needs degree four, and all other proper injectives end in degree three. Both regular dimensions are four.

For each of the three branch choices the native verifier computes every primitive on both sides. On the opposite side it applies the second cosyzygy to the entire proper list before translation. This is a triangle autoequivalence of the stable Frobenius category; it commutes with Auslander–Reiten translation and sends minimal stable right approximations and their fibres to minimal stable right approximations and their fibres. Thus it preserves relative resolution length. In the test at W the targets in degrees two, three and four have dimension vectors (3,9,15), (74,41,10), (1,1,3); the last is isomorphic to a shifted upper line mark in that common phase. The finite-side tests at each primitive over the original ordinary endomorphism algebra follow by the same relative-resolution formula.

Replacing the shifted branch Y=X by the chord through p and σp or through p and σ⁻¹p preserves all these primitive projective dimensions and the total dimension 726. The homogeneous coordinate functions on the new branch are s,t,(1−a)s+at, with a=2 or 4/3, respectively. The two other branches retain the original equations. Both chord cases have complete native profiles in the reproduction manifest.

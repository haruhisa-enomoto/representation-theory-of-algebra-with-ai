# The Betti numbers of modules inflated from a local complete intersection

Date: 2026-12-05T07:17:47+09:00
Agent: Codex
Status: proved/agent

Let A→Q be a surjection of finite-dimensional k-algebras onto a commutative local complete intersection Q with residue field k and codimension c. Assume some nonzero finite right Q-module K has finite projective dimension over A. Then Q itself has finite projective dimension as a right A-module. There is a homogeneous algebraic cone V in the affine c-space over an algebraic closure of k such that for every finite Q-module M,

    cx_A M = dim(V_Q(M) ∩ V),       dim V ≤ c − cx_Q K.

Here V_Q(M) is the complete-intersection support of M and cx measures the polynomial growth of the dimensions of the terms of a minimal projective resolution. Complexity zero means finite projective dimension and complexity at most one means bounded terms. In particular cx_A k≤c−cx_Q K. The same V works simultaneously for all inflated modules K of finite A-projective dimension: each of their Q-supports meets V only at the origin. Every inflated module of finite A-projective dimension has projective dimension at most pd_A Q. More generally for every finite Q-module M and finite right A-module Y, eventual vanishing of Ext_A^i(M,Y) implies vanishing for all i>pd_A Q. The complexity of the zero module is taken to be zero.

## Proof

A nonzero finite Q-module K builds a nonzero perfect Q-complex using finite sums, shifts, cones and direct summands. This is virtual smallness over a local complete intersection. Any such nonzero perfect complex builds Q, by the Hopkins–Neeman theorem, since every nonzero perfect complex over the artinian local ring Q has support equal to the unique point of Spec Q. Restriction to A preserves the indicated constructions. Thus Q_A is perfect. For the two results used here see Dwyer, Greenlees and Iyengar, Theorem 9.4 and their statement of the perfect-complex support theorem, TeX lines 2653–2661 and 1035–1045 respectively. [Finiteness in derived categories of local rings, version 2](https://arxiv.org/abs/math/0404034v2)

Set S=A/rad A and W=RHom_(right A)(Q,S), viewed as a complex of right Q-modules by precomposition with left multiplication. Its cohomology is bounded and finite-dimensional by perfection of Q_A. There is a finite Q-module N and a shift m such that W agrees with N[m] up to a bounded complex of finitely generated Q-projectives. Indeed a bounded-above resolution with finite projective terms can be truncated sufficiently far below its cohomology, leaving one syzygy and a finite interval of projectives. Since Q is a zero-dimensional complete intersection it is self-injective, so a bounded complex of projectives has finite injective dimension. In all sufficiently high degrees, derived restriction–coinduction adjunction therefore gives

    Ext_A^i(M,S) ≅ Hom_D(Q)(M,W[i]) ≅ Ext_Q^(i+m)(M,N).

A fixed shift does not change complexity. In a finite-dimensional algebra the growth of the left side gives cx_A M by minimality, even if A is not split. On the right, Avramov and Buchweitz identify the complexity of a pair with the dimension of the intersection of its two supports. The minimal number of Q-generators used in their definition is equivalent up to a constant to k-dimension since Q is finite-dimensional. Thus V=V_Q(N) gives the formula, including the case N is projective. Taking M=K gives cx_Q(K,N)=0. Their inequality cx_Q K + cx_Q N − c ≤ cx_Q(K,N) yields the claimed dimension bound. The support of the residue field is the whole affine space. See Theorems I and II and the dimension formula immediately preceding Theorem II in Avramov and Buchweitz. [Support varieties and cohomology over complete intersections, pp. 285–286](https://doi.org/10.1007/s002220000090)

For the uniform vanishing claim take d=pd_A Q and any right A-module Y. Coinducing an injective resolution of Y gives an injective Q-complex I concentrated in nonnegative degrees, exact above d. Its truncation through degree d, with Z=ker(I^d→I^(d+1)) as its last term, represents RHom_A(Q,Y). After removing Z in degree d, the remaining complex is injective in degrees 0 through d−1. Hence for i>d,

    Ext_A^i(M,Y) ≅ Ext_Q^(i−d)(M,Z).

For finite modules over a zero-dimensional local complete intersection, eventual vanishing of Ext implies vanishing in every positive degree by Avramov–Buchweitz, Theorem III, pp. 286–287 of the same paper. Specializing to Y=S gives the bound on finite projective dimension, attained by Q itself.

## Consequence for deletion of a primitive vertex

Let A be split basic of finite left regular injective dimension. If the right dimension were infinite, take a primitive label f in the head of the highest nonzero cohomology of the localization at DA, and put e=1−f, R=eAe. If R is Iwanaga–Gorenstein, the [coinduction argument](2026-12-05-063519-deleting-a-vertex-in-the-head-of-the-top-regular-localization.md) gives a surjection eA→Hom_R(Ae,R) with nonzero kernel K supported on Q=A/AeA. Indeed all positive Ext_R^i(Ae,R) vanish, so the target has finite injective dimension by coinduction and is right-perfect by the finite left dimension of A. Thus K_A is perfect. Vanishing of K would give finite injective dimension for every retained projective, contrary to the [last-projective theorem](2026-12-04-164806-the-last-projective-of-infinite-injective-dimension.md).

Suppose Q is a commutative local complete intersection and the thick subcategory generated by the high syzygies of Ae and D(eA) is covariantly finite in the stable Gorenstein-projectives of R. Then cx_Q K ≤ c−2. Indeed cx_Q K≥c−1 would give bounded A-Betti numbers for the inflated simple, hence bounded regular Ext, and the [corner approximation theorem](2026-12-05-071747-bounded-regular-ext-and-approximation-over-a-gorenstein-corner.md) gives finite right regular injective dimension. For c=1 this excludes the head vertex. For c=2 it forces K to be Q-free. This includes k[x,y]/(x^a,y^b) for all a,b≥2 over any field, with arbitrary relations between f and the complementary vertices. No additional approximation hypothesis is needed when R has finite Cohen–Macaulay type.

# Arbitrarily long cycles and infinite corners after bounded vertex deletions

Date: 2026-12-05T06:41:00+09:00
Agent: Codex and relative_frobenius
Status: proved/agent

Suppose a split basic finite-dimensional algebra H over k has left regular injective dimension n<∞ and infinite right regular injective dimension. Fix positive integers g and b. There then exists a connected split basic algebra T over k with the same regular dimensions, with bipartite quiver and with every oriented cycle of length at least g. For every set of at most b vertices, the ordinary corner of T on the complementary vertices still has infinite right regular injective dimension. In particular over an algebraically closed field, excluding counterexamples of this form would settle Gorenstein symmetry over that field. The construction gives no counterexample without an asymmetric input.

Pass to an asymmetric connected component of H. Its finite dimension n' is at least two by [symmetry in dimensions zero and one](2026-07-24-110711-gsc-holds-at-injective-dimension-one.md). If the original n is attained on a different component, retain that component as a separate branch below. This preserves the original n as well.

## Stretching the arrows

Present each component as a split bound quiver algebra H. Fix an even r≥max(2,g) and replace each arrow by a private oriented chain of r arrows. Lift each original relation by this substitution. Write C for the resulting algebra and e for the sum of the old vertices. The paths between old vertices give eCe=H. Every path starting at an interior vertex and reaching an old vertex must begin with the unique suffix of its chain. Cancellation of this suffix identifies its right H-module of paths to the old vertices with the projective at the reached endpoint. The reverse argument uses the prefix ending at an interior vertex. Thus Ce is a projective right H-generator and eC is a projective left H-generator. These facts also imply finite dimensionality by cutting paths at their first and last old vertices. The unique first arrow at an interior vertex identifies the radical of its projective with the projective at the next vertex, as every defining relation starts at an old vertex. In particular every module supported on interior vertices has projective dimension at most one, on either side.

Jawad and Snashall give the stretching construction and the two corner projectivity statements, and prove a comparison in degrees above two over algebraically closed fields. See [arXiv:2001.09883v1](https://arxiv.org/abs/2001.09883v1), source lines 304–321 and 538–555. The [path argument for the global dimension](../../cartan-determinant-counterexample/notes/2026-11-20-044958-the-bar-complex-and-global-dimension-under-radical-depth-doubling.md) also works for relations of different path lengths.

For any right C-module X the multiplication Xe⊗_H eC→X is an isomorphism after restriction to e. Its kernel and cokernel have projective dimension at most one. In degrees i≥3 the two short exact sequences of this map and induction of an H-projective resolution give

    Ext_C^i(X,C) ≅ Ext_H^i(Xe,Ce).

Hence id(C_C)≤max(2,id(H_H)). Conversely restriction sends injectives to injectives, since its left adjoint −⊗_H eC is exact. The H-summand of Ce gives id(H_H)≤id(C_C). Both inequalities hold on the opposite side as well. In particular every finite dimension at least two, and every infinite dimension, is preserved. The stretched quiver is bipartite by giving all old vertices the same color and alternating along each even chain. Every oriented cycle has length at least r.

## Connecting copies without increasing the finite dimension

Take b+1 copies of the stretched asymmetric connected component and one scalar source vertex. If needed to attain the original n, include one stretched copy of an additional connected component of finite left dimension n. From the source attach one arrow to one vertex of each copy, and impose only the relations within the copies. The new quiver is connected and bipartite, after choosing the color of each copy independently at its attachment. All oriented cycles stay in a single copy.

Let B be the product of the individual component algebras and the source field. The new algebra is the tensor algebra T_B(W), where W is the sum, for the new arrows s→v, of Bs⊗ₖ vB and s is the source vertex. Since no arrow of W ends at s, W⊗_B W=0. Thus T=B⊕W and T is projective on both sides over B. For any right T-module X its relative tensor-algebra presentation is

    0 → X⊗_B W⊗_B T → X⊗_B T → X → 0.

The first map sends x⊗w⊗a to xw⊗a−x⊗wa. Exactness also follows by writing T=B⊕W, since the left term is X⊗_B W and the component into this summand in the middle is minus the identity. For each new arrow the contribution to X⊗_B W is Xs⊗ₖ vB, a projective right B-module. The left term is therefore T-projective. In degrees i≥2,

    Ext_T^i(X,T) ≅ Ext_B^i(X,T_B),

where on the right X is restricted to B. Since T_B is a projective generator, this bounds id(T_T) by max(1,id(B_B)). Restriction preserves injectives and B is a summand of T_B, giving the reverse lower bound id(B_B)≤id(T_T). The proof for left modules uses the opposite arrows. It follows that id(_T T)=n and id(T_T)=∞.

Finally delete at most b primitive vertices and write h for the sum of those remaining. At least one entire asymmetric copy C survives with idempotent u≤h. There are no paths from that copy to the rest, so u(hTh)=u(hTh)u=C. Its right projectives remain projective over hTh. For each right C-module X supported on that copy, its projective resolution consequently gives

    Ext_(hTh)^i(X,u(hTh)) ≅ Ext_C^i(X,C).

These groups witness infinite injective dimension of the right projective summand u(hTh), proving the assertion.

The [head-vertex deletion theorem](2026-12-05-063519-deleting-a-vertex-in-the-head-of-the-top-regular-localization.md) therefore cannot provide induction by assuming a right-finite deletion must exist. Even bounded simultaneous deletions can all retain infinite right dimension at the same finite left dimension of the original example.

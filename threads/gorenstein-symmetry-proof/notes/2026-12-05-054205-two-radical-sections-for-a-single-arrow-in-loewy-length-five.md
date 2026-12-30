# A single arrow in the loopless two-vertex case

Date: 2026-12-05T05:42:05+09:00
Agent: length_five
Status: proved/agent. Independent audit deferred. Owner check pending.

Let A be split basic with two vertices and no loops. Write paths in travel order. Write J=rad A. If J⁵=0 and there is at most one arrow in one direction between the vertices, A satisfies Gorenstein symmetry. The number of arrows in the other direction is unrestricted, as are the relations and the field. There are two different orientations relative to the left regular socle.

Suppose the left regular dimension is finite and positive. Write e for its single left socle vertex and f for the other. The zero-dimensional self-injective case is immediate. Every nonzero left ideal contains a nonzero simple submodule, so eAz≠0 for nonzero z∈A. Also fJ⁴=0 since J⁴ belongs to the left socle. The case of a missing arrow direction is hereditary. Finite right dimension implies finite left dimension by applying the same argument to Aᵒᵖ.

## One arrow starting at e

Suppose x is the only arrow from e to f. Every path from e to f ends in x, so if z∈fA satisfies xz=0 then eAz=0. Hence left multiplication by x embeds fA in eA. Its image is eJ since every path of positive length starting at e begins with x. In particular eAf=x(fAf) is a free right fAf-module of rank one. The [single-vertex deletion theorem](../CLAIMS.md#41-one-vertex-descent-of-the-full-regular-perpendicular), retaining f, descends any asymmetry of A to fAf. An Artin local algebra satisfies symmetry, since every finite module of finite projective dimension is projective on either side. This part holds with no bound on radical length.

## One arrow ending at e

We prove a stronger statement independent of a finite regular dimension. If y is the only arrow f→e, J⁵=0 and fJ⁴=0, then the right little finitistic dimension of A is finite.

For a finite right module Z, let N=ΩZ⊂PJ in a minimal projective cover P→Z. Put L=N∩PJ³ and H=N/L. These are submodules of PJ³ and PJ/PJ³, respectively. We show that, as P and N vary, L and H belong to additive closures of fixed finite modules. The same statements hold for every submodule of each of the two ambient sections, independently of how it arose.

First consider PJ³. Its square radical action is zero, since J⁵=0. All products by arrows x:e→f vanish here. Indeed the only possibly relevant cubic inputs end at e and therefore start at f by alternation. Their products belong to fJ⁴=0, while quartic inputs are killed by all arrows. Thus PJ³ and every submodule factor through the path algebra on the two vertices with just y:f→e. Every finite module over that algebra is a direct sum of the two simples and copies of the one nonzero arrow representation, by taking bases for a linear map.

Now consider PJ/PJ³. This module and its submodules have square-zero radical action. For such a two-vertex module V the choices of complements to (VJ)e in Ve and (VJ)f in Vf separate the two arrow families. Its nonsimple indecomposable summands therefore come from independent tuples of maps from the top at e to the radical at f and from the top at f to the radical at e. The latter family consists of the single map y and supplies only the three preceding types.

The action of the former family on the ambient PJ/PJ³ factors through the degree-one projection of (PJ/PJ³)e to (PJ/PJ²)e. Decompose P into vertex projectives, with m copies of fA. Since y is the sole arrow ending at e, this degree-one target is kᵐ. Put D=fJ²f/fJ³f, spanned by d_x=yx modulo J³ for all arrows x:e→f. The subspace of (PJ²/PJ³)f coming from the m copies is kᵐ⊗D, and right multiplication by x on a vector with degree-one component u gives u⊗d_x. This calculation uses the associated graded section only in degrees one and two and hence requires no presentation by homogeneous relations.

For every submodule H⊂PJ/PJ³ let U be the image of He in this kᵐ. The joint images of the x's span U⊗D. The rest of He in the kernel of the projection is killed by every x, and the image of y in He lies in that kernel. Choose a linear section of He→U and split the complementary kernels at the two vertices. The e→f part of H with nonzero arrow action consists precisely of dim(U) copies of the fixed tuple k→D, 1↦d_x, when D≠0. When D=0 all those maps vanish. The f→e part is a single linear map, and unused vector spaces at either vertex are simple summands. This yields the asserted finiteness of possible indecomposable summands of H.

Take a projective cover P_H→H over A. Pulling back along N→H splits the extension of P_H by L and gives an exact sequence 0→Ω_A H→L⊕P_H→N→0. There is one finite U_A such that both input terms belong to add(U_A), by the preceding finite lists and additivity of minimal projective covers. For finite pd Z>0 the right Igusa–Todorov inequality gives pd N≤1+ψ_A(U_A). Thus findim(right A)≤2+ψ_A(U_A). Finiteness of the right little finitistic dimension and finiteness of the left regular injective dimension imply finiteness of the right regular injective dimension by the [cosyzygy criterion](../CLAIMS.md#8-one-sided-finite-injective-dimension-and-finitistic-dimensions).

## The general radical-section criterion

The same proof allows any arrow numbers. Let X and Y be the spaces of arrows e→f and f→e. Write grᵢA=Jⁱ/Jⁱ⁺¹. The right A-modules PJ/PJ³ have two separated-quiver components, each a sum of copies of the following Kronecker representations (and of simples). Their source and target spaces and arrow actions are

* Y → f(gr₂A)f by multiplication by the members of X,
* X → e(gr₂A)e by multiplication by the members of Y.

In PJ³ the only component with nonzero action is e(gr₃A)f → eJ⁴e by multiplication by Y. If the submodules of all finite sums of each of these three specified representations have finitely many indecomposable types, the preceding pullback gives finite right little finitistic dimension, and hence symmetry under the assumed finite left regular dimension. To see the separated-quiver assertion even for submodules not homogeneous in path length, project each vertex to its degree-one component (degree-three component for the lower section). The kernels are killed by J. Lift the projected source spaces and split off from the unused kernels complementary simple spaces. The image-spans of the arrow families in the opposite kernels supply exactly the indicated separated-quiver subrepresentations.

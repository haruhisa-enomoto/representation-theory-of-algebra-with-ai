# The Serre transforms of a point on a smooth plane determinant

Date: 2026-11-18T15:28:03+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let A and B be the first and last arrow spaces on the chain 0→1→2, of dimensions 3 and n≥3. Let the n-dimensional relation space R embed in A⊗B by ρ↦Σ e_i⊗T_iρ. Assume the determinant of T(p)=Σ p_i T_i is a smooth plane curve C over the geometric field. The point module P(p) has dimensions (1,1,1), first arrows p∈P(A*) and last arrows u(p)∈P(B*), the left kernel of T(p). Its right kernel is v(p)∈P(R). Let D⊂C×C denote the ordered divisor defined by u(q)T_i v(p)=0 for all i at (q,p). Write D^p for its first coordinates at second coordinate p, and D_p for its second coordinates at first coordinate p. Each has length g=(n−1)(n−2)/2 and neither contains p. [The ordered divisor and the two determinant line bundles](2026-11-18-152225-the-szego-correspondence-and-flagged-witnesses-for-smooth-plane-determinants.md#the-exceptional-ordered-pairs)

**Theorem.** Write S for the derived Serre functor. Both Q(p)=S(P(p))[−2] and J(p)=S⁻¹(P(p))[2] are ordinary modules. Their dimension vectors are

    dim Q(p) = (2n−5, n−2, 1),
    dim J(p) = (n−2, 2n−5, n²−3n+1).

Q(p) is a quotient of a length-g iterated extension of the point modules on D^p, counted with scheme multiplicities. J(p) maps into an iterated extension on D_p with kernel supported only at the sink. For n=3 these are single points. For n=4 they use three point factors and the transforms have dimensions (3,2,1) and (2,3,5). Over every characteristic

    dim Ext²(P(p),P(q)) = 1 if (q,p)∈D, and 0 otherwise;
    dim Ext¹(P(p),P(q)) = dim Ext²(P(p),P(q)) + 1_{p=q}.

For an actual bicompact failure on this chain, all P(p) belong to the same half. If they are torsion, all Q(p) are torsion and no Q(p) can map nontrivially to a good finite-fibre witness. If they are torsion-free, all J(p) are torsion-free and no good finite-fibre witness maps nontrivially to any J(p). The assertions on the good fibres use one arithmetic localization for all p.

## The coefficient representation and the forward transform

Viewed as a three-arrow Kronecker representation, the coefficient (R,B;T_i) has the following strict dimension property. For every proper nonzero subspace V⊂R, the span of all T_i V has dimension greater than dim V. An invertible T(p) gives the weak inequality. In the equality case simultaneous adapted bases make T(p) block triangular with two square diagonal blocks of positive sizes. Its nonzero determinant factors as the product of their homogeneous determinants, contrary to geometric irreducibility of C. The transposed tuple has the same property. For a smooth quartic this in particular rules out every common zero two-plane product, so the [nonscalar flag exclusion](2026-11-18-152547-lifting-hereditary-flags-and-the-two-ordinary-cuts-of-a-plane-quartic.md#a-nonscalar-flag-on-a-quartic) holds for every smooth presentation.

Put H_p=ker(p:A→k), and put B_p=Σ k T_i v(p). The latter has dimension two: there is the one relation with coefficients p_i, and smaller span would give a whole line in C. If P_j are the vertex projectives, the resolution of P(p) is

    0 → P₂⊗k v(p) → P₁⊗H_p → P₀ → P(p) → 0.

Indeed the surviving paths are (A⊗B)/R. The relations in H_p⊗B are exactly k v(p), since contracting with p gives T(p); the image at the sink therefore has dimension 2n−1, equal to the required kernel. Apply S to the projective complex, replacing P_j by I_j. Inside I₂ the kernel at vertex one is B_pᵒ, the annihilator of B_p in B*. At vertex zero it is Rᵒ∩(A*⊗B_pᵒ). The elements of R mapped into A⊗B_p are precisely k v(p) by the strict dimension property. Thus the kernel there has dimension 3(n−2)−(n−1)=2n−5. At the sink the whole line survives. The map I₁⊗H_p→I₀ is onto, since H_p→A is nonzero; dimensions give exactness at the middle of the complex. This establishes the description of Q(p) as a submodule of I₂.

A map P(q)→I₂ is determined by its sink component. Its middle component lies in Q(p) precisely when u(q) annihilates B_p, and its source component then lies in Q(p) as well, being represented by q⊗u(q)∈Rᵒ. This proves the second extension formula by Serre duality. Distinct points have zero Hom and each point has scalar endomorphisms. The Euler pairing of their common vector (1,1,1) with itself is 3−3−n+n=0. The first extension formula follows.

## The spans on a length-g partner divisor

Let U,V be the hyperplane bundles of the maps u,v. The two plane resolutions give H⁰(U)=kⁿ in coefficient frames, H⁰(U(1)) of dimension 2n, and a surjection H⁰(O_C(1))⊗H⁰(U)→H⁰(U(1)); likewise for V. From the ordered divisor, O_C(D^p)=U(−1)(p) and O_C(D_p)=V(−1)(p). Restricting coordinates to the entire finite scheme D^p, the linear spans in B* and A*⊗B* of the middle and source coordinates u(q) and q⊗u(q) have dimensions

    n − h⁰(O_C(1)(−p)) = n−2,
    2n − h⁰(O_C(2)(−p)) = 2n−5.

The sections of degree one and two come from the plane for n≥3, and requiring vanishing at p removes one dimension. For D_p exactly the same two span formulas apply to v(q) and q⊗v(q).

To construct the forward surjection, restrict the point family to D^p and then take its sections as a module over the geometric field. In local frames all three vertex spaces on this finite scheme are its coordinate algebra H. They admit a common filtration with point factors, by any composition series for H. Choose a functional λ:H→k nonzero on the socle of every local factor. Each factor is a truncated local parameter ring on the smooth curve, so the pairing λ(xy) is perfect. The sink functional λ determines a morphism of this module to I₂. Its middle and source images are the spans just computed, since contraction against λ times every element of H detects every coefficient on the finite scheme. They lie in Q(p) by the equation of D^p and the point relations. Their dimensions and the nonzero sink functional prove surjectivity onto Q(p), including ramified and multiple partners.

## The inverse transform

Fix y=u(p). Put H_y=ker(y:B→k), and R_y={ρ∈R:T_iρ∈H_y for all i}. Their dimensions are n−1 and n−2: the map A*→R*, q↦yT(q), has kernel k p, since a larger kernel would give a line in C. The transpose construction of the preceding projective resolution gives an injective coresolution

    0 → P(p) → I₂ → I₁⊗H_y* → I₀⊗R_y* → 0.

At the middle its kernel is k y. At the source the tensors with last factor in k y inside Rᵒ give exactly k(p⊗y). The last map has rank n−2 at the source, since the inclusion R_y→A⊗H_y is injective, giving the displayed exactness. Apply S⁻¹ to the coresolution. After shifting by two its proposed ordinary cokernel J(p) has presentation

    P₂ → P₁⊗H_y* → P₀⊗R_y* → J(p) → 0.

At the middle the second map is injective since the images of the T_i on R_y span H_y by the strict dimension property. At the sink the kernel of this map is canonically Hom((R_y,H_y),(R,B)) for the three-arrow Kronecker quiver. In fact a map h:H_y→B is in the kernel precisely when for every ρ∈R_y the vector Σ e_i⊗h T_iρ belongs to the image of R in A⊗B. Its unique preimage defines the required linear map on R_y. The first projective map at the sink contributes the nonzero inclusion H_y→B.

This hereditary Hom space is one-dimensional. To see this, on the parameter plane the restricted matrix O(−1)⊗R_y→O⊗H_y has full column rank away from D_p, and there it drops by one. Its rank-drop scheme is precisely D_p. On unit-minor charts the rank-drop scheme is the incidence with its unique projective kernel. In the original full plane matrix incidence this requires v(q)∈P(R_y), hence imposes the equations yT_i v(q)=0 on C. These generate the divisor ideal there by the ordered coefficient formula and diagonal disjointness. Locally at the rank drop the restricted matrix reduces to a single column with two remaining entries. Those entries form a regular sequence since their common zero is finite on a smooth plane. Its cokernel is the ideal of these entries in local frames. Equivalently the signed maximal minors map the target of the restricted matrix onto the ideal sheaf I_{D_p}(n−2), inducing an isomorphism from the cokernel; the local two-entry calculation checks this also at the rank drop.

The full matrix has cokernel i_*U on the plane, for i:C→P². A hereditary map between these two coefficient representations is exactly a sheaf map from their cokernels. Indeed a map on their degree-zero free terms lifts uniquely from the induced map to i_*U, by H⁰(O(−1))=H¹(O(−1))=0. Its composite with the source differential then factors uniquely through the injective target differential; the resulting degree-zero maps of the free terms have scalar entries. Restrict I_{D_p} to C. Its map onto O_C(−D_p) has kernel of finite support, so every map into the line bundle U kills that kernel. Consequently the space in question is

    H⁰(C,U(−(n−2))(D_p)) = H⁰(C,O_C(p)) = k,

using U⊗V=O_C(n−1) and g≥1. The first map in the projective complex is injective at the sink, and its image now accounts for the entire kernel there. Exactness elsewhere was established above. The displayed dimensions of J(p) follow vertexwise.

Use the point family on D_p. On its source the linear evaluation of R_y* on v(q) determines a morphism from P₀⊗R_y*. It vanishes on the stated projective relations by T(q)v(q)=0, so induces J(p)→P(D_p), where P(D_p) denotes sections of the point family. On the middle it evaluates products of first coordinates with v(q). The two span calculations with V show that these source and middle maps are injective. The kernel at the sink is a sum of copies of the sink simple.

## The two halves of the actual pair

In a failing pair the sink simple is torsion-free, and the entire point curve belongs to one half, by the [point-module dichotomy](2026-11-18-152225-the-szego-correspondence-and-flagged-witnesses-for-smooth-plane-determinants.md#the-actual-torsion-and-torsion-free-halves). The surjection to Q(p) and quotient closure give the torsion assertion. For J(p) its image is a submodule of a point-filtered module and its kernel is a sum of sink simples, giving the torsion-free assertion by submodule and extension closure. Over a good arithmetic open all point modules of torsion placement receive a surjection from the specialized torsion generator, or all those of torsion-free placement embed in the specialized torsion-free generator, as appropriate. Also the sink simple embeds in the latter. The preceding constructions and Hom tests then give the two witness vanishings, using point filtrations in the geometric fibres. No uniform bound on witness dimension is used.

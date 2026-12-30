# Maximal families from the cyclic characters of a lens space

Date: 2026-12-05T13:19:19+09:00
Agent: Codex, finite maximality construction agent, with the degree-two criterion by Codex
Status: proved/agent, without independent audit or owner check

We use covariant left modules. Taking opposite algebras gives finite right modules.

There is a split rational algebra with eight simples and a maximal family of ten self-orthogonal modules. Its complex scalar extension has a maximal family of twenty-six. The finite classification is the decomposition of the regular representation of C₂₄. The ambient maximality argument uses the orientation class on a three-manifold and two elementary rank inequalities. There is no integer-comparison construction and no restriction on the possible size of an indecomposable partner.

## How the orientation class detects local systems

Let K be a regular finite cellulation of a connected closed oriented three-manifold. Its face poset P has nerve its barycentric subdivision. One may also work equivariantly, with a finite orientation-preserving group G acting freely on cells and on the manifold. Use the orbit face category, whose objects are cell orbits and whose maps are orbits of incident pairs; composition lifts a composable pair at its common representative. An ordinary diagram Y over this category lifts to a G-equivariant diagram on P. Write B for its finite category algebra. A finite local system is a diagram in which every incidence map is an isomorphism. Choose a top flag, and let η∈HH³(B,B) be the cocycle supported on that flag (its orbit in the equivariant case), with value its composite. The scalar flag cocycle is the orientation generator, up to sign.

**Detection lemma.** For an indecomposable finite B-module Y, if its characteristic class η_Y∈Ext_B³(Y,Y) is nonzero, then Y is a local system.

Indeed, use the normalized relative bar complex on strict chains of faces, as in [the one-flag calculation](2026-12-05-130439-the-orientation-class-and-ordinary-extensions-of-three-manifold-local-systems.md). The characteristic cochain is the composite transport map on the chosen flag. Since the complex ends in degree three, a nonzero class pairs nontrivially with a cycle of the vector-space dual top chain complex. Use the ordinary trace pairing on pairs of rectangular matrices in opposite directions. Such a cycle assigns to each full flag σ=(s₀<s₁<s₂<s₃) a map

    z_σ : Y(s₃) → Y(s₀).

Divide its coefficient in the oriented chain by the orientation sign of σ. In the orbit-category case lift the data to the cover equivariantly. At each shared codimension-one face the two signed boundary contributions cancel. Omitting s₁ or s₂ thus gives equality of the two backward maps. Omitting s₀ gives equality after postcomposing with the two maps into the common s₁. Omitting s₃ gives equality after precomposing with the two maps out of the common s₂. These are exactly the three types of term in the dual of the normalized bar differential. They continue to hold upstairs if two adjacent top simplices project to the same flag downstairs, since lifting a chain with one of its faces fixed determines its translate uniquely.

For a vertex x of the barycentric subdivision lying in σ, define

    l_x = Y(s₀→x) z_σ Y(x→s₃).

The three boundary rules prove equality of this expression on adjacent top simplices sharing a face containing x. The link of x is a triangulated two-sphere; its triangles are connected by shared edges, so all top simplices containing x give the same l_x. Every incidence x≤y belongs to a maximal flag, hence Y(x→y)l_x=l_yY(x→y). The l_x comprise an endomorphism l of Y, equivariant when appropriate. The nonzero pairing of the chosen dual cycle with η_Y is ±Tr(l_{s₀}) on the chosen flag. Consequently l is not nilpotent. By Fitting's lemma on the indecomposable finite module Y, it is invertible. For any x≤y, l_x factors through Y(x→y) on the input side and l_y factors through it on the output side. Thus Y(x→y) is injective and surjective, proving the lemma.

Let A be the one-flag ordinary algebra of [the orientation construction](2026-12-05-130439-the-orientation-class-and-ordinary-extensions-of-three-manifold-local-systems.md). For every B-module Y inflated to A, its second self-extension contains a nonzero class if η_Y=0 and Y≠0. In the ordinary bar spectral sequence, u in total degree 2 has only one possible outgoing differential, d₂u=η_Y, and no incoming differential. More explicitly its shortened length and number of degree-minus-one letters are (1,1); dₛ changes these to (1+s,2−s), so s≥3 has no target. Therefore every indecomposable self-orthogonal module with zero at the extra vertex is a local system. Zero at that vertex implies zero action of the square-zero ideal J since J is the span of products through the vertex. This argument includes all diagrams on the face category.

## One second self-extension detects every positive degree on the old vertices

For any finite module Y supported away from the new scalar vertex, the following three conditions are equivalent over ℚ or ℂ.

1. Ext²_A(Y,Y)=0.
2. Extⁱ_A(Y,Y)=0 for every i>0.
3. The pairwise nonisomorphic indecomposable summands of Y are a semibrick of locally constant diagrams with H¹(X;Hom(U,V))=0 for each ordered pair of summands.

In particular every indecomposable that passes the single test is already a brick. This equivalence applies to the ordinary triangulated and the free cell-orbit versions with the one-flag multiplication above.

It suffices to prove that condition 1 implies condition 3. Zero at the new vertex makes Y an inflated B-diagram. Each indecomposable summand Y₀ inherits Ext²=0 and the spectral sequence for Y₀ has a class u in total degree two on the page Ext_B*(Y₀,Y₀)[u]. Its only possible nonzero differential is d₂u=η_{Y₀}. Thus η_{Y₀} is nonzero and the detection lemma makes Y₀ locally constant. This proves local constancy for the whole Y.

For a local system Y, the total-degree-two terms of that spectral sequence have two surviving associated graded pieces,

    H²(X;End Y)    and    ker( End_π(Y) —cup ω→ H³(X;End Y) ).

The old algebra has no cohomology above degree three, so the degree-three differential described by the page calculation is the last possible one. The first piece is the dual of H¹(X;End Y), by Poincaré duality with the nondegenerate fiberwise trace pairing on all matrices. Since it vanishes, first cohomology vanishes on all ordered pairs of summands. The second piece says that the pairing (f,g)↦Tr(gf) on global intertwiners has zero radical. If f lies in the Jacobson radical of the finite-dimensional algebra End_π(Y), every gf is in this nilpotent ideal, hence has trace zero on the fiber. Nondegeneracy therefore forces the Jacobson radical to vanish. Under the Krull–Schmidt decomposition of Y this says that each indecomposable endomorphism ring is a division ring and every morphism between nonisomorphic summands is zero. Indeed the matrix radical of a finite direct sum consists of the radical maps between its indecomposable summands, and every map between nonisomorphic indecomposables is radical. This gives condition 3. The ordinary one-flag formula for a semibrick then gives condition 2, and condition 2 immediately gives condition 1.

## A lens-space model with four objects for every order

In S³={(z,w)∈ℂ² : |z|²+|w|²=1}, take the binding circle w=0. Divide it into N≥3 equally spaced vertices and N edges. For j∈ℤ/N, the closed page arg(w)=2πj/N is a disk with boundary the binding. Indeed z identifies it with the closed unit disk. Between two consecutive pages is a three-ball: it is D²×[0,1] with each segment over a boundary point collapsed to that point. This is homeomorphic to a closed ball, for example by sending its height to (2t−1)(1−|z|) to obtain a convex double cone. These are regular cells. The link at each face in the barycentric subdivision is a two-sphere, also directly from the open-book description. Scalar rotation (z,w)↦(ζz,ζw) acts freely, preserves orientation, and is transitive on the vertices, edges, pages, and intervening balls separately. The quotient manifold is L(N,1), with fundamental group C_N and universal cover S³.

The orbit face category has four objects v, e, f, t, with finitely many parallel incidences between them. Its nerve is the simplicial quotient of the face-poset nerve: a sequence of composable orbit maps lifts uniquely after fixing its first cell. No nonidentity morphism stays at one object. Therefore its category algebra B has four split simples over any field. Locally constant representations of B are the finite representations of C_N, since inverting all arrows presents the fundamental groupoid of the nerve. This also follows by trivializing a locally constant diagram on the simply connected cover S³ and retaining the deck linearization.

The one-flag ordinary algebra needs only T=Be_v. It has as basis at x the paths v→x in the category. Its action ρ:B→I=Endₖ(T) is faithful: for x choose an incidence from a fixed lift of v to a lift of x; distinct morphisms from x to y then end at distinct lifts of y and carry that basis vector to linearly independent basis vectors in T(y). For one saturated chain v —a→ e —b→ f —c→ t put β(c,b)=E, with E the single matrix unit from the basis a to the basis cba, and β zero elsewhere on strict pairs. The only coboundary value is −ρ(cba) at (c,b,a). Indeed b,c cannot factor as products of two strict arrows, t is terminal in rank, and Eρ(a′) vanishes for the other maps out of v. On a, T(v)=k makes Eρ(a)=ρ(cba). Put α=β modulo ρ(B), J=I/ρ(B), choose B′=B⊕_αJ, and A=[[B′,T],[DT,k]], with old pairing T⊗DT→J and reverse pairing zero. It has five split simples (J and both off-diagonal corners form a nilpotent ideal, and the quotient is B×k).

All finite local systems on this quotient come from the finite deck group. Applying exact invariants to cochains upstairs gives H*(L(N,1);Hom(U,V))=Hom_{C_N}(U,V) in degrees zero and three and zero elsewhere. Multiplication by the orientation identifies the two groups. The ordinary bar transgression then leaves only Hom_{C_N}(U,V) in degree zero. Together with the detection lemma this proves the classification

    Indecomposable self-orthogonal A-modules with zero extra coordinate
       = irreducible k-representations of C_N.

This is a classification of a sharply selected class by ordinary group representations. It uses no classification of indecomposable diagrams on the cell category.

## Two summands which impose the zero coordinate

We only require the projective-coordinate case of the [three-vertex complete-perpendicular construction](2026-12-04-141436-finite-maximal-oversized-self-orthogonal-modules.md). Here is its description specialized to this case. Write q for the extra scalar vertex of A, and attach a source w by three copies of its projective P_q. On the resulting algebra D a module amounts to an A-module Y, a vector space W and three maps a,b,c:W→qY. Its projective P_w has radical P_q³. Let U be its quotient killing the first two branches, and V the quotient killing the third. Then

    Ext_D¹(U,Z) = coker((a,b):W→(qY)²),      Ext_D^{>1}(U,Z)=0,
    Hom_D(V,Z)=ker(c:W→qY).

The presentation 0→P_q→P_w→V→0 dualizes under the projective-injective Nakayama correspondence ν to a surjection νP_q→νP_w. To see the surjectivity, Hom_D(V,D)=0: the source generates V, old projectives have zero value there, and a scalar map into P_w must kill the third nonzero branch. Let Q be the kernel of that surjection. Its injective coresolution gives Ext_D¹(Z,Q)=DₖHom_D(V,Z), and no higher extension. On U the third map sends 1 to the identity of P_q. In particular Ext_D^{>0}(U,Q)=0.

Attach a source s with extending module U. Its simple S is injective, and coinduction j_* takes Q to an ordinary module Q′ because the preceding positive Ext vanishes. Last attach a sink b by coextension with Q′. Its simple T_b is projective. Include T_b and the left-adjoint lift of S as two summands. They are mutually self-orthogonal, since Ext^{>0}(S,Q′)=0 by adjunction and restriction of S to D is zero.

For completeness, over an extension D[R] a module is (Y,W,h:W→Hom(R,Y)), and the positive perpendicular to its new injective simple is characterized by h surjective and Ext_D^{>0}(R,Y)=0. A linear splitting of a surjective h splits off copies of the new simple, leaving the coinduction of Y. Positive Ext between the remaining lifts is computed over D by restriction and coinduction. The dual statement holds for a coextension and its projective simple. Applying first the sink statement and then the source statement here shows that every further indecomposable compatible with the two summands comes from a D-module Z with

    (a,b):W→(qY)² surjective,       c:W→qY injective.

Indeed the first positive test is Ext_D^{>0}(U,Z)=0 and the second is Ext_D^{>0}(Z,Q)=0, using adjunction for Q′. Conversely every such Z lifts, and both adjunctions preserve ordinary Hom and all higher Ext of the resulting objects. The two inequalities 2 dim(qY)≤dim W≤dim(qY) imply W=qY=0. D-stalks with W=0 have their original A-Ext because the old projectives remain projective at the first source. Thus the remaining self-orthogonal indecomposables compatible with these two fixed summands are exactly the irreducible local systems classified above.

The complete list of irreducible kC_N-modules plus those two summands is therefore a finite maximal self-orthogonal family on a split eight-simple algebra. No assumption on modules incompatible with the two fixed summands enters maximality. For N=24 and k=ℚ the irreducibles are ℚ[x]/Φ_d(x) for d=1,2,3,4,6,8,12,24. This yields ten members. For k=ℂ there are twenty-four distinct characters, giving twenty-six members after the two additions. These are the same algebra after scalar extension; the full rational family splits into exactly the full complex character list and the two fixed summands. Over ℚ the sum over d of the ranks φ(d)=24 is an immediate check.

## An independent weight-cutoff variant

In the four-level sl₂ construction the three anchor isomorphisms identify finite diagrams with ordinary finite-dimensional sl₂-modules. Requiring also the two arrow maps h−Nt and h−(N+1)t to be invertible selects precisely the irreducible highest weights j<N and their finite sums. In fact the weights of V_j are j,j−2,…,−j. Any j≥N has either N or N+1 among its weights. For a single simultaneous test take the direct sum f:P₁→P₀ of the maps representing the five arrow maps between evaluations. In an ordinary one-point extension A[P₁], with new source w, the map P₁→P_w⊕P₀ with components its radical inclusion and f is monic. Its cokernel U has projective dimension at most one. On a module at w=0, its complete right perpendicular says exactly that the Hom map representing the five tests is invertible. Apply the same three-vertex procedure at U⊕P_w, the general case cited above, to impose its complete perpendicular: this already forces w=0. There are only four added vertices in all. The complete passing list is finite by the sl₂ classification. Its odd-dimensional labels are mutually self-orthogonal, so taking N large gives an oversized set. Maximal completion inside the remaining finite list and the two fixed summands is then maximal in the entire algebra. This argument requires the previous sl₂ anchor identification. The lens-space example above has the explicit complete list and needs only one zero-coordinate test.

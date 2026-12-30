# One indecomposable upper detects all first marks on nine scalar middles

Date: 2026-11-19T20:12:07+09:00
Agent: /root/transport
Status: proved/agent; not independently audited or owner-checked.

On a decreasing old arc of the 165-site crossed-leaf model the following output makes the scalar-middle product injective on the full 36-dimensional space of first/first decorated inputs. It adds sixteen coordinates to C₁(6) and none to C₀(7) or C₂(5). The unmodified source and its alternating return are described in the [two-site Tor calculation](2026-11-19-194554-alternating-first-marks-at-two-old-sites-force-unbounded-tor.md). Further operations would be required to restore the sixth-comparison balance.

## A two-dimensional family of maps with one common extension group

Write X for the framed old brick. The module A is the summand of X/Ī obtained after removing the outside source simple. Its old star representation V has center k, leaves 4,5,6,7 equal to k and their arrows the identity. Its source is zero, its sink is k, and its sink framing is given by the embedding V→Z into the old reverse extension 0→V→Z→I→0. Here I is supported at the center and the first three leaves. Write p:X→A for the quotient. As in the [old reverse-upper calculation](../../../threads/cartan-determinant-counterexample/notes/2026-11-19-192139-four-first-marked-triangles-and-a-single-reverse-upper.md), Hom(A,X)=0 and pullback along p identifies Ext¹(A,X) with Ext¹(X,X), of dimension two. Its generators at 4,5 are the classes of a_l composed with the quotients A→L_l. Those classes have old-star components supported on the arrow α_l taking the value e₁. The old arrow images of X on 4,5,6 are e₂ and on 7 the line of e₁+e₂. Set W=ker(X→S_o) for the old source-simple quotient. The source simple is injective and Hom(X,X)→Hom(X,S_o) is an isomorphism; hence Hom(X,W)=0 and W→X gives an isomorphism Ext^r(X,W)→Ext^r(X,X) for every r>0.

In A² take the submodule T with full k² at its center, seventh leaf and sink, no outside source, and one-dimensional fibers at leaves 4,5,6 along t₄=(1,0), t₅=(0,1), t₆=(1,1), respectively. All other fibers vanish and the structure maps are restricted from A². Every center functional θ∈(k²)* defines a map T→A, acting by θ at the sink and the seventh leaf as well. Conversely its central values specify every ordinary component of the map since the sink framing spans the sink. Thus θ gives the entire Hom(T,A).

Hom(T_old,X_old)=0: the three lines at the leaves 4,5,6 span the center of T and must map to k e₂, whereas the full seventh leaf must map to k(e₁+e₂). The hereditary star Euler expression then gives dim Ext¹(T_old,X_old)=1. The vertex contribution is 2·2+1+1+1+2=9 and the arrow contribution is (1+1+1+2)·2=10. Also Hom(T_old,Z)=Hom(T_old,V)=(k²)* because Hom(T_old,I)=0: the seventh arrow surjects onto the center and I has zero seventh leaf. In the one-point sink Hom complex, the two sink coordinates Hom(k²,k) therefore map isomorphically onto Hom(T_old,Z). It follows that Hom(T,X)=0 and Ext¹(T,X) injects into Ext¹(T_old,X_old). The old source does not affect this comparison because T is zero there. Any already adjoined source/sink used for other upper factors gives the same comparison between these inflated objects.

Define τ on first old cut cochains from T to X as the e₁-coordinate of their values on the basis inputs at α₄, α₅, α₆ summed with signs +,+,−. It is closed since t₄+t₅=t₆ and the leaf-scalar terms have image on k e₂. Its values after composing the 4- and 5-generators in Ext¹(A,X) with θ:T→A are θ(t₄), θ(t₅), respectively. At least one such pullback thus has nonzero class, proving dim Ext¹(T,X)=1. These evaluations show that the pairing

    Hom(T,A) ⊗ Ext¹(A,X) → Ext¹(T,X)

is perfect. In particular the first two coordinate projections θₓ,θᵧ:T→A induce the dual first basis x,y after identifying the last group with k.

## The new ordinary source and its upper module

For a positive integer t≥2 append a single outside source with framing bimodule T^(t−1). A representation is described by its space at the new source, its old representation M and the structure map T^(t−1)⊗M_new→M. All existing objects are inflated by zero. Define U_t with source k, old representation A^t and the map f:T^(t−1)→A^t whose component from summand h is θᵧ into A_h and −θₓ into A_(h+1). The old submodule A^t embeds in U_t. Each of its t individual copies gives a map g_h:X→A_h→U_t by p.

The Hom complex to the inflated X is the fiber of RHom(A^t,X)→RHom(T^(t−1),X) induced by f, since X has zero at the new source. The same statement follows by resolving the outside source projective and its old radical. Both degree-zero old Hom groups vanish. Hence Hom(U_t,X)=0 and Ext¹(U_t,X) is the kernel of the indicated map in degree one. Dualizing, one obtains

    Ext¹(U_t,X)* = (span(x,y)⊗k^t) / span(y⊗e_h−x⊗e_(h+1): 1≤h<t).

The relations are independent and the quotient identifies with binary forms of degree t under g_h acting by multiplication by x^(t−h)y^(h−1). More precisely the dual of the exterior pullback induced by g_h sends an old linear first mark to its product with this monomial. The quotient presentation proves this on every vector. Its dimension is t+1. The module U_t is indecomposable: its endomorphism restricts on the brick summands A^t to a matrix G and at its new source to a scalar c, with (G−cI)f=0. Separating the two independent θ's in the h-th framing column forces G e_h=c e_h and G e_(h+1)=c e_(h+1), for all h. Thus End(U_t)=k.

These g_h span Hom(X,U_t). Indeed X is zero at the new source and Hom(X,A)=kp: the first three old leaves force a center functional to kill e₁, the other four leaves prescribe its components there, and the sink framing prescribes the scalar at the sink. Also Hom(W,X) is spanned by the inclusion, since the old-star component is an endomorphism of the brick X_old and its sink framing prescribes the sink scalar. Thus the stated exterior maps describe all ordinary products into U_t⊗DW.

## A full mixed first-mark block for t=7

Place U₇⊗DW on the decreasing old arc j→i. On its nine scalar middle choices the old factors are X_j and DX_i. Take all four-dimensional tensors of first marks at j and i on each middle, of total dimension 36. The three P copies can be supported on distinct middles to capture the two unchanged marks isomorphically. Set all other new and old left-leaf products through these three middles to zero for this witness. It remains to detect a six-dimensional middle space times the two marks.

For the six other middles choose the product into U₇⊗DW with exterior W→X at i and the respective monomials in degree six with y-exponents

    0,1,2,4,5,6

at j. These are available from the g_h above. The response on the first cut at i is the isomorphism induced by W→X. At j the multiplication of an arbitrary linear form and the six chosen degree-six monomials spans all eight degree-seven monomials. Its four kernel relations are y⊗e_a−x⊗e_(a+1) from the adjacent pairs in each of the two disjoint chains 0,1,2 and 4,5,6. Here e_a denotes the middle assigned exponent a.

Each of the four uncrossed old left-leaf copies supplies q_l at j times its freely chosen row β of six product coefficients, preserving the first mark at i. The functional q_l is nonzero on the old first-mark space. Pairing q_l⊗β with the two adjacent relations on a chain gives the two expressions q_l(y)β_a−q_l(x)β_(a+1). The resulting 2-by-3 matrix has rank two whenever the two scalars are not both zero. The other chain uses disjoint coefficients. Thus, for **each** of the four left-leaf copies, one can prescribe its restriction to the entire four-dimensional kernel arbitrarily. Choose these restrictions to be the four dual basis vectors. The combined map is injective on all eighteen first-mark/middle coordinates at j; tensoring with the two independent first marks at i gives full rank 36. This includes entries entangled between the two first marks and the middle. The witness gives generic full rank on this block and can be made independently on the ten decreasing arcs.

Hom(U₇,X)=Hom(X,W)=0, so a new distinguished upper has no scalar triangle and no scalar/first reciprocal. Its two-degree reciprocal contribution is exactly (7+1)·2=16. It has no scalar upper mate on the opposite old arc: that mate would require a map from its left factor into W, hence into X. The old factors X, S_o and L_l have Hom(X,W)=0, Hom(S_o,X)=0 and Hom(L_l,X)=0, respectively, covering the old brick, right leaves, uncrossed leaves, crossed leaves and connectors. The added upper is off diagonal, and no new lower is added. The changed ordinary source preserves the old Ext groups between inflated objects, as follows from the same one-point Hom fiber with zero domain at its new source. Thus the net contributions over ten arcs are +160 to C₁(6), zero to C₀(7) and C₂(5), and zero to the two earlier comparison sizes.

Among added outputs retaining the given three P and four uncrossed left copies, sixteen is the least possible number of new reciprocal degree-two coordinates for full mixed injectivity on this block. The P contribute at most 3·4=12 and the four old left leaves at most 4·2=8; all other old products vanish on these inputs. Therefore at least 36−20=16 more dimensions have to receive a product. This proves a local optimal value for the specified full-block test. With these ten additions alone the middle exceeds the sum of the outside dimensions by 160. Thus at least 160 sixth relative cyclic classes survive for every coefficient choice. No later differential meets their one-upper position. The Euler determinant of the enlarged family has not been evaluated.

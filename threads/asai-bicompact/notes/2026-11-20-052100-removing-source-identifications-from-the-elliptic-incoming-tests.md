# Removing source identifications from the elliptic incoming tests

Date: 2026-11-20T05:21:00+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Let L be one transverse [two-relation block with its local rank-two Y corner equation](2026-11-20-045223-high-source-generated-tests-with-prescribed-first-relations-passing-the-residues.md#rational-corner-equations-attaining-the-bound) on the rational elliptic graph. Its dimensions are (5,18,12). Let D be a quotient of a finite direct sum of copies of L, with x sources and y sinks. Suppose 3y>7x. Allow arbitrary source and sink relations, including relations between different copies.

If there is at most one additional middle relation modulo those forced by the source relations, D cannot belong to the torsion class of a compatible rational pair passing the general two-length residues at unbounded orders and having no finite rational common orthogonal. More generally, from any such torsion member D, with any number of extra middle relations, one obtains a high torsion quotient on a sum of whole blocks with all native sources independent. Projection to the remaining blocks never increases the required number of extra middle relations.

## A bound for the four corner maps

Let S and T denote the source and sink of L, and C the four-dimensional corner space. For a multiplicity space V and a subspace U of S⊗V put a=dim U, c=dim CU. Let H be the smallest subspace of V with U⊂S⊗H and write h=dim H. Then

    3c − 7a ≥ h.

The constant is attained on U=S⊗H. We prove the inequality geometrically, so it holds after every extension of the field of the block.

View S→T as a four-arrow Kronecker representation. We first construct a representation B of dimensions (5,3) with a one-dimensional space of maps L_end→B, spanned by a map invertible on sources. Here L_end refers only to the four corners. The Euler pairing of (5,12) with (5,3) is 1, so every B receives a map. We show that a general B receives no nonzero map with a singular source matrix. A map with zero source is zero since the corners generate T.

Write S=X⊕Y with dimensions 2 and 3. The sink is the direct sum of the free X corners on Y (dimension 6), the Y corners on X modulo the rank-two equation (dimension 3), and the diagonal quotient G (dimension 3). The X corners on X jointly span G, since the seven forced diagonal multiples project onto all six Y corners on Y. The Y corners on Y form a regular pencil on three eigenvectors, with at least two distinct eigenparameters by transversality. Denote the diagonal images of subspaces of X and Y by G_X and G_Y, respectively. A general Y corner induces an isomorphism Y→G. Every X line has nonzero diagonal image: if one were killed by both arrows, the whole X space would have diagonal image of dimension at most two. Only finitely many X lines have diagonal image of dimension one. Otherwise the two-dimensional pencil of maps C_X→G obtained by varying the X source would consist of maps of rank at most one. Two independent rank-one matrices whose entire span has rank at most one have a common image line or a common kernel. In either case the images together span at most two dimensions of G.

For a proposed source kernel U₀⊂S of dimension a between one and four put c₀=dim CU₀. On a stratum of dimension d₀ of such subspaces, the incidence of target representations and maps has dimension at most

    d₀ + 5(5−a) + 3(12−c₀) + 12a = 61 + d₀ − (3c₀−7a).

Indeed choose the source map of fixed kernel, then a sink map killing CU₀. The four target maps are determined on the source image and free on a complement. Scalar multiples of the morphism give at least a one-dimensional fibre over B. The target space has dimension 60, so 3c₀−7a>d₀ excludes dominance. We may discard all kernels containing X at once. Their corner images contain G and every Y corner on X, so both Y arrows of B annihilate the nonzero source image. A general pair of maps from dimension five to three has zero joint kernel.

Here are the details of the dimension check for the remaining strata. Put i=dim pr_X U₀, j=dim pr_Y U₀, A=U₀∩X, F=U₀∩Y and d=i+j−a. Then dim A=a−j and dim F=a−i. Choosing the projections, the intersections and an isomorphism between their d-dimensional quotients gives stratum dimension

    D=i(2−i)+j(3−j)+ad.

Projection on the two off-diagonal sink summands gives the lower bound

    c₀ ≥ 2j + (2i−[i=2]) + dim(G_X(A)+G_Y(F)).

Indeed the two groups of arrows hit the off-diagonal summands independently, and the stated diagonal subspace lies in their joint image with zero off-diagonal part. In dimension i=1 the Y corners on the X line miss the rank-two local equation. Use dim G_X(A)≥dim A for dim A≤1 and dim G_Y(F)≥dim F. The following table gives 3c₀−7a−D with just these lower bounds, grouped by a. Only the pairs (i,j) listed can occur after discarding kernels containing X.

| a | (i,j) and lower bound |
|---|---|
| 1 | (0,1): 0; (1,0): 1; (1,1): 1 |
| 2 | (0,2): 2; (1,1): −2; (1,2): 2; (2,1): 0; (2,2): 1 |
| 3 | (0,3): 6; (1,2): 0; (1,3): 5; (2,2): −2; (2,3): 3 |
| 4 | (1,3): 4; (2,3): 1 |

For (a,i,j)=(1,0,1) or (3,1,2), equality in the diagonal lower bound requires F to be invariant under the endomorphism given by the regular Y pencil after identifying Y with G by an invertible arrow. This is a proper closed condition on lines or planes because the endomorphism is nonscalar. For (2,2,1), equality requires one of the finitely many exceptional lines A. In each case the stratum dimension drops by at least one. For (2,1,1) and (3,2,2), a diagonal span of dimension at least two improves the table by three. If it has dimension one, A is one of the finitely many exceptional lines and F is determined by that line via the fixed invertible Y arrow. Fixing A and F cuts the stratum dimension by three: these two lines vary independently in projective spaces of dimensions one and two before imposing the condition. This proves the required strict bound throughout.

Over the algebraic closure, a vector space of square matrices of dimension at least two contains a nonzero singular matrix, by restricting the determinant to a projective line. Thus the Hom space for a general B has dimension one. The Euler formula now gives Ext¹(L_end,B)=0. For the subrepresentation P=(U,CU) of L_end⊗V, heredity gives Ext¹(P,B)=0 as well. Each functional on V gives a map from L_end⊗V to B by composing the multiplicity projection with the chosen morphism. The restrictions to P span h independent maps, since the source matrix of that morphism is invertible, and a functional kills U precisely when it annihilates H. The Euler formula for P gives dim Hom(P,B)=3c−7a. This proves the bound.

## Removing all source relations

Take U to be the source kernel of L⊗V→D. Kill in D the submodule generated by the image of S⊗H. This loses exactly 5h−a sources and at most 12h−c sinks. The latter estimate counts only the native sinks on H, where CU is already zero. The excess 3y−7x therefore changes by at least 3c−7a−h≥0. In particular a nonzero high quotient remains. On V/H all remaining native sources are independent, and the other first relations are precisely the projected extra middle relations, up to dependence. The argument uses arbitrary actual sink equations. It applies to the full local block before any aggregate equations are chosen.

Suppose the resulting high module lies in a failing torsion class. Kill additional whole multiplicity subspaces whenever the quotient remains high, stopping at t remaining copies. Every step is a torsion quotient. The [lower bound on the least high source size](2026-11-20-041743-preserving-one-coefficient-dependence-while-moving-the-syzygies.md) gives 5t≥59. Killing any one copy loses five sources and at most twelve sinks, hence reduces the excess by at most one. Stopping requires excess exactly one. Thus t≡1 modulo three, t≥13, and the total sink loss from Lᵗ is n=(t−1)/3. In fact every multiplicity line retains its twelve native sinks. More generally, for every nonzero multiplicity subspace J, the part of the sink kernel on T⊗J has dimension at most (dim J−1)/3. This follows by killing J, which changes the excess by three times that kernel dimension minus dim J.

## At most one further middle relation

A quotient with no new middle relations has just the independent two-relation first cut. With s blocks, any torsion member on that cut with more than 8s sinks forces a finite common orthogonal by the [one-colour deformation](2026-11-20-045223-high-source-generated-tests-with-prescribed-first-relations-passing-the-residues.md#how-many-of-the-original-blocks-an-insertion-must-involve). This applies in particular at a high endpoint.

Suppose instead that one additional middle vector z is required after removing the source kernel and passing to t copies. Write e for the dimension of its last-arrow span in the native sink of Lᵗ and g=n−e for the number of remaining independent sink equations. Its multiplicity support has dimension at most 18. If e≤3, some nonzero last direction w kills z, which bounds its support by the dimension of the kernel of w on the middle of L. The rank of w there is at least six. Its X matrix has rank at least one, giving three independent images on the free X slots on Y. Its Y matrix gives at least two images on the Y slots on X, even after the rank-two local equation: at matrix rank one all those images have the same corner line, and at matrix rank two the quotient has dimension three. In the diagonal summand it has at least one image on the Y slots since the corner functionals have at least two distinct lines. Thus the support has dimension at most twelve. Also e≥1. Joint last evaluation on the diagonal middle is injective by the [diagonal computation](2026-11-20-045851-all-high-source-preserving-quotients-of-the-optimal-array-force-finite-witnesses.md#joint-last-evaluation-on-one-diagonal-block). On the two off-diagonal summands it is injective by the full matrix actions: a nonzero rank-one first tensor on the Y slots on X has a two-dimensional last span missing the rank-two equation, and a rank-two tensor spans all four dimensions before that equation.

Delete the multiplicity support of z. With s blocks left the sink dimension is at least 12s−g, since all e forced losses were on the deleted support. If e≤3 then s≥t−12 and g≤(t−1)/3−1<4(t−12) for t≥13. The clean quotient exceeds 8s sinks. If e=4 and t≥19 then s≥t−18 and g=(t−1)/3−4<4(t−18), with the same conclusion.

The only remaining sizes are t=13,16 with e=4. Here respectively g=0,1. On a general residue of order d the [local solution space](2026-11-20-045223-high-source-generated-tests-with-prescribed-first-relations-passing-the-residues.md#solutions-of-the-two-first-relations) after the local Y equation has dimension d+1 per copy. The one middle equation costs at most 12d, the dimension of the residue middle, and each remaining sink equation costs at most 4d. For both sizes t(d+1)>12d+4dg. A nonzero incoming map survives, contradicting torsion membership for a pair passing those residues. This finishes the exclusion.

## Canonical implications

The local five-source constructions require at least two genuinely additional middle relations for any high torsion quotient on this counterexample route, regardless of source identifications, aggregate sink equations, or multiplicity. With more middle relations one may restrict the search to high quotients with independent sources, excess one, and the subspace bound on their sink kernels. This reduction concerns quotients of copies of L.

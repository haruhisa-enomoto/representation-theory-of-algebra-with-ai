# Rank-two free extensions with a derivation at the exceptional edge

Date: 2026-11-27T05:05:19+09:00

Agent: Codex, one-sided-inclusion discovery agent; connected-rank consequence by the lead

Status: proved/agent, pending independent audit and owner check.

Let R⊂S be a split local inclusion of finite-dimensional algebras. The exceptional arrow has bimodule {}_S S_R, with the regular left S-action and S free of rank two as a right R-module. We use left modules for dimensions of stable families. The mixed projective differential consists of an S-matrix with row operations over S and column operations over R.

Every chain statement allows either orientation of every identity edge. It also covers an exceptional arrow {}_R S_S with S free of rank two on the left, by applying the theorem to Rᵒᵖ⊂Sᵒᵖ and taking the opposite algebra. Vector-space duality gives the corresponding contravariant equivalence on modules, preserving bricks and pairwise Hom vanishing. Operator criteria for a left-free edge are read in the opposite rings, and a concrete weight quoted in projective coordinates uses the convention in its proof. For a separately free bimodule whose rank is one on the large-ring side, fixing a generator identifies its action from the small side with a ring inclusion: faithfulness follows from freeness on that side. Thus the two conventions cover either orientation of such an exceptional arrow. Where the small-ring side also has the other freeness property the two-sided normal-quotient theorem applies instead.

## A complete classification when the smaller radical squares to zero

Choose a generator (u∈rad S) such that (1,u) are a right (R)-basis of (S). Such a basis exists for any free rank-two inclusion: (1) has nonzero residue in (S/SJ), with (J=rad R), so extend it to a basis modulo (SJ), lift and subtract a scalar from the second vector. Write

    r u = u σ(r) + δ(r),       u² = u a + b.

Then σ is a unital algebra endomorphism and δ is a twisted derivation, with δ(rs)=δ(r)σ(s)+rδ(s). These statements follow by comparing the two coefficients of (rs)u. The inclusions σ(J)⊂J and δ(R)⊂J follow respectively by nilpotence of each element of J and by the residue map of S. Since SJ is a left ideal, left multiplication by u on S/SJ is a nilpotent linear endomorphism. Its companion matrix has trace ε(a) and determinant −ε(b), so a,b∈J.

**Theorem.** Suppose (J^2=0). Set (H=σ|_J) and (D=δ|_J). The two-vertex algebra is brick-finite if and only if

    dimₖ J/(H(J)+D(J)) ≤ 1.

If the dimension is at least two the weight (3,−2) is missing, and the same weight extended by zeros is missing upon adjoining arbitrary identity tails in a tree. In the finite case this theorem claims finiteness only for the two-vertex diagram.

For r∈J, comparison of r u² with (ru)u gives D²=0 and DH+HD=0, using J²=0. The two coefficients of u²u=u u² give

    D(a)=(1−H)b,       D(b)=0.

We first work over an algebraically closed field. In the Fitting decomposition (J=J_{inv}⊕ J_{nil}) of H, both summands are D-stable. If (J_{inv}≠0), the square-zero operator D has nonzero kernel there and this kernel is H-stable. Take any H-eigenvector z in it, say Hz=λz, with λ≠0. In R it is central and satisfies z²=0. In S it satisfies zu=λuz and hence zS=Sz=kz+ukz. The corresponding diagonal element at both vertices generates the same left and right ideals even on the arrow block, which is the regular bimodule S. The normal nilpotent quotient theorem in [the normal-element note](2026-11-27-042622-normal-nilpotent-quotients-and-acyclic-tensor-algebras-with-frobenius-vertices.md) permits quotienting both rings by these ideals: the g-fan and brick-finiteness are preserved. The quotient is again right free of rank two and the induced H,D descend. Since z∈HJ, the dimension in the theorem does not change. Iterating reduces to nilpotent H.

For nilpotent H put (c=(1+H)^{-1}a). Anticommutation gives (Dc=(1-H)^{-1}Da=b). Replacing u by u−c does not change H or D because J²=0, and the square of the new generator is

    u(a−c−Hc)+b−Dc=0.

Work henceforth with this square-zero generator. For (I=HJ+DJ), both H and D preserve I, and (I+uI) is a two-sided ideal of S by the product formulas. The quotient inclusion on R/I now has H=D=0 and square-zero generator. If dim J/I≥2, the canonical family of the [one-sided inclusion note, “Finiteness and two fixed-vector families”](2026-11-27-042622-bricks-of-one-sided-local-inclusions-of-index-two.md) gives weight (3,−2) and stable modules of vector (2,3). Inflation preserves all submodules. The family on our reduced inclusion also inflates through the preceding sequence of normal quotients. Killing all added vertices on a tree is again a quotient, which proves the tail assertion for this case.

Suppose now dim J/I≤1. Let p and q denote the numbers of high target rows and low source columns of a differential in the only mixed orthant with a nonzero entry space. We show that (M_{p,q}(S)) has an open orbit under (GL_p(S)× GL_q(R)) for all p,q. In the other orthants the disjoint-support projective presentation has no differential entries. The stabilizer is the unit group in the vector space of chain endomorphisms and is smooth. Thus a differential in an open orbit has zero first self-Hom in the homotopy category, and its class lies in the presilting fan. Integral coverage gives brick-finiteness by [the arbitrary-field rank-two theorem](../CLAIMS.md#1-arbitrary-field-rank-two-demonet-theorem-planar-slice-completeness-and-purely-transcendental-rigidity).

When q≤p, a general matrix has a unit q-minor over S in its given row order (equivalently a chosen square residue block is invertible). Row operations suffice. For q>p put ℓ=q−p. The first p columns of a general matrix form an invertible S-matrix. Left multiplication by its inverse gives an identity block. Subtract the R-components of the remaining columns by R-column operations. The matrix becomes

    X_B = [1_p | uB],       B∈M_(p×ℓ)(R).

B ranges freely on this chart, as is seen by starting with any invertible first block and any R-components and reversing the operations. In the comparison (G X_{B'}=X_B E) write (E=(P,Q;W,Z)) with row blocks p,ℓ. Comparing the first p columns gives (G=P+uBW). The remaining columns give

    Q=δ(P)B',      BZ=[σ(P)+δ(BW)]B'.

Here σ and δ are applied entrywise. Using the twisted Leibniz rule and writing (Z'=Z-δ(W)B'), the second equation becomes

    B Z' = [σ(P)+δ(B)σ(W)]B'.                 (1)

In particular whenever (1) holds for invertible P and Z' and arbitrary W, the original matrices are equivalent. Indeed (Q mod  J=0) and (Z mod  J=Z' mod  J), so E has invertible residue matrix, and G is invertible over S by reduction to the residue field.

For ℓ≥p the general B is equivalent to [1_p,0] using R-column operations. For 0<ℓ<p write s=p−ℓ. For residue-column-independent B, scalar row changes and R-column changes put it in the form

    B = [1_ℓ ; X],           X∈M_(s×ℓ)(J).

To do this first reduce its residue column space to the standard one, then multiply on the right by the inverse of its top ℓ×ℓ block. Put (P=(A,0;U,F)) with A∈GL_ℓ(k), F∈GL_s(k), and U∈M_(s×ℓ)(J); choose (Z'=A), and (W=[W_1,0]) for (W_1∈ M_ℓ(k)). Equation (1) specializes to

    X A=H(U)+F X'+D(X) W₁.                  (2)

Thus HJ-valued coefficients can be discarded, by arbitrarily choosing U. In (V=J/HJ) the operator D induces (D̄), with square zero, and (dim V/D̄ V≤1). The possible V are zero, one-dimensional with zero differential, or two-dimensional with basis v,w and (D̄v=w,D̄w=0). The first two situations have finitely many matrix classes under the displayed moves, in the second case by ordinary matrix rank. In the last case write (X=vM+wN) in the quotient. Formula (2) gives the relations

    M A=F M',         N A=F N'+M W₁.

Fix the rank of M and put M in normal form. The W₁ term removes precisely arbitrary maps into im M. The residual datum is the map (N̄:k^ℓ→ k^s/im M). The stabilizer of M induces all changes of domain preserving ker M, and independently all changes of its target cokernel: the induced domain automorphism on the quotient by ker M specifies the necessary action on im M, and the action on a complement is arbitrary. Such maps have finitely many orbits, classified by the rank of (N̄) on ker M and its total rank. Indeed the stabilizer first normalizes that restriction, then arbitrary maps from a complement of ker M into ker M remove its components in the image of the restriction. Ordinary rank classifies the remaining map to a complement of that image.

Consequently the original dense chart is covered by finitely many base-change orbits for every p,q. Some orbit is dense; algebraic group orbits are locally closed, so it is open. This finishes the positive direction over the algebraic closure. Over any field one can apply the [split base-extension criterion, Claim 10](../CLAIMS.md), since both vertex algebras are split local, their radical ideals remain radicals, and the two coefficient operators commute with scalar extension. In the negative direction, if the specific weight were covered over the original field, the presilting completion witnessing coverage would still witness it after extension.

For an example with an outer δ, take (R=k⊕ kx⊕ ky) with radical square zero and (S=k⟨ x,u⟩/(x^2,u^2,xux)), embedding (y=xu). The surviving monomials are (1,x,y,u,ux,uy), which give (S_R=R⊕ uR). Here H=0, D(x)=y and D(y)=0. A change of generator (u↦ u-c) on this square-zero smaller radical changes D only by a scalar multiple of the identity when H=0, so this D cannot be eliminated. More generally changing the right-basis generator to (uh+c), with h a unit, scales D by the nonzero residue of h and adds such a scalar. Left freeness fails since JS has dimension two and JR² has dimension four. The theorem gives brick-finiteness.

## Arbitrary derivation on a uniserial smaller ring

Let (R=k[x]/(x^m)), m≥2, assume (σ(x)=f∈(x^2)), and put q=ord(f), with q=m for f=0. Since (x-f=x·unit) and (δ(x)∈(x)), choose c∈R with (c(x-f)=δ(x)). For (v=u-c) this gives (xv=v f), hence (rv=vσ(r)) for all r. Necessarily c∈(x): otherwise v would be a unit of S, so σ would be injective by the commutation rule, whereas its image is of smaller dimension. In this new basis write (v^2=v a+b), again with a,b∈(x). Associativity applied to (xv^2) and (v^2v) gives

    a(f−σ²(x))=0,         b(x−σ²(x))=0,
    a²+b=aσ(a)+σ(b).

The second equality gives (b∈(x^{m-1})), so (σ(b)=0), and hence (b=aσ(a)-a²). If a has order j and is nonzero, then either (2j≥m) or (aσ(a)-a²) has order exactly 2j. In particular (2j≥m-1).

**Positive criterion.** The inclusion algebra is brick-finite for q≤3, regardless of a,b and the initial derivation. The same presentation chart (X_B=[1_p|vB]) is available after the basis change. With W=0, one can transport B by any left (GL_p(σ(R))) and any right (GL_ℓ(R)): lift an invertible matrix over σ(R) to an invertible matrix over R by taking arbitrary entry lifts (the residues are unchanged), then use the block-diagonal E and (G=P) as in (1). This computation uses only (rv=vσ(r)). Write T=σ(R). Over the commutative rings T⊂R, transposition identifies this subsidiary matrix action with right (GL_p(T)) and left (GL_ℓ(R)) on (M_{ℓ,p}(R)). The two-vertex algebra of T⊂R is brick-finite when q≤3 by [the free-thickening argument in the one-sided note](2026-11-27-042622-bricks-of-one-sided-local-inclusions-of-index-two.md). Accordingly its presentation spaces have open orbits. Their orbits pull back to dense original orbits by the same chart argument. Rank-two integral coverage finishes the proof.

**Negative criterion.** If q≥4 and m≥6, the weight (3,−2) is missing. This also holds for m=4,5 when (a∈(x³)). Use (U=R/(x^4)), on which σ acts through scalars, with (aU⊆soc U) and bU=0 by the preceding bounds. In the m=4 exception the additional condition on a ensures b=0 by its formula. Put (L_λ=⟨ 1,x+λx³⟩⊂ U) and form the S-submodule of (S⊗_R U) with graph

    K_λ = { −a l + v l : l∈L_λ }.

Closure under R follows because every r acts on −al and on vl as its scalar residue; closure under v follows from (v^2=va+b) and bU=0. The associated module has low space U, high space ((S⊗_R U)/K_λ), and the natural structural map. Every morphism between two of these objects is uniquely determined by its low component, multiplication by p∈U, and exists precisely if (pL_λ⊂ L_μ); its action on the graphs then commutes with multiplication by a. For (p=c+d(x+μx³)), comparing successively the x² and x³ coefficients of (p(x+λx³)) forces d=0 and ((λ-μ)c=0). All modules are therefore bricks and are mutually Hom-orthogonal for different parameters. Their common dimension is (4,6). For any low ideal I⊂U its S-span in the high space has dimension (2dim  I-dim (I∩ L_λ)), since multiplication by a preserves I. For the proper nonzero ideals these dimensions are 5,4,2 in order of decreasing dimension, proving (3,−2)-stability. Inflation handles identity tails as before, and extension to an infinite field handles finite k.

A genuinely non-square-zero example is (R=k[x]/(x^6), σ=ε, xv=0, v²=vx³). Associativity and right freeness can also be checked from monomial reductions on (x^6,xv,vv): the only nontrivial overlap vvv reduces to zero by both routes, as does xvv. The basis is (x^j,vx^j) for 0≤j<6. There is no skew square-zero right-basis generator w. Indeed write (w=vh+c) for h a unit in R. If (xw=wσ'(x)), the v-component forces (σ'(x)=0), then (xc=0), hence (c∈(x⁵)). It follows that (w²=v h(ε(h)x³+c)≠0). The canonical quotient obtained by killing coefficients of the quadratic relation kills (x³) and is brick-finite. The graph family above supplies the explicit missing weight for the original algebra.

## The final singular uniserial cases

Suppose q≥4, m∈{4,5} and the coefficient a has order two, say coefficient a₂≠0 at x². The inclusion is brick-finite precisely when m=4 or σ(x)≠0. In the remaining case m=5 and σ(x)=0 the weight 3[P_S]−4[P_R] is missing in the stated matrix convention.

To see this, retain the skew generator v, and redo the unrestricted comparison of [1|vB] when v²=va+b. For G=P+vBW, the remaining columns in the equation G X_(B')=X_B E give

    Q=b σ(BW) B',        B Z=[σ(P)+a σ(BW)] B'.

Conversely every such solution with P,Z having invertible residues gives an equivalence, since Q has zero residue and G has the residue of P. The reductions q_columns≤p, ℓ≥p and B=[1_ℓ;X] for s=p−ℓ>0 remain valid. Here and below q_columns is the number of low source columns and ℓ=q_columns−p.

First take m=4; then necessarily σ=ε. On B=[1_ℓ;X], B'=[1_ℓ;X'] with X,X' radical, write the entries of σ(P) in two blocks of sizes ℓ,s. The bottom-left block must vanish by reducing BZ modulo (x); let the other three blocks be A,C,F. Set σ(W)=[W₀,W₁]. Since σ(B)=[1_ℓ;0], the top row of the matrix equation determines Z. The bottom row becomes

    X(A+C X'+a W₀+a W₁ X')=F X'.                 (3)

Here A∈GL_ℓ(k), F∈GL_s(k), and C,W₀,W₁ are arbitrary scalar matrices of the indicated sizes. Every solution gives an equivalence: choose constant matrices P,W lifting these prescribed blocks. The two invertibility requirements follow from those on A,F. Write X=xM+x²N+x³L. The three coefficients of (3) are

    M A = F M',
    N A + M C M' = F N',
    L A + M C N' + N C M' + a₂ M W₀ = F L'.      (4)

On the dense locus where M has full possible rank, these admit finitely many orbits. In fact, if M is surjective put M=M' in standard form. The freedom MCM removes arbitrary components of N on a complement to ker M since these are exactly maps vanishing on ker M. The stabilizer of M acts independently on its kernel and target, so the restriction of N to ker M has finitely many rank types. The last equation is then always solvable using W₀, since M is onto and a₂ is nonzero.

If s>ℓ normalize M to the column [1;0] with lower block of size t=s−ℓ. The second and third equations allow the upper ℓ rows of N and L to be zeroed by C and W₀ respectively. Denote their lower blocks by Y and Z. After this normalization write F=(A,G;0,H) and C=[C₁,C₂]. The upper rows of the second equation prescribe C₁=G Y'. The upper rows of the third equation can always be satisfied by W₀. The remaining conditions are exactly

    Y A=H Y',          Z A+Y G Y'=H Z'.           (5)

On the dense locus where Y has full possible rank, these have only finitely many orbits. If Y is onto, YGY removes exactly the maps vanishing on ker Y, and only the rank of Z restricted to ker Y remains, as above. If Y is injective, YGY removes all maps with image in im Y; the rank of the map from the full domain to coker Y suffices since its two change-of-basis groups act independently. All the imposed generic ranks describe nonempty dense conditions: the entries in the next lower block were arbitrary independent coefficients before each elimination. Thus the projective presentation orbit is open for each multiplicity, proving brick-finiteness when m=4.

For m=5 and σ(x)≠0 write σ(x)=d x⁴ with d nonzero. The calculation modulo x⁴ is exactly the preceding m=4 calculation. Every equivalence we used there lifts. Indeed choose the scalar blocks A,C,F,W₀,W₁ as above and initially lift them as constants. Since a∈(x²) and σ(X)∈(x⁴), the product aσ(BW) equals [aW₀,aW₁;0,0] in R. Take the upper block equation to define Z exactly. The lower block can fail only in degree four. Its entire degree-four error can be removed by adding x times an arbitrary scalar s×ℓ matrix to the lower-left block of P, since σ sends this addition to d x⁴ times that matrix. This does not change the upper equation, the prescribed lower coefficients in smaller degrees, nor invertibility. Consequently a general B in the five-layer case is classified, up to equivalence, by the finitely many generic four-layer forms above. Each of these forms can be lifted by coefficients with zero x⁴ term. There is an open orbit as required.

Finally take m=5 and σ=ε. The derivation of (3) did not use m=4. For p=3, ℓ=1 and s=2 the factor on the left in parentheses is a single unit of R. Hence the span of the two entries of X in J, as a k-subspace, is determined up to multiplication by a common unit under every equivalence. It ranges over the entire Grassmannian Gr(2,J) on the open locus of independent entries. This Grassmannian has dimension four. The five-dimensional unit group of R has trivial action on subspaces by scalars and by 1+soc R, two independent one-dimensional subgroups. Its orbits have dimension at most three, so none is dense. If the original matrix space had an open orbit, it would induce a dense orbit also in the normalized X-space: the general first-block normalization, subtraction of R-parts, and normalization of the residue of B all have invertible chart coordinates and leave the entries of X free. Its image in Gr(2,J) would be dense, a contradiction. The resulting missing weight inflates to every larger tree containing this edge (alternatively its two-vertex missing weight gives E-infinitude there by quotient). For the specific weight extended by zeros one can note directly that its differential and endomorphism spaces on the two retained labels are the same for such a tree, since the unique paths between these vertices lie in the retained edge.

This completes the classification for every singular endomorphism of every uniserial smaller vertex, with arbitrary twisted derivation and arbitrary associative quadratic relation. For an invertible σ one has a left as well as right R-basis 1,u, by the leading coefficient in ru=uσ(r)+δ(r). The two-sided normal-quotient reduction in [the normal-element note](2026-11-27-042622-normal-nilpotent-quotients-and-acyclic-tensor-algebras-with-frobenius-vertices.md) gives brick-finiteness. The one-edge classification therefore covers every uniserial smaller vertex.

## Universal quotient for arbitrary one-sided inclusions and long small-ring tails

Return to an arbitrary split local R and an arbitrary quadratic generator u. On E=J/J² let H,D be induced by σ and δ. These maps are well defined: both preserve J, and the twisted derivation rule implies δ(J²)⊂J². The subspace J²+uJ² is a two-sided ideal of S by the multiplication formulas, and quotienting by it at S and by J² at R preserves the free rank-two inclusion. Thus the square-zero proof applies to this actual quotient.

Write e=dim E/(HE+DE). If e≥2, the original inclusion has the missing weight (3,−2). For e≥1 the same proof over an algebraic closure gives actual compatible surjective ring maps from the inclusion to the canonical pair

    k[t]/(t²) ⊂ k[t]/(t²) ⊕ w k[t]/(t²),        tw=w²=0.

Indeed the successive Fitting reductions are compatible ideal quotients, followed by a change of generator with square zero. Quotient by HE+DE as before and, if e>1, by a complementary radical hyperplane to retain one direction. These maps simultaneously give a surjection on any tree enlarged by identity arrows, by using the same quotient of R on every R-vertex and the same quotient of S on every S-vertex. Tensor multiplication along paths respects the maps. Conversely, e=0 forces σ to be invertible. On V=E/HE the induced operator D has square zero, as proved in the square-zero quotient. Hence e=0 implies V=DV=D²V=0. Surjectivity of H on E gives surjectivity of σ on each Jⁱ/Jⁱ⁺¹ because the graded algebra of the radical filtration is generated in degree one. Nilpotence of J then gives surjectivity, hence invertibility of σ on R. For invertible σ, the map r↦ru has σ as its coefficient on the second basis vector, so 1,u are also a left R-basis. This also shows by the left residue calculation that a genuinely one-sided free inclusion must have e≥1.

Consequently every genuinely one-sided inclusion, irrespective of R and of the derivation and the quadratic polynomial, gives an E-infinite path as soon as the exceptional S-vertex is incident to a chain of four R-vertices. This follows by inflating the canonical dual-number tree quotient just obtained and the sharp n=5 obstruction of [the identity-chain note](2026-11-27-043133-sharp-brick-finiteness-cutoffs-for-chains-at-a-one-sided-inclusion.md); all orientations of the regular edges are covered. Over an arbitrary field use split descent of E-finiteness from the algebraic closure. Additional tree vertices may be killed. When σ(J) and δ(J) both lie in J² one has e=dim J/J². Any non-uniserial low vertex then already gives the two-vertex missing weight, and otherwise the exact one-edge classification above applies.

## All placements of the exceptional edge on long chains

**Theorem.** Every chain of at least five vertices with one genuinely one-sided rank-two free inclusion and otherwise identity edges is E-infinite. The exceptional edge may occupy any position. The orientations of all identity edges are arbitrary.

By the preceding compatible quotient it suffices, over an algebraically closed field, to treat the canonical dual-number pair R=k[t]/(t²) ⊂ S=R⊕wR, with tw=w²=0. Any connected subchain can be obtained by quotienting out the other vertices. As above four small vertices together with their adjacent large vertex give the earlier five-vertex small-tail example.

For the opposite placement, use the five-vertex auxiliary tensor algebra with diagram

    k → k → k → R ← R,

all arrows given by regular inclusions. Its locally free Euler form on ranks (a,b,c,d,e) is a²+b²+c²+2d²+2e²−ab−bc−2cd−2de, which vanishes at (1,2,3,2,1). The [local Nakayama classification](2026-11-27-040024-quadratic-classification-for-acyclic-tensor-algebras-over-local-nakayama-algebras.md) makes it E-infinite. It admits an infinite semibrick by [Claim 9](../CLAIMS.md#9-equal-class-zero-hom-pairs-give-stable-dependent-semibricks-and-the-three-tier-fixed-algebra-collapse).

Apart from finitely many arm-supported bricks, its bricks are represented by a flag of k-spaces L₁⊂L₂⊂L₃⊂U and an R-submodule M⊂U. Indeed restrict the three k-module arrows, including the underlying k-map into U, to the ordinary four-vertex equioriented path, and decompose this representation into intervals. All intervals ending before U split off in the full representation: their inclusion and projection have component zero at U, so they still commute with the R-actions and with the remaining R-arrow. A brick supported on such an interval is one of finitely many possibilities. For the R-arrow M→U, any nonzero kernel gives a nonzero endomorphism supported on M, by mapping a simple quotient of M into its kernel through the unique simple R-module. Such an endomorphism is a nonunit when U or any other vertex is nonzero. With support solely on M the only brick is the simple. This proves the required flag description, allowing repeated or zero flag spaces. Morphisms are precisely R-maps on U respecting all those subspaces and the R-submodule M.

Now use one vertex R with module U, the adjacent S-vertex with module V=(S⊗_R U)/wL₁, and the usual inclusion U→V. As a vector space V=U⊕w(U/L₁), with w sending U into the second copy, killing that copy, and t acting there as zero. For the next three S-vertices take the following nested S-submodules, in order from the far leaf toward V:

    w(L₂/L₁)  ⊂  w(L₃/L₁)  ⊂  M ⊕ w(U/L₁)  ⊂  V.

Here M is included in the first copy U and is R-stable. Each indicated inclusion is S-linear. A morphism between two core pairs U→V is determined uniquely by its R-component p, and it exists exactly when pL₁⊂L₁', because the map S⊗p must send wL₁ to wL₁'. At the remaining three vertices the maps are restrictions of the resulting map of V and exist exactly when p respects L₂,L₃,M. This gives a fully faithful functor on all flag objects and sends the infinite semibrick obtained by dropping the finitely many exceptions to an infinite semibrick. Thus a single small vertex with four large vertices is E-infinite. For arbitrary orientations of the identity arrows, reflect repeatedly at large vertices away from the vertex incident to the exceptional edge, applying the kernel/cokernel equivalences from [the identity-chain note, “Explicit obstructions and the orientations”](2026-11-27-043133-sharp-brick-finiteness-cutoffs-for-chains-at-a-one-sided-inclusion.md). Removing at most one vertex simple before each equivalence preserves the resulting infinite semibrick. These reflections leave the exceptional bimodule intact.

When there are at least two vertices of each type, use the further compatible quotient R→k and S→D=k[w]/(w²) sending t to zero. The regular inclusion arrow descends onto the regular arrow of k⊂D. For at least five vertices the resulting local Nakayama chain contains either three k-vertices and two D-vertices, or two k-vertices and three D-vertices. In order from the k-end to the D-end, the corresponding locally free forms vanish at (1,2,3;2,1) and (2,4;3,2,1), respectively. Thus the Nakayama classification again gives E-infinitude, independent of orientation; its infinite semibrick inflates. All the E-infinitude conclusions over an arbitrary field follow using the split base-extension result. This completes the chain theorem. Branching diagrams containing such a chain inherit its obstruction by vertex quotient.

A sharper three-vertex bound holds if the original pair maps onto the canonical augmented pair with smaller ring R₃=k[t]/(t³) and high ring S₆=R₃⊕wR₃, tw=w²=0. For two small vertices and one large vertex this is the cited sharp identity-chain result. For one small vertex and two large vertices take the auxiliary path k→k→R₃, whose locally free Euler form vanishes at (1,2,1). All bricks except the finitely many ordinary intervals supported solely on the k-arm are flags L₁⊂L₂⊂U, by the same interval argument. The flag construction uses V=(S₆⊗U)/wL₁ and the single additional high submodule w(L₂/L₁)⊂V. Its fully faithful image therefore contains an infinite semibrick, and reflection covers the opposite identity-edge orientation.

In particular for R=k[x]/(xᵐ), m≥4, and q=ord σ(x)≥3, every three-vertex chain containing the exceptional edge is E-infinite, for arbitrary derivation and quadratic relation. In the skew basis v above, the ideal (x³)+v(x³) is two-sided. In the quotient one has σ(x)=0, b=0 and a∈(x²) by the inequality 2 ord(a)≥m−1 and the formula for b. Since (x²) is now the socle, changing v to v−a makes its square zero and preserves the augmentation commutation rule. This gives the required canonical quotient.

## A sharp positive cutoff for the uniserial case of commutation order two

Let R=k[x]/(xᵐ) and q=ord σ(x)=2 (including m=2 with σ(x)=0). Assume S forms the end of the path, so that all other vertices carry R and are linked by identity arrows. For an arbitrary derivation and quadratic relation the path is brick-finite for n≤4 vertices and E-infinite for n≥5. Only the positive assertion remains to prove. Work over the algebraic closure and use a skew generator v as before.

Orient projective morphisms from all the small labels toward S. Remove unit-pivot interval complexes and isolated labels exactly as in [the sharp identity-chain note, “Generic cancellation at the small labels”](2026-11-27-043133-sharp-brick-finiteness-cutoffs-for-chains-at-a-one-sided-inclusion.md). This step uses only the regular bimodules between the small vertices and the full regular left S-block to clear entries in a pivot column. The remaining differential consists of p rows over S and d columns grouped over R by the original small source labels. The domain Rᵈ carries its standard flag of partial source multiplicities, and its automorphisms are the invertible R-matrices preserving the flag. For d≤p a general differential is reduced to a coordinate inclusion using only S-rows. For d>p the first p columns of a general differential form an invertible S-block; after left normalization subtract the R-parts of the other columns using these p pivot columns. These operations respect the flag, ordering source blocks nearest S first, as every remaining column comes no earlier than every pivot column. The resulting matrix is [1_p | vB]. Under the coordinate split Rᵈ=L⊕K into the first p and last d−p columns, the source flag has the form Lᵢ⊕Kᵢ.

It suffices to use the restricted set of isomorphisms W=0 in the comparison. For all parabolic P and Z independently preserving the flags on L and K, respectively, the source change diag(P,Z) is allowed. The target change G=P preserves the identity block and the relation P v=vσ(P) gives the subsidiary row and column transformations on B by the parabolic over T=σ(R) on Tᵖ and the parabolic over R on K. Every T-parabolic element lifts to a corresponding R-parabolic P: lift its entries from T through σ, using zeros in all prescribed zero blocks. The residue is the same and ensures invertibility.

Lift the commutative inclusion T⊂R to T'⊂R' where R'=k[x]/(xᵐ'), m'=2⌈m/2⌉ and T'=k[f] for a lift of f=σ(x) of order two. In the exceptional case m=2 and f=0, simply take R'=R, T'=k. As in the free-thickening construction, R' is free of rank two over T'; the rings map onto R,T. We may solve the subsidiary matrix problem over R' and T'. Reduction is a surjective equivariant linear map on the spaces of matrices, so a dense orbit over the thickening maps into a dense orbit downstairs. The given flag parabolics reduce to the appropriate parabolics, and a block-diagonal form reduces to a block-diagonal form.

Over R',T' interpret B as the middle arrow of the auxiliary valued chain with one T'-vertex for each nonrepeat proper Lᵢ and one for T'ᵖ, and one R'-vertex for each nonrepeat proper Kᵢ and one for R'^(d−p). Each arm consists of split inclusions toward its respective central space. The central map is T'-linear from R'^(d−p) to T'ᵖ. To see its coefficient space as entries in R', write R'=T'·1⊕T'·x and take the T'-linear functional λ:R'→T' extracting the x-coefficient. The multiplication pairing λ(rs) in this basis has matrix (0,1;1,λ(x²)), whose determinant is −1. Thus λ identifies R' with its T'-dual, compatibly with multiplication on both sides. The central map space and its parabolic row and column operations are exactly the required ones.

The auxiliary chain has at most n vertices: each strict intermediate original flag contributes at most one proper Lᵢ or proper Kᵢ. Its only multiple edge is the central rank-two edge. At total rank ≤4 its locally free Euler form is positive definite for any position of this edge, including the middle edge of F₄. The local Nakayama classification applies. More precisely the argument in [the sharp identity-chain note, “Positive cases and finiteness of normal forms”](2026-11-27-043133-sharp-brick-finiteness-cutoffs-for-chains-at-a-one-sided-inclusion.md) now applies verbatim to these auxiliary locally free chains: the general arrow matrix with fixed split flags has an open parabolic orbit, and in flag-adapted bases it is a sum of a fixed finite list of indecomposable locally free rigid representations as the ranks vary.

Reducing the resulting adapted block-diagonal matrices gives a finite list of summand matrices with their label flags for the original B, covering a dense set at each size. To lift the decompositions to [1|vB], lift the T-row change using σ to the flag on L; use the same lift on the S-rows, so that the first block remains 1. The K-column change is already allowed. In the resulting direct-sum bases each T-row summand of B specifies equally many target S rows and pivot L columns; each R-column summand specifies the corresponding K columns at their original labels. Thus each summand is the lift [1|v B_summand] with its prescribed labels and the general differential is a sum of a fixed finite list. It lies in an open orbit: the pivot charts allow B to vary freely, and its dense subsidiary orbit is contained in one original orbit. Every presilting differential must lie in the unique open orbit at its size. It follows that there are only finitely many indecomposable two-term presilting objects, proving brick-finiteness. Reflections away from the exceptional edge preserve brick-finiteness for every orientation of the small identity edges as before. The universal five-vertex theorem supplies the negative half.

## Connected tensor algebras with at least five vertices

Let A be the tensor algebra of a finite connected acyclic quiver on at least five vertices, based at finite-dimensional split local rings, with arrow bimodules projective separately on both sides. Over every field, E-finiteness is equivalent to brick-finiteness for A. When the locally free Euler form Q is positive definite, the finite cases are precisely the all-regular diagram and the diagram whose exceptional index-two inclusion is free on both sides over the smaller ring. Here parallel arrows between the same two vertices are combined before speaking of an edge. For Q not positive definite the earlier locally free resolution gives a missing weight.

For the reduction to weighted trees, use [the local tensor-algebra argument](2026-11-27-042622-normal-nilpotent-quotients-and-acyclic-tensor-algebras-with-frobenius-vertices.md). For positive Q the graph is a tree, each regular edge has normalized weight one, at most one edge has unequal ranks, and an index-three edge is isolated. With a single index-two edge the graph must be a path. Otherwise take a branch vertex and the shortest path from it to the nearer endpoint of the double edge (length zero is allowed). Put one along this path, 1/√2 at the far endpoint of the double edge, and 1/2 at each of two other neighbors of the branch vertex. Put zero elsewhere. For Q in normalized coordinates, the path contributes one, the far endpoint and its edge contribute −1/2, and the other two neighbors and their edges contribute −1/2 together. This contradicts positive definiteness. Thus the one-sided case has a five-vertex subpath containing the exceptional edge and is E-infinite by the chain theorem above. Regular bimodules on the other edges can be identified along the tree. In the all-regular and the two-sided index-two cases the normal-quotient argument cited above gives brick-finiteness.

Together with the rank-two theorem, the only unresolved connected ranks for the implication in this split local tensor-algebra class are three and four. A product is E-finite (respectively brick-finite) exactly when each connected factor is, so a total-rank bound alone does not exclude a small unsettled component.

## Canonical implications

The one-edge classifications allow arbitrary derivations and quadratic coefficients. The long-chain exclusion proves Demonet for every connected local tensor algebra in the stated class with at least five vertices.

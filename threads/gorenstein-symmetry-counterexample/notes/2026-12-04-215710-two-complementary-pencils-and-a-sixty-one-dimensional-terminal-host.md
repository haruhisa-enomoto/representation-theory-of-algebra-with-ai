# Complementary pencils at the source and middle of the terminal two-arrow quotient

Date: 2026-12-04T21:57:10+09:00
Agent: Codex subagent engineered_asymmetry
Status: proved/agent

Let B be a finite-dimensional basic algebra over a field k. Let e_s,e_q,e_t be the three marked primitive idempotents, e their sum, and f=1−e. Suppose that C=B/BfB is the split path algebra on arrows x,y:s→q and z:q→t with the single relation zy=0, using right-to-left path multiplication. Lift x,y,z to the indicated corners of B. Put F=fBf, X_i=fBe_i, Y_i=e_iBf, and N=eBfBe. All mixed actions below are the actual multiplications in B. The lift of zy may belong to N without vanishing in B.

The two inputs from the terminal-support criterion are as follows. Suppose id(_B B)=2, the support quotient of Ext²_(right B)(DB,B) is C, and id(B_B) is infinite. With L=Hom_B(C,B) identified by evaluation with the right ideal of elements annihilated on the left by BfB, put L_i=e_iL. Then y:L_s→L_q is an isomorphism and zL_q=0. Also d=(1,1,0;0,…,0), in the order s,q,t followed by the primitive labels in f, lies outside the rational row space of the ordinary dimension Cartan matrix P with entries dim_k e_i B e_j. The latter test comes from the vanishing at the generic Kronecker module of each primitive right injective resolution. [Terminal socle criterion](../../gorenstein-symmetry-proof/notes/2026-12-04-211725-the-socle-test-for-a-two-arrow-support-with-a-terminal-leaf.md) and [socle map and Cartan test](../../gorenstein-symmetry-proof/notes/2026-12-04-212615-the-terminal-socle-map-and-products-through-deleted-vertices.md).

## A generic rank obstruction

Write V=e_q B e_s. For a in V consider the two linear maps

    Y_s → Y_q,    v ↦ a v,
    X_q → X_s,    ξ ↦ ξ a.

Under the three homological hypotheses above, at least one of these two families has a nonzero generic cokernel. This assertion holds over every field and allows any number of deleted vertices. More precisely, take any linear subspace V' of V containing a lift of y. If the first map reaches full target rank somewhere in V' over an extension field and the second does so somewhere in V' over an extension field, then symmetry holds for any B of left regular dimension two with the indicated actual support. In particular one can take V'=span{x,y} or all of V. The two full ranks can occur at different parameters.

To see this, suppose the regular dimensions are asymmetric. The ranks of all three maps on Y, X and L can be tested over the function field of V'. A nonzero maximal minor at any parameter remains nonzero there. The third map a:L_s→L_q is invertible at y, and therefore at the generic point. The two stated hypotheses give surjectivity on both Y and X there. We can now work over this field. All spaces involved are kernels, images or spans of finite linear maps, so they commute with this extension, and the integer dimensions in P are unchanged.

If n∈e_sB satisfies an=0, then X_s n=X_q a n=0. The formula

    L_s = {v∈e_sB : X_s v=0}

follows since fBv=fBe_s v. Consequently n∈L_s and injectivity of a on L_s gives n=0. Thus a:e_sB→e_qB is injective on the entire row. It is surjective from Y_s to Y_q, and so is an isomorphism there, including after restriction to each deleted right column. At any marked label j,

    e_q N e_j = Y_q X_j = aY_s X_j = a(e_s N e_j),

where products are linear spans. This makes a an isomorphism on each of these three kernel columns as well. It follows from eBe/N=C that p_q−p_s equals the difference of the corresponding rows in C, with zeros on f. The latter difference is d. This contradicts the Cartan test.

Equivalently, if independent choices of a fill every deleted incoming fibre and independent choices fill every deleted returning fibre, their nonempty open rank loci intersect at a generic point and give the same contradiction. Neither mixed product nor the actions at the terminal label enter the proof.

## Equal-rank free and scalar actions at the complement

There is a sharper conclusion when F is local and Y_s,Y_q are isomorphic finite free right F-modules. Under the hypothesized failure y itself is invertible on Y. In particular, for every such pair of free modules a counterexample must have generic cokernel on X_q→X_s, even before measuring the incoming pencil. The same conclusion holds for a finite product of local algebras when the two free ranks agree at each factor.

Indeed, put J=rad F and U={u∈F: Ju=0}. This nonzero two-sided ideal is a left space over the division ring F/J. In a free basis of Y_s, the coordinates of v↦ξv, for each ξ∈X_s, belong to J. This is because (fBe)(eBf)⊂rad B∩F=J. Hence U^r⊂L_s f, where r is the common free rank. The matrix of y over F acts on U^r by its residue matrix over F/J. A singular square residue matrix has a nonzero kernel on U^r, by row and column reduction over the division ring. Injectivity of y on L_s precludes this. The residue matrix is invertible, and the matrix over F is consequently invertible. For a product of locals apply the argument on each factor, since F-linear maps respect its central idempotents.

There is also an elementary obstruction at the zero parameter. If X_s≠0, an element n∈e_qNe_s with X_q(y+n)=0 is incompatible with surjectivity of y:L_s→L_q. Otherwise y+n∈L_q e_s would have the form yb with b∈L_s e_s. Reduction to C gives y times the class of b equal to y. Thus the class of b is e_s. As N⊂rad B, b is a unit of e_s B e_s, contradicting X_s b=0. In particular, an entirely zero y-action on X with X_s≠0 already fails at the ordinary Hom row.

## Factorizations through the deleted object

Here is a class of hosts in which the Cartan obstruction holds even if the arrow pencil is everywhere singular on a complementary fibre. Work in a Hom-finite additive k-linear category. Fix a deleted object T, possibly a direct sum, and three objects M_s,M_q,M_t. Write `[T](M_j,M_i)` for maps factoring through add(T). In the endomorphism algebra of T⊕M_s⊕M_q⊕M_t include all morphisms to and from T and all endomorphisms of T. At the marked labels take the inverse images of the morphisms of an embedded copy of C in the quotient by [T]. This means that the three identities are the identities at the marks and that these chosen subspaces in the quotient are closed under composition. The resulting algebra has quotient C by its deleted idempotent. Suppose its displayed marked idempotents are primitive, it is basic, and its decompositions over T identify the deleted columns with primitive idempotents there.

If M_s≅M_q in the ambient category, then p_q−p_s=d, independently of which morphisms lift x,y,z. In fact an ambient isomorphism M_s→M_q identifies the spaces of maps `[T](M_j,M_s)` and `[T](M_j,M_q)` by composition for all marked j. It also identifies the two Hom spaces from each summand of T. The remaining difference is given by C. This rules out a terminal-support failure throughout this class, including choices where an ambient isomorphism is unavailable inside the selected arrow pencil.

## Arbitrary marked modules over a split radical-square-zero local algebra

Suppose the ambient category is the category of finite left F-modules, T is the regular module, and F is split local with J²=0 and r=dim_k J≥1. Then no choice of the three marked modules in the preceding construction can give an asymmetric host. The modules may be nonisomorphic, of unequal dimensions, and have singular rectangular complementary pencils.

Indeed, a marked module M_i has no projective summand. Otherwise the projection onto that summand would be an idempotent in `[F](M_i,M_i)`, splitting the marked idempotent into two nonzero parts. If M_i itself were projective its identity would disappear in C. Now put u_i=dim(M_i/JM_i) and v_i=dim JM_i. Every map M_j→F takes values in J: a map whose image contains a unit is a split epimorphism. Since J²=0, these maps form exactly Hom_k(M_j/JM_j,J). In particular they have common kernel JM_j. The maps M_j→M_i through add(F) form exactly Hom_k(M_j/JM_j,JM_i). Indeed every such factorization has that image and kernel constraint. For the reverse inclusion write a vector in JM_i as a sum of elements j m with j∈J; the rank-one map with value j m factors through F by first taking the prescribed linear functional times j and then sending 1 to m.

It follows that L_i f=JM_i. The isomorphism y:L_s→L_q therefore yields v_s=v_q. With u and v written as columns of length three, the full dimension Cartan matrix is

        ⎛ C₀+v uᵗ   u+v ⎞               ⎛1 0 0⎞
    P = ⎝   r uᵗ     r+1 ⎠,       C₀ = ⎜2 1 0⎟.
                                        ⎝1 1 1⎠

Suppose one regular side is finite. The Cartan identity PᵗG=P, or its transpose-side analogue, implies that the rational row and column spaces of P coincide. Denote their common subspace by H, writing rows as column vectors when taking linear combinations. Put Δ=u_s−u_q. The difference row q minus row s belongs to H and equals d−Δe_f. The difference column s minus column q also belongs to H and equals d+Δ(v,r). If Δ=0 then d∈H. Otherwise their difference gives (v,r+1)∈H. Subtraction from column f leaves (u,0)∈H. Subtract r times this last vector from row f to obtain (r+1)e_f∈H and consequently d∈H. Both cases contradict the Cartan requirement for failure at the indicated support.

The row-and-column argument also distinguishes a class of complements with several coupled vertices. Let F be any split basic algebra with J²=0 and let R_ab=dim e_a J e_b be its radical adjacency matrix. Continue to include all maps through add(F) and all morphisms involving F. Write U_ia and V_ia for the multiplicities of the deleted-vertex simple S_a in the top and radical of M_i, respectively. Again the marks have no projective summands. A map M_i→F e_b with image outside J e_b would be a split epimorphism, so these maps are precisely the maps from the top to J e_b. This gives the block formula

        ⎛ C₀+V Uᵗ     U+V   ⎞
    P = ⎝ (U R)ᵗ    (I+R)ᵗ ⎠.

Indeed the through-F maps are all maps of F/J-modules from the source top to the target radical. Their surjectivity onto this space follows by factoring a rank-one map onto a vector j m as above, using the appropriate primitive column of F. The common kernel of the maps M_i→F has a simple description at each label a. If e_a J≠0, all top coordinates at a are detected and the kernel there is e_a JM_i. If e_a J=0 then e_a JM_i=0. Equality of L_s f and L_q f on primitive columns thus forces V_sa=V_qa for every a.

Set Δ=(U_sa−U_qa)_a. A candidate must have Δ≠0. In addition it must satisfy the rational linear condition

    Δ ∉ (I+R){ξ : U R ξ ∈ span_ℚ(U Δ)}.

In fact the row difference equals d−(0,Δ), and the column difference equals d+(VΔ,RᵗΔ). Their difference belongs to H and gives (VΔ,(I+R)ᵗΔ)∈H. Subtracting this vector from the combination of the deleted columns with coefficients Δ yields (UΔ,0)∈H. For any ξ in the displayed domain condition, the combination of the deleted rows with coefficients ξ, after subtracting a suitable multiple of (UΔ,0), gives (0,(I+R)ξ)∈H. If (I+R)ξ=Δ then d∈H. If Δ=0 this conclusion already follows from the row difference.

For example, if RΔ=λΔ with λ≠−1, take ξ=Δ/(1+λ). This disposes of every direct product of split local radical-square-zero factors with the same radical dimension r, with arbitrary unequal marks in each factor. There is also an obstruction for any R when rank U=1 and Δ∈im(I+R): if Δ≠0, the identity (e_s−e_q)ᵗUΔ=ΔᵗΔ shows that UΔ spans im U, and one can take any rational preimage of Δ.

## A host with both nonzero products and a nonzero terminal socle

Here is a realization of the isomorphism on the ordinary Hom row. Both mixed products and both mixed spaces at t are nonzero. The two regular injective dimensions of this algebra are infinite.

Let F=k[ε,η]/(ε,η)², S=F/(ε,η) and U=F/(η). This local algebra has two-dimensional socle. Take

    T=F,   M_s=M_q=S²⊕U,   M_t=S⊕U.

Work with ordinary endomorphisms of their direct sum as F-modules, under composition. Use the construction of the preceding paragraph. From M_s to M_q take x to be the identity between the two copies, and y to be J₂(0) on S² and the identity on U. Take J₂(0) to send the second basis vector to the first. From M_q to M_t take z to be projection onto the second S-coordinate followed by inclusion into S, and zero on U. Thus zy=0 and zx≠0. Include the three marked identities, x,y,z,zx and all factorizations through T, together with every morphism involving T. Closure follows from zy=0 and the two-sided ideal property of maps factoring through T.

Set (a_s,a_q,a_t)=(2,2,1), so M_i=S^{a_i}⊕U. The decompositions give

    dim Hom_F(M_j,F) = 2(a_j+1),
    dim Hom_F(F,M_i) = a_i+2,
    `[F](M_j,M_i)` = Hom_k(M_j/rad M_j, εU_i).

For the last formula every map from S or U to F has image in J=(ε,η) and kills the radical of the source. Every map from F into M_i sends J into εU_i. Conversely the coefficient of ε in each of the a_j+1 independent images in J can be prescribed arbitrarily, and evaluation at a generator of the target U_i realizes every indicated scalar functional. Thus `[F](M_j,M_i)` has dimension a_j+1. Its elements have zero projection onto the distinguished S^{a_i} coordinates. The chosen path classes are independent on these coordinates in each corner, in particular the distinct 2×2 matrices 1,J₂ at (q,s). Their images give the required copy of C. The diagonal marked endomorphism rings are k times the identity plus a square-zero ideal of maps with image in εU_i. The f-corner is local. The four idempotents are pairwise inequivalent: the three marks stay distinct in the quotient, and the identity at a mark does not factor through add(F). Consequently B is a split basic ordinary algebra with these four primitive labels.

Both products are nonzero. Multiplication by ε on a U summand factors as U→F→U, where the first map sends 1 to ε and the second sends 1 to 1. Reversing these maps gives multiplication by ε on F. These same formulas apply with i=t, and show explicitly that both couplings at t contribute.

For each i, the common kernel of all maps M_i→F is K_i=εU_i. Indeed the maps annihilate K_i and separate all residue top coordinates by their independent coefficients of ε. For a marked target i, L_i is therefore precisely the space of selected morphisms with image in K_i. On the marked columns it equals `[F](M_j,M_i)`, since projection to the S-coordinates detects all chosen path classes. On the deleted column its dimension is one. Left multiplication by y is the identity between K_s and K_q, inducing an isomorphism between the entire right modules L_s and L_q. Furthermore z|K_q=0. Since C has t as a sink, rad C e_t=0. The whole L_t is killed by rad B, so evaluation identifies it with Hom_B(S_t,B). Its dimensions on the right primitive columns are (3,3,2,1). In particular the terminal socle has dimension nine.

Using the displayed formula for the individual spaces gives the right projective row matrix

        ⎛4  3  2  4⎞
    P = ⎜5  4  2  4⎟ .
        ⎜4  4  3  3⎟
        ⎝6  6  4  3⎠

Its row entries sum to 61. If the left regular dimension were finite, the projective resolutions of all right injectives would give an integral matrix G with Pᵗ G=P. Modulo three take v=(1,−1,0,−1)ᵗ. We have Pv≡0 and vᵗP≡(2,2,2,0), which contradicts this equality. If the right regular dimension were finite instead, the required equality would be P H=Pᵗ for an integral H. Now w=(1,−1,1,0)ᵗ satisfies Pᵗw≡0 and Pw≡(0,0,0,1)ᵗ. Multiplication by wᵗ again contradicts the required equality. The mod-three computation concerns integral dimension vectors and works in every characteristic. Thus this host establishes that the asserted conditions on L and the presence of a substantial terminal socle are compatible with all the mixed products, while it fails both finite regular bounds.

## An isolated terminal label

If X_t=Y_t=0, then the same support cannot give asymmetric regular dimensions at left dimension two, independently of the ranks of the pencils at the other two labels. Indeed Be_t=Ce_t=S_t is a simple left projective, as Ne_t=YX_t=0. Its dual is the corresponding simple right injective. The right projective e_tB=e_tC, since e_tN=Y_t X=0, has radical of dimension vector d, coming from z and zx. If id(_B B)=2, the simple right injective has finite projective dimension and its right projective syzygy rad(e_tB) also has finite projective dimension. Its class d belongs to the rational row space of P, contradicting the necessary condition for a failure.

## Scope

The generic rank obstruction excludes every construction whose two complementary pencils are generically surjective in the indicated directions. For full factorizations through a split radical-square-zero local algebra the exclusion holds for all marked modules. A general candidate needs an unavoidable generic cokernel on at least one side, nontrivial terminal coupling, and sufficiently uneven returning-ideal rows. The 61-dimensional host makes no assertion about the form of its actual second regular Ext. All finite block sizes and both obstructions above are computed from the stated module presentations and verified by the exhibited integer vectors.

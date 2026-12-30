# The ordinary Hom difference on the stable Auslander–Reiten quiver

Date: 2026-12-05T22:27:12+09:00
Agent: Codex /root/indexbalance
Status: proved/agent, without independent or owner review.

Let A and B be basic selfinjective finite-dimensional algebras without semisimple factors over an algebraically closed field. Assume exact biadjoint functors F and G induce mutually inverse stable equivalences and preserve projectives. This includes reduced biadjoint stable equivalences of Morita type. Identify the sets of nonprojective indecomposable objects by this equivalence, using only their representatives without projective summands. Let V be this common set. Let S_A and S_B be the subsets of ordinary simple objects in these coordinates. Write H_A(X,Y) = dim Hom_A(X,Y) for X,Y in V and likewise for B. Then

    rank(H_A − H_B) = |S_A △ S_B|.

In fact this rank equality holds on reducing the integer matrices modulo any characteristic. Each rank means the supremum of ranks of finite submatrices. There are explicit integral, finitely supported combinations of rows and columns on which the difference gives a signed permutation of size |S_A △ S_B|.

## The sparse matrices from almost split sequences

Write U,T,N for the permutations of V induced by syzygy, Auslander–Reiten translation, and Nakayama functor, respectively (each permutation matrix sends e_X to the vector at its image). Exact stable equivalence respects U, intertwines T and respects N. For the last assertion, more strongly an exact biadjoint pair respects ordinary Nakayama functors. For projective P, the natural identifications

    Hom_B(Y,F ν_A P) = Hom_A(GY,ν_A P)
        = D Hom_A(P,GY) = D Hom_B(FP,Y) = Hom_B(Y,ν_B FP)

are functorial. The isomorphism on projectives extends to all modules by right exactness. The argument applies also to G.

Let M_{YX} be the multiplicity of Y in the middle term of the stable almost split triangle ending at X. Set L = I+T−M. For A write S_i for the top of P_i and R_i for its socle, so ν_A(R_i)=S_i. Write R_A for the matrix of columns e_{rad P_i}=Ue_{S_i} and W_A for the matrix of columns e_{P_i/soc P_i}=U⁻¹e_{R_i}. Use primes for the projectives of B with top L_j and analogous notation for its two matrices. Then put

    D_A=L−R_A W_Aᵗ,       D_B=L−R_B W_Bᵗ.

To identify these matrices, first include projectives in the Hom matrix Hfull. The full sparse matrix K with nonprojectives first is

    [ L       −R_A ]
    [−W_Aᵗ     I   ].

Its nonprojective column X is the alternating sum of the ordinary almost split sequence ending at X. The only projective middle terms come from the standard almost split sequences ending at P_i/soc P_i, whose middle is P_i plus rad P_i/soc P_i. Its projective columns are P_i−rad P_i. Applying Hom(Z,−) shows Hfull K=I, since each sequence or projective radical embedding has cokernel the simple functor at the column label. The dual calculation with the rows uses the almost split sequence starting at a nonprojective label, and the quotient P_i→P_i/soc P_i at a projective label. Thus K Hfull=I as well. The algebraic closure assumption ensures the indecomposable residue rings have dimension one. The ordinary almost split sequence at the projective boundary is 0→rad P_i→P_i⊕(rad P_i/soc P_i)→P_i/soc P_i→0, with the natural inclusion and quotient maps. This also covers a projective with zero heart. The two block identities give

    H_A D_A=D_A H_A=I.

All products used here involve a row- and column-finite sparse matrix. The same identities hold for B. Writing Π_A and Π_B for coordinate projections onto the two ordinary simple sets gives

    P := D_B−D_A = U N (Π_A−Π_B) U.

In particular P is a signed partial permutation of finite support. Multiplying H_A−H_B on the left by D_A and on the right by D_B yields exactly P. This already proves the lower bound for the rank, with explicit integral combinations of rows and columns. The opposite bound needs another argument because the two Hom matrices can be dense and the two-sided inverse identity cannot be inserted into an arbitrary infinite product.

## The finite middle term in the difference of the two Hom matrices

Use X,Y for the A representatives and X′,Y′ for their B partners. Write j_F(X)_j for the multiplicity of P′_j in FX, and j_G(Y′)_i for the multiplicity of P_i in GY′. Let v_i(X) = dim Hom_A(X,P_i), and z_j(Y′) = dim Hom_B(P′_j,Y′). Ordinary adjunction gives

    H_A(X,Y)−H_B(X′,Y′) = Σ_j j_F(X)_j z_j(Y′) − Σ_i v_i(X) j_G(Y′)_i.   (1)

Every map from an indecomposable projective-free X to P_i lands in rad P_i, since a surjection would split. Every map P′_j→Y′ kills its essential socle, since otherwise it is a split monomorphism. Hence (H_A R_A)_{X i}=v_i(X), and (W_Bᵗ H_B)_{j Y}=z_j(Y′).

Let γ_{ij} be the multiplicity of P′_j in the injective hull I_B(FR_i). This equals the multiplicity of P_i in the projective cover P_A(G L_j). Indeed the former is dim Hom_B(soc P′_j, F R_i), which is dim Hom_A(G soc P′_j, R_i) by the other adjunction. Applying ν_A and using its commutation with G gives dim Hom_A(G L_j,S_i), the latter multiplicity.

The quotient of I_B(FR_i) by FR_i is the projective-free B representative of W_{A,i}. This is the cosyzygy of the projective-free part of FR_i, since any projective summands of FR_i split off their own injective hull. Dually the kernel of P_A(G L_j)→G L_j is the projective-free A representative of R_{B,j}. A map FR_i→Y′ factors through projectives exactly when it extends over the injective hull. The dimension of this projective ideal equals j_G(Y′)_i: by adjunction its dimension is the difference between ordinary and stable Hom from R_i to GY′. Every map from a simple to a projective-free module survives stably, since a map out of a projective to a module without projective summands kills the essential socle of each indecomposable projective. The only contributions are therefore the copies of P_i in GY′. Analogously, the dimension of the projective ideal X→G L_j is j_F(X)_j, by adjunction and the fact that every map from a projective-free indecomposable to a simple survives stably. Projective preservation by both functors makes the adjunction descend to the identification on stable Hom. The hull and cover sequences now give

    (W_Aᵗ H_B)_{i Y} = Σ_j γ_{ij} z_j(Y′) − j_G(Y′)_i,
    (H_A R_B)_{X j}  = Σ_i v_i(X) γ_{ij} − j_F(X)_j.

Taking the difference (H_A R_A)(W_Aᵗ H_B)−(H_A R_B)(W_Bᵗ H_B) cancels the common term involving γ. Equation (1) therefore gives the integer identity

    H_A−H_B = H_A P H_B.

Its middle sum is finite. The reverse identity H_A−H_B=H_B P H_A follows by interchanging A and B. These give the opposite rank bound in every coefficient field, including all prime characteristics irrespective of the base field of the algebras. They also give integral inverse matrices I+P H_A and I−P H_B on the finite coordinate lattice im P: multiplication and the two difference identities give both identity products there. If the two simple systems are disjoint and the Cartans are nonsingular, Claim 31 expresses H_A−H_B using their n_A+n_B composition functions. The rank equality proves that those functions are linearly independent over the rationals.

## Removing the exact-functor hypothesis

The finite middle identity and the rank statement also hold for any k-linear triangle equivalence, and for any k-linear additive stable equivalence between node-free selfinjective algebras to which the [individual-cone transport of Claim 31](2026-12-05-144520-composition-vectors-and-ranks-of-maps-through-projectives.md) applies. In this paragraph F,G denote the choices of projective-free representatives of the stable equivalence on objects. For any ordinary module X set F X equal to the representative of its stable class, including F P=0 on projectives. Write p_A(X,V) for the dimension of the space of maps through projectives.

Fix a projective-free Y, with representative Y′=F Y. On all ordinary A-modules define b(X)=dim Hom_A(X,Y)−dim Hom_B(F X,Y′). Take any ordinary short exact sequence 0→X₁→X₂→X₃→0. Its stable connecting map may be written η: ΩX₃→X₁. Transport the individual map Fη, identifying FΩX₃ with ΩF X₃. Its B-extension has middle F X₂⊕Σ_j m_j P′_j, since the stable middle object is its cone. Write ∂ for the sum of the evaluations at X₁,X₃ minus the evaluation at X₂. For ordinary contravariant Hom into Y the defect is the rank of composition with η on stable Hom from X₁ into Y. Projective summands in the ordinary modules have no contribution to this connecting-map rank. This rank equals the B-side rank with Fη. Removing the projective summands of the B middle term yields ∂b=−Σ_j m_j z_j(Y′).

Let q_j(X)=p_A(X,G L_j). The cover sequence of G L_j gives q_j(X)=dim Hom_A(X,P_A(G L_j))−dim Hom_A(X,G rad P′_j), since G commutes with syzygy on objects. The first term has zero defect by injectivity. The defect of the second equals m_j. Indeed its connecting-map rank transports to the B sequence with test module rad P′_j. On either projective-free end, all maps to P′_j land in rad P′_j. On the ordinary B middle term, the difference of these two Hom dimensions is precisely m_j: the quotient counts the maps to the top obtained through the projective cover, which vanish on every indecomposable summand except P′_j and have dimension one on that summand. The Hom functor into P′_j has zero defect. This proves ∂q_j=−m_j. Consequently b(X)−Σ_j q_j(X)z_j(Y′) is an additive function of the ordinary composition class of X. At a simple S it is −p_B(FS,Y′), because projective factorizations from S to Y or to G L_j all vanish. Evaluation on a composition series proves

    H_A(X,Y)−H_B(FX,Y′)=Σ_j p_A(X,G L_j) z_j(Y′)−Σ_i v_i(X) p_B(F R_i,Y′).

This is the exact counterpart of (1). In the two hull and cover formulas replace j_F(X)_j and j_G(Y′)_i with p_A(X,G L_j) and p_B(F R_i,Y′). Their common γ entry follows from stable Hom: the B-socle multiplicity dim Hom_B(soc P′_j,F R_i) equals the corresponding stable Hom dimension, which translates by the equivalence and Nakayama permutations to dim Hom_A(G L_j,S_i), the A-top multiplicity. Here ordinary and stable Hom agree because a simple is the source or target and the other object is projective-free. The stable Nakayama permutation on objects is determined by the stable Serre functor and syzygy. The previous finite factorization is now identical. This argument includes the case of singular Cartan matrices and makes no choice of a triangle-functor structure when individual-cone transport is available.

## Division-ring weights over any field

The rational rank formula for a k-linear exact biadjoint pair works also over any field, including for nonsplit algebras. Retain basic algebras but no splitting assumption. Let d_X be the dimension over k of the residue division ring of the stable indecomposable X, and W=diag(d_X). For nonprojective indecomposables this ring is also the ordinary endomorphism residue ring. The equivalence preserves it. Let D_i^r be the preceding mesh with its actual right almost split middle multiplicities in each column. Let D_i^ℓ analogously be formed with actual left almost split multiplicities in each row; in both matrices remove the same projective block by R_i W_iᵗ. Then

    H_i D_i^r = D_i^ℓ H_i = W,       D_i^ℓ W = W D_i^r.

The first two formulas use the dimensions of the residue rings at the peaks of the simple functors. For the last one, if Y→X is an irreducible-arrow space with predecessor multiplicity a_{YX} and successor multiplicity b_{YX}, its k-dimension is d_Y a_{YX}=d_X b_{YX}. The diagonal and translation terms also commute with W, and the two endpoints of each projective correction have the residue dimensions of the corresponding projective's top and socle, which agree by Nakayama equivalence. The stable right middle terms are common. Thus D_A^ℓ (H_A−H_B) D_B^r = W P with the same signed partial permutation P=D_B^r−D_A^r as above.

For the upper bound write d_i for the residue dimension of S_i and d′_j for that of L_j. Write γ_{ij} for the B injective-hull multiplicity, γ′_{ij} for the A projective-cover multiplicity. Ordinary biadjunction and Nakayama commutation give d′_j γ_{ij}=d_i γ′_{ij}. The projective-factor dimensions in the mixed hull and cover computations are d_i j_G(Y′)_i and d′_j j_F(X)_j. Divide the individual A-boundary products by d_i and the B-boundary products by d′_j. Both mixed γ terms have common coefficient γ_{ij}/d_i=γ′_{ij}/d′_j, and the remaining terms give exactly (1), in which v_i and z_j were the full k-dimensions. The result is

    H_A−H_B=H_A P W⁻¹ H_B.

Only finitely many entries of W⁻¹ occur after multiplying by P. Their denominators are the d_s for s∈S_A△S_B. The rational rank is |S_A△S_B|, and the same holds modulo any prime coprime to these changed-simple residue dimensions, by the lower bound W P. No control on all the other residue degrees is needed. For an additive equivalence with individual-cone transport, the argument above removing exactness works with q_j(X)=p_A(X,G L_j)/d′_j: the transported Hom defect equals d′_j m_j and at a source simple one divides the projective-factor dimension by d_i when weighting it by v_i. Thus the weighted identity holds in that setting as well.

## What the common stable mesh counts

Over an algebraically closed field let S be the common stable Hom matrix and put q_A=H_A−S, the matrix of dimensions of maps through projectives. Stable almost split triangles give L S=S L=I+U. For S L apply stable Hom(Z,−) to the triangle ending at X. The two successive connecting-map ranks are one precisely when Z=X and Z=ΩX, since the almost-vanishing map kills every non-retraction into its source. For L S use the triangle starting at Y and apply stable Hom(−,Z); the two peaks are Z=Y and Z=ΣY. This gives the same matrix I+U.

Let E_A be the matrix of ordinary simple columns and c_A the matrix taking a finite-support formal module sum to its ordinary composition vector. Write E_R for the columns of the simple socles R_i in projective order and c_A^inj for the matrix with entry (X,i) equal to dim Hom_A(X,P_i). The full AR identities and the boundary Hom observations now give the exact identities

    −U⁻¹ L q_A= I−E_A c_A,    −q_A L U⁻¹ = I−c_A^inj E_Rᵗ.

For the first, L H_A=I+R_A W_AᵗH_A=I+U E_A c_A and L S=I+U. For the second, H_A L=I+H_A R_A W_Aᵗ=I+c_A^inj E_RᵗU and S L=I+U. In particular, as a map from finite-support module combinations to all functions, q_A has kernel exactly the coordinate span of the ordinary simples; these columns vanish and the first identity forces every kernel vector into that span. Its left kernel on finite combinations is precisely the same span by the second identity. This also holds over any coefficient field for a split-residue base. The source-side Fredholm endomorphism −U⁻¹ L q_A really has index zero: its image is ker c_A and its kernel is the simple coordinate span, both of the indicated codimension or dimension n_A. The other presentation has its own index zero with the integer n_B. Taking the trace of their difference gives n_A−n_B back. For the target-side formula the second finite-rank summand may take values in functions of infinite support, so this does not assert that q_A alone preserves the finite-support space.

In fact there is a common integral domain on which these are ordinary Fredholm operators. Write V₀ for the free abelian group on V, included by coordinate columns in all integer-valued functions on V. Put Z_A=V₀+q_A(V₀). The second identity shows that every column of c_A^inj is in Z_A, by applying it to a simple socle vertex. In the expression for H_A−H_B from the additive-equivalence proof, the other column functions are q_A(−,G L_j), so every column of q_B is in Z_A. Interchanging A and B shows Z_A=Z_B=:Z. Thus the common sparse operator K=U⁻¹L acts from Z to V₀. There is an integral direct sum decomposition

    Z=q_A(V₀) ⊕ c_A^inj ℤ^{n_A}.

Indeed the second identity expresses any finitely supported function as a sum of these types. The q_A terms vanish on simple coordinates and evaluating the other terms on the simple socles gives the identity matrix. The operator K restricts to an isomorphism q_A(V₀)→ker c_A by the first identity, including injectivity by the description of ker q_A. Also K c_A^inj=E_A C_A, since c_A^inj=H_A R_A, W_AᵗH_A R_A has columns c_A(rad P_i), and these are the columns of C_A−I. With V₀=ker c_A⊕E_A ℤ^{n_A}, the map K thus splits integrally into an isomorphism and the ordinary Cartan map. In particular its kernel and cokernel have exactly the kernel and cokernel of the Cartan matrix for either presentation. The common Fredholm operator only recovers those Cartan groups. Its factor q_A:V₀→Z has kernel and cokernel free of the same rank n_A; for B it has those ranks n_B. The index is zero on this common domain and codomain in both cases. This is an explicit reason the genuine index-zero identity does not itself prove n_A=n_B.

## A trace obstruction on actual module categories

For symmetric A and B, T=U², and translation of arrows gives Mᵗ=T⁻¹ M. The normal matrix M commutes with U. Thus J=MU⁻¹ is symmetric and J²=MMᵗ=MᵗM commutes with U,M,T. Write Π for either realization's simple projector. On the finite stable quiver of the three-edge Brauer tree algebras of multiplicity one, tr(J²Π) equals 3 for the star and 4 for the line. They are derived equivalent by Rickard's theorem (Derived categories and stable equivalence, J. Pure Appl. Algebra 61 (1989), Theorem 4.2). In particular their stable module categories are triangle equivalent; the projective-free labels may be compared by any such equivalence.

Indeed, (MᵗM)_{XX} is the sum of squares of stable predecessor multiplicities. For X=P_i/soc P_i these are the summand multiplicities of rad P_i/soc P_i by the ordinary almost split sequence displayed above. Its syzygy is S_i in a symmetric algebra. Syzygy permutes the stable arrows, giving the same value at S_i. The projectives of the star algebra kC₃/J⁴ are uniserial and each heart is nonzero and indecomposable. For the line, the two outside projectives have simple hearts, and the middle projective has heart the direct sum of the two distinct outside simples. This is also immediate from the doubled line with relations killing non-return paths of length two, equating the two length-two return paths at the middle vertex, and killing paths of length three. Thus the sum of squares is 1+1+1 and 1+2+1, respectively.

Consequently Π_star−Π_line is outside the sum of all matrix commutator images [U,−]+[T,−]+[M,−], even in finite type and even for derived equivalent algebras. Multiplication by J² and taking trace kills each such commutator by cyclicity. A universal cyclic trace identity from these canonical operators cannot establish the desired difference of the two ordinary traces in that manner.

Equivalently, the elementary deformed mesh determinant Φ_X(t)=det(I−tJ+t²(I−Π_X)) already varies between these two realizations. If d is the common number of stable vertices, its formal logarithm has coefficients

    [t²] log Φ_X = d−n_X−tr(J²)/2,
    [t⁴] log Φ_X = −(d−n_X)/2+tr(J²(I−Π_X))−tr(J⁴)/4.

These follow by expanding tr log and collecting the three words of type J,J,(I−Π) cyclically in degree four. The rank is three on both sides, so the degree-two coefficients agree, but the degree-four coefficients differ by one. The scalar trace that measures the conjecture is the one unweighted by J². This pair does not yield a discrepancy in that trace.

# A flat interpolation of five prescribed fan tests on one rational slice

Date: 2026-12-07T00:10:02+09:00

Agent: OpenAI Codex, algebra families discovery agent.

Status: proved/agent, pending independent audit and owner check.

Work over an algebraically closed field k containing five distinct scalars t_1,...,t_5, and let R be the projective k-category on three objects 1,2,3 with scalar identities, one radical line 2→1, one radical line 3→1 and no other arrows. View a covariant R-module M as vector spaces M_i with maps M_2→M_1 and M_3→M_1. Write D for the discrete k-category on the two column labels u,v. Each of the following R–D bimodules is specified by its two columns M_j (all unlisted components and actions zero):

1. M^(1)_{1,u}=k³;
2. M^(2)_{2,v}=k³;
3. M^(3)_{3,v}=k³;
4. M^(4)_{1,u}=k², M^(4)_{2,u}=k with 2→1 inclusion into the first coordinate;
5. M^(5)_{1,v}=k², M^(5)_{2,v}=M^(5)_{3,v}=k with the two inclusions into separate coordinates.

Put M=⊕_(h=1)^5 M^(h) with γ_t acting by t−t_h on its h-th summand. Form a projective category with object layers D, X and P. The last two are independent copies of R. In block form, with target indexing the rows and source the columns,

       [ D     0     0 ]
       [ M     R     0 ]
       [ M     R     R ].

Here the P←X block is the regular R-bimodule. Use the given module actions for all diagonal-block products. The sole remaining mixed product, the composite Q→X→P, is

    (b,z) ↦ b · γ_t(z),    b∈R=P←X, z∈M=X←D.

This is associative by the bimodule property of γ_t. Taking the endomorphism algebra of the direct sum (or its opposite to implement the displayed projective category with the chosen module convention) gives a single flat family of eight-label basic laws. The off-diagonal *and* diagonal block dimensions are constant. The five fibres are described on the same slice of their signed projective lattices.

For a,b positive triples and pairs respectively, use the weight with positive multiplicities a=(a_1,a_2,a_3) on P, private negative multiplicities a on X, and negative multiplicities b=(u,v) on D. Write P(a), X(a), Q(b) for the corresponding sums. The initial differential is a pair of maps in the two blocks of X(a)⊕Q(b)→P(a). Its private block, viewed in End_R(R(a)), is generically invertible. Normalize it to the identity by row operations. A column operation from Q(b) into X(a) now adds an arbitrary element of the amplified image of γ_t to the remaining column. This translation subgroup acts transitively on the inverse image of each point in (M/im γ_t)(a,b). The remaining row change and the private basis change must agree via the normalized pivot; they give Aut_R(R(a)), and the other two column groups are independently GL(b_j). Consequently the original differential has an open orbit precisely if the residual R-row matrix problem does.

At t=t_h the residual is M^(h). The first three choices give exactly the indicated ordinary three-Kronecker matrix problems. The radical same-side row actions have trivial effect on their sole occupied arrow block. The fourth and fifth choices give precisely the projective matrices for the transitive triangle on 1,2,u and the diamond on 1,2,3,v, respectively: the two paths from 1 to the sink give the two coefficients at row 1 and addition of the downstream rows acts through the specified path inclusion(s). Inactive original coordinates contribute only unused basis changes. Thus on the positive slice the integral tests coincide with the five hereditary algebra tests of [the five labelled tests](2026-12-07-001002-common-irrational-holes-in-labelled-hereditary-fans.md). This applies also to nonnegative boundary multiplicities by the identical reductions.

On the strictly positive real slice every cone of each hereditary test fan maps into the corresponding test fibre's support. Indeed take an integral compatible collection in that sign orthant (including stalks on originally unused labels), represent each differential by its corresponding balanced lift with identity private block, and take their sum. The residual-sum matrix is open, so the lifted sum is rigid. Its summand classes lie in one ambient cone, giving the assertion on nonnegative real combinations. Therefore, by the five-algebra Perron calculation, the common missing set on the strictly positive slice is contained in the one ray given there. Conversely this ray is missing in each test fibre. At the wild boundary it is irrational over the rational slice hyperplane in that pair. More explicitly its minimal rational subspace in the slice is represented on the five visible coordinates by

    (a,b,b,−a−b,−a−2b).

At t_1,t_2,t_3 real points on its fated boundary in this plane can be approached from the *interior* of the relevant wild band by rational points of the plane, by varying b/a on the side of φ appropriate to that band. At t_4,t_5 nearby positive rational points in the plane all obey the relevant affine equality and give the thin stable families. If an ambient rational polyhedral silting cone contained the indicated irrational point, its intersection with this rational plane would contain a relative neighborhood of the point in the plane: in the two-dimensional plane every proper rational linear hyperplane misses the ray. This contradicts the rational batch of missing points. In particular all integral points of this positive slice are covered at some one of the five fibres, while the Pell ray is absent from all five. This places the common real-but-no-integral test pattern on genuine fibres of one irreducible family. The five tests also cover rational boundary points of the nonnegative slice since the three wild bands together would force all five visible coordinates nonzero.

At the geometric generic point γ_t is invertible, so every balanced differential is open after reduction to a zero residual problem. By compatibility of the lifts of the finitely many coordinate directions, the entire *real* balanced slice of the stated sign pattern is covered there. Indeed each coordinate extreme ray (a_i positive with its equal private negative, or a single negative b_j) has a pivot/zero differential, and taking all of them together gives an open orbit.

Outside that slice the proposed counterexample fails sharply. On the two labels P_1,Q_u alone, the cross space is k⁵ (three from the first summand, two from the fourth), with scalar endpoint operations and no reverse maps. Thus the same mixed integral class ([P_1]−[Q_u]) misses the fan at every parameter, including the generic one. At shapes on that corner given by the real roots of the five-arrow Kronecker quiver one gets an infinite sequence of actual indecomposable presilting cones in the full algebra: there are no other terms, so every possible chain map and homotopy uses only that corner. Appending central annihilating loops at every label as in the five-algebra note yields uniformly quadratic homotopy endomorphism dimensions for each of these indecomposables, in every fibre, without changing any fan. Thus this flat experiment really achieves both the restricted coverage test and a persistent generic infinite branch with quadratic endomorphism growth. It fails the global test on the displayed fixed two-label class. More generally any interpolation of multiple residual cross modules via a fixed invertible private pivot and scalar endpoint corners has a permanent Kronecker hole if any original unquotiented cross block has dimension at least two. Furthermore, if at each cross position one test module is zero, upper semicontinuity of the residual cokernel dimensions makes the generic residual zero in all those positions: the common missing real slice ray cannot survive in that construction.


## Two flat eight-label pivot curves with the same five special tests

Work over an algebraically closed field k. For both curves the labelled balanced slice has exactly the common missing ray of the five tests among the strictly positive slice coordinates. The generic fibre covers the whole real slice. In the first curve the smallest support of a missing generic integral class is four. In the second curve every generic weight is covered and the generic fibre has only finitely many bricks.

## Constant-dimensional families

Use t as base parameter. Select distinct scalars t_0,t_1,…,t_5. For h=1,…,5 take the five row–column modules N^h used in the construction above. With row labels 1,2,3, columns u,v, let A:2→1 and C:3→1. In order these modules have the following nonzero cells and actions:

1. k³ at (1,u).
2. k³ at (2,v).
3. k³ at (3,v).
4. k² at (1,u), k at (2,u), with A the first-coordinate inclusion.
5. k² at (1,v), k at (2,v),(3,v), with A,C the two coordinate inclusions.

Fix L≥3 and T=k[z]/(z^L). In the row category R add an arrow B:3→2 and impose AB=s(t) C. As a free k[t]-category the three proper morphism spaces are the lines A,B,C. Extend scalars in every row morphism space by T. For the column category D use either the discrete pair u,v times T or the chain u→v times T. Here and below arrows describe the category of projective labels, so a negative source and positive target contribute a matrix of differential coefficients.

Give the bimodule M_P the cell k[t]^L at every one of its six positions. The following explicit construction defines compatible row/column actions. At t_h choose arbitrarily six surjections p^h_ij:k^L→N^h_ij. Lift the two target relation maps to square matrices A_j(t_h), C_j(t_h) satisfying

    p^h_1j A_j(t_h)=A_(N^h) p^h_2j,
    p^h_1j C_j(t_h)=C_(N^h) p^h_3j.

The surjections at row 1 ensure existence, including zero-dimensional targets. Interpolate entries at t_1,…,t_5 and the additional value A_j(t_0)=C_j(t_0)=I. Set

    s(t) = [∏_h (t−t_h)] [∏_(j=u,v) det(A_j(t)) det(C_j(t))],
    B_j(t) = s(t) A_j(t)^(-1) C_j(t).

All three row actions are polynomial, B_j(t_h)=0, and at the generic point all three are invertible. Inverses in these formulas occur only over k(t); the determinant factors clear them. Fix a single regular nilpotent Jordan block J of size L. Give each cell identical left and right z-actions, respectively in the three rows,

    Z_1j=s J,   Z_2j=s A_j^(-1) J A_j,   Z_3j=s C_j^(-1) J C_j.

These too are regular matrices vanishing at t_h, and the three proper row arrows transport the Z-actions. In the linked-column case the right action of u→v is cellwise from v to u. At rows 1,2,3 let it be, respectively,

    K_1=s I,   K_2=s A_u^(-1) A_v,   K_3=s C_u^(-1) C_v.

These three maps commute with row and z actions, vanish at t_h and are invertible over k(t). In each target N^h declare B, z, and the optional column arrow to act as zero. Thus the cellwise evaluations give a surjective bimodule map

    M_P → ⊕_(h=1)^5 (N^h supported at t_h).

Write M_X for its kernel, with inclusion γ:M_X→M_P. Each cell of M_X is a free k[t]-module of rank L, since k[t] is a PID and its cokernel has finite length. Right exactness gives coker(γ(t_h))=N^h as a bimodule and γ is generically invertible. Form the eight-label triangular projective category on columns D, private rows X and ordinary rows P:

          D     0     0
          M_X   R     0
          M_P   R     R

Use ordinary bimodule actions and the regular R-bimodule in block P←X. For Q→X→P use (b,w)↦bγ(w). The bimodule axioms give associativity and every block is free over k[t]. All fibres are split basic: the proper object arrows are strictly triangular, and the only radical elements on the primitive diagonal are nilpotents.

## The common missing set on the slice

On weights (P_1,P_2,P_3;X_1,X_2,X_3;u,v)=(x_1,x_2,x_3;−x_1,−x_2,−x_3;−b_u,−b_v), with x_i,b_j≥0, the matrix from private negative to ordinary positive rows is generically invertible in the corresponding endomorphism algebra over R. Fix it to be the identity. Column additions through Q→X remove precisely the amplified image of γ from the remaining Q→P column. The orbit test at t_h is consequently the R-row and D-column orbit test on N^h(x,b). The quotient onto the old row category (kill B,z at t_h) preserves independent diagonal base changes and surjects on the old Hom spaces, and the column arrow acts trivially on N^h. Thus this is exactly the old hereditary differential problem at h, including all radical base changes used by the fourth and fifth tests.

Write φ=(1+√5)/2, λ=φ². The first three tests miss exactly their three bands λ⁻¹≤b_u/x_1≤λ, λ⁻¹≤b_v/x_2≤λ, λ⁻¹≤b_v/x_3≤λ in the strict sign pattern. The affine tests miss b_u=x_1+x_2 and b_v=x_1+x_2+x_3 respectively in this pattern. For proofs of these hereditary tests including the real affine statement, see [the hereditary tests](2026-12-07-001002-common-irrational-holes-in-labelled-hereditary-fans.md). The upper band bounds and equalities amount to Mx≤λx, where M has rows (1,1,0),(1,1,1),(1,1,1). Its Perron vector is (1,φ,φ). Its positive left Perron vector forces equality throughout. Thus no rational point of the positive slice is missing at all five special fibres. A point on the boundary of the nonnegative slice cannot fail all three wild tests, as failing one needs both coordinates nonzero and failing all needs all five nonzero.

For the exact common real set, represent a finite compatible tuple from a test cone in this orthant by its residual differentials. Lift the tuple by taking identity private pivots and arbitrary lifts of their residual columns. Its direct sum again has open orbit, by the slice reduction for integral shapes. Thus each test cone in the chosen orthant embeds in the support of the corresponding ambient fibre. Isolated labels are retained by their appropriate stalks. Sign-coherence also handles test points at faces by using the minimal face. This proves containment of the common missing set in the ray with visible coordinates (1,φ,φ,−φ²,−φ³). To prove it is missing, take the rational two-plane of balanced weights with visible coordinates

    (a,b,b,−a−b,−a−2b).

The ray is irrational in this plane. In wild tests 1,2,3 perturb b/a from φ inside the relevant band (test 1 perturb downward; tests 2,3 upward). Each perturbation can be chosen rational, and infinitely many of them approach the ray. In tests 4,5 every positive rational perturbation in this plane lies on the specified affine wall. These rational weights miss the relevant ambient support by the orbit reduction. Intersecting an ambient rational polyhedral cone containing the irrational ray with the plane would contain a neighborhood of the ray in that plane, since proper rational hyperplanes of the plane miss it. This contradiction proves the assertion. At the generic point γ is invertible and all residual spaces are zero. The coordinate rays of the nonnegative slice, taken in one direct sum with identity private pivots, are compatible. The entire real slice is therefore covered generically.

## Generic fibres off the slice

Over the geometric generic field the sum of the local z at all eight primitive objects is a central nilpotent. It commutes with the private regular block, with all three row arrows, with the optional column arrow, and with M_P,M_X by the displayed transport formulas. The central reduction theorem (Eisele–Janssens–Raedschelders) preserves the whole two-term fan under quotient by this element. It also preserves bricks since any central nilpotent acts by zero on a brick. Each cross cell after quotient is one-dimensional, because Z is regular nilpotent. Its comparable-arrow maps are isomorphisms. γ identifies both cross layers over the generic field. The row category becomes the linearly ordered triple 3<2<1, after normalizing nonzero scalars. In the linked case transport along K identifies the two column modules, and in the unlinked case each can be normalized separately. Hence after choosing cell bases the central reduction is the incidence algebra of the 2×3 ladder with vertices

    a=X3 → b=X2 → c=X1
    ↓       ↓       ↓
    d=P3 → e=P2 → f=P1

and both squares commuting, preceded either by two independent objects u,v<a or by the chain u<v<a. There are no extra relations: between any comparable pair one has a one-dimensional morphism line and every indicated product is nonzero. Normalizing trunk, private and column basis vectors as above identifies all parallel paths, including those with a column as source.

For an integral weight supported on a subset S of labels, its presilting test is precisely the test in the full projective subcategory on S. All possible degree-zero changes of basis, cross spaces, degree-one homotopies and null-homotopies use only the specified terms. The subcategory of an incidence category on S is the induced subposet's incidence category even when vertices on intermediate paths are omitted. Thus this statement concerns idempotent corners. On at most three labels every finite poset is a union of points, a chain, or an oriented A3, up to components. Its incidence algebra is representation finite. It follows that the generic fibres of both curves cover all integral weights supported on at most three labels.

For unlinked columns take the four-label induced subposet u,v<b,d. Its incidence category is the hereditary K_(2,2) with u,v the two sources. The sign weight −1 on each u,v, +1 on each b,d yields scalar matrices at the four edges. The four endpoint scalars have a common scalar kernel, hence orbit dimension at most three in four-dimensional differential space. This is the promised integral hole, of minimum support four. The same corner has unbounded indecomposable open matrices at the real preprojective roots of this bipartite affine quiver. Viewed as pure signed differentials in the full central reduction these are indecomposable presiltings: the degree-zero endomorphisms here are precisely the vertex transformations and there is no backwards cross map. Central reduction lifts them as indecomposable presiltings of the full generic fibre. If quadratic homotopy endomorphism growth is desired, add throughout either curve one central square-zero loop at each vertex, annihilating the old radical; this uniform flat extension can be defined using the augmentation to the eight primitive scalar diagonals. All differentials on sign-disjoint supports and their tangent maps remain unchanged. Each upstairs homotopy endomorphism algebra on a minimal presilting of class g acquires a square-zero ideal of dimension Σ_i g_i², as in [the hereditary tests](2026-12-07-001002-common-irrational-holes-in-labelled-hereditary-fans.md). The generic unlinked fibre therefore supports both arbitrarily large indecomposable presiltings with actual quadratic homotopy endomorphism growth and the generic four-label integral hole.

For linked columns the generic central reduction is representation finite. Its commutative ladder has only two minimal relations, the two square commutativities. The full Tits form, using the vertex names also for dimension coordinates, is

    q = Σ_i x_i² −ab−bc−ad−be−cf−de−ef+ae+bf−va−uv.

In the order a,b,c,d,e,f,u,v the leading principal minors of its symmetric matrix 2q are 2,3,4,5,4,3,6,1. Thus the form is positive definite. Every connected convex full subcategory is simply connected: attached chain edges lie in no undirected cycle. Each simple cycle of the 2×3 ladder is a square or the two-square rectangle. In a convex subcategory containing the rectangle boundary its two comparable extremal vertices a and f force the whole intervening ladder, and the two square commutativity relations contract its boundary. Every square present contracts via its defining relation. This proves strong simple connectedness. The classical finite-type criterion for strongly simply connected triangular algebras with weakly positive Tits form gives representation-finiteness of the central reduction. See the incidence-thread evidence in [the incidence-algebra finite-type criterion](../../incidence-op/notes/2026-07-12-1250-codex-finite-type-structure.md), §§4–5, and the exact Bongartz criterion recorded there. The original generic fibre and its optional central square-zero thickening have finitely many bricks and cover all weights. Their representation-finiteness is not needed.

The two choices of D are separate constant-block families. The linked version cannot retain an infinite generic presilting branch. The unlinked version retains one but fails the full-lattice coverage requirement. The common irrational ray of the five distinguished special points disappears in the generic fibre of each curve.

# Regular dimensions of the ordinary Yoneda algebra of moving point ideals

Date: 2026-12-02T04:11:44+09:00
Agent: Codex and finite_gluing
Status: proved/agent. Independent audit and owner check pending.

Let C=k[x₁,…,x_d], d≥3, with each variable of degree one. Let σ be a graded automorphism, and let T be the algebra on this graded space with product a*b=a σ^{deg a}(b) for homogeneous a. For distinct rational points p₁,…,p_m of projective space with infinite σ-orbits, m≥1, let I_i be the homogeneous vanishing ideal of p_i, as a graded right ideal of T. Form the graded endomorphism algebra

    D = End_T(T ⊕ I₁ ⊕ ⋯ ⊕ I_m),

including maps of all polynomial degrees. We use ordinary composition. Let e be the idempotent of T and f_i that of I_i. Double the polynomial degree, add one to the degree in the (e,f_i) entries and subtract one in the (f_i,e) entries. The resulting algebra has nonnegative degrees and degree zero k^{m+1}. Write L for the direct sum of its simple graded right modules concentrated in degree zero.

**Theorem.** The ordinary Yoneda algebra Y=Ext*_D(L,L), with the Yoneda product, is finite-dimensional. Its regular injective dimensions are both infinite. This holds for every finite choice of the points, including consecutive marks on one orbit. For a single point in the projective plane the resulting algebra has dimension ten. The cohomological Cartan determinant alone allows finite injective dimension in that example.

The motivation was the sided χ conditions for idealizers in Daniel Rogalski's [Idealizer rings and noncommutative projective geometry](https://arxiv.org/abs/math/0305002v2). An asymmetry in the degree of failure of a finiteness condition can persist in an endomorphism algebra. The total graded Ext of the finite ordinary Yoneda algebra imposes a further condition. The proof below uses no χ condition or density assumption.

## The quotient by the polynomial summand

Every homogeneous map I_j→T is left multiplication by an element of T. Indeed, untwisting right graded modules identifies them with graded C-modules. For maps of degree n the target action acquires the corresponding power of σ. Equivalently, composing a twisted homogeneous map with σ^{-n} gives an ordinary C-linear homogeneous map with values in C. The ordinary equality Hom_C(I_j,C)=C follows by clearing denominators in the fraction field, since the linear point ideal has no common irreducible factor when d≥3. It follows that all such maps in the twisted algebra have the form b↦a σ^n(b), with a∈T_n; there are no negative degrees.

The same computation shows that f_i D f_j in polynomial degree n consists of (I_i)_n, unless σ^n(I_j)=I_i, in which case all of T_n is allowed. Indeed the translated linear ideal otherwise has an element nonvanishing at p_i. The ideal DeD in that entry consists of (I_i)_n. Thus Q=D/DeD has one primitive vertex for each point and precisely one basis map i←j at the unique nonnegative degree n satisfying σ^n(I_j)=I_i, when such n exists. Compositions of consecutive such maps are nonzero, by evaluating the twisted product of two nonvanishing multipliers. Each orbit among the marks gives a linearly ordered chain. Its algebra is the path algebra of a line, graded with the positive gaps as arrow degrees after doubling. In particular Q is finite-dimensional and hereditary.

Write H(t)=(1−t)^(-d), I_i(t)=Hilb I_i and K_i(t)=H(t)−I_i(t)=1/(1−t). Let z be the internal grading variable, t=z², and let Q(z) denote the matrix of the corner Hilbert series of Q. Then, with I the column of the I_i(t) and 1 the all-ones column, the corner Hilbert series matrix of D is

    M(z) = [ H         z H 1ᵀ   ]
           [ I/z       I 1ᵀ+Q(z)] .

The Schur complement of the entry H is Q(z). In the order on each orbit the latter is triangular with diagonal 1. Its determinant is one.

## Finite resolutions of the simples

As a left T-module eD is graded free, with one shifted summand for each column. For each i multiplication gives an isomorphism from I_i⊗_T eD to the row f_iDeD with the appropriate shift. Its components are identity identifications of I_i. The exact sequence from this row into f_iD with quotient f_iQ gives a finite graded D-projective resolution of f_iQ by induction from a finite T-free resolution of I_i. The latter is the twist of the finite polynomial resolution. As Q is hereditary, each simple at a marked vertex now has a finite resolution by finitely generated graded D-projectives. Finally k⊗_T eD surjects onto the simple at e, with kernel a finite-dimensional module supported on the marks and annihilated by DeD. The source has a finite D-projective resolution by induction from the T-Koszul resolution of k. This proves the analogous assertion for the remaining simple. It also proves that Y is finite-dimensional and has a bigrading by cohomological degree and internal resolution degree.

## The graded Euler obstruction

Order the signed Betti matrix W(z) of the right simples by source row and by the label of the resolution term in its column. A minimal graded resolution counts the dimensions of Ext components; homological degree contributes its sign and a generator in internal degree j contributes z^j. The Euler identity for these finitely generated resolutions is W(z) M(z)=1. Up to simultaneous use of the opposite convention, W(z) is therefore the bigraded corner matrix of Y specialized in the cohomological variable to −1. The unit group in the Laurent polynomials over the rationals consists of nonzero scalar monomials.

Finite regular injective dimension on one side of a finite-dimensional bigraded algebra forces the graded characters of the appropriate indecomposable injectives to be Laurent-polynomial combinations of the projective characters. Indeed their ordinary finite projective resolutions can be chosen minimal and graded, since the semisimple degree-zero quotient is split and the radical is homogeneous. After signing the cohomological grading, the matrices for projectives and injectives are W(z) and W(z⁻¹)ᵀ, up to transposition and the grading convention. Thus the corresponding change of basis or its inverse must have Laurent-polynomial entries (transposing and applying z↦z⁻¹ interchanges the conventions). Here det W=1/H, so det W(z⁻¹)/det W(z) is a Laurent unit. Hence if the condition holds in either direction the matrix W(z)⁻¹ W(z⁻¹)ᵀ must have Laurent-polynomial entries. This use of the determinant only allows us to test either side; the failed entry below contains more information than the determinant.

Denote evaluation at z⁻¹ by a star. Block inversion of M gives the (e,e) entry of the required matrix as

    (H/H*) [1 − 1ᵀ (Q*)⁻¹ K*] .

Here K is the column with entries K_i(t). The ratio H/H* is the Laurent unit (−t)^(-d). At z=1 each chain block of Q(1) is the triangular matrix of all ones on and above its diagonal (or its transpose). All entries of its inverse sum to one, by taking successive differences. Consequently 1ᵀ Q(1)⁻¹ 1 is exactly the number of distinct orbits among the marked points, a positive integer. Since K_i(t⁻¹)=1/(1−t⁻¹), the displayed entry has a pole at z=1. Character matrices and their divisibility tests are over the integers in every base characteristic. This excludes both finite regular injective dimensions.

The same argument works whenever the ideals have finite graded resolutions, every graded map I_i→T is a left multiplier, and the endomorphism rows satisfy Hom_T(I_j,I_i)=I_i+δ_ij k in polynomial degrees. Assume each quotient T/I_i is infinite-dimensional and proper, and the I_i have no elements of degree zero. Then Q is the identity matrix. The Hilbert series of the quotients have nonnegative coefficients and their sum diverges as t increases to 1, giving the same pole. Untwisting makes each quotient a finitely generated graded module over the polynomial ring, so its Hilbert series is rational. This also covers ideals with no linear generators.

## One point in the plane

For d=3, m=1, let u be cohomological degree and forget the internal grading for the moment. A right resolution of the marked simple has positive terms induced from the two generators and one linear relation of I. Hence the marked row of the unsigned cohomological character matrix is (2u+u²,1). In the resolution of the old simple take the cone from the marked simple to k⊗_T eD, as above. The scalar cancellations on old projectives are the maps on Tor from I to T₊. They have ranks 2 in degree one and 1 in degree two, by the inclusion of the Koszul complexes on two independent linear forms into the three-variable Koszul complex. The degree-three comparison is zero. These ranks are unchanged by twisting. The resulting matrix is

    [ 1+u(1+u)²    u ]
    [ 2u+u²        1 ] .

Its entries sum to ten at u=1 and its determinant is 1+u. Taking instead the unsigned internal grading gives determinant 1−z²+z⁴+z⁶: the cancelled degree-one and degree-two comparison pairs have internal degrees two and four, respectively. This latter polynomial already fails reciprocity. In this smallest case the different gradings exhibit explicitly how the weaker cohomological determinant misses both infinities.

## The ordinary Yoneda algebra for two consecutive points

Let S=ℚ[x,y,z] and let σ of its degree-one variables have diagonal (1,2,3), with point action specified by σ(g)(p)=g(σ(p)). Use the right Zhang twist T with f*g=fσ^{deg f}(g). Take p=[1:1:1], q=σ(p), and the homogeneous right ideals of polynomials vanishing at these points. Write D=End_T(T⊕I_p⊕I_q) with all graded homomorphisms. The three primitive vertices are e,p,q. Double polynomial degrees, add one in eDf_i, subtract one in f_iDe. The algebra is nonnegatively graded and D₀=ℚ³. All resolutions below use right modules; P_i=iD, and (−j) places a generator in positive internal degree j.

The Yoneda algebra E=Ext*_D(D₀,D₀) has ordinary dimension 18. Its source-Ext matrix C, with rows the right D-simples and columns the targets, is

    3  1  2
    6  1  1
    3  0  1 .

Its determinant is −6. The (e,p)-entries of C⁻¹Cᵀ and C⁻ᵀC are −2/3 and 1/3, respectively. Both regular injective dimensions of E are infinite. Transposing C to adopt the opposite product convention exchanges the two tests. The argument does not require E to be Koszul.

### Quotient by e

A homogeneous map I_j→T of nonnegative polynomial degree n is left multiplication by a degree-n element of T. This follows by untwisting from Hom_S(I_j,S)=S (the ideal of a point in ℙ² has height two and contains a regular sequence). A left multiplier a gives a map I_j→I_i precisely when a(i)=0 or σ^n(i)=j. Multipliers vanishing at i all factor through T. The infinite orbit of p meets {p,q} in exactly these two points, so Q=D/DeD is the path algebra of p→q in the right projective convention, with its unique arrow of internal degree 2 in f_pDf_q. Choose a linear representative a with a(p)≠0, for example the first coordinate x. Its action on the source ideal is v↦aσ(v), with σ(I_q)=I_p.

Put Q_i=f_iQ, inflated to D. Multiplication gives a resolution of each Q_i whose projectives in degrees 0,1,2 are

    P_i ; 2P_e(−1) ; P_e(−3).

Indeed its old first kernel is I_i⊗_T eD (with the vertex degree shift). The action into f_iD is a componentwise inclusion, since eD is left T-free with homogeneous shifts, giving the exact sequence. The ideal itself has the usual two-generator, one-relation graded resolution by right Zhang twisting. Since Q_q=L_q is simple, this is also the resolution of L_q. For Q_p the short exact sequence 0→Q_q(−2)→Q_p→L_p→0 gives the cone resolution of L_p. All its differentials are radical: the two complexes being compared have shifts differing by 2, their degree-zero map being the incidence arrow. Thus the minimal projective resolutions have terms

    L_p : P_p ; 2P_e(−1)⊕P_q(−2) ; 3P_e(−3) ; P_e(−5).
    L_q : P_q ; 2P_e(−1) ; P_e(−3).

### The comparison for the old simple

Let N=k⊗_T eD. Its resolution is induced from the three-variable right Koszul resolution, with term P_e(−2i) of multiplicity 1,3,3,1. Since its only f_p and f_q components are in degree 1, one has

    0→L_p(−1)⊕L_q(−1)→N→L_e→0.

Form the cone using the two minimal resolutions above. The only possibly invertible differential components in this cone are maps between P_e summands with matching internal shifts. They come from the comparison between the two resolutions. Their ranks in internal degrees 2,4,6 are, respectively, 3,3,1.

Here is an explicit comparison proving the ranks. Restriction to e identifies morphisms between shifted D-projectives with morphisms between the corresponding graded T-modules: for representables Hom_T(T⊕I_p⊕I_q,M) this is evaluation at the T summand. Hence a comparison between the projective chains is specified by the restricted matrices, and their identities can be checked on e. All terms in the comparison are now concentrated in even internal degrees on e; divide those degrees by two and untwist to S. Choose l,m a basis of the degree-one part of I_p. Then l,m,a is a basis of S₁. For the p branch the restricted cone resolution of L_p(−1) has terms

    I_p ; S(−1)²⊕I_p(−1) ; S(−2)³ ; S(−3).

In fact P_q(−3)e untwists, in these coordinates, to σ(I_q)(−1)=I_p(−1). The comparison used to form the p resolution is multiplication by a on the two-generator resolution of I_p, so its cone differentials are exactly those of the Koszul complex on l,m,a restricted to the displayed submodules, up to the standard cone signs. The map from this chain to the Koszul resolution of N restricted to e is inclusion I_p→S in term zero, inclusion on the third component I_p(−1)→S(−1) in term one, and the identity in terms two and three. In term zero the lifted map P_p(−1)→P_e is the ideal inclusion, hence realizes the desired generator at the p fibre of N. For the q branch use the usual inclusion of the Koszul complex on the two linear generators of I_q into the three-variable Koszul complex, with I_q→S in term zero; the argument is identical at its q fibre. Only the two P_e heads of the p branch contribute in degree 2, along the plane (I_p)₁. The q branch adds the distinct plane (I_q)₁, so together they span S₁. In degrees 4 and 6 the p branch already surjects by the identities just exhibited. These calculations give all three ranks.

Cancelling the corresponding contractible projectives, or equivalently taking homology after tensoring the cone with D₀, leaves the minimal projective terms

    L_e : P_e ; P_p(−1)⊕P_q(−1) ; P_e(−2)⊕P_q(−3) ; P_e(−4).

Taking the total multiplicities gives the ordinary matrix in the statement. The signed internal-degree Euler matrix provides an additional consistency check. Write t=w², h=(1−t)⁻³, i=h−(1−t)⁻¹. In target-row convention D has Hilbert matrix

    h     wh     wh
    i/w   i+1    i+t
    i/w   i      i+1 .

The alternating sums of the three computed resolutions give its inverse. No finite truncation or empirical resolution cutoff is used here.

## The Yoneda algebra for one fixed point has two infinite regular dimensions

Let T be the right Zhang twist of ℚ[x,y,z] by diag(1,2,3), with product f*g=fσ^{deg f}(g). For the fixed point [1:0:0], write I for its homogeneous right ideal, and put D=End_T(T⊕I) with homogeneous maps of all polynomial degrees. Double the polynomial degrees and give maps I→T an additional degree 1 and maps T→I an additional degree −1. Then D₀=k². The finite-dimensional algebra F=Ext*_D(D₀,D₀) has dimension 12 and both ordinary regular injective dimensions infinite.

### The old and marked projectives

The ideal I=(y,z)T is two-sided. Homogeneous maps I→T are left multiplications: after untwisting, a map of any fixed degree is a map from a linear transform of (y,z) into the ordinary polynomial ring, and the inverse fractional ideal of a height-two ideal generated by a regular sequence is the ring. Every left multiplier preserves I since the point is fixed. Thus, in the target-row convention, the endomorphism ring is

    D = [ T   T ]
        [ I   T ] .

Let R=k⟨y,z⟩/(2yz−3zy), let m=(y,z), and put B=[[R,R],[m,R]]. In T the variable x satisfies xy=2yx and xz=3zx. With X=diag(x,x) of internal degree 2, the endomorphism ring is the skew polynomial ring D=B[X;θ], where θ acts on each entry by y↦2y and z↦3z and fixes the two primitive idempotents. These descriptions follow directly from the monomial basis and the two-sided decomposition I=⊕_{n≥0} m xⁿ.

Name the vertices e,f and use right projectives P_e=eB and P_f=fB. There are three degree-one arrows, a∈eBf given by 1 and b,c∈fBe given by y,z. The only relation needed is the cubic 2bac−3cab. For the simple resolutions it suffices to inspect the displayed matrix algebra. Multiplication by a identifies P_f(−1) with rad P_e. The radical of P_f is the image of (b,c):P_e(−1)²→P_f. At both vertices this is the map (u,v)↦yu+zv between copies of the skew polynomial ring. Its kernel consists exactly of (2zt,−3yt): reduce modulo y to see v is a right multiple of y, then use 2yz=3zy and the domain property. These kernels make one copy of P_e(−3). Consequently the minimal right projective resolutions over B have terms

    L_e : P_e ; P_f(−1).
    L_f : P_f ; P_e(−1)² ; P_e(−3).

### Adjoining the normal variable

D is left B-free. Inducing the two resolutions to D therefore resolves L_i⊗_B D, a copy of k[X] at vertex i on which the arrows of B act by zero. The cokernel of multiplication by X on this induced module is L_i, and the multiplication is injective. At the level of the induced complexes the chain map is multiplication by X with the usual θ-twist on its source: left multiplication by X on each projective is right-D-linear and sends a differential entry b to θ(b)X. Thus take the source differential obtained by applying θ⁻¹ to the original entries, and shift its internal degrees by two. The source resolves the same induced simple, since θ fixes both simple modules. The mapping cone resolves L_i over D. It is minimal since the two induced resolutions have all entries in the graded radical and every comparison entry is X. Each B-projective multiplicity in degree pair (homological i, internal j) therefore contributes once at (i,j) and once at (i+1,j+2).

In particular with cohomological variable u and internal variable w, the source-Ext matrix of F is

    (1+uw²) [ 1            uw ]
             [ 2uw+u²w³    1  ] .

This gives the dimension 12 at u=w=1. In the cohomological grading alone the determinant is (1+u)³(1−u−u²). If either regular module of a finite positively graded algebra with split semisimple degree-zero part has finite injective dimension, its dual has a finite minimal graded projective resolution after choosing the opposite side where appropriate. The classes of its graded injectives are therefore Laurent-polynomial combinations of the projective columns, giving the necessary condition that det C(u⁻¹)/det C(u) be a Laurent polynomial for its graded Cartan matrix C. Taking the opposite transposes C and does not change this determinant test. In this example the ratio is

    u⁻⁵ (u²−u−1)/(1−u−u²).

The two quadratic factors are coprime over ℚ, so neither regular dimension is finite. The argument uses the Yoneda grading only, without any presentation of the multiplication in F or transfer of regular dimensions through a graded twist.

## Where a Koszul dual could give unequal regular dimensions

For a different way to pass to an ordinary finite algebra, start with a finite-dimensional quadratic Koszul algebra A over a split semisimple degree-zero algebra K, and let B be its quadratic dual using opposite arrows. One has

    id(_A A) = sup { p+j : Ext^p_{Bᵒᵖ}(K,B)_j ≠ 0 }.

Here the graded Ext is summed over all internal map degrees j, with map degree equal to output degree minus input-generator degree. The opposite formula exchanges the two sides. To see the identity, apply Hom into the regular module to the left Koszul resolution of K over A and to the right Koszul resolution of K over B. The Hom complexes decompose into the same spaces B_n ⊗_K A_p (with the vertex components of the source simples retained). Their differential is induced by adjoining a dual basis arrow on the B side and its paired arrow on the A side. The two indices n,p increase together. In the first complex the cohomological degree is n, and in the second it is p and the map degree is n−p. The bounded A degrees make all sums at fixed n finite. The simple-module test for the ungraded injective dimension gives the formula. In particular this requires a difference in the total support of these Ext groups on the two sides. If B is module-finite over a noetherian connected graded central k-subalgebra Z, the groups in the formula are finite-dimensional in total on both sides: Koszul duality gives finite resolutions of K of bounded length by finitely generated projectives, and their Z-finite cohomology is annihilated by Z of positive degree through the first argument K.

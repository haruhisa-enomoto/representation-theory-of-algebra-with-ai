# Resolving a negative algebra by local modules and the sign after omitting two branch radicals

Date: 2026-11-19T16:15:49+09:00
Agent: /root/endomorphism
Status: proved/agent, not independently audited or owner-checked.

We use right modules and the Hom matrix with source in rows; its determinant is the Cartan determinant of the endomorphism algebra regardless of the opposite convention.

## A criterion for finite simple resolutions

Let M be a finite basic family of modules with simple split tops over a split finite-dimensional algebra. Set Γ=End(M) and F_X=Hom(M,X), a right Γ-module. The maps between the summands that have zero map on tops form an ideal. Its quotient is the incidence algebra of the poset of the summands ordered by existence of a surjection: between two simple-top modules a map nonzero on tops is surjective, the image algebra on the tops has dimension exactly one whenever a surjection exists, and strict surjections decrease length. Fixed bases of the simple tops identify the products with the incidence products. The quotient simples are all the Γ-simples, since the zero-top ideal is nilpotent by the radical filtration on M. Its vertex projectives inflated to Γ are precisely

    Δ_X=F_X/F_{rad X}.

If every radical rad X is in add M, each Δ_X has projective dimension at most one. Since the incidence algebra is directed and has finite global dimension at most the longest strict chain, resolution of its simples by its vertex projectives bounds gldim Γ by one plus this chain length. The change from the columns F_X to Δ_X subtracts only columns of strictly smaller length, so it has determinant one. The Δ matrix is the incidence matrix, also of determinant one. This proves det C_Γ=1. The finite-resolution argument also shows finiteness whenever all F_{rad X} have finite projective dimension, with the analogous bound. No grading or assumption of representation-finiteness is needed. In particular finite families of monomial path ideals and projectives closed under the radicals give this repair: each radical splits as the sum of its nonzero one-arrow extensions.

## Negative input with incompatible local modules

Over an algebraically closed field of characteristic zero, start with a vertex v carrying x,y with xy=yx=x³=y³=0 and a vertex w. Add two arrows v→w and three w→v; any product having one of these arrows and another radical input is zero. The underlying two-vertex algebra has Cartan rows (5,2),(3,1). Set T equal to a single size-three nilpotent Jordan block. Use local modules U_a and V_b supported at v, with actions

    U_a: (x,y)=(T,aT²),       V_b: (x,y)=(bT²,T).

Take distinct parameters within each axis (arbitrary finite sets). The radicals of these modules are respectively the length-two modules X and Y with x or y acting by a single size-two Jordan block and the other action zero. Introduce a source t by a one-point extension with projective radical the sum of all chosen U_a and V_b. Write A for the resulting algebra. If there are K,L modules on the respective axes the Cartan rows in order t,v,w are

    (1,3(K+L),0),    (0,5,2),    (0,3,1).

The determinant is −1 independently of K,L. The simple S_v has Ω² containing S_v⁶ because rad P_v=X⊕Y⊕S_w² and rad P_w=S_v³. In particular A is singular.

Take both 0 and 1 on each axis. The source extension is intrinsically ungradable with positive radical weights. Indeed a positive grading would give a connected one-parameter group of automorphisms fixing vertex idempotents after conjugation by a unit, since its semisimple degree-zero algebra lifts the same vertices. Its action preserves the isomorphism types of all source radical summands: they range in a fixed finite set under twisting, and the resulting action on their annihilator ideals has finite orbits in a Grassmannian, hence fixes them. In the commutative v-corner these include precisely the four ideals (y),(y−x²),(x),(x−y²) from the specified modules. Preserving (y) and (x) forces x↦αx+βx² and y↦δy+εy². The other two force δ=α² and α=δ². The connected torus therefore acts trivially on x,y modulo the square of the local radical, which contradicts strictly positive grading weights there. The argument applies also when further parameters are present.

## All partial repairs for two parameters on each axis

Keep all three projectives. Allow any subset of the original local branches U_a,V_b, the radicals X,Y, and S_v,S_w. Let k,l be the retained numbers on the two axes (any nonnegative integers subject to the input multiplicities). Let r indicate whether S_v is present, and put m=0 if S_w is present and m=1 otherwise. There is a closed formula for the sign.

The source projective contributes a triangular unit diagonal and can be suppressed, since it maps to no other summand. For an axis with k length-three summands define d,g,b,c by

    length-two radical omitted:  d=k+1, g=k/(k+1), b=3g, c=2g;
    length-two radical present:  d=1,   g=1,       b=2,  c=1.

Use subscripts x,y for these four quantities. Then

    r=1:   det = d_x d_y (3−c_x−c_y),
    r=0:   det = d_x d_y [(5−6m)(1+g_x+g_y)−(3−6m)(b_x+b_y)].

Here is the Hom calculation. Within an axis, maps between two length-three modules send the generator to an arbitrary element of the target for equal parameters (dimension three), and into its radical for unequal parameters (dimension two). Hom between two opposite-axis modules has dimension one, through the socle. The same-axis entries between a three-dimensional module and its length-two radical, in both orders and on the latter's diagonal, have dimension two. Maps with S_v have dimension one in either direction. These statements follow by imposing the two source annihilator equations on the image of the cyclic generator. From P_v to a local module the Hom dimension is its length. From a nonsimple local module to P_v it is three: on the x side the possible images span x,x²,y², and on the y side they span y,x²,y². From S_v the dimension is two. From any local v-module to P_w the dimension is three, in the other direction zero. The projective Hom matrix at v,w is [[5,3],[2,1]]. The extra simple S_w has entries P_w→S_w of dimension one and S_w→P_v of dimension two, and all its other off-diagonal entries are zero.

Eliminate S_w when present and then P_w. The surviving P_v diagonal is 5−6m, and the column into it has entries 3−6m for every nonsimple and 2−6m at S_v. The v-local Hom block is the all-ones matrix plus the two independent axis matrices

    B = 11ᵀ + diag(1,...,1 [,0]),

where ones in the diagonal term correspond to the k length-three modules and the optional final zero to X or Y. There is a further zero block in this correction if S_v is present. Now det B=d, 1ᵀB^{-1}1=g, and for the length column a on the axis, aᵀB^{-1}1=b and (a−1)ᵀB^{-1}1=c. The empty axis uses the empty determinant and zero pairings. Eliminating S_v when present removes the all-ones matrix and changes its adjacent projective entries as in the first formula. When it is absent, the rank-one determinant formula for the all-ones addition gives the second.

For exactly K=L=2 these two formulas exhaust all 256 subsets. The only negative unit occurs with none of the eight additions, which is the already singular A. The positive unit occurs exactly when S_v,X,Y are all present. To see the cases directly, with S_v present the determinant is 1 for both radicals present, 2 for exactly one, and 3+k+l−kl for neither. Without S_v but with S_w it is 3 for both radicals, 4 for one and 5+k+l−3kl for neither; these values are never units for 0≤k,l≤2. With neither simple the formula is d_xd_y[−1+(3b_x−g_x)+(3b_y−g_y)]; it gives −1 on the empty set, and has value at least 3 otherwise (an occupied axis contributes 8k/(k+1) or 5).

Every positive unit above is finite. Discard P_t momentarily. All retained nonsimple branches then have radical X or Y, and all radicals are in add M except possibly the S_w summands of rad P_v. If S_w is omitted, P_w→S_w is still a right add(M)-approximation: among retained objects only P_w has a nonzero map to S_w. Its kernel S_v³ is retained, giving pd F_{S_w}≤1. The incidence resolution argument above gives finite global dimension. Restoring the source projective makes a triangular algebra with the other diagonal k, preserving finiteness. Conversely all excluded nonunits forbid finite global dimension; the empty singular base was treated explicitly. In particular the full 11-summand radical closure of the 24-dimensional input is a finite positive repair.

## A negative repair after both recurring simples are retained

Use two x parameters and six y parameters, each including 0 and 1. Keep all eight of these branch modules, both simples and every projective, but omit X,Y. This is a rank-13 endomorphism algebra over the 36-dimensional ungradable A. Its Cartan determinant is 3+2+6−2·6=−1. Both original recurrent simples are now summands of the generator, so their representable functors are projective.

Nevertheless the new algebra is singular. Remove the one-point triangular factor P_t; a finite full algebra would give a finite remaining corner, since for a triangular algebra both diagonal module categories embed with their Ext by choosing the side closed under projectives or injectives. The determinant is unchanged. In the remaining algebra Γ let e select both simples. Multiplication Γe⊗_{eΓe}eΓ→Γ identifies its source with the ideal of maps factoring through simples. Indeed at an indecomposable source module X, only its own simple top receives a nonzero map, unique up to scalar and surjective, so composition into each target is injective. As eΓe=k², the ideal is projective on both sides. The quotient Γ' is a homological epimorphism: its length-one projective resolution via this ideal has zero first Tor with the quotient because the ideal is generated by e. Thus finite global dimension would descend. Eliminating the identity Cartan block at e subtracts exactly the maps just described, so det C_{Γ'}=−1.

We finally describe a positive grading of Γ'. Every other module has simple head; in a Hom space quotienting by the ideal just deletes maps whose generator image lies in the target socle. P_w becomes an isolated field (its cross maps with P_v have socle image). On P_v and the retained branches the surviving generator images have degrees zero and one only. At P_v on its v-corner they have bases selected from 1,x,y; at a branch they are selected from 1,T. This follows from the same annihilator calculation as the Hom count. Give each nonzero class the basis degree of that image. Two degree-one maps compose to zero because their composite goes into the radical square of the target, contained in its socle. For a degree-zero basis map send the chosen generator to the chosen generator. Such maps are surjections, and their products have degree zero. A degree-zero map sends a first-radical basis vector to a linear combination in the first radical, with any possible corrections in the socle. In particular y=T²b or x=T²a corrections contribute zero in this product. Composing on either side with degree zero therefore respects degree. This gives a nonnegative grading; its degree-zero radical consists solely of strict surjections, which lower ordinary module length. To make every radical weight positive, assign a map X→Y of old degree n the weight Nn+length(X)−length(Y), with N exceeding all module lengths. Degree-zero diagonal maps are scalars. Thus Γ' has a positive radical grading over a semisimple degree zero part.

For a finite-global-dimension algebra with such a grading, the graded projective resolutions of the simples give a polynomial inverse to the graded Cartan matrix. Its determinant is a constant unit, equal to one at degree zero. This contradicts det C_{Γ'}=−1. This argument excludes finite global dimension at any number of distinct parameters for which both simples are retained and the corner has negative sign. The same argument permits either or both radicals X,Y in the retained set (with the same basis rule).

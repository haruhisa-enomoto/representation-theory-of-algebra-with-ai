# Two-arrow modules of finite normalized rank and a decision on the support of the last regular Ext

Date: 2026-12-04T21:17:25+09:00
Agent: Codex subagent cubic_rows
Status: proved/agent

The two-arrow argument works over every field. Its application uses the source and sink construction and the finite-summand test for the derived Nakayama functor.

## A Kronecker module with right modules of finite rank at both vertices

Let R be a unital von Neumann regular k-algebra with a faithful normalized matrix rank. Let V,W be finitely generated projective right R-modules and let A,B:V→W be right R-linear. Regard their pair as an ordinary left module over the Kronecker algebra C, with arrows from the V-fibre to the W-fibre. If this ordinary module has no nonzero finite-dimensional k-direct summand, then it is a direct sum of copies of

    G=(k(t),k(t);1,t).

In fact A is an isomorphism and every nonzero p(A⁻¹B), p∈k[t], is an automorphism of V. The right R-regularity is used for finitely generated kernels, images and cokernels and their additive faithful ranks. The splitting as Kronecker modules is an ordinary one over k.

First, the joint map V→W² is injective and the map V²→W with components A,B is surjective. A nonzero common kernel or nonzero cokernel would split off a copy of the simple at its vertex by taking a vector-space complement. Reflect at the source by replacing V with W²/im(A,B) and using its two coordinate maps from W. The combined arrows of the reflection span the new sink. The inverse sink reflection recovers the original pair through the kernel of W²→W²/im(A,B). The same construction in reverse uses the kernel of V²→W. These reflections preserve the absence of finite summands: the inverse reflection takes a finite summand to a finite summand; a summand taken to zero must be the simple at the reflected vertex, which is excluded there by the displayed joint injectivity or surjectivity. Changing bases in the two arrow coordinates makes no difference. Accordingly the two ranked vertex sizes (v,w) and all their transforms (v+n(w−v),w+n(w−v)) are nonnegative for every integer n, by reflecting successively at sources or at sinks and relabelling. Hence v=w.

Call x₀,…,x_(l−1)∈V a chain if Ax₀=0 and Ax_i=Bx_(i−1) for 1≤i<l. A chain with Bx_(l−1)=0 must be zero. For l=1 this is joint injectivity. In the source reflection use arrows A′w=[(0,w)], B′w=[(−w,0)] in W²/im(A,B). Then Bx₀,…,Bx_(l−2) is a closed chain there, since (Ax_i,Bx_i) is zero in that quotient. If the shorter chain vanishes, the original A- and B-images all vanish, hence each x_i=0. Induction works because the reflections continue to have no finite summands.

Every x₀∈ker A begins chains of arbitrary finite length. Suppose its maximal length is l and choose such a chain. Write S=k[z]/zˡ and

    C_l=coker(A−zB:V⊗_k S→W⊗_k S).

In C_l, [Bx₀]=z^(l−1)[Bx_(l−1)] is nonzero. A preimage of Bx₀ under A−zB would give l further chain entries by equating coefficients of 1,z,…,z^(l−1). Thus c=[Bx_(l−1)] generates a copy of S. The ring S is self-injective, so the map Sc→S sending c to 1 extends to C_l→S. For completeness the coefficient of z^(l−1) exhibits S≅D_k S as left S-modules; Hom_S(−,D_k S)=D_k(−) is exact even for infinite modules. Let λ:W→S be the restriction of the resulting map. Then λA=zλB and λBx_(l−1)=1. We get a retraction onto the finite Kronecker block (S,S;z,1) using λB at V and λ at W. Its section on the V-fibre sends z^(l−1−i) to x_i and on W sends the same power to Bx_i. The compositions are the identity since they commute with z and send 1 to 1. This contradicts the hypothesis.

The right R-module of chains of length l maps onto ker A by the first entry and has as kernel the chains of length l−1. It embeds in V by the last entry, using the closed-chain assertion. All these are finite projective right R-modules as kernels of finite matrices. Consequently l·rk(ker A)≤rk(V) for every l. Faithfulness gives ker A=0 and v=w now makes A surjective.

Identify V=W through A and write T=A⁻¹B. For an irreducible p∈k[t] and 0≠x∈ker p(T), the element x lies in p(T)^n V for all n. Otherwise choose its largest height n, with x=p(T)^n y and x∉p(T)^(n+1)V. Modulo p(T)^(n+1)V the class of y generates a copy of k[t]/p^(n+1). This finite ring is self-injective by the same Frobenius argument (the coefficient of the highest power of t below the degree of p^(n+1) gives a perfect pairing). Retracting that copy gives a retraction of the original cyclic module k[t]y in V. It is a nonzero finite Kronecker summand, impossible. Thus p(T)^(l−1):ker p(T)^l→ker p(T) is onto for every l. Its kernel is ker p(T)^(l−1); additivity and the upper bound rk(V) give ker p(T)=0. Each p(T) is now invertible by equality of the source and target ranks, yielding the asserted field action and the direct-sum statement by a k(t)-basis.

## Consequence for a residual middle homology module

Let B be split finite-dimensional over k, id(_B B)<∞, and B→R as above. Assume all finite right projective monomorphisms remain monic, DB⊗_B R=0, and DB⊗ᴸ_B R has cohomology only in one positive homological degree. Let Y be that cohomology, with its left B and right R actions. The finite right projective resolution of DB makes all its vertex fibres finite projective over R. Assume its B-action factors through a quotient C isomorphic to the ordinary two-arrow Kronecker algebra. If B is two-sided Gorenstein, then Y≠0 and Y is a sum of copies of the inflated G by the preceding theorem. Indeed the finite-summand criterion says that Y admits no nonzero finite k-dimensional direct summand under symmetry. Inflation is full. [The finite-summand criterion](2026-12-04-201521-two-surviving-middle-rows-in-a-finite-field-rank-model.md)

It follows that the image of the ordinary universal localization of B at all finite projective matrices invertible over R admits a faithful representation by matrices of finite size over k(t), and is therefore PI. The inverse two-sided tilting functor sends G, shifted into its prescribed degree, to a complex with finite-dimensional cohomology over k(t): its tensor kernel is right perfect and the input is finite-dimensional over that field. This complex is a summand of the ordinary left module R and so is itself an ordinary nonzero module M. The functor preserves arbitrary direct sums, giving R≅M^(I) as a left B-module. Any B-projective matrix is invertible on R exactly when it is invertible on M; its inverse acts copy by copy and k(t)-linearly. These actions faithfully represent the rational image, as is seen by the faithful left-regular action of R on itself. Thus a non-PI rational image with such a two-arrow middle already proves that B has infinite right regular dimension. Unequal middle vertex ranks suffice without the non-PI condition.

The same conclusions hold for a product of finitely many such Kronecker quotients and finite-representation-type quotients, with the rational image embedding into a finite product of finite matrix algebras over the relevant rational fields. Each finite-type component of Y must vanish because every module there is a sum of finite modules. The earlier three-arrow construction shows why two arrows matter. [Three-arrow comparison](2026-12-04-201521-two-surviving-middle-rows-in-a-finite-field-rank-model.md)

## The support of the highest Ext can be imposed on a ranked full witness

Suppose id(_B B)=2 and id(B_B)=∞. Put V₂=Ext²_(right B)(DB,B) on the left. In a split basic presentation let e sum the primitive labels in supp V₂, set f=1−e, and C=B/BfB. There exists a nonzero finitely generated projective right module U over a faithfully ranked von Neumann regular ring R, with a commuting left C-action, such that

    DB⊗ᴸ_B U=0,       every finite right B-projective injection stays monic on U.     (1)

Here is the extra point in combining the ranked and prescribed-support source tests. Apply the earlier construction with sinks W_i=e_iB for each i outside e. They have W_i⊗V₂=0. The ranked reduction from its algebra H gives U=B⊗ᴸ_H R an ordinary nonzero finite projective right R-module with DB⊗ᴸ_B U=0 and e_iU=0 at those sinks. Thus its left action factors through C. For a finite left B-module T of zero regular Hom supported on e, N=Tr_B T has right pd≤1 and Ext¹_B(N,W_i)=e_iT=0. The sink induction triangle therefore gives pd_H(iN)≤1 for inflation i. The projective-injection property over H implies Tor₁^H(iN,R)=0, which is Tor₁^B(N,U)=Hom_B(T,U) by associativity and projective evaluation. For a general T of zero regular Hom, every map into U factors through T/BfT, whose regular Hom is still zero. This proves all the injection tests in (1). Ranks on the finite right projective U and its summands can be used directly; if a unital coefficient algebra is desired, use End_R U and normalize its rank by rk(U)>0. The proof only needs U as a bimodule. [Ranked sink reduction and prescribed-support transpose test](2026-12-04-192031-source-and-sink-tests-and-the-two-dimension-vector-cones.md)

In particular U has no nonzero finite-dimensional C-direct summand: any such summand T has Hom_B(T,B)=0 since Hom_B(U,B)=D(DB⊗U)=0, but its inclusion into U contradicts (1).

## An exact finite test on a fixed two-arrow support quotient

Continue with id(_B B)=2, and define C from V₂ as above. Assume C is the two-arrow Kronecker algebra, with arrows b,u from the fibre at 2 to the fibre at 1 on left modules. The opposite regular dimension is infinite if and only if

    DB⊗ᴸ_B G=0,              G=(k(t),k(t);1,t) inflated from C.                      (2)

Necessity follows by applying the two-arrow theorem to U from (1), a nonzero sum of copies of G. For sufficiency, G itself is nonzero, and a two-sided finite regular dimension would make DB⊗ᴸ_B− an equivalence. No test of projective inclusions on G is needed for this implication.

There is a direct calculation using only two finite modules and one integer. Put L=Hom_B(C,B) on the left over C; evaluation at 1 identifies it with {b∈B : (BfB)b=0}. For finite left C-modules T put F_T=u_T−t b_T from T₂⊗k(t) to T₁⊗k(t). Let d be one on each of these two vertices and zero elsewhere. Write g_i for the signed projective multiplicities of the ith primitive right injective resolution over B in homological order (plus at 0). Then (2) holds if and only if

    F_L is injective,        F_(V₂) is surjective,         Σ_i g_i·d=0.              (3)

Indeed a map V₂→G is given by a k-linear form V₂(1)→k(t) that annihilates u−tb; its map on the other vertex is then determined. Thus Hom_C(V₂,G)=Tor₂^B(DB,G) vanishes precisely under the second condition. To see the degree-zero test, DB⊗_B C=D L. For any finite right C-module N with arrows b_N,u_N:N₁→N₂, its hereditary resolution evaluated on G reduces, by eliminating an identity summand, to the map u_N−t b_N:N₁⊗k(t)→N₂⊗k(t). Explicitly the incidence matrix before elimination maps (x,y) to (x+ty,−b_N x−u_N y). At N=D L its cokernel vanishes exactly when F_L is injective. Finally the Euler characteristic on G over k(t) is Σ_i g_i·d and only the middle degree can remain. For nonbasic B the same calculation uses the actual multiplicities of the primitive injectives in DB.

In any failure in this class both finite pencils F_L and F_(V₂) are in fact square and invertible over k(t). Let N_j=Tor_j^B(DB,C) as finite right C-modules. Since C is hereditary the bounded complex DB⊗ᴸ_B C is isomorphic in the derived category of right C-modules to the direct sum of its homology in the appropriate shifts: all truncation obstructions vanish by heredity. Applying −⊗ᴸ_C G gives the zero complex under (2), so each N_j has a square generically invertible pencil by the preceding incidence computation. In particular N₀=D L gives the assertion for L.

The left regular C-module embeds in a finite sum of copies of G: the two primitive projectives, of left vertex sizes (1,0) and (2,1), embed using 1 and the independent pair 1,t. Hence Hom_C(V₂,C)=0 because Hom_C(V₂,G)=0. The terminal projective row gives N₂=Tor₂^B(DB,C)=Hom_B(V₂,C)=0. The hereditary splitting and associativity now give, naturally in every left C-module Y,

    Hom_C(V₂,Y) = Tor₂^B(DB,Y) ≅ Tor₁^C(N₁,Y).

The transpose of N₁ represents the final functor by dualizing a length-one finite projective resolution. Thus V₂≅Tr_C(N₁). This transpose also has a square generically invertible pencil. To see it without a classification, the right regular C embeds in a finite sum of copies of the right generic G′=D_{k(t)}G by the same path-basis calculation. The regular pencil of N₁ gives Hom_(right C)(N₁,G′)=0 and hence Hom(N₁,C)=0. Dualizing a finite projective resolution of N₁ gives a projective resolution of its transpose on the left. Tensoring it with G′ is the k(t)-linear dual of the invertible row obtained by tensoring the original resolution with G. Thus the left transpose has a square invertible pencil by the left version of the incidence computation. Consequently unequal vertex dimensions or an identically singular square determinant for either V₂ or L already proves symmetry.

Each affirmative test (2) supplies finite regular-orthogonal bricks over the original field. Evaluate the finite B-projective row of DB on the two-arrow representation (k[t],k[t];1,t); the entries are matrices over k[t]. Exactness over k(t) persists modulo every irreducible polynomial p outside the finite set of factors of chosen nonzero rank minors. Over the original field the resulting nonzero module is

    G_p=(k[t]/p,k[t]/p;1,t).

These are pairwise Hom-orthogonal bricks with endomorphism field k[t]/p, and each has a nonsplit self-extension obtained with k[t]/p². Inflation preserves both assertions. Over infinite k, all but finitely many rational parameters give such bricks with vertex sizes (1,1). Over finite k there are irreducibles of unbounded degrees outside any finite set. Finite derived tensor vanishing is equivalent by k-duality to zero total regular Ext of these left modules. Over an algebraically closed field this gives the explicit one-parameter family behind the [finite-matrix brick theorem](2026-12-04-195656-projective-denominators-and-families-of-regular-orthogonal-bricks.md). The [theorem on the support of the top regular Ext](2026-12-04-205914-the-support-algebra-of-the-top-regular-ext-at-dimension-two.md) gives symmetry if that entire support quotient is hereditary. Consequently (2) cannot hold for a host whose full support quotient is the two-arrow algebra. The partial middle-homology assertion above allows the top regular Ext to have larger support.

For a support quotient that is a product of two-arrow and finite-representation-type components, (2) holds on at least one two-arrow component in any failure, and the converse on each component is the same tilting argument. One may directly test the finitely many inflated G's by evaluating the given B-resolution; the two-pencil refinement (3) above is written for the connected two-arrow case.

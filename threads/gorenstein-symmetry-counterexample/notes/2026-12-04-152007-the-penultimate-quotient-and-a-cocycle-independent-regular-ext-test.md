# The penultimate quotient and a cocycle-independent regular Ext test

Date: 2026-12-04T15:20:07+09:00
Agent: Codex, cubic_rows
Status: proved/agent. Independent audit deferred. Owner check pending.

All algebras are finite dimensional over a field. Write D for vector space duality. Let I be a two-sided ideal of A, projective as a right A-module, with I³=0. Put B=A/I, C=A/I², V=I/I² and W=I². Suppose B is Iwanaga–Gorenstein (IG). Perfection for a module means finite projective dimension. The [projective-ideal result](2026-12-04-143844-nonsplit-extensions-by-a-projective-right-ideal.md) gives the layer formula and the criterion for both regular sides to be finite.

## Passing from A to the flat lift over C

Multiplication identifies I⊗_A I=I², as follows by tensoring I→A with I_A flat. The right A-modules I and I² are projective. Each is already annihilated by I² on both sides. Hence they are also projective as right C-modules, by applying −⊗_A C. Similarly V and W are right B-projective, W=V⊗_B V, and V⊗_B V⊗_B V=0. The identifications are bimodule identifications.

There is a right projective resolution of B over C,

    0 → I² → I → C → B → 0.

The middle map sends x to its image modulo I². Tensoring with the left C-module I gives the inclusion W→I as its only nonzero differential, since I²⊗_C I=I³=0 and I⊗_C I=I². Thus the canonical map B⊗ᴸ_C I→V is an isomorphism. The ordinary projection is a bimodule map, so vanishing for positive Tor establishes the identification with the outer B- and C-actions as well. In particular I is a derived lift of V, with pd(B_C)≤2.

Assume id(_A A)<∞. The right A-module DA is perfect. Since DB is perfect over B and pd(B_A)≤1, its inflation is right A-perfect. The dual of 0→I→A→B→0 gives right A-perfection of DI. Now DI is inflated from C. The right perfection detection in the projective-ideal result applies to A→C since its square-zero kernel I² is right A-projective. Thus DI is right C-perfect, or equivalently _C I has finite injective dimension. This reduction uses no section.

## Splitting of the first neighborhood suffices

Assume, in addition, that C→B has a unital algebra section. Restrict to B along this section. The right B-module C=B⊕V is projective, so right C-perfect modules restrict to right B-perfect modules. In particular DI is right B-perfect. It follows that _B I has finite injective dimension. Because B is IG, its finite injective modules are perfect, so _B I is perfect.

As a B-bimodule I has the two-layer filtration 0→W→I→V→0. The two outside terms are projective as right B-modules, as is the middle term. The natural quotient map I⊗_B I→V⊗_B V is an isomorphism. Indeed the terms W⊗_B V and V⊗_B W are V cubed and vanish, while W⊗_B W is V to the fourth power and vanishes as well. Tensor the filtration one factor at a time, using right projectivity when filtering the second factor and the right splitting of the filtration when filtering the first. This also computes the derived product. Choose a finite projective resolution on the left of the second copy of I. Tensoring with the first copy gives a finite complex with terms summands of sums of the left B-perfect I. Hence W=I⊗ᴸ_B I is left B-perfect. The filtration gives that V is left B-perfect. By the projective-ideal result both regular dimensions of A are finite.

Consequently a counterexample of this form must have a nonzero first-order extension class in HH²(B,V). There is no splitting hypothesis on A→B here. The next constructions demonstrate both possible splitting behaviors of C→B even when A→B has no section.

## Two 24-dimensional nonsplit cubic examples

Use traversal-order multiplication for paths, so e_iR consists of paths starting at i. Let R be a radical-square-zero directed triangle on vertices 1,2,3. It is Frobenius, since the functional equal to 1 on the arrows and 0 on the idempotents pairs each idempotent with the arrow leaving it on the right and with the arrow entering it on the left. Write S_i for the simple left module at i, and W_ij=S_i⊗_k e_jR as an R-bimodule. Put U=W_12⊕W_23. The product W_ij⊗_R W_lm is W_im if j=l and zero otherwise. Thus U²=W_13, U³=0. Here superscripts on U denote tensor powers. Each U^q is right R-projective. The tensor algebra Γ=T_R U has dimension 6+4+2=12. Write J for its positive part. The map U⊗_R Γ→J is an isomorphism of right Γ-modules, so J_Γ is projective.

Given a central w in J, write A=Γ[t]/(t²−w) with t central and I=JA. The unit and t give a basis over Γ on both sides. Hence I=J⊗_Γ A is projective as a right A-module, I²=J²A≠0, I³=0 and B=R⊗_k k[t]/(t²) is Frobenius. The dimensions are dim A=24, dim B=12, dim I²=4. The left B-module V restricts to the nonprojective R-module U⊕U. Indeed U contains S_1 and S_2, neither of which is projective over this self-injective directed triangle. B-projectives restrict to R-projectives, so V has infinite left B-projective dimension.

Both regular dimensions of Γ are infinite. Apply the split quotient result of the projective-ideal result to Γ→R, whose first layer U is nonperfect on the left over R. Both regular dimensions of A equal their counterparts for Γ. In detail, the coefficient of t gives a Frobenius extension pairing with matrix [[0,1],[1,0]] on 1,t over Γ. Thus the coinduction of the regular Γ-module is the regular A-module, on either side. Restriction preserves injectives by flatness, and its value on A is Γ⊕Γ. Coinduction preserves injectives, and is exact by projectivity. The two inequalities in each orientation give the asserted equalities, including infinite dimensions.

1. Give R the orientation 3→1→2→3. Choose w=1⊗[3→1] in W_13=J². Its left and right supports are both 1, and the radicals on both sides annihilate it. Multiplication with J vanishes on both sides, so w is central. Modulo I² the relation becomes t²=0 and the natural R and t give a section B→C. Nevertheless A→B has no section. A putative section can be conjugated by a unit in 1+I so that the image of e_1 is e_1, by the usual conjugacy of idempotents equal modulo a nilpotent ideal. Explicitly, if p is its image, the invertible u=e_1p+(1−e_1)(1−p) carries p to e_1. Now e_1 W_12 e_1=e_1 W_23 e_1=0, while e_1 W_13 e_1=kw. Hence e_1 I e_1 is spanned by w and tw. Every lift of e_1 t in this corner squares to w modulo k·tw, independently of the characteristic. Its image in B squares to zero. This proves nonsplitting, with the first-order extension split.
2. Give R the orientation 2→1→3→2. Choose w=1⊗[2→1] in W_12⊂J. As before, w commutes with R. The product wU is zero since the vector in its right projective factor is in the radical and every left factor of U is simple. The product Uw is zero since the right projective types in U are 2 and 3, whereas the left support of w is 1. Thus w is central. Modulo I² the image of w remains nonzero. Every lift of e_1 t to C has square congruent to w modulo t(I/I²), as the kernel is square zero and t times the kernel has t-coordinate only. Hence C→B already has no section. In this example the nonzero first-order extension and the cubic right projective ideal coexist, and both regular dimensions are infinite.

## An active first-order class with regular dimensions three or infinity

Let the base R have the arrows b:3→2 and a:2→1, with radical square zero. We treat two choices, the line on these two arrows and the directed triangle obtained by adding 1→3. Define an R-bimodule U on the right by

    e₁U=x(e₂R),      e₂U=y(e₃R),      e₃U=0.

Thus x starts at 1 and ends at 2, while y starts at 2 and ends at 3. Among the left arrow actions the sole nonzero one is ax=yb; extend this on the right R-linearly. The radical-square-zero relations hold because b(yb)=0 and ba=0. The second tensor power is the single right row xy(e₃R) at 1, and the third tensor power vanishes. For the line dim R=5, for the triangle dim R=6, and in both cases dim U=4, dim U²=2.

Set Γ=T_R U and w=xa+yb. The two summands are supported at (1,1) and (2,2). All R-arrows annihilate w on both sides, by the radical-square-zero relations and ax=yb. We have

    wx = x(ax) = xyb = xw ≠ 0,         wy = 0 = yw.

Thus w is central in Γ and multiplication by w is nonzero from J to J². Define A=Γ[t]/(t²−w) with I=JA and B=R⊗E, E=k[t]/(t²). The preceding free-extension argument gives I_A projective, I³=0≠I², and V=U⊗E. The quotient C→B does not split. Indeed every lift in C of the square-zero element e₁t has square congruent to the nonzero xa modulo tV. The first-order cocycle evaluated on this lifted element acts on x∈I by the nonzero length-two vector xyb. This distinguishes the deformation from a first-order class annihilating the entire ideal.

Over the line, gldim R=2. Indeed the radical of the left projective Re₁ is S₂, the radical of Re₂ is the projective S₃, and each projective has simple top. All simple Γ-modules inflate from R. For any inflated simple left modules L,N there is a direct sum

    Extⁿ_Γ(L,N) = Extⁿ_R(L,N) ⊕ Extⁿ⁻¹_R(U⊗_R L,N).

To see the bimodule splitting explicitly, use the resolution of the right Γ-module R over R–Γ given by 0→U⊗_R Γ→Γ→R→0. On tensoring with R the differential vanishes, giving R⊗ᴸ_Γ R ≅ R⊕U[1] as R-bimodule objects. Apply this formula to L, using right projectivity of U, and use change-of-rings adjunction with N. All Ext between simples vanishes above 3 and Ext³_Γ(S₂,S₃) is nonzero, since U⊗_R S₂=S₁ and Ext²_R(S₁,S₃)=k. Thus gldim Γ=3. Both regular injective dimensions equal the global dimension in a finite-dimensional algebra of finite global dimension. This also follows on either side by applying Hom(−,Γ) to a minimal projective resolution of maximal length, whose last summand cannot split off through the preceding radical differential. The Frobenius extension Γ⊂A preserves both regular dimensions. The same argument applied to R⊂R⊗E gives both dimensions 2 for B. Hence this 22-dimensional A has regular dimensions (3,3), even though the first-order class is nonzero and acts nontrivially on I.

Over the triangle, the four basis elements x,xa,y,yb exhibit the left module U as Re₁⊕S₁⊕S₂, the projective summand spanned by x,yb. The left module U² is two copies of S₁. Since R is Frobenius, U is nonperfect. The split-quotient result applied to Γ and Frobenius extension to A give regular dimensions (∞,∞) for this 24-dimensional A. A direct witness below covers every deformed multiplication with this first layer.

## An Ext test independent of the extension classes

Return to arbitrary A,B,I as above. If X is a left B-module with V⊗_B X=0, then B⊗ᴸ_A X≅X. Apply −⊗ᴸ_B X to the bimodule triangle V[1]→B⊗ᴸ_A B→B→V[2] and use right projectivity of V. For every inflated left B-module Y, adjunction therefore gives an isomorphism Extⁿ_A(X,Y)=Extⁿ_B(X,Y). As DB is right A-perfect, _A B has finite injective dimension. Thus id(_A I)<∞ if the left regular dimension of A is finite. The sequence 0→W→I→V→0 now requires

    Extⁿ_B(X,V)  ≅  Extⁿ⁺¹_B(X,W)       for all sufficiently large n.

The bound can be chosen uniformly in X. The condition tests B, V and W=V⊗_B V alone. For example, if the source dimension exceeds the target dimension for infinitely many n then the long exact sequence also gives explicit nonvanishing of Extⁿ_A(X,A) in all sufficiently large such degrees.

For the triangle in the preceding section take X=S₁⊗E. As the right U-rows are e₂R and e₃R, V⊗_B X=0. The left simples have syzygies ΩS₁=S₂, ΩS₂=S₃ and ΩS₃=S₁. Tensoring a minimal R-projective resolution of S₁ externally with E, and using the above decompositions of U and U², gives in every degree n=3m≥3

    dim Extⁿ_B(X,V) = 2,               dim Extⁿ⁺¹_B(X,W) = 0.

Since B is Frobenius, DB_A has projective dimension at most one. For n≥3 the groups Extⁿ_A(X,I) and Extⁿ_A(X,A) coincide. Hence dim Ext³ᵐ_A(X,A)≥2 for all m≥1, for every cubic extension with this quotient, right projective ideal and prescribed B-bimodule V. Independently, the left B-module V is nonperfect as seen by restriction to R, so the projective-ideal result yields infinite right regular dimension for every such extension.

## The penultimate quotient in arbitrary nilpotence index

The first-neighborhood proof has an extension to every index m≥2. Assume I^m=0 and retain the right-projective ideal, IG quotient and finite left regular dimension. Assume the map C=A/I^{m−1}→B has a section. The left and right actions of A on I factor through C. The kernel I^{m−1} is right A-projective and square zero, so the same perfection detection for the right module DI gives id(_C I)<∞. Restricted to the section, C_B is right-projective, because its layers V^{⊗s} for 0≤s<m−1 are right-projective. Therefore _B I is perfect. Its filtration has right-projective B-bimodule factors V^{⊗s} for 1≤s<m. Relative to this section, the left and right B-actions on each layer are its given quotient actions.

Each I^{⊗_B n} is left perfect by iteration, and is right-projective. Filter it by the sums of the tensor-factor degrees. As all right factors and their layers are right projective, the filtration quotients are copies of V^{⊗s} for s≥n. Its quotient of least total degree is precisely V^{⊗n}, with every remaining nonzero layer of strictly higher total degree. Starting at n=m−1 and descending shows that V^{⊗n} is left perfect: the higher layers are already left perfect and form the kernel of the map onto V^{⊗n}. Hence V is left perfect and both regular dimensions of A are finite. The very last square-zero extension defining A can be nonsplit.

## An arbitrary central thickening of a cyclic Nakayama fibre

Let T be a commutative finite-dimensional local Frobenius k-algebra with residue k and maximal ideal m. Suppose B is free over the central subalgebra T and R=B/mB is the radical-square-zero algebra of a connected oriented cycle. Assume the left and right T-actions on V agree. No homomorphism T→A or section B→A/I² is required. Under the cubic hypotheses, finite left regular dimension forces V to be **projective** on the left over B. The conclusion also holds when R is the path algebra of an oriented n-cycle modulo all paths of length three, provided gcd(n,3)=1.

Write U=V/mV. Right B-projectivity gives that V and W=V⊗_B V are T-free. Centrality on V gives the same property on W and yields W/mW=U⊗_R U, with U right R-projective and its third tensor power zero. For an inflated R-module X, V⊗_B X=U⊗_R X. Moreover, for Y equal to V or W there is a natural identification

    RHom_B(R,Y) = soc_T(Y) ≅ Y/mY

as a left R-module in degree zero. Indeed B⊗_T a free T-resolution of k resolves R over B, and Hom into Y is computed by Hom_T(−,Y). Positive Ext vanishes since the T-free Y is T-injective. The ordinary degree-zero identification uses multiplication by any nonzero generator of the one-dimensional socle of T; its kernel and image on a T-free module are mY and soc_T(Y). This map commutes with B. Hence Extⁿ_B(X,Y)=Extⁿ_R(X,Y/mY) by adjunction. The section-free Ext test therefore says

    Extⁿ_R(X,U) ≅ Extⁿ⁺¹_R(X,U²)     for n sufficiently large, whenever U⊗_R X=0.

Let F=U⊗_R−, an exact functor with F³=0. The case U=0 is immediate. Otherwise some simple S_j has F(S_j)=0: if U_R contained every indecomposable projective type, F would be faithful, contrary to nilpotence. At least one other simple has nonzero image. Write σ for the cyclic permutation of vertices following the radical layers of left projectives, and Ω for the syzygy in a minimal projective resolution.

For the radical-square-zero fibre, every left module is a sum of projectives and simples and ΩS_i=S_{σ(i)}. Let s_i and w_i denote the respective multiplicities of the simple direct summand S_i in U and U². The Ext identity at X=S_j, over one full period in arbitrarily high degrees, gives s_i=w_{σ(i)} for every i. This says ΩU is isomorphic to the nonprojective part of U², in particular it is a direct summand of U². Thus F(ΩU)=0. Tensoring the minimal projective cover P→U now gives U²=F(U)≅F(P)∈add(U), since F(Re_i)=Ue_i is a direct summand of U. It follows that the simple summand types of U² are contained in those of U. These two sets have the same cardinality and one is the cyclic shift of the other. A nonempty set would contain every simple, whereas F(U²)=0 and F is nonzero on some simple. Hence U has no nonprojective summand.

For the fibre with paths of length three zero, write L_i for the indecomposable module of length two with top S_i. Modules of lengths one and two are all the nonprojective indecomposables. This cyclic Nakayama classification also follows by decomposing a graded vector space with its degree-one nilpotent arrow action into homogeneous Jordan chains. The formulas ΩS_i=L_{σ(i)} and ΩL_i=S_{σ²(i)} give Ω²S_i=S_{σ³(i)}. Since gcd(n,3)=1, the orbit of the chosen S_j under Ω visits every nonprojective indecomposable. As R is Frobenius, positive Ext is stable Hom from syzygies and Ω is an autoequivalence of its stable category. The Ext identities hence give equality of the stable Hom dimensions from every indecomposable into ΩU and into U². In the following table δ is the Kronecker delta; rows are sources and columns are targets.

| Stable Hom dimension | S_j | L_j |
|---|---:|---:|
| S_i | δ(i,j) | δ(i,σ(j)) |
| L_i | δ(i,j) | δ(i,j) |

The simple source maps to the socle and the simple target receives the top. A map between the two length-two modules with image in the socle factors through the length-three projective of top j, by inclusion of its radical and subsequent quotient by its socle. These descriptions give the table, including a loop's radical endomorphism when n=1.

Let d_i,e_i be the differences of multiplicities in U² minus in ΩU for S_i,L_i, respectively. The two rows of the table give d_i+e_{σ⁻¹(i)}=0 and d_i+e_i=0. Thus d_i=c and e_i=−c for one integer c. Choose i with F(S_i)≠0. Since F is exact and S_i is a quotient of L_i, F(L_i)≠0 as well. As F(U²)=0, neither S_i nor L_i is a summand of U². Thus d_i and e_i are both nonpositive, which forces c=0. Consequently ΩU is isomorphic to the nonprojective summand of U². As in Loewy length two, the exact functor F annihilates ΩU and U²≅F(P) belongs to add(U). The set of nonprojective summand types of U² is the shift by Ω of that of U and is contained in it. The single Ω-orbit implication again leaves it empty. Hence U is left R-projective in both cases.

Finally R⊗ᴸ_B V ≅ k⊗ᴸ_T V=U because B and V are T-free. Reducing a minimal left B-projective resolution modulo mB preserves nonzero terms and minimality, as mB is nilpotent and lies in the radical. Since the reduction is a projective resolution of the projective U, there are no positive terms. Thus V is left B-projective.

In fact B is Frobenius: lift a k-linear Frobenius functional on R to a T-linear functional on the T-free B. The associated multiplication pairing over T reduces to the nondegenerate pairing on R, so its determinant is a unit in T. Compose this functional with a Frobenius functional of T to obtain a nondegenerate scalar pairing for B. If V is left B-projective, then all the layers of A are projective on both sides over B. The right projective dimension of B over A is at most one. Its left projective dimension is likewise at most one, by the previously cited bimodule triangle restricted on the left (it splits there as B⊕V[1]) and reduction of a minimal projective resolution. Thus the dual layers of A have projective dimension at most one on both sides over A, and both regular dimensions are at most one. If I≠0, A cannot be self-injective, since then the projective right ideal I would be injective and its proper inclusion into rad A⊂A would split. In particular in the genuinely cubic case the two possible outcomes in this family are (1,1) and (∞,∞), with (1,1) occurring exactly when V is left projective.

The case T=k and a radical-square-zero cycle was independently covered by the other session's right-support corner splitting argument. The central thickening here does have genuinely nonzero first-order classes, including the explicit example above with T=k[t]/(t²), w=xa+yb and wx≠0. It uses no lifting of T through the top algebra, and imposes no scalar-extension presentation on B or V.

## Remaining capping question

For the cubic setup of the first section, id(_A A)<∞ is equivalent to id(_C I)<∞. Only the reverse direction needs addition: if DI is right C-perfect then its inflation is right A-perfect since pd(C_A)≤1; the right module DB is also A-perfect, so DA is A-perfect by its short exact sequence with DB and DI. Thus the remaining question asks whether the specific lift I with B⊗ᴸ_C I=V can have finite injective dimension when V is nonperfect over the IG quotient. For an arbitrary nonzero first-order class the tensor product I⊗_B I used in the first-neighborhood argument is unavailable. The kernel-of-F Ext obstruction above need not include simple detectors of every singularity component for a general IG quotient. These reductions alone do not settle that case.

For the unthickened connected radical-square-zero cycle the right-support corner already gives an algebra section at every nilpotence index. The central Frobenius thickenings treated here can have a genuinely nonsplit first neighbourhood. [The support argument](2026-12-04-151109-sections-over-frobenius-quotients-and-a-noncentral-cubic-ideal.md)

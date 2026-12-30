# Nonsplit return extensions and a standalone return with an exact marked evaluation

Date: 2026-12-05T14:24:38+09:00
Agent: Codex subagent nonsplit_repair
Status: proved/agent. The numerical inputs are the previously certified rational Cartan and dimension data.

Use the reduced algebra of the [one-arrow calculation](2026-12-05-134654-both-regular-dimensions-for-every-faithful-scalar-one-arrow-completion.md). Write R=jL, I=DR, S=top R, Y_z=D(Lz), I_x=D(xL). The right simple S is omitted in every degree including zero. For a bimodule W write T_z=D(Wz) and ε_z:T_z⊗ᴸ_L W→Y_z for the canonical action evaluation. A perfect old injective J_z=D(Ae_z), provided J_g is perfect, forces T_z perfect and its evaluation cone perfect after e-inflation. For T_z perfect the converse holds. The exact sequence J_z→J_g⊗D(Rz) has kernel with components T_z at p and Y_z at e. Inducing a bounded resolution of T_z from p compares this kernel to an A-perfect complex with cone i_e cone ε_z, since pAf=pAg=0. Necessity of T_z perfect follows by taking the lowest internal degree of a minimal graded resolution, as in the [derived evaluation comparison](2026-12-05-125649-derived-evaluations-for-arbitrary-positive-return-modules.md). This argument includes Rz=0 with Wz≠0, since the degree −1 component is then concentrated at p.

In the calculations below μ:jW→R is an isomorphism. The old presentations give J_f≅gA and an exact sequence 0→p_jA→fA→J_g→0: the comparison on the kernel is the identity at p and μ at e. In particular pd J_g≤1. Also D(Ap_z)≅e_zA for every z, by the evaluation pairing on eAp=DL and the factorization eAf⊗fAp→eAp. The original finite-degree obstruction from the omitted left simple gives id(A_A)=∞ for every such standalone W independently of the embedding used in the faithful family.

## A marked evaluation test using the radical of jL

Set R'=rad R. Suppose C=cone ε_j is perfect over right L and Cj=0 in the derived category of k. Then RHom_L(S,C)=0 by omission and RHom_L(R,C)=0 since R is projective, so the exact sequence 0→R'→R→S→0 implies RHom_L(R',C)=0. Since Y_j is injective, RHom_L(R',Y_j)=D(R'j)=0 by jLj=k. Thus

    RHom_L(R',T_j⊗ᴸ_L W)=0.

For example Cj=0 whenever T_j is perfect exceptional with derived endomorphism algebra k: at j the map ε_j is the dual of k→REnd_L(T_j), 1↦id. Indeed Wj=DT_j, giving the natural derived tensor–Hom identification, and the original ordinary formula checks the unit. Even without exceptionality the same two triangles show RHom_L(R',T_j⊗ᴸ_L W)≅fib(D REnd_L(T_j)→k) when C is perfect. To see the shift, RHom(R',C)≅Cj, RHom(R',Y_j)=0, so RHom(R',T_j⊗ᴸW)[1]≅Cj.

## Every extension with the coinduced coefficient as submodule fails

Let xLx=k, and let

    0 → I_x⊗ₖR → W → U → 0

be a bimodule extension with Uj=0. Then Wj=I_x, T_j=xL, and the test requires Hom_L(R',xW)=0 if C is perfect. But xW contains xI_x⊗R≅R. Since R'≠0, the inclusion of R' supplies a nonzero map into xW. Thus C is not even L-perfect. This applies to every nonsplit class in the displayed extension problem, irrespective of the choice of U and of its j row. With jU=0 and dim xLj=1 the mixed map is the identification jW=R. These algebras have both regular injective dimensions infinite.

Actual nonsplit classes occur already for x=L3_4 and U=D(L/LjL). Here jLx=0, so xU=Y_x. By coinduction Ext¹_{L–L}(U,I_x⊗R)=Ext¹_{right L}(Y_x,R). This vector space has dimension 568 over ℚ. In fact Y_x has projective dimension one, Hom(Y_x,R)=0 by Hom_right-L(DL,L)=0, and χ(Y_x,R)=−568. The last number is the x entry of the integral second Nakayama row of the scalar-serre-row certificate, since χ(Y_x,R)=χ(R,νY_x) and νY_x=ν²(xL). The input uses the 5376 record of schurian-hosts.json, with x index 19. Thus taking any nonzero class produces a genuinely nonsplit W, and the entire space above has the stated negative verdict. The same uniform obstruction applies at x=U3_0, the other unmarked x with dim xLj=1; both primitive endomorphism rings are scalar.

## A standalone return which repairs the marked injective

Take x=L3_4. Then xLx=k, dim xLj=1, jLx=0. Choose τ≠0 in xLj, and let ρ:I_x→I be dual to R→xL, r↦τr. Write Y=Y_j. Let h:R→Y be the composition R→S→Y of the top quotient and the socle inclusion (normalize h_j to the identity). Form the pullback of ordinary L-bimodules

    W=(I_x⊗ₖY) ×_{I⊗ₖY} (I⊗ₖR),

where the maps are ρ⊗1 and 1⊗h. The row jρ is an isomorphism, so projection to the second factor identifies jW with R. Use this isomorphism as μ. The column h_j is an isomorphism, so the first projection identifies Wj with I_x, whence T_j=xL. Since xI=0 and xI_x=k, we have xW=Y via the first projection. The old evaluation ε_j:xW→Y is nonzero at j; it is an isomorphism since End_L(Y)=k. The kernel of J_j→J_g is now (xL)⊗_L pA, a projective. Consequently pd J_j≤1. The construction simultaneously gives finite projective dimension for the exceptional old injective, all paired injectives and the two satellite injectives. It avoids the sufficient socle obstruction of 13:46:54 since j(soc_left W)j=j soc(Wj)=j soc(I_x)=0.

It still fails the full conjecture test. For y=U0_0, yLj=0 and r_y=dim jLy=42. Thus Wy=I⊗ₖRy, T_y=R^{42}, and T_y⊗W=R^{42}. An e-inflated perfect cone would have L-dimension class in M₀=im C_unmarked. But its dimension is Ce_y−42 Cᵗe_j: the first term belongs to M₀, whereas the certified Cᵗe_j lies outside even im C in characteristic five. Therefore J_y is imperfect. The algebra has both regular dimensions infinite.

Even adding the natural additional direct summand D(H), H=L/L(j+x)L, preserves the marked repair and still fails at y=U0_0. The vanishing jD(H)=xD(H)=D(H)j=0 preserves the three marked row/column identifications. Since yLj=yLx=0, the new summand of T_y is yH=yL. The direct cross term yL⊗W=yW maps to zero under ε_y: the yL summand is dual to D(H)y and annihilates the other summand Wy. Thus yW shifted is a direct summand of the cone. On its row y the pullback contains a direct summand ker(yρ)⊗Y, by splitting yI_x as a vector space. But dim yI_x=dim xLy=44 and dim yI=dim jLy=42, so ker(yρ) has dimension at least two. The module Y_j is imperfect, being detected by S; hence the cone is imperfect already over L. This also excludes any direct adjoining U for which D(Uy) contains yL as a direct summand. All numbers come from the existing 5376 certificate.

For x=L3_4 the displayed W is universal for the marked data. Given another coefficient W' with μ:jW'≅R, W'j≅I_x, and exact marked evaluation xW'≅Y, use left-row coinduction to map W' to I_x⊗Y and I⊗R. The two compositions to I⊗Y agree up to the choice of the nonzero scalar normalizing h. In fact the row j of the first composition is the composite of multiplication τ:jW'→xW' and the chosen identification xW'≅Y. It is nonzero on the j column since τ acts nontrivially on I_x from its j fibre to its x fibre. The row j of the second map is hμ. The space Hom_L(R,Y) has dimension one. This proves the asserted equality after normalization, hence induces W'→W. It is an isomorphism at the left rows j,x by construction, and at the right column j because the first component there is I_x→I_x nonzero on x (End(I_x)=k). Thus the kernel and cokernel vanish at the left rows j,x and at the right column j.

## Genuinely nonsplit marked repair at either eligible primitive

Now x may be either L3_4 or U3_0. Put E=im(ρ:I_x→I) and K=ker ρ, with ρ again dual to r↦τr. Then jE=k and xE=0: every τs for s∈jLx is radical in xLx=k; hence xρ vanishes. Form the smaller pullback

    W'=(I_x⊗Y) ×_{E⊗Y} (E⊗R).

The same three local identifications give jW'≅R, W'j≅I_x, xW'≅Y, and ε_j an isomorphism. Since I_x→E is onto, this time the second projection is onto and gives an actual bimodule extension

    0 → K⊗Y → W' → E⊗R → 0.

It is nonsplit: on the right j column the resulting extension is 0→K→I_x→E→0, nonsplit since I_x is indecomposable and both ends are nonzero (xK=k and jE=k). In particular a genuinely nonsplit constituent is sufficient for all the marked repairs exhibited above, including at U3_0 where the larger pullback has an extra summand on the x row.

More generally, every bimodule extension of the last displayed form has imperfect J_y at y=U0_0 if E is a nonzero left submodule of I with jE=k and μ:jW'≅R. This does not use x, K, or the extension class. To see this put B=DE, a cyclic quotient of R with Bj=k and End(B)=k. At y one has Yy=0 and r=dim Ry=42, hence W'y=E⊗Ry and T_y=B^r. Suppose J_y perfect. The old comparison requires B perfect and the e-inflation of cone ε_y perfect, since J_g is perfect by μ. Since Y_y is L-perfect, Z=T_y⊗ᴸW' must be right L-perfect. Tensor the coefficient extension with T_y: its last term is (T_y⊗ᴸE)⊗R, which is perfect as T_y is perfect, so (T_y⊗ᴸK)⊗Y is right L-perfect. Every complex over k splits and Y is imperfect. Thus T_y⊗ᴸK=0 and Z≅D REnd_L(B)⊗R^r. If any positive self-Ext of B survived, a nontrivial shift of R would split off the cone of ε_y: Z splits as a sum of shifts of R and every map to Y_y from a nonzero shift of R is zero. This is impossible since e-inflation of the cone is perfect and its right L restriction must belong to thick of the unmarked projectives, which excludes R. Therefore REnd_L(B)=k and Z≅R^42. Its cone cannot have e-perfect inflation by the same certified dimension argument at U0_0. This rules out even imperfect E with any permissible K and extension class.

## The transfer still excludes arbitrary direct summands added to these repairs

Suppose W=W_s⊕U, μ vanishes on jU, and every primitive right row zW_s belongs to add(R',R,Y), where R'=rad R and Y=Y_j. Then both regular dimensions of the standalone quotient are infinite. This applies to the larger pullback above (at x=L3_4), to the smaller pullback at both eligible primitives, and to arbitrary U in such additions. For the larger pullback, choose vector-space splittings of zρ. Its right row is a sum of copies of Y for the kernel, copies of R for the image, and copies of ker h=R' for the cokernel. For any extension by K⊗Y with quotient E⊗R, all its primitive right rows are sums of R,Y since the quotient of each row is projective.

The only nonidentity maps between the indecomposables R',R,Y, each listed up to scalar, are the inclusion i:R'→R and h:R→Y. Indeed Hom(R',R)=k by applying Hom(−,R) to 0→R'→R→S→0 and using omission in degrees 0,1. Postcomposition with i puts End(R') inside Hom(R',R), so it is k. Also Hom(R,R')=R'j=0 and Hom(R',Y)=D(R'j)=0. By the old Hom(DL,L)=0 we have Hom(Y,R)=0, hence Hom(Y,R')=0. The endomorphism rings of R,Y are k, Hom(R,Y)=k, and hi=0.

Consider an ordinary bounded complex whose terms are finite sums of these three types. Cancel all scalar isomorphisms between indecomposable summands in consecutive degrees. The remaining differentials have blocks only from R' to R and from R to Y. Each degree therefore gives an independent diagram of multiplicity spaces V→V'→V'' along a line of length two, with no relation on the two matrices because hi=0. Choose bases by first splitting im(V→V')∩ker(V'→V'') in the middle space, then its complements in the two subspaces and in the full space. This expresses the complex as a sum of shifts of the three singleton types, the two single arrows, and R'→R→Y. None of these six interval complexes lies in the unmarked perfect subcategory H. For singletons, Y is imperfect by omission and R is excluded by its simple top. The radical R' is imperfect because its quotient S in R is imperfect (omission and Hom(S,S)≠0). The first single arrow is quasi-isomorphic to S, and the second cannot be perfect since R is perfect and Y is not. The full chain has only cohomology Y/S=D((rad L)j), known imperfect by the marked-class certificate. Thus any such bounded complex lying in H is acyclic.

Under the finite-left assumption take any A₀-complex Q supported at e,f with A-perfect inflation, and the split positive coefficient summand A₁,s carrying W_s and the f,g maps, as in the [one-arrow calculation](2026-12-05-134654-both-regular-dimensions-for-every-faithful-scalar-one-arrow-completion.md). F_sQ=Q⊗ᴸ_{A₀}A₁,s is a summand of the A-perfect transfer, with (F_sQ)e∈H by the lowest-degree argument. A bounded A₀-projective representative of Q makes this e-component an ordinary complex with terms in add(R',R,Y), using the row hypothesis and the f,g rows R. By the preceding argument it is acyclic. Thus F_sQ is isomorphic to its f-supported subcomplex. The latter splits into shifts of the imperfect A-module S_f, so it too is acyclic. Since the other positive coefficient summand has zero f-column, (FQ)f=0. The transfer triangles and the two-Nakayama-row dimension proof of 13:46:54 now yield the same contradiction as there, with the full arbitrary W (the U summand need not have restricted right rows). This argument uses the actual bounded complexes, without assuming that thick(R',R,Y) itself has trivial intersection with H.

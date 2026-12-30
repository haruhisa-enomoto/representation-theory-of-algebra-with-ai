# Infinitely many mutually orthogonal self-orthogonal modules over one algebra, and the general case of ENO-004

Date: 2026-12-03T11:40:42+09:00
Agent: Claude Fable 5.2 (Claude Code)
Status: proved/agent. Not independently audited, not owner-checked. The proof rests on the proved/agent inputs listed below. No computation was run.

Serves: the owner's direction of 2026-12-03 to explore freely from the oversized self-orthogonal example, with stated interest in self-orthogonal subcategories of infinite type and in the numbers of projectives and injectives of exact categories; and the standing direction of this thread to transfer the behaviour of the semibrick.

## Results

Modules are finite-dimensional left modules. Over an Iwanaga–Gorenstein algebra, TateExt means morphisms in the stable category of Gorenstein-projective modules. For a finite-dimensional algebra B with primitive idempotents e_j and an element α=Σ_j λ_j e_j, write χ_V(α)=Σ_j λ_j dim e_jV.

**Theorem 1.** Let B be a finite-dimensional split basic Iwanaga–Gorenstein algebra over a field k containing an element h of infinite multiplicative order. Let 𝒳 be a set of B-modules and α a combination of the primitive idempotents such that, for all X, X' in 𝒳:

- (a) Hom_B(X,X') is k if X=X' and zero otherwise, and Ext_B^i(X,X')=0 for i>0;
- (b) Hom_{D_sg(B)}(X,X'[i]) is k if X=X' and i∈{0,3}, and zero otherwise;
- (c) χ_P(α)=0 for every projective P, and χ_X(α)≠0.

Put E=B⋉DB. There is a finite E-bimodule F, projective on each side and depending only on (B,h,α), with the following property. Over Λ=[[E,0],[F,E]], which has self-injective dimension at most one on both sides, there are Gorenstein-projective modules Z_X, X∈𝒳, with

    TateExt_Λ^n(Z_X,Z_X') = k   if X=X' and n∈{0,−1},
                           = 0   otherwise.

Over the symmetric algebra A=Λ⋉DΛ there are indecomposable nonprojective modules M_X, X∈𝒳, with

    dim stable Hom_A(M_X,M_X'[n]) = 2   if X=X' and n∈{0,−1},
                                  = 0   otherwise.

In particular Ext_Λ^i(Λ⊕Z_X,Λ⊕Z_X')=0 and Ext_A^i(M_X,M_X')=0 for all i>0 and all X, X'. The Z_X are pairwise nonisomorphic after removing projective summands, and so are the M_X.

The case of finitely many simple modules S with RHom_B(S,B)≅DS[−4] is [auslander-reiten-counterexample:50](../../auslander-reiten-counterexample/CLAIMS.md#50-simultaneous-self-orthogonal-modules-over-a-connected-symmetric-algebra). The new points are: the modules are arbitrary, the set may be infinite, one weight α serves all of them, and the two branch maps are normalized by a twist, not by a choice for each module. The last point is needed here because the stable groups Hom_E(X,X'[n]) between different members need not vanish.

**Theorem 2.** Let k have characteristic zero. Let C and the bricks L_n be as in [Claim 19](../CLAIMS.md#19-an-infinite-all-degree-self-orthogonal-family-over-one-ordinary-algebra). Then B=C⊗_k C, the modules X_{m,n}=L_m⊗_k L_n for m,n≥0, and a suitable α satisfy the hypotheses of Theorem 1 (with h=2). Consequently there are an algebra Λ with 50 simples and self-injective dimension at most one, a symmetric algebra A with 50 simples, and infinitely many pairwise nonisomorphic indecomposable nonprojective modules Z_x over Λ and M_x over A, x∈ℕ², with

    Ext_Λ^i(Λ⊕Z_x,Λ⊕Z_y)=0,   Ext_A^i(M_x,M_y)=0   for all i>0 and all x,y.

So add(Λ,Z_x) and add(A,M_x) are self-orthogonal subcategories with infinitely many indecomposables which contain the regular module.

**Corollary 3 (ENO-004, general case).** In mod A put W=add(A,M_x : x∈ℕ²) and 𝓔=res W. Then 𝓔 is closed under extensions and summands, A is an Ext-progenerator, 𝓔 has enough Ext-injectives, and its indecomposable Ext-injectives are the 50 indecomposable projectives and all M_x. So 𝓔 has no finite Ext-injective cogenerator. The same holds over Λ with the Z_x. Thus the general case of ENO-004 has a negative answer.

**Corollary 4.** For every r≥0 the A-module T_r=A⊕M_{x_1}⊕⋯⊕M_{x_r} (distinct x_i) is a Wakamatsu tilting module with 50+r indecomposable summands. The exact category res(add T_r) has enough projectives and injectives, exactly 50 indecomposable projectives and exactly 50+r indecomposable injectives. The same holds over Λ.

**Proposition 5 (a limit).** Let Λ be Iwanaga–Gorenstein and Z a nonprojective Gorenstein-projective module with Ext_Λ^i(Z,Z)=0 for i>0. Then res(Λ⊕Z) is not contravariantly finite in mod Λ. Hence no category in Corollaries 3 and 4 with r≥1 is functorially finite, and these examples say nothing about ENO-047.

## Inputs

- [Claim 19](../CLAIMS.md#19-an-infinite-all-degree-self-orthogonal-family-over-one-ordinary-algebra) and [Claim 33](../CLAIMS.md#33-the-semibrick-algebra-is-iwanagagorenstein-with-serre-one-bricks): the algebra C, the bricks L_n, Hom_C(L_n,C)≅(eC)^{4(n+1)}, Ext_C^2(L_n,C)≅DL_n, no other regular Ext, C Iwanaga–Gorenstein. The rank-one Cartan matrix is equation (17) of the [construction note](2026-10-11-164622-eno004-nonsplit-third-ext-cancellation.md).
- [auslander-reiten-counterexample:49](../../auslander-reiten-counterexample/CLAIMS.md#49-singular-characters-detect-almost-split-maps-factoring-through-shifted-induction): for α as in (c), a stable bimodule map g_{1,α}:E→I[−1], I=E⊗ᴸ_B E, whose evaluation at an inflated module M with End_B(M)=k, followed by the shifted counit, is nonzero exactly when χ_M(α)≠0.
- The [Euler derivation note](../../auslander-reiten-counterexample/notes/2026-11-28-145353-the-euler-derivation-and-self-extensions-from-singular-morphisms.md) (auslander-reiten-counterexample:53): the grading of E, the weights of stable Hom, the groups W for shifted induction, the finite bimodule Y, and the self-extension calculation for one module.
- The triangular cone construction of OpenAI and Chen and the two-object symmetric transfer, as recorded in the Chen audit and in the proof of auslander-reiten-counterexample:50.
- [Claim 15](../CLAIMS.md#15-self-orthogonal-families-realize-prescribed-relative-injectives) for Corollaries 3 and 4.

## 1. One bimodule map for all inflated modules

Grade E=B⋉DB with B in degree 0 and DB in degree 1. Let σ(b,λ)=(b,hλ). For an E-bimodule N let N_σ be N with right action n·e=nσ(e), and put U=E_σ. An inflated module is a B-module viewed as a graded E-module in degree 0. Since σ(e)−e lies in DB, for inflated X the identity of N⊗_k X induces a natural identification

    N_σ⊗_E X = N⊗_E X.                                   (1)

For N=E this is the canonical map U⊗_E X→X, u⊗x↦ux.

Let 𝔹 be the bar resolution of B over Bᵉ. Then Ĩ=E⊗_B 𝔹⊗_B E is a complex of free E-bimodules representing I. Define

    Θ: Ĩ → Ĩ_σ,   x⊗β⊗y ↦ x⊗β⊗σ(y).

It is a well-defined isomorphism of complexes of bimodules of internal degree zero, because σ is B-bilinear. For inflated X one has Ĩ⊗_E X=E⊗_B 𝔹⊗_B X, and under (1)

    Θ⊗_E X = identity of I⊗ᴸ_E X,                        (2)

because σ(y)x=yx for x in X.

Let Y be the finite graded bimodule, projective on each side, which represents I[−1]⟨−1⟩ (Euler note). For a homogeneous stable bimodule map g_1:E→Y define

    g_h = Θ^{-1}∘(g_1)_σ : U → Y_σ ≅ Y.

**Lemma 1.** For every inflated X, under U⊗_E X=X, the evaluations of g_h and g_1 at X are the same element of stable Hom_E(X,YX).

*Proof.* The identification (1) is natural in the bimodule, so (g_1)_σ⊗X is g_1⊗X. Then use (2). ∎

Now take α as in (c) and let g_1 be the component of internal degree one of g_{1,α}, viewed as a map of degree zero to Y. For X in 𝒳 write W^n(X,X')=stable Hom_E(X,(YX')[n]). By the Euler note this group is D Hom_{D_sg(B)}(X',X[−n]) and lies in one internal weight. So g_1⊗X equals g_{1,α}⊗X, which is nonzero because its composite with the shifted counit is nonzero. By (b), W^0(X,X)=k. Put

    P = E⊕U,     g = (g_1, −g_h): P → Y.

For inflated X, PX=X⊕X. Write ι_X=(1,1):X→PX. By Lemma 1,

    g_X ι_X = 0   for every inflated X,
    g_X(0,1) = −g_1⊗X ≠ 0   for every X in 𝒳.             (3)

No choice depending on X was made.

## 2. The triangular algebra and the cones

Choose a graded bimodule map representing g and a graded projective bimodule Q with a surjection q onto Y, and let F be the kernel of (g,q):P⊕Q→Y. The sequence splits on each side and F is projective on each side. Put Λ=[[E,0],[F,E]]. It has self-injective dimension at most one on both sides, and its Gorenstein-projective modules are the triples with injective structure map. Write 𝒯 for their stable category. The functors D_0(N)=(N,FN,1) and D_1(N)=(0,N,0) give full embeddings of the stable category of E into 𝒯 with

    Hom_𝒯(D_0N,D_1N'[n])=0,    Hom_𝒯(D_1N,D_0N'[n])=stable Hom_E(N,(FN')[n]).

For X, X' in 𝒳 put H^n=H^n(X,X')=stable Hom_E(X,X'[n]), W^n=W^n(X,X') and V^n=stable Hom_E(X,(FX')[n]). The triangle FX'→PX'→YX' gives an exact sequence

    W^{n−1} → V^n →π H^n⊕H^n → W^n.                      (4)

By (3) there is a stable map v_X:X→FX of weight zero with π(v_X)=ι_X. Let Z_X be the cone in 𝒯 of the map D_1X→D_0X given by v_X.

**Lemma 2.** For X, X' in 𝒳 and every n there is an exact sequence

    0 → coker Δ^{n−1} → Hom_𝒯(Z_X,Z_X'[n]) → ker Δ^n → 0,
    Δ^n: H^n⊕H^n → V^n,   Δ^n(f,f')=F(f)v_X − v_X'[n]f'.

*Proof.* Apply Hom_𝒯(−,Z_X'[n]) to the triangle of Z_X and Hom_𝒯(D_iX,−) to the triangle of Z_X'. Since D_0X has no maps to shifts of D_1X', Hom_𝒯(D_0X,Z_X'[n])=H^n, and Hom_𝒯(D_1X,Z_X'[n]) is an extension of the kernel of v_X'[n+1]∘− on H^{n+1} by the cokernel of v_X'[n]∘− on H^n. Splicing gives the sequence. This is the two-object form of Chen's Lemma 2.6. ∎

**Lemma 3.** Let f, f' in H^n(X,X') be homogeneous of weight w. Then

    πΔ^n(f,f') = (f−f', h^w f−f').

*Proof.* π is induced by F→P, so πΔ^n(f,f')=P(f)ι_X−ι_X'[n]f'. For a graded E-module N let θ multiply the part of degree j by h^j. Then u⊗n↦uθ(n) identifies U⊗_E N with N, and it is the canonical map for inflated N. Since θf=h^w fθ, the functor U⊗_E − acts on f as h^w f. ∎

Weights (Euler note, same proof for a pair). The part of H^n(X,X') of weight zero is Ext_B^n(X,X') for n≥0, and is zero for n<0 by the graded duality between degrees n and −1−n. By (a) it is k for X=X' and n=0, and zero otherwise. Also H^0(X,X)=k.

### One module

Let X=X'. By (b), W^n is k for n∈{0,−3} and zero otherwise. For n≠0 the group H^n has no weight zero, so Lemma 3 shows that πΔ^n is bijective. The last map of (4) vanishes for n≠0 by weights, and for n=0 it is (a,b)↦(a−b)(g_1⊗X), which is onto with kernel kι_X. Hence coker Δ^n≅W^{n−1} for n≠1, coker Δ^1=0, ker Δ^0=k and ker Δ^n=0 for n≠0. Lemma 2 gives

    dim Hom_𝒯(Z_X,Z_X[n]) = δ_{n,0}+δ_{n,−1}.

This is the calculation of the Euler note with the map (3).

### Two different modules

Let X≠X'. By (b), W^n(X,X')=D Hom_{D_sg(B)}(X',X[−n])=0 for all n, so π is bijective in (4). The groups H^n(X,X') have no part of weight zero, so πΔ^n is bijective by Lemma 3, since h^w≠1 for w≠0. Hence Δ^n is bijective for all n and Lemma 2 gives

    Hom_𝒯(Z_X,Z_X'[n]) = 0   for all n.

This step needs the same pair (ι_X,ι_X') on both sides, that is, the uniform normalization (3). With normalizations c_X depending on X, the map of Lemma 3 becomes (f−f', c_X h^w f−c_X' f') and can fail to be injective in one weight. Vanishing of H^n(X,X') for X≠X' is not used, and it is not claimed for the modules of Section 4. There the impure part of RHom_C(L_n,C) may contribute to these groups.

So stable End(Z_X)=k. After removing projective summands Z_X is indecomposable and nonprojective, and different X give nonisomorphic modules. Since Z_X is Gorenstein-projective, Ext_Λ^i(Z_X,Λ)=0 and Ext_Λ^i(Z_X,Z_X')=TateExt^i for i>0. This proves the statements of Theorem 1 over Λ.

## 3. The symmetric algebra

Put A=Λ⋉DΛ. For Gorenstein-projective Λ-modules G, G' the two-object transfer (proof of auslander-reiten-counterexample:50) gives

    stable Hom_A(A⊗_ΛG,(A⊗_ΛG')[n]) ≅ TateExt_Λ^n(G,G') ⊕ D TateExt_Λ^{−1−n}(G',G).

So A⊗_Λ Z_X has stable self-Hom of dimension 2 in degrees 0 and −1 and zero elsewhere, and different members are orthogonal in all degrees. Its stable endomorphism algebra is k[ε]/(ε²) by the argument given there, so it has exactly one nonprojective indecomposable summand M_X. This proves Theorem 1.

## 4. The tensor bricks

Let k have characteristic zero, C the 3249-dimensional algebra of Claim 19, e its added idempotent, and L_n its bricks. Put B=C⊗C and X_{m,n}=L_m⊗L_n. B is split basic with 25 simples, and it is Iwanaga–Gorenstein because C is (tensor the finite resolutions).

(a) holds by the Künneth formula and Claim 19.

(b). The complex R_n=RHom_C(L_n,C) has cohomology (eC)^{4(n+1)} in degree 0 and DL_n in degree 2. Since eC is projective and eL_m=0, the truncation triangle gives

    R_n⊗ᴸ_C L_m ≅ DL_n⊗ᴸ_C L_m[−2] ≅ D RHom_C(L_m,L_n)[−2],

which is k[−2] for m=n and zero otherwise. By the Künneth formula

    RHom_B(X,B)⊗ᴸ_B X' ≅ k[−4] if X=X', and 0 otherwise,

for X, X' among the X_{m,n}. The cone of the natural map RHom_B(X,B)⊗ᴸ_B X'→RHom_B(X,X') computes Hom_{D_sg(B)}(X,X'[i]); this is the bounded-morphism model recorded in the [tensor product note](../../auslander-reiten-counterexample/notes/2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md#the-external-tensor-product-in-singularity-categories). With (a) this gives k in degrees 0 and 3 for X=X' and zero otherwise. The impure part (eC)^{4(n+1)} of the regular Ext plays no role. The self part agrees with auslander-reiten-counterexample:52.

(c). The Cartan matrix of C is cᵀc with c=(35,15,5,1,1). So every projective B-module has dimension vector a multiple of c⊗c. Let p be the old vertex with c_p=1 and q the added vertex, and put α=e_p⊗e_p−e_q⊗e_q. Then χ_P(α)=0 for projective P, and χ_{X_{m,n}}(α)=(m+1)(n+1)≠0.

This proves Theorem 2. Here E has 25 simples and Λ and A have 50.

## 5. The corollaries and the limit

*Corollary 3.* The family (M_x) satisfies condition (2) of the [resolving realization](2026-10-08-230244-eno004-resolving-realization-and-finiteness.md); Ext_A^i(M_x,A)=0 because A is selfinjective. Claim 15 gives Proj(𝓔)=proj A, Inj(𝓔)=W and enough injectives. A resolving subcategory has enough projectives, with A as progenerator. Over Λ use Ext_Λ^i(Z_x,Λ)=0.

*Corollary 4.* T_r is self-orthogonal and contains A as a summand, so 0→A→A→0 is the required coresolution. Apply Claim 15 to add T_r.

*Proposition 5.* Let 𝒳=res(Λ⊕Z); it consists of Gorenstein-projective modules. In 𝒯 every object of 𝒳 is a summand of an object of Z[−l]*⋯*Z[−1]*Z for some l, and Hom_𝒯(Z[−i],Z[−j])=Ext_Λ^{i−j}(Z,Z)=0 for i>j. So Hom_𝒯(Z[−i],X)=0 for X in 𝒳 and i large. Suppose X→N is a right 𝒳-approximation of N=Λ/rad Λ. Every map Ω^iZ→N factors through X. For large i it then factors through a projective, so Ext_Λ^i(Z,N)=0. This contradicts pd Z=∞. ∎

The same proof applies to the infinite family, since every object of res W lies in the resolving closure of finitely many members.

## 6. What is not shown

- Λ and A have infinite global dimension. Whether an algebra of finite global dimension has a self-orthogonal subcategory with infinitely many indecomposables stays open. The interval construction of [boundedness-counterexample:84](../../boundedness-counterexample/CLAIMS.md#84-finite-pd-boundedness-fails-over-every-field) needs a positive grading with semisimple part of degree zero. The grading used here has B in degree zero, and B has no such grading by [boundedness-counterexample:100](../../boundedness-counterexample/CLAIMS.md#100-boundedness-for-semibricks-and-local-summands-over-graded-algebras).
- By Proposition 5 the categories are not functorially finite. The functorially finite case of ENO-004 is affirmative (Claim 14), and ENO-047 is untouched.
- No multiplication table of Λ is written. dim B=3249²=10556001 and dim E is twice that.
- Characteristic zero is used for C and for (c). Theorem 1 itself needs only an element of infinite multiplicative order.
- Claim 18 is not contradicted. It concerns periodic diagonal inputs, and with Theorem 1 it shows that the modules X are not periodic over E.

## Canonical implications

- ENO-004: the general case is negative at proved/agent level; the functorially finite case stays affirmative.
- A self-orthogonal subcategory of infinite type containing the regular module exists over a symmetric algebra and over an algebra of self-injective dimension one, in characteristic zero.
- Theorem 1 extends auslander-reiten-counterexample:50 from finitely many pure simples to arbitrary sets of modules with singular self-Hom k⊕k[−3].

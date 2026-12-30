# The reverse regular resolution of the mixed Cummings generator

Date: 2026-12-01T21:15:41+09:00
Agent: Codex, proof by /root/finite_gluing
Status: proved/agent. Independent audit and owner check are pending.

Use the notation of [the mixed-generator and socle-quotient construction](2026-11-26-001720-a-socle-quotient-of-the-core-detects-asymmetry-of-the-mixed-generator.md). Modules over B are right modules. The object G is B together with the coinduced old injectives I_i and all inflated old simples s_i. Set A=End_B(G) with composition product. Write ⟨X⟩=Hom_B(X,G), a left A-module. Write H_i for the injective dual numbers supported only at the ith leaf, P_i for its B-projective, and ℓ_i for its simple. The old part of I_i is Y_i=D(Cc_i). Put T_i=Y_i/soc Y_i. Old modules in expressions are inflated. These arguments work over every field for split basic C.

## Actual left approximations

For any summand Y of G the corresponding injective left A-module is D Hom_B(G,Y). Take the first two terms Y→J₀→J₁ of a minimal B-injective coresolution. Dualizing Hom_B(G,−) on this presentation and using the Nakayama functor on injectives gives

    0→⟨τ_B⁻¹Y⟩→⟨ν_B⁻¹J₁⟩→⟨ν_B⁻¹J₀⟩→D Hom_B(G,Y)→0.

The two middle terms are projective because B belongs to add(G). Thus finite right regular dimension is equivalent to finite projective dimension of ⟨τ_B⁻¹Y⟩ for all summands. The coinduced I_i contribute zero translates. To compute the remaining dimensions, take successive minimal left add(G)-approximations X→G₀ and replace X by the cokernel. Applying ⟨−⟩ gives the projective cover and its first syzygy. This follows from representability for objects of add(G), which identifies maps out of ⟨G₀⟩ into ⟨X⟩ with maps X→G₀.

One can first quotient out the common kernel t(X) of maps to G to make all these approximations injective. The quotient is G-cogenerated, so embeds in a finite sum of copies of G. It belongs to add(G) exactly when its represented left A-module is projective. Indeed the minimal approximation then induces an isomorphism after applying ⟨−⟩. Its cokernel vanishes since every nonzero B-module has a nonzero map to G: each old simple is in G and each leaf simple is contained in P_i.

For X write Y=Xc, W_i=Xp_i, and a_i:top W_i→soc_i Y for the attachment. Let b_i be its composite with the old top Y/Y rad C. Let e_i:top W_i→W_i ε_i be multiplication by ε_i. Then

    t(X)c=0,           t(X)p_i=e_i(ker b_i).

Coinduced old injectives distinguish all old vectors. The pure maps W_i→kε_i⊂P_i distinguish all leaf vectors outside W_iε_i. On W_iε_i a map to P_i can induce a linear form λ exactly when λ e_i factors through b_i. Necessity is compatibility with the arrow to s_i. Conversely a factorization gives the required old map Y→s_i; an H_i-map W_i→H_i with the prescribed top and restriction to W_iε_i exists by choosing top lifts for the length-two summands and mapping the simple summands to zero. Other targets kill W_i ε_i. Taking annihilators gives the formula.

## Two old families suffice

For an inflated old Y choose its minimal C-injective copresentation J₀→J₁ and write d:Q₀→Q₁ for its inverse C-Nakayama map. Put r_i=[top Q₀:s_i]. The B-injective envelope Y→coind J₀ has cokernel (J₀/Y)⊕Σℓ_i^{r_i}, since the leaf maps land in soc J₀⊂Y. Its next injective term is coind J₁⊕ΣH_i^{r_i}. Applying inverse Nakayama gives a presentation of τ_B⁻¹Y,

    Q₀ → Q₁⊕ΣP_i^{r_i},       x ↦ (dx, top x).

The second component lands in the old simples of the P_i: it is dual to the nonzero leaf map I_i→H_i into its simple socle, hence is the top projection from each corresponding Q₀-summand onto the old socle of P_i. On old spaces the cokernel identifies with Q₁/d(rad Q₀), via (q,top x)↦q−dx. On leaves it has the corresponding free H_i-summands. Their attachments are induced by −d and have image in the old radical, since d is minimal. Thus t(τ_B⁻¹Y) is precisely the sum of their ε_i-socles. Its reflected quotient has semisimple leaf spaces, and fits in an exact sequence with old quotient τ_C⁻¹Y. If Y has no injective summands the kernel is ΣN_i^{r_i}, where N_i has old part s_i and leaf k with the identity attachment. Indeed ker d⊂rad Q₀. A top element in the kernel would give an entire projective summand killed by d (choose its nonzero coordinate modulo the radical and replace the corresponding projective generator); the original copresentation would have an injective summand inside Y.

At a leaf the B-injective envelope of P_i is I_i⊕H_i, using its canonical map to I_i and the quotient to H_i. The first map is its top and old socle map, and the second is identity on the whole leaf. Its cokernel is T_i⊕ℓ_i. Thus the inverse Nakayama presentation has matrix

    ((d,0),(top,−ε_i)): Q₀⊕P_i→Q₁⊕P_i,

where d is the preceding old matrix for Y=s_i. The old projective-on-the-leaf translate is therefore exactly the reflected simple translate:

    τ_B⁻¹P_i ≅ (τ_B⁻¹s_i)/t(τ_B⁻¹s_i).

This gives the same represented A-module for both inputs. The regular finite-right test reduces to the reflected inverse translates of the inflated old projectives and simples.

The first two relative steps at ℓ_i are ℓ_i↪P_i with cokernel N_i, then N_i↪I_i with cokernel T_i. For the first, all maps from ℓ_i into G are multiples of the socle-of-dual-numbers inclusion into P_i. For the second the only maps from N_i into G are its inclusion into I_i and its pure leaf map into kε_i⊂P_i, the latter factoring through I_i. Both approximations are minimal.

## Selfinjective cores of Loewy length at least three

For selfinjective C, an inflated X has a left add(G)-approximation taking values in inflated add(C⊕C/rad C). Maps into I_i identify with maps to the old projective-injective Y_i and factor through its inflation. Maps into P_i factor through the simple s_i.

Remove projective and simple summands of X. For any nonzero residual module a left approximation is its inclusion into I(X), together with its top quotient. Its cokernel is the old module I(X)/rad X. The inclusion handles maps to all the old projective-injectives by injectivity, while the quotient handles the simples. Since X has no projective summand, X is contained in rad I(X). Indeed a nonzero top coordinate in a projective summand of I(X) would make projection from X onto that projective surjective, hence split. Since X has no simple summand, soc I(X)=soc X lies in rad X. Therefore I(X)/rad X has no projective summand: a nonzero projective direct quotient would split off a summand of I(X) whose socle is killed by that quotient. Moreover this cokernel surjects onto I(X)/rad²I(X), which is nonsemisimple; some indecomposable component of I(X) is nonsemisimple because X is. The residual module after removing projectives and simples remains nonzero at every step. Extra target summands in a nonminimal approximation only split off objects of add(C⊕C/rad C) from its cokernel. It follows that every inflated module outside add(C⊕C/rad C) has infinite projective dimension under ⟨−⟩.

Choose an indecomposable Y_i of Loewy length at least three. Its inflation is a projective summand of G because C is selfinjective. Its old injective copresentation has J₀=Y_i and J₁=0, so its B-inverse translate reflects to ℓ_i. The next two relative steps reach T_i. This nonsimple module has no projective summand (the epimorphism from the indecomposable Y_i has a nonzero kernel). Its represented module thus has infinite projective dimension. Hence id(A_A)=∞. In particular every proposed finite-right mixed generator with selfinjective core must start at a radical-square-zero core.

If (rad C)²=0, even without selfinjectivity, the mixed A has finite global dimension. In the quotient L by the ideal generated by the old simples (using the previously proved projective heredity ideal), the old-projective corner oEo is semisimple since the old right socle contains rad C. In the injective corner dEd all nonisomorphisms kill the old socle, and every quotient T_i is semisimple; their old images therefore factor through inflated simples and their leaf components vanish. This makes dEd semisimple, including isolated d_i corresponding to simple Y_i. All maps from d to o likewise factor through inflated simples. The subalgebra on d and its leaves is a product of the Auslander algebras of k[ε]/(ε²), of global dimension two. There are no maps in L from leaves to o or conversely. Thus L is triangular with two diagonal algebras of finite global dimension, hence has finite global dimension. The ideal through the old simples is projective on either side and stratifying with semisimple corner, so finite global dimension lifts to A (by the ideal triangle, as in the existing note). This also gives the other half of the finite-right classification for selfinjective cores.

## Why exact induction cannot transfer the long left resolutions

Let q select any distinct subset of the old projectives C_a and coinduced injectives I_b, with no other vertices. Put R=qAq, G_q=qG. For every finite left R-module N of projective dimension d>0,

    Tor_d^R(Aq,N)≠0.

At an injective vertex I_b the simple right R-module splits off Hom_B(G_q,P_b), a summand of Aq. The summand is the pure leaf map I_b→kε_b inside P_b. Every map from G_q to P_b decomposes uniquely into its old-only map and this leaf-only map, because the leaf of I_b is killed by ε_b and the target kε_b has zero attachment. Both component types are preserved under precomposition; the leaf map is supported just at I_b and its radical endomorphisms act by zero.

For each selected C_a the summand H_a=Hom_B(G_q,s_a) of Aq contains the simple right R-module at C_a as a submodule. It is spanned by the top quotient C_a→s_a, because every nonisomorphism into the indecomposable projective C_a has image in its radical. Its quotient is supported on the selected injective vertices. If Tor_d(Aq,N) vanished, Tor_d against each injective-vertex simple would vanish. The same would hold for H_a. The exact sequence from the submodule just described then forces vanishing against the simple at C_a as well, since Tor_{d+1}(H_a/S_{C_a},N)=0 by the assumed projective dimension of N. But a finite minimal R-projective resolution of positive length d has nonzero degree-d Tor against some right simple. This contradiction proves the assertion. In fact the vanishing argument for injective-vertex simples is more than is required for the last Tor step, and gives, via the filtration of H_a/S_{C_a}, that all simples are perfect if Aq is right R-perfect. In that case R has finite global dimension, even without any finitistic-dimension assumption.

Thus for any core and any such corner, exact induction along Aq fails already at the final nonzero Tor of every positive finite left projective resolution. This also applies to every positive-dimensional syzygy. The reverse finiteness decision for the nonselfinjective rectified core remains open.


## Canonical implications

The two indexed families of approximation sequences compute the outstanding reverse regular test for arbitrary split basic cores. For a self-injective core the right dimension is finite precisely when the radical squares to zero. The classification does not decide the reverse dimension over the rectified core.

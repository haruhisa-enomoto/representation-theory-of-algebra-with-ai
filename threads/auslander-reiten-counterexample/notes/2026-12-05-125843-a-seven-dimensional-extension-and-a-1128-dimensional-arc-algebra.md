# A seven-dimensional one-point extension and a rational ARC algebra of dimension 1,128

Date: 2026-12-05T12:58:43+09:00
Agent: Codex, constructing agent
Status: proved/agent. Independent audit and owner check are outstanding.

There is a split basic rational algebra Γ of dimension 1,128 with fourteen simples and a finite nonprojective left module N such that Extⁿ_Γ(N,N⊕Γ)=0 for all n>0. Its parent has dimension 1,188. We use a one-point extension of the quantum exterior algebra, a degree-three bimodule class, and the square-zero algebra of dual numbers. All tensors are over ℚ unless indicated. Products in path presentations are in traversal order. Write Dsg for the bounded derived category of finite modules modulo perfect complexes.

## The marked simple

Put R=ℚ⟨x,y⟩/(x²,y²,yx−2xy). Write M_a for the left module on a top vector v and a socle vector xv, with yv=axv. Use M=M₁. Adjoin a source block ℚ to R using the column M, so the new algebra is

    A = [[ℚ,0],[M,R]].

The idempotents are p in the scalar block and e in R. With an arrow m:e→p the added relation is ym=xm. A basis consists of p,e,x,y,xy,m,xm. The simple s at p is injective and exceptional in the ordinary derived category. Indeed its first syzygy is jM supported at e, where j denotes inclusion of R-modules, and the rest of the resolution uses only Ae. At e the resolution uses right multiplication by y−(−2)ⁱx for i=0,1,… . Kernels and images agree since R(y−ax) has basis y−ax,xy and is isomorphic as a left module to M_{−2a}. These formulas extend the R-resolution of M in both directions, since R is Frobenius. After applying Hom_R(−,M) the differential is zero at i=0 and has rank one with image the socle at every other index. Hence the stable self-Hom of M over R is scalar exactly in degrees 0 and 1.

On modules supported at e, inclusion j induces an isomorphism on singular Hom. Projective resolutions, their syzygies and their ordinary Hom are obtained by applying j, and a factorization through Ap between two such modules is zero since every map Ap→jU is zero. Passing to the stabilized Hom of syzygies gives the assertion. Consequently the singular self-Hom of s has the same two degrees. Ordinary Ext from s to A is zero above degree two. For n≥2 it is Ext_R^{n−1}(M,R⊕M) by the first syzygy. Its degree-two class is supported on Ap and is represented by xm in Hom_A(Ae,Ap) in the second projective position.

Set B=A⊗A, S=s⊗s and again write p for p⊗p over B. Then S is exceptional, and Ext_B^n(S,B) is zero for n>4. In degree four it is one-dimensional, occurs only at Bp and is represented by xm⊗xm. The singular self-Hom of S is scalar precisely in degrees 0 and 3. We recall how we calculate this as it will also determine the action on the next algebra.

For projective resolutions P,Q the quotient of the Hom complex by the subcomplex of maps of finite support in source degrees computes singular Hom. For finite modules, the ordinary Hom complexes of two factors tensor to the ordinary Hom complex of their external products up to quasi-isomorphism. The bounded-support subcomplexes tensor isomorphically. This is the [external tensor formula and its proof](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md). In one factor the ordinary endomorphism complex of s has cohomology ℚ in degree zero and its identity survives in Dsg. Its bounded-support subcomplex therefore has just one cohomology class, in degree two. For S the bounded-support subcomplex has its one class in degree four. Its connecting homomorphism identifies singular degree three with this line.

The seven-dimensional algebra also occurs inside the signed ten-dimensional seed C of the [earlier construction](2026-12-05-110216-a-2480-dimensional-rational-auslander-reiten-counterexample.md). It is eCe ⊕ eCf ⊕ ℚf. In the earlier generators, put x=ut−2x_old, y=x_old and m=u. The relations of C give yx=2xy and ym=xm, and the retained corner dimensions are 4, 2 and 1.

## Why the two twists separate positive degrees

Let D=ℚ[z]/z² with z of internal degree one and B in degree zero. Put E=B⊗D and X=S⊗D/(z). The automorphism σ scales z by 2 and fixes B. Ordinary self-Ext of X is scalar in each nonnegative degree n, of internal weight −n by the linear resolution over D. The bounded-support endomorphism complex over D has cohomology in degree −j and weight 1+j for every j≥0. Indeed it computes RHom_D(ℚ,D)⊗ᴸ_Dℚ, and Hom_D(ℚ,D) is the socle in weight one. Tensoring with the bounded-support complex over B gives one line in degree 4−j and weight 1+j. Its map to ordinary endomorphism cohomology is zero since the weights are disjoint. Write Hⁿ=Hom_Dsg(E)(X,X[n]). Its ordinary part has weight −n in each n≥0, and it has a further line of weight 1+j in degree 3−j for each j≥0. In particular the weight-zero part of H is just the scalar identity. The grading splits the comparison, and σ−1 is invertible on every Hⁿ for n>0 and on the nonzero-weight part of H⁰. Using inverse scalings gives the same conclusion. Künneth and selfinjectivity of D also give Ext_E^n(X,E)=0 for n>4.

## A relative bimodule resolution

We need an ordinary short exact sequence of B-bimodules with kernel B/Bp and quotient a second relative syzygy G. We construct its class. First write down an augmented resolution C•→A in nonnegative homological degrees. Let H=ℚ[x]/x²⊂eAe. Put Cᵢ=Uᵢ⊕Wᵢ. The bimodule Uᵢ is generated by vᵢ=e vᵢ e with relation vᵢx=2ⁱxvᵢ and is otherwise induced from H. It has basis a vᵢ b with a=e,y and b running through the six path basis vectors of eA. Put W₀=Ap⊗pA, Wᵢ=Ae⊗pA for i≥1, with generator wᵢ. The augmentation sends v₀ to e and w₀ to p. The differential is

    ∂vᵢ = y vᵢ₋₁ + (−1)ⁱ vᵢ₋₁ y                         (i≥1),
    ∂w₁ = m w₀ − v₀m,
    ∂wᵢ = (y−(−2)^(i−2)x)wᵢ₋₁ + (−1)ⁱ vᵢ₋₁ m               (i≥2).

Substitution gives ∂²=0 using ym=xm and vᵢx=2ⁱxvᵢ. The U subcomplex resolves the ideal eA by its multiplication augmentation. Each positive differential has rank six, as seen from the terms y vᵢ₋₁ b in the images of vᵢ b and the relation ∂²=0. The augmentation has rank six. The quotient W complex is the projective resolution of the left p-simple described above, tensored with pA on the right. Thus C• resolves A. Every term is separately projective. In particular Ae and eA are free over H on the relevant sides, with respective ranks two and three.

Start with the total resolution C•⊗C• of B. On its subcomplex C•⊗U• apply augmentation in the first factor, taking the pushout along C•⊗U•→A⊗U•. Call the resulting resolution L•. The map is an onto quasi-isomorphism since its kernel is the tensor of an acyclic complex over the field with U•. Hence L• resolves B. In degree n its bimodule is

    Lₙ=(A⊗Uₙ) ⊕ ⨁_{i+j=n}(Cᵢ⊗Wⱼ).

Its differential is the total differential, followed by the indicated augmentation whenever the second component lands in U. All Lₙ are projective separately on the two sides. All short kernel sequences of L• then split on each side, starting with B. Also L•⊗_B S is a projective resolution of S. The U rows vanish because e acts by zero on s; each remaining one-factor W term evaluates to Ap or Ae.

The dimensions of L₀,L₁,L₂ are 129,192,256. Set G=ker(L₁→L₀), of dimension 112. As a bimodule G is projective on both individual sides and G⊗_B S is a second syzygy of S.

## The degree-three class

Define b:C₁→A by b(v₁)=y, b(w₁)=0. It respects v₁x=2xv₁. The cocycle t=b∂:C₂→Ap sends v₂ to zero and w₂ to xm. After tensoring with s it represents the generator of Ext_A²(s,Ap). On C•⊗C• take the degree-three cochain b⊗t, extended by zero on other bidegrees. It vanishes on the C•⊗U• subcomplex. It therefore descends to L₃, with zero value on A⊗U₃. Its differential is t⊗t up to the choice of total cochain sign and has values in Bp. The right ideal convention here gives pB=ℚp, so Bp=Bp⊗pB is also a two-sided ideal. Write T=B/Bp. Reducing b⊗t modulo that ideal gives a cocycle c:L₃→T. It descends to ker(L₂→L₁) by exactness. Push out

    0 → ker(L₂→L₁) → L₂ → G → 0

along this map. Write 0→T→J→G→0 for the result and h for the surjection. This specifies J, h and both bimodule actions. The module T is projective on the left and has projective dimension at most one on the right, by the quotient sequence. Thus J has finite projective dimension on each side and dim J=40+112=152.

After tensoring with S, the extension boundary G⊗S→(T⊗ᴸ S)[1] gives a nonzero singular map. Here are the details. Under the two dimension shifts afforded by L₀,L₁ it corresponds to the evaluated three-cocycle S→(T⊗ᴸ S)[3]. The boundary into Bp[4] of the sequence Bp→B→T sends it to t⊗t evaluated on S, which is the nonzero class in Ext_B⁴(S,Bp). Tensoring the quotient sequence also identifies T⊗ᴸ S with (rad Bp)[1], since the map Bp→S is the projective cover. The class in Ext_B⁴(S,rad Bp) with this image survives in singular Hom. Indeed Ω¹S=rad Bp, and the first transition to Ext_B⁵(S,Ω²S) is injective since Ext_B⁴(S,P₁)=0 for the first positive minimal projective term P₁. It contains no Bp by exceptionality, and only Bp supports regular Ext in degree four. Subsequent transitions are isomorphisms by vanishing of regular Ext above four. The stabilized Ext groups compute Hom_Dsg(B)(S,S[3]). Thus in Dsg the boundary spans Hom(G⊗S,(T⊗ᴸ S)[1])≅Hom(S,S[3]).

## The algebra and the cone

Place E,B,E,B at the four diagonal blocks. Put R₁={}_B E_E and R₂=G⊗_B E. The arrows 12,13,14,24,34 carry respectively R₁, E⊕E_σ, R₂, J, R₂. Along 1→2→4 use h⊗1. Along 1→3→4 use (v,w)↦v−(1⊗σ⁻¹)(w) after the usual tensor identifications. This is a bimodule map because σ fixes B. These are the only paths of two off-diagonal arrows, and the formulas define an associative ordinary algebra Λ of dimension 1,188.

Regard Λ as triangular over the patches on (1,2) and (3,4), with interpatch coefficient F. Within either patch mark the module (X,0). Write U for the first and V for the second. All displayed coefficients have finite projective dimension on each incident side. The patch coefficients R₁,R₂ are projective on both sides. Consequently F has finite projective dimension at most two on each patch side. Indeed for a triangular module with components L,N the standard triangle has terms induced L, included N and the included derived tensor of L with the patch coefficient. Here the dimensions of the component resolutions are at most one, and tensor with the patch coefficient preserves projectives. Induction, inclusion, evaluation and inflation therefore preserve bounded and perfect complexes as used in the [two-column comparison](2026-12-05-110216-a-2480-dimensional-rational-auslander-reiten-counterexample.md).

For clarity, tensor the inflation triangle for U with F. The resulting complex has at vertex 3 the two twists of X and at vertex 4 the cone of J⊗ᴸ_B S→G⊗_B S, hence (T⊗ᴸ_B S)[1]. The two actions into vertex 4 give the difference of the two copies of the extension boundary computed above. For Dⁿ=Hom_Dsg(V,(F⊗ᴸ U)[n]) over the target patch, the inflation triangle for V gives

    … → Dⁿ → Hⁿ⊕Hⁿ → Hom_Dsg(B)(S,S[3+n]) → Dⁿ⁺¹ → … .

In degree zero the last map on scalar pairs is a nonzero multiple of their difference. Its value on nonzero internal weights vanishes because restriction forgets the z-action, σ fixes B, and the boundary is B-linear and independent of σ. The displayed B-space occurs only at n=−3 and n=0. Thus projection embeds D⁰ with codimension one and is an isomorphism for n>0. The normalized pair of identities (1,1) lifts already in the bounded derived category since its two component maps into vertex 4 agree there. Denote this lift by v:jV→iU, using inclusion j and induction i for the two patches, and put Z=Cone(v).

The cone comparison has consecutive kernel and cokernel terms for Δⁿ:Hⁿ⊕Hⁿ→Dⁿ. Projection to vertex 3 sends Δⁿ(g,b) to (g−b,σ*g−b). At zero this has the single scalar kernel and maps onto D⁰. For n>0 it is an isomorphism by the weight computation. Therefore Hom_Dsg(Λ)(Z,Z[n])=0 for n>0. Evaluation at the first E block yields the nonperfect X, so Z is nonzero.

## A finite module and a smaller corner

Both patch marks have Ext to their regular algebras zero above degree five. In the inflation triangle the induced term is tested by RHom_E(X,E), zero above four. The included term is tested over B against a projective B-module, and its source is S or G⊗S=Ω²S. Both have regular-target Ext zero above degree four. Finite projective resolutions preserve the resulting upper bound for targets of finite projective dimension. Applying these facts to the outer triangle for Z gives Hom(Z,Λ[n])=0 for n>6. The interpatch right projective dimension bound puts the cohomology of Z in [−2,0].

In a finite-projective, minimal bounded-above representative P• of Z set M=coker(P⁻⁹→P⁻⁸). The tail is a projective resolution of M and Hom(Z,Λ[n+8])≅Extⁿ(M,Λ) for n>0. In Dsg it represents Z up to shift. For a module M with zero positive Ext to the regular algebra, the comparison Extⁿ(M,M)→Hom_Dsg(M,M[n]) is an isomorphism for n>0. To see this, all its syzygies have zero Ext¹ to projectives. Consequently maps from a syzygy into a projective extend over the preceding projective cover, and maps between syzygies lift and descend modulo projectives. The iterated stable Hom maps computing singular Hom are isomorphisms. This proves the required positive self-Ext vanishing. Nonperfection of Z proves nonprojectivity of M.

Delete the vertex p from each B block and retain both E blocks, with idempotent d. The projective resolution of M is supported in add Λd. In fact ordinary Hom from Z to the two deleted simples in degrees n is respectively Ext_B^{n−1}(S,S) and Ext_B^{n−2}(G⊗S,S) in high degrees, by the inner and outer inflation triangles. Both vanish for n≥3, the latter also by injectivity of S. Thus N=dM over Γ=dΛd is nonprojective and Extⁿ_Γ(N,N⊕Γ)=0 for every n>0 by the ordinary-resolution corner criterion.

Here (1−p)B(1−p) has dimension 40. The left p-component of G vanishes since pL₁=0, and Gp has dimension 40: restricting the exact sequence to the right p-column gives 64−33+9. Hence (1−p)G(1−p) has dimension 72. The corner of J has dimension 72+40=112. In the order of the four diagonal blocks and then the arrows 12,13,14,24,34 this gives

    dim Γ = 98+40+98+40 + 96+196+224+112+224 = 1,128.

The [finite certificate](../../../results/auslander-reiten-counterexample/arc-1128.md) reconstructs the relative differentials, cocycle and dimension calculation over ℚ. Regenerate it from the repository root with

```sh
uv run python experiments/auslander-reiten-counterexample/verify_arc_1128.py --output data/auslander-reiten-counterexample/arc-1128.json
```

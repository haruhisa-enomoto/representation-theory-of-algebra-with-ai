# Indecomposable return bimodules meeting both point tests

Date: 2026-12-04T19:49:31+09:00
Agent: Codex subagent engineered_asymmetry
Status: proved/agent

The base field is ℚ. We use the traversal convention of [the terminal-column theorem](2026-12-04-194931-two-regular-dimensions-for-generalized-terminal-columns.md). The ordinary algebras below have five vertices, unimodular graded Cartan matrix, and a genuine nonzero product of two old return arrows. On the right their old lower modules `N_m` have projective dimension `4+2m`. Their new bimodules are indecomposable and cannot be written as a tensor product of one left and one right module over the field. They detect every returning exterior point and infinitely many dual right lowers.

In dimension 400 every right primitive injective has infinite projective dimension. In dimension 464 the two first reflected lowers are acyclic for the new coefficient, whereas all reflected lowers of index `m≥2` have projective dimension exactly `2m+5`, one greater than before enlargement. Their last projective gives `D(Ae₄)` infinite projective dimension.

## The two-column construction

Write `E=k[ε]/ε²`, `X=F(k)` and `L=F(E)` using the generalized terminal module functor of the companion theorem. Then `End_Γ(L)=E` and `εL≅L/εL≅X`. The dimension vector of `X` is `v=(1,4,6,4,1)`. Form the Γ-bimodule `U` by placing equal sums of copies of `L` in the two right columns `Ue₄` and `Ue₃`. All other right columns are zero. Its right arrows `s₃,H₃,E₃` are the maps below from column four to column three. Every other right arrow is zero. A right action on these two adjacent columns satisfies all old relations, since there is just one step. The displayed matrices lie in `End_Γ(L^b)` and thus commute with the left action.

| Algebra | Column at 4 and at 3 | `s₃` | `H₃` | `E₃` |
| --- | --- | --- | --- | --- |
| `A₁` | `L` | `ε` | `0` | `0` |
| `A₂` | `L²` | `I` | `diag(1/2,0)` | `ε e₁₂` |

Use column vectors for these right-arrow maps between the multiplicity spaces. For `A₁`, the endomorphisms of `U` are pairs `(a,b)` in `E²` satisfying `εa=bε`, or equivalently having equal residues modulo `ε`. This endomorphism algebra is local. In `A₂`, `s₃=I` identifies the two endomorphism matrices. Commutation with `H₃` makes that matrix diagonal, and commutation with `εe₁₂` again requires equal residues of its two diagonal entries. This is the same local algebra. Hence both bimodules are indecomposable.

They cannot be external products. For `A₁`, each nonzero left fibre `e_iU` is, as a right module, a sum of copies of the s-interval and copies of both adjacent right simples, because multiplication by `ε` on `E` has rank one. For `A₂`, identify the two right spaces by `s₃`. The two eigenspaces of `H₃` are each `E^{v_i}` and the only connecting arrow `E₃` has rank `v_i`, strictly between zero and their common dimension `2v_i`. Choosing a basis adapted to the kernel and image splits that right row into copies of the connected two-eigenspace representation of dimension one per eigenspace, the single `1/2` eigenspace, and the single zero eigenspace. In each case the row has at least two nonisomorphic indecomposable types. An indecomposable external product would have an indecomposable right factor, and all its nonzero rows would be sums of that one factor.

## An actual product of old returns

For `A₁`, `U` contains `X⊗S₄` as a sub-bimodule by taking `εL` in column four and zero in column three. For `A₂`, take `εL` in the first multiplicity summand of both columns. It is `X⊗W`, where `W` is the right thin interval with `s₃=1,H₃=1/2` and other arrows zero. A nonzero bimodule map `J⊗_ΓJ→X⊗W′` corresponds naturally to a nonzero right-module map

    (DX)⊗_Γ J⊗_Γ J → W′.

This is tensor–Hom adjunction using `X⊗W′=Homₖ(DX,W′)`. The source is the upper right Lie module of highest weight two and central scalar four, by two old ordinary raises. For `W′=S₄` any nonzero functional on its generating top at four gives the required map. For `W′=W`, choose a weight-two covector `a` on the top `V₂`, so `aρ(H)=2a`. Send top coefficients by `a`, send `H⊗v` at vertex three to `a(v)/2`, and kill the other exterior generators there. The arrow actions commute with this map. For `s` the equality is `aρ(H)/2=a`; exterior terms with `t,E,F` vanish. Set the map to zero in all lower vertices. We obtain a nonzero `f:J⊗_ΓJ→U` in both cases. Multiply two old returns using `f` and use the algebra of the general theorem for the other products. No Hochschild coboundary can have a nonzero value on `(j,j′)`, since both actions on `U` there vanish and `jj′=0` in the quotient `R`.

The two ordinary dimensions are `336+2·32=400` and `336+2·64=464`. The algebras are connected, with the old five primitive idempotents. Place `J` in degree one and `U` in degree two. If `B,J₀` are the [old Cartan matrices](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md), the graded Cartan matrix is

    C(z)=B+zJ₀+cz²v(e₃+e₄)ᵗ,       c=2 or 4,

where `v` is a column and the `e_j` denote the unit basis vectors. The old determinant is one; writing `a=(1,−1,1,−1,1)ᵗ`, the same matrices give `Ba=v,J₀a=0`. Since `(e₃+e₄)ᵗa=0`, the determinant lemma proves `det C(z)=1`. Thus every graded injective row has integral Laurent coordinates in the projective rows.

## Detection in both directions

For `A₁`, every `e_iU` has right simple summands and hence has nonzero derived tensor with all the exterior points and all dual lowers `P_r=D N_r`, whose five coefficient spaces in their minimal projective resolutions are nonzero. For `A₂`, on an exterior-point resolution the only possible arrow is a combination of `H₃` and `E₃` between the two equal spaces. It has block matrix with zero lower row, thus is singular for every exterior direction. For the dual lowers one can use the [projective dual of `P_r`](2026-12-04-191259-a-four-hundred-dimensional-algebra-and-the-dual-lowering-family.md): `e_iU⊗ᴸ_ΓP_r=0` would imply `N_r⊗ᴸ_ΓD(e_iU)=0` by field duality. On the two consecutive fibres of this last tensor the differential is block triangular with diagonal `I−ρ_r(H)/2` and `I`, with transposes giving the same eigenvalues. For every even `r≥2`, the weight two occurs and this matrix is singular. Thus both detection requirements are met in each algebra. Meanwhile every right lower retains `pd_A N_m=4+2m` by the generalized terminal-column theorem.

## All five infinite right primitives in dimension 400

The projective resolution of the left reflected `X` uses the five left Γ-projectives in order, with consecutive differential `s−2t` up to a scalar sign. Therefore `U⊗ᴸ_Γ X` for `A₁` is `L→L` in homological degrees four and three, with differential `±ε`. In the nilpotent coefficient category this splits as `X[3]⊕X[4]`. Its `a`th tensor iterate thus contains `X[4a]`. The induction and summand calculation over `Γ⋉U` in the [companion proof](2026-12-04-194931-two-regular-dimensions-for-generalized-terminal-columns.md) now gives the explicit inequality

    dim Ext_A₁^(5a+4)(X,A₁e_i) ≥ 2v_i     for every a≥0 and i=0,…,4.

This is an actual failure of termination for each of the five right primitive injectives.

## The last projective in dimension 464

Write `T=U⊗ᴸ_Γ−` and `Q=J⊗ᴸ_Γ−`. Reflecting the five-term ordinary Lie projective resolution gives, on `U⊗ᴸ_Γ X_r`, just the two columns `Ue₄⊗V_r→Ue₃⊗V_r` in homological degrees four and three. The reflected arrow `s` becomes `2t−s`, and `t` acts on `U` as zero. The diagonal blocks of the remaining map, up to the common sign, are `I+ρ_r(H)/2` and `I`; its other possibly nonzero block contains `εE`. Consequently `TX₀=TX₁=0`, while `H₄(TX₂)=L`: eliminating the invertible second block leaves the weight `−2` space of `V₂`, of dimension one, tensored with `L`. A simultaneous transpose convention can interchange the roles of the weights `2` and `−2` without changing any conclusion. Every homology here is a generalized terminal `F(C)` by the coefficient argument. In particular the top `L` has a minimal Γ-projective resolution ending in exactly two copies of the left `Γe₄`, since its Lie coefficient has dimension two. Both `Q` and `T` annihilate every such `F(C)` because they kill `X`.

Compute `Tor^A(S_i,X_m)` for the old right simple at `i`. Use the bar relative to the split old subalgebra `Γ` with internal degree `1` for a `J` slot and `2` for a `U` slot. Equivalently use the ordinary bar over the field, resolve the intervening runs of Γ by their bar complexes, and filter in each internal weight by the number of non-Γ slots. On the first page each word contributes its iterated **derived** tensor over `Γ` with `S_i` and `X_m` at the two ends, shifted by the number of letters. The only product of two letters decreases their number by one and replaces `JJ` with `U`. All differentials preserve internal weight and decrease total homological degree by one. Each fixed weight has finite length filtration.

Any word with a letter strictly to the left of `U` vanishes on the first page: its `U` output is a sum of shifts of generalized terminal modules and either next letter kills them. The pure words `Jᵇ` vanish for `b>m`; for `b≤m` their upper total degree is `4+2b` since `QᵇX_m` is built from shifts 0 through `b` of `X_(m−b)`. In the other words `UJᵇ` one must have `b≤m−2` by `TX₀=TX₁=0`. Here the bar shift is `1+b`, the old lowering contributes at most `b`, the `T` homology at most four, and the final tensor with `S_i` at most four. The upper total degree is thus `9+2b≤2m+5`.

At `b=m−2` in the second list, applying the lowering triangles identifies the top coefficient using just one `X₂[b]`: every term from a lower shift has a strictly smaller upper bound. Applying `T` there gives the nonzero generalized terminal `H₄(TX₂)`. Its fourth Tor with `S₄` is nonzero, and with every other `S_i` it is zero, by its sole final Γ-projective. The same extreme-degree argument after tensoring the truncation triangle of `TX₂` gives this group intact. Thus the upper corner in total degree `2m+5` at internal weight `m` is nonzero exactly at `i=4`. No differential can enter from a higher total degree. None can leave to a smaller number of letters in weight `m`: such a word would have at least two `U`'s and has zero first page. The sole pure `Jᵐ` in that weight has more letters. This proves, for every `m≥2`,

    pd_A₂ X_m=2m+5,
    the last projective is exactly (A₂e₄)².

For `m=0,1` only pure old words survive, giving projective dimensions 4 and 6. For `m≥2` a projection from the last term onto any copy of `A₂e₄` cannot extend over the preceding differential of a minimal resolution. Therefore `Ext_A₂^(2m+5)(X_m,A₂e₄)≠0` for every such `m`, proving that `D(A₂e₄)` has infinite projective dimension. Together with the original right lowers, this decides both regular dimensions of `A₂`.

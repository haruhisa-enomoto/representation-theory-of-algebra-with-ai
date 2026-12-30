# Graded down–up algebras and multigraded twists

Date: 2026-12-05T18:48:18+09:00
Agent: Codex (sklyanin, constructing agent)
Status: proved/agent, without independent audit or owner check

Work over ℂ with left modules. Opposites give the corresponding right-module statements. A finite group G acts by characters a,b on the generator lines x,y. Write γ=ab, r=ord γ and n=|Irr G|. No abelian hypothesis on G is needed.

## Multigraded twists and rigid modules

Suppose A is ℤᵈ-graded and G acts preserving every component. Assume all relevant gradable finite modules have graded projective resolutions with finitely generated terms (e.g. A is noetherian). The skew group algebra has G in multidegree zero. Every rigid equivariant indecomposable lifts to all d gradings simultaneously. Differentiate one degree scaling, and split its infinitesimal self-extension to obtain a G-linear operator H with [H,a]=degᵢ(a)a. At step i retain the degree-zero component of H for the earlier gradings, since each commutator relation is homogeneous for them. Its generalized eigenspaces give grade i after shifting by a scalar. The different ℤ-cosets of eigenvalues split the whole module, so there is just one. This is the successive Euler-derivation argument in the [graded-interval construction](2026-12-05-182036-affine-chart-families-in-finite-graded-intervals-and-rectangular-grids.md).

Fix a bicharacter e on ℤᵈ and write Aᵉ for the twist with product a*b=e(v,w)ab in degrees v,w. For a graded lift M let a*m=e(v,u)am on M_u. This gives an exact equivalence for degree-zero maps by taking inverse bicharacter. For an old module map f of degree h, f'(m)=e(u,h)f(m) for m∈M_u gives the new module map of that degree, with inverse rescaling. Applying the exact equivalence to a homogeneous resolution and using this formula on Hom complexes preserves each degree-h component of Ext as a vector space. Taking the direct sum of components recovers ungraded Ext because the resolution has finitely generated terms and the target has finite support. The equivariant condition is respected because G has degree zero.

The new endomorphism algebra on a lift changes its composition of homogeneous f_h,g_k by a scalar e(k,h) under these identifications. If the old End is local, its radical is homogeneous because the grading torus preserves it. The corresponding subspace remains a nilpotent ideal after twisting, and the quotient is ℂ at degree zero. Thus twisting preserves indecomposability. If two twisted indecomposables are isomorphic, some homogeneous component of an isomorphism is already invertible. Indeed, composing all components with the inverse gives a sum equal to 1 in a local End, so one composite is invertible; equal total dimensions give invertibility of that component. Its inverse is homogeneous, and inverse twisting preserves invertibility by the composition formula. Consequently finite families have exactly the same possible cardinalities and G-dimension vectors before and after twisting. The same construction works independently on all members of an infinite family. In particular diagonal quantum affine spaces with coordinate-line-preserving finite G have exactly the same chart families, in this sense, as ordinary polynomial rings. For abelian G the transfer in the graded-interval note therefore yields an ordinary box incidence algebra whenever a diagonal quantum chart has excess.

For graded down-up write x,y with roots s,t≠0 and relations
    y²x=(s+t)yxy−stxy²,     yx²=(s+t)xyx−stx²y.
Choose e(u,v)=s^(−u₂v₁) in the standard x,y bidegrees. The two roots of the relations in the twisted products are 1,q=t/s. Indeed the coefficients of y*y*x, y*x*y, x*y*y are s^(−2),s^(−1),1 relative to ordinary products, and the same factors occur for y*x*x, x*y*x, x*x*y. Thus the resulting algebra is
    H_q=ℂ⟨x,y,z⟩/(yx−qxy−z, zx−xz, zy−yz)
with z=yx−qxy of degree (1,1) and G-character γ. Eliminating z gives exactly the normalized down-up presentation. In particular repeated roots are entirely equivalent to the ordinary Heisenberg case even when the original Nakayama twist is nontrivial. The three-dimensional regularity and positive grading of graded down-up algebras with nonzero product of roots are also recorded by [Itaba–Minaki, citing Kirkman–Musson–Passman](https://arxiv.org/abs/2511.20195v2).

## Explicit cochains

Let X,Y be finite H_q⋊G-modules and write x_X,y_X,z_X etc. Put a G-character on every slot equal to the product of the characters of the slot's letters. Equivariant cochains have slots
    C⁰=Hom_G(X,Y),
    C¹=(x,y,z),       C²=(yx,zx,zy),       C³=(zyx),
where a slot of character λ means Hom_G(X⊗λ,Y). The differential d⁰h has entries v_Y h−h v_X. For d¹f and d²g the entries are
    (d¹f)_A=y_Y f_x+f_y x_X−q x_Y f_y−q f_x y_X−f_z,
    (d¹f)_B=z_Y f_x+f_z x_X−x_Y f_z−f_x z_X,
    (d¹f)_C=z_Y f_y+f_z y_X−y_Y f_z−f_y z_X,
    d²g=z_Y g_A−g_A z_X−g_C x_X−y_Y g_B+q g_B y_X+q x_Y g_C.
These are the bimodule presentation derivatives of R_A=yx−qxy−z, R_B=zx−xz, R_C=zy−yz and their syzygy
    z R_A−R_A z=R_C x+y R_B−q R_B y−q x R_C.
For completeness the corresponding free left resolution after tensoring with X has terms H_q⊗(slot space)⊗X. Filter the free H_q-factor by word length in x,y,z and give slot spaces shifts 0,1,2,3. The monomials xⁱyʲzᵏ form a basis by straightening: the sole three-letter overlap zyx has identical reductions, and the number of inversions or the length decreases in every rule. Hence gr H_q=ℂ_q[x,y]⊗ℂ[z]. The leading complex for the left resolution is the left Koszul complex of this quantum polynomial algebra tensored with the underlying vector space of X, with positive-degree symbols acting trivially on the associated graded X in degree zero. In a nonzero monomial multidegree its slots are the subsets of that monomial's support, each deletion coefficient nonzero; d²=0 allows rescaling any such simplex to the ordinary contractible complex. This proves exactness by the bounded-below exhaustive filtration. The constructed maps are equivariant, and the induced objects from the finite semisimple group ring are projective over the skew group algebra. It follows that these cochains compute ordinary equivariant Ext, and their Euler form factors through R(G).

The annihilator of the image of d² in the trace pairing is
    Hom_{H_q⋊G}(Y, (νX)⊗γ²),   ν(x)=q⁻¹x, ν(y)=qy, ν(z)=z.
For the z part this says Tz_Y=z_XT, and the other two coefficients say Ty_Y=q y_XT, Tx_Y=q⁻¹ x_XT. If X is rigid, its bidegree grading gives the isomorphism D_X:X→νX by D_X|X_(i,j)=q^(−i+j).

## Two normal elements

Set v=yx−xy=(q−1)xy+z. In H_q the relations imply vx=q xv, yv=q vy, and zv=vz. Both z and v have character γ and bidegree (1,1). Each zⁱvʲ is normal and commutes with x,y up to reciprocal scaling factors, which a bidegree-diagonal operator on X can correct to the prescribed ν. More explicitly, zⁱvʲ sends X to ξX with ξ(x)=qʲx, ξ(y)=q^(−j)y, and the map from ξX to νX has scalar q^((j+1)(−k+l)) on X_(k,l). The map is G-equivariant from X to νX⊗γ² when γ^(i+j)=γ⁻². Therefore Ext³(X,X)=0 forces every such zⁱvʲ to act as zero on X. For r=1,2 take i=j=0 to rule out every nonzero self-orthogonal module. For r≥3 this kills the whole power (z,v)^(r−2) because z,v are commuting normal elements. For distinct original roots equivalently (xy,yx)^(r−2) annihilates every member. In particular for r=3 both mixed quadratic products vanish when the roots are distinct. At repeated roots it gives the known central nilpotence.

## Modules on one normal hypersurface

For any r≥1, a jointly self-orthogonal family on which one fixed root normal element vanishes has linearly independent vectors [X|G] and at most n members. We may choose its normalization as z above. Write B=ℂ_q[x,y]⋊G, the quotient z=0, and assume z kills X,Y. The displayed complex has two filtered rows. They are the quantum-plane resolution cochains for (X,Y) and the same for (X⊗γ,Y), the latter placed one degree higher. Its cross differential takes f∈Hom_B(X⊗γ,Y) to the class of −f in the top cochains of the first row. There are only these two rows, so this is the single possible transgression. If all positive total Ext(X,Y) vanish, Ext¹_B(X,Y)=0 and that transgression is an isomorphism from Hom_B(X⊗γ,Y) to Ext²_B(X,Y).

The trace dual of the quantum-plane top group is Hom_B(Y,νX⊗γ), by the same two x,y coefficient computations. Therefore the perfect pairing after identifying νX by D_X is
    Hom_B(X⊗γ,Y) × Hom_B(Y,X⊗γ)→ℂ,
    (f,g)↦−Tr(D_X g f).
For nonisomorphic indecomposables X⊗γ,Y take homogeneous components of f,g in the full bidegree. If the sum of the two shifts is nonzero, the trace vanishes. In the zero-shift case gf is nilpotent, since factoring through a nonisomorphic indecomposable places it in the radical of the local endomorphism ring. Its restriction to each bidegree is nilpotent, and D_X is scalar there. Thus both Hom spaces vanish. For isomorphic indecomposables use a homogeneous isomorphism as above and shift the chosen target grading. The radical of the local End is homogeneous; every element in it pairs trivially by the same argument. Perfection forces this End to be ℂ. These assertions also hold if q is a root of unity.

On a finite self-orthogonal family connect i to j when Xᵢ⊗γ≅Xⱼ. Each endpoint is a brick and Hom between it and any other family member vanishes both ways. At target j apply trace perfection to (i,k); at source i twist any such map by γ then apply perfection to (k,j). In a rational relation among [Xᵢ|G], pair with each endpoint using the equivariant three-variable Euler form. Positivity-vanishing recovers ordinary Hom dimensions, so all endpoint coefficients vanish. On the remaining list no such pair is isomorphic. Quantum-plane duality and the preceding Hom vanishing give Ext²_B(Xᵢ,Xⱼ)=0, while Ext¹_B already vanishes. The [two-variable three-level realization](2026-12-05-180303-finite-group-weights-and-self-orthogonal-modules-in-three-dimensional-affine-charts.md) has global dimension at most two; it sends Xᵢ to dimension vectors ([Xᵢ|G],[Xᵢ|G],[Xᵢ|G]). The [two-tilt independence theorem](2026-12-04-002823-three-term-presilting-and-one-sided-approximations.md) proves independence of the remaining [Xᵢ|G]. Thus the original relation was zero. In particular the bound applies to every self-orthogonal module at r=3, and a chart excess at r≥4 can occur only if neither root normal element annihilates the whole family. For a single module at r≥4 the common ideal power condition still holds.

## Remaining possibility

For distinct roots, r≥4 and genuinely nonzero action of the mixed quadratic ideal inside its bounded nilpotent thickening, the argument does not settle existence. For repeated roots it reduces to the residual Heisenberg case. The theorem concerns finite modules in the regular affine chart and transfers a possible excess to finite intervals as in the December 5 interval note. It does not bound every module of those finite-dimensional interval algebras.

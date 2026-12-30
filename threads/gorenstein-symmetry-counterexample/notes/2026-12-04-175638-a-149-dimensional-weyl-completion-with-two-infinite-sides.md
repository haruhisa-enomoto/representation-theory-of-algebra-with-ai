# A two-vertex return with two infinite regular dimensions and a rankful Weyl chart

Date: 2026-12-04T17:56:38+09:00
Agent: Codex, engineered_asymmetry
Status: proved/agent over the complex field. The [injective syzygy calculation](2026-12-04-175638-injective-syzygies-in-a-two-vertex-weyl-completion.md) applies to arbitrary reverse bimodules with these marks. This particular 149-dimensional connected ordinary algebra passes the simultaneous integral Cartan equations for a chart of rank one at all six vertices. Two actual injectives on opposite sides have infinite projective dimension.

## Old corner and nontrivial new actions

Write paths in order of travel. Let the old algebra `B` have vertices `0,1,2,s`, the arrows `x_i,y_i,z_i:i→i+1` for `i=0,1`, the arrow `t:2→s`, and relations

    z₀x₁=x₀z₁,     z₀y₁=y₀z₁,     x₀y₁−y₀x₁=z₀z₁.

Put `P_i=e_i B` and let `S_i` be the right simple at `i`. The marks `U₀,U₁` are the cokernels of the injective maps `P_(i+1)→P_i` given by the arrows `z_i`. The old projective dimension rows are

    P = [[1,3,6,6],[0,1,3,3],[0,0,1,1],[0,0,0,1]].

Thus `dim B=26`. Both marks can be realized as consecutive homogeneous pieces of the ordinary polynomial ring in two variables, starting with scalars at their first vertex, ending in degree two or one at vertex 2, and repeating this fibre at `s`. The `x_i,y_i` multiply by the variables, the `z_i` are zero and `t` is the identity.

Write `h=f+g` for the sum of the two new idempotents and take

    Γ=hAh=k(f ⇄ g)/(paths of length three),      p:f→g,  q:g→f,
    C=Γ/rad²Γ.

The socle elements are `u_f=pq,u_g=qp`. The two-vertex quotient `Γ→C` is nonsplit because arrow lifts differ by socle elements and their product remains nonzero. Set `e=1−h`, `L=eAh` and `N=hAe`. The old restrictions of the new injectives are the right `B`-modules

    U_f=U₀⊕U₁⊕S₂²,          U_g=U₁²⊕S₂.

Give their direct sum `U` a left `C` action in right `B`-modules. The map `p:U_g→U_f` multiplies the first `U₁` by `x` into `U₀`, identifies the second `U₁` with the indicated summand `U₁`, and kills `S₂`. The map `q:U_f→U_g` is the identity from the first `S₂` to `S₂` and is zero elsewhere. Both compositions vanish. Put `L=DU` with its resulting two-sided action. Its dimension columns are `(1,3,7,5)ᵗ,(0,2,5,4)ᵗ`.

## A reverse bimodule whose auxiliary cycle cannot have positive degree

Let `V=k²`, with a nonzero Jordan block `J` satisfying `J²=0`. Define a right `B`-module `E` by its fibres `(0,V,V⊕V,V⊕V)`. The arrows `x₁,y₁` are the two standard inclusions, `z₁(v)=(Jv,0)`, and `t` is the identity. Its old relations hold because the fibre at 0 is zero. Its endomorphisms are precisely the maps `a` on `V` and `diag(a,a)` on the later fibres with `aJ=Ja`, hence form the dual number ring `k[ε]/(ε²)`. Write `T` for the endomorphism given by `J`. The kernel and image of `T` coincide with a copy of `U₁`; thus `E` is an indecomposable self-extension of `U₁`.

Form the `(C,B)`-bimodule `M` with `E` at both new vertices and both left arrows given by `T`. Its only idempotent endomorphisms are zero and one: each component is in the local ring `End_B E`, and the two idempotents must agree because `T≠0`.

Let `Z₀` be the radical of `U₀`, of dimensions `(0,2,3,3)`. Put

    Z=Z₀⊕S_s⁴,                 K=U₀³⊕S₀⊕S₁⊕P₂⊕S_s,
    N=(Cf)⊗_k(U₁⊕Z) ⊕ (Cg)⊗_k P₂ ⊕ M ⊕ ({}_C S_f)⊗_k K .

The last new factor is the left simple at `f`. The two left projectives `Cf,Cg` have dimensions one at both vertices, with respectively `q,p` as the unique nonzero arrow. Therefore

    dim N_g=(0,5,10,14),    dim N_f=(4,12,20,25),    dim K=(4,7,10,11).

The reverse bimodule has no grading that keeps `B` in degree zero, keeps primitive idempotents homogeneous, and assigns nonzero total degree to the intrinsic two-arrow cycle. To see this, suppose the degrees of `p,q` are `a,b`; these two one-dimensional arrow corners must be homogeneous. Twist the left action by scaling the arrows by `λᵃ,λᵇ` respectively. Two twists of `M` with parameters `λ,μ∈ℂ×` can be isomorphic only if `(λ/μ)^(a+b)=1`: the component units of `End_B E` have nonzero scalar residues, and the two intertwining equations multiply to this identity on the residues. If `a+b≠0`, the twists of `M` thus contain infinitely many indecomposable isomorphism classes. A graded `N` is isomorphic to every twist of itself by scaling homogeneous summands. Since each twist of `M` is a direct summand of the corresponding twist of `N`, this contradicts Krull–Schmidt for the finite-dimensional bimodule `N`. This calculation concerns gradings with the old algebra in degree zero.

## Both products in the complementary socle

For the product `NL→Γ` take the following diagonal pairings. Let `π_f:N_f→U_f` on the top copy of `U₁` in `Cf⊗(U₁⊕Z)` be multiplication by the variable `y` into `U₀`, and let it vanish on the other components. Let `π_g:N_g→U_g` on the top copy of `P₂` in `Cg⊗P₂` be the quotient `P₂→S₂`, zero elsewhere. For `n∈iN, l∈Li` put

    n l = π_i(n)(l) u_i,       i=f,g.

Set the off-diagonal products to zero. Both maps `π_i` are right `B`-linear, so the pairings are balanced over `B`. They vanish on the left radical action on `N`, and their images in `U` are killed by the left radical action. This gives left and right `Γ`-linearity of the product because both target loops lie in the socle. Set the other mixed product `LN=0`. The two Morita context identities now follow because the image of `NL` annihilates both crossing modules. Both socle loops occur, so `Γ/NL=C`.

The resulting ordinary algebra

    A = [[B,L],[N,Γ]]

is connected. Its dimensions by corners are `26,27,90,6`, for total 149. All four radical actions by the two intrinsic arrows on the two crossing modules are nonzero.

## A concrete chart of rank one at both new vertices

Given any right module `X` over `W=ℂ⟨x,y⟩/(xy−yx−1)`, put `X` at each of the six vertices. The old action uses the indicated Weyl generators, with the three arrows `z₀,z₁,t` acting as identity. Give the right new arrow `p` the identity and `q` the zero map. All of `L` acts as zero. On `N`, use only the summand `Cg⊗P₂`. Both its `g`-top copy and its `f`-socle copy of `P₂` act via the natural map

    X⊗_k P₂ → X_e,      v⊗e₂ ↦ v at vertex 2.

On the terminal fibre it takes `v⊗t` to the same `v` at `s`. This is `B`-linear. Multiplication by `p` on the left maps the specified top copy isomorphically to the socle copy in the direction `g→f`, which matches the identity right action `X_f→X_g`; multiplication by `q` is zero on this summand. Thus the `N`-action is balanced over `Γ`. Both possible mixed products act as zero on these fibres, since `L=0` on them and `pq,qp` act as zero. This gives ordinary modules with nonzero maps from both new vertices into the old ones for every nonzero `X`.

## The simultaneous integral test and the two actual infinite dimensions

Use vertex order `0,1,2,s,f,g`. The right-projective dimension rows form the matrix

    R = [[1,3,6,6,1,0],
         [0,1,3,3,3,2],
         [0,0,1,1,7,5],
         [0,0,0,1,5,4],
         [4,12,20,25,2,1],
         [0,5,10,14,1,2]].

Its Schur complement at `P` is the two-by-two all-ones matrix. Both rational kernels `ker R,ker Rᵗ` have the same generator `u=(4,−5,1,1,−1,1)ᵗ`. Let `d` be the all-ones column of length six. The integer matrix `H` with the first five columns of `R` followed by `d` has determinant one. Hence mapping the first five columns of `R` to those of `Rᵗ` and `d` to zero defines an integral `G`; the common kernel relation with final coefficient one supplies the sixth column identity. Explicitly

    G=[[-111,182,-70,8,28,-37],
       [-109,177,-67,8,28,-37],
       [-66,105,-38,5,18,-24],
       [-70,110,-39,5,19,-25],
       [49,-80,33,-6,-12,16],
       [84,-138,55,-8,-21,28]].

This verifies `G R=Rᵗ` and `Gd=0` simultaneously over the integers.

For the right injective `D(Ag)`, two copies of the old projective `P₂` inflated to `A` split off a kernel of a projective epimorphism by the companion note. Its ordinary dimension row `(0,0,1,1,0,0)` pairs to 2 with `u`. It lies outside the rational projective row space, so it has infinite projective dimension. A finite resolution of `D(Ag)` would force finite projective dimension of each direct summand of that kernel, which is impossible.

For the left injective `D(fA)`, use its projective induced from the new corner via the symmetric socle functional at `f`. On the old component its image in `D N_f` is the image of the dual of `π_f`. Thus it misses the direct summand `D S₁` coming from `K`. Add the old left projective cover `B e₁→D S₁` for this summand and separate covers for the rest, as in the companion splitting proof used over the opposite algebra. In the `B e₁` coordinate the old kernel is `k x₀ ⊕ k y₀ ⊕ k z₀`, three copies of the simple projective `B e₀`. The summand `k z₀` has zero action into the new corner since `N z₀=0`. This equality holds on each displayed summand of `N`: the only ones with an old fibre at 0 are summands of `K`, where `z₀` is zero. In the same induced old left projective `A e₁`, its new component acts back toward the old corner through `LN=0`. Therefore inclusion and projection split off the inflated left `B e₀` as an `A`-module summand of this kernel, even though the other two old kernel coordinates can have nonzero new action. Its dimension vector `(1,0,0,0,0,0)` pairs to 4 with the generator of `ker Rᵗ`, so it cannot belong to the span of the left projective dimension rows. This proves that `D(fA)` has infinite left projective dimension.

By finite-dimensional duality the two regular injective dimensions of `A` are infinite. For arbitrary `N` and products with the same left marks, the companion result concerns the proposed orientation and rankful chart. The certificate of the opposite infinite dimension here uses the specified choice of `K`.

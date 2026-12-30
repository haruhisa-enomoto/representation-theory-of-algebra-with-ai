# A summand of an actual injective syzygy over a nonsplit two-vertex return

Date: 2026-12-04T17:56:38+09:00
Agent: Codex, engineered_asymmetry
Status: proved/agent over the complex field. Write `A` in corners with `B=eAe`, `Γ=fAf`, `L=eAf`, `N=fAe` and `LN=0`. All ordinary modules are right modules unless the action is explicitly indicated.

## An old syzygy in the projective cover of a new injective

Suppose the restriction to `Γ` of the new right injective `I_j=D(Af_j)` is a projective `Γ`-module. Write it as `Q` and choose an isomorphism `Q→I_j f`. Induction gives a map

    Q⊗_Γ fA → I_j.

On `e` its image is a submodule `V` of `U_j=D(eAf_j)`. Suppose `U_j=U′⊕U″` with `V⊂U′`. Let `P→U″` be a finite right `B`-projective cover with kernel `K`. If the map `K⊗_B L→P⊗_B L` induced by inclusion is zero, then finiteness of `pd_A I_j` implies finiteness of the projective dimension of the *inflated* old module `K`.

Indeed construct a projective epimorphism to `I_j` using the displayed map and old induced projective covers for `U′` and `U″`. Choose the old lifts to map into their indicated direct summands on `e` by the ordinary induction-restriction adjunction. This gives an epimorphism on `e`, and the complementary components are already covered by `Q`. In the kernel the `e`-component splits as `K⊕K′`, with `K` in the chosen `P`-coordinate. The action from `K` to the new corner is zero by the tensor hypothesis. The action from the new component of the kernel into the `P`-coordinate is zero as well: inside an old induced projective `P⊗_B eA`, the new component acts by `N` through `LN=0`. Projection onto `K` and inclusion from it thus give right `A`-morphisms splitting the inflated `K` off this kernel. A projective epimorphism differs from a minimal cover only by projective summands. In particular any nonprojective indecomposable summand so obtained occurs in the actual first syzygy. This argument permits arbitrary actions on `L,N` and uses no grading.

## The nonsplit auxiliary quotient and its restrictions

Use the four-vertex old corner `B=B′` and right modules `U₀,U₁,S₂` of the [four-vertex Weyl construction](2026-12-04-171549-integral-weyl-ranks-and-a-terminal-vertex.md). Their dimension rows are `(1,2,3,3),(0,1,2,2),(0,0,1,0)`. In particular `U₁` has projective presentation `0→P₂−z₁→P₁→U₁→0`, and the old homogenizing arrow `z₁` acts as zero on all three modules. Put

    Γ=k(f ⇄ g)/(paths of length three),
    p:f→g,       q:g→f,       C=Γ/rad²Γ.

Thus `Γ` is symmetric: the functional taking value one on the two socle paths `pq,qp` and zero on the other four path basis elements is symmetric and nondegenerate. The map `Γ→C` has no algebra section, since any lifts of `p,q` differ from them by radical-square elements and still have nonzero product.

The two old right restrictions of new injectives are

    U_f=U₀ ⊕ U₁ ⊕ S₂²,         U_g=U₁² ⊕ S₂.

Make `U=DL` a left `C`-module in right `B`-modules. Let `p:U_g→U_f` embed the first `U₁` into `U₀` by multiplication by the old `x` and the second identically into the `U₁` summand. It kills `S₂`. The first map is injective, since on the old `z=0` line it is multiplication by a polynomial variable on the appropriate consecutive homogeneous pieces of `k[x,y]`. Let `q:U_f→U_g` take the first `S₂` isomorphically to the `S₂` summand and kill the other terms. Both maps are nonzero, both mixed composites are zero, and `ker(p:U_g→U_f)=S₂`. Dualizing gives a nontrivial right radical action on `L`. The proof below also applies to any other such action with `ker p⊂S₂` and radical square zero on `L`.

Let `N` be any returning bimodule. For the following conclusion its dimensions and radical actions are unrestricted. Allow every associative reverse product `NL⊂Γ` compatible with the specified modules and `LN=0`. Such a product lands in `rad²Γ`: its image annihilates `L` on the right by associativity, while both one-dimensional off-diagonal arrow spaces act nontrivially on `L`. Each diagonal corner of an image element also has zero scalar coefficient: a diagonal element with nonzero scalar coefficient is invertible on the corresponding nonzero component of `L`. Thus its only possible outputs are the two socle loops.

Choose the socle functional at `g` (coefficient of `qp`) to get `gA→I_g`. Its restriction to `Γ` is an isomorphism by the Frobenius pairing. Its old component is the map `π_g:gN→U_g` given by `π_g(n)(l)=tr_g(nl)`. For `l′∈Lf` at the individual vertex `f`, the product `n(l′p)=(nl′)p` is zero because `NL⊂rad²Γ`. Hence the image of `π_g` lies in `ker p=S₂` in `U_g`. Both copies of `U₁` are disjoint from this image. In their projective covers the kernels are the two copies of `z₁P₂`. They have zero product with `L` since multiplication by `z₁` on `L=DU` is zero. The preceding splitting lemma gives

    pd_A I_g finite  ⇒  pd_A(inflated P₂) finite.

In fact two copies of the inflated `P₂` split off the indicated kernel. One can take the cover minimal directly: the socle functional survives the `A`-top since `rad(A)·qp=0`; add the two old `P₁` cover summands and a `P₂` only if the image in `S₂` vanishes.

## Finiteness forces nonsingular ordinary Cartan for every return

Take `P` for the old projective dimension rows, `L₀` for the two old-to-new dimension columns and `D` for the new diagonal projective rows:

    P = [[1,3,6,6],[0,1,3,3],[0,0,1,1],[0,0,0,1]],
    L₀ = [[1,0],[3,2],[7,5],[5,4]],       D=[[2,1],[1,2]].

Write `R=[[P,L₀],[N₀,D]]` for the full right-projective rows, where `N₀` is arbitrary. If every right injective is perfect, its alternating projective row gives an integer matrix `G` with `G R=Rᵗ`. In particular the rational row spaces, hence also right kernels, of `R,Rᵗ` coincide. If `R` were singular, take a nonzero common kernel vector `(x,v)`. As `P` is invertible, `v≠0` and `x=−P⁻¹L₀v`. The remaining block equations give

    vᵗ D v = (L₀ v)ᵗ P⁻¹(L₀ v) = χ_B(L₀v,L₀v).

For example `N₀ᵗv=Pᵗ P⁻¹L₀v` by the left kernel and `Dv=N₀P⁻¹L₀v` by the right kernel. The finite-pd inflated `P₂` has dimension row `(0,0,1,1,0,0)` in the row space of `R`. Pairing with the same kernel gives `7v_f+5v_g=0`, since that old row is the third projective row of `P`. It follows that `v` is proportional to `(5,−7)`. At that pair the two sides of the preceding equality are respectively `78` and `20`. Indeed `L₀v=5U₀−9U₁+3S₂`, and

    χ_B(aU₀+bU₁+cS₂,aU₀+bU₁+cS₂)=c²−bc−(a+b)².

This contradicts a nonzero common kernel. Thus **finite projective dimension of the entire right `DA` forces an invertible ordinary Cartan matrix for every returning bimodule and compatible product in this family**. It follows that some primitive right injective detects every nonzero Weyl module in any fixed chart with finite free vertex ranks, including rankful complementary fibres: otherwise `G` would kill its nonzero rank column by the hereditary simple Weyl algebra argument, whereas `G` is invertible over `ℚ`. At finite left regular dimension two this also proves symmetry by the known nonsingular-Cartan criterion. At higher dimension this last argument excludes the proposed ordinary Weyl perpendicular; it does not claim general Gorenstein symmetry just from nonsingular ordinary Cartan.

In the [149-dimensional algebra with these marks](2026-12-04-175638-a-149-dimensional-weyl-completion-with-two-infinite-sides.md) the ordinary integral Cartan equations pass, so the forced inflated projective identifies one concrete failed injective. That construction has both actions nonzero on both crossing modules, a nonsplit return quotient, and both socle products nonzero, beyond the radical-trivial hypotheses of counterexample claim 174.

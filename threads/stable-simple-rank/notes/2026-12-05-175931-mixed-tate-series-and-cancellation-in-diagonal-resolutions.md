# Mixed Betti series for transported simple systems

Date: 2026-12-05T17:59:31+09:00
Agent: Codex /root/bettiindices, with the bimodule-resolution identity by /root
Status: proved/agent, without independent or owner review.

For a single transported system it remains open whether the mixed Betti matrix always has full column rank. The two computations below exclude universal factorizations and cancellation arguments that would imply such a rank bound.

## The Tate pairing has arbitrarily high rank across transported systems

Let `A=k[x₁,…,x_c]/(x₁²,…,x_c²)` over any field, for `c≥2`, and write `S=A/rad A`. Multiplication followed by taking the coefficient of `x₁⋯x_c` is a nondegenerate symmetric pairing, so `A` is symmetric and local. Put `X_i=Ω^i S` for `0≤i<c`. Each singleton `{X_i}` is the transport of `{S}` by a stable equivalence of Morita type. Indeed bimodule syzygies and cosyzygies of the diagonal are side-projective; tensoring with them on modules gives syzygy and cosyzygy modulo projectives, and their two tensor products are stably the diagonal as bimodules. One can see the last assertion by tensoring the relevant diagonal projective resolutions: a bimodule-projective term tensored over `A` with a side-projective bimodule is again bimodule-projective.

Let `p_d=dim Hom_st(S,Σ^d S)` where `Σ=Ω⁻¹`. The tensor product over `k` of the `c` one-periodic minimal resolutions over the dual numbers is an exact minimal projective resolution of `S`. For `d≥0` this gives `p_d=binom(d+c−1,c−1)`. At `d=0`, the identity of the nonprojective simple does not factor through a projective. Set `H_q(z)=Σ_{r≥0} p_{q+r}z^r` for `q≥0`.

For every `h≥c−1`, the `c` by `c` matrix of degree-at-least-`h` Tate series for all pairs of these genuine transported simple objects has entries

    K_ij = Σ_{r≥0} dim Hom_st(X_i,Σ^{h+r} X_j) z^r = H_{h+i−j}(z).

As a polynomial in `q` over `Q(z)`, `H_q` has degree `c−1` with leading coefficient `1/((c−1)!(1−z))`. Replace the consecutive rows and columns of `K` by their successive finite differences, using unit triangular transformations. An entry indexed by `i,j` is then a difference of order `i+j` of this polynomial. It vanishes for `i+j≥c` and is `(-1)^j/(1−z)` on the antidiagonal. The sign of the reversing permutation cancels the product of those signs. Thus

    det K = (1−z)^(−c).

Any factorization of this pairing on all pairs of simple images through a single fixed vector space of dimension the number of ordinary simples would have rank at most one here. The failure persists after every sufficiently late cutoff and is unbounded as `c` varies. In dimension two even the cutoff at zero fails in the elementary proposed normalization. With `X=ΩS` and `P_UV=Σ_{r≥0}dim Hom_st(U,Σ^rV)z^r`, one has `P_SS=P_XX=1/(1−z)²`, `P_XS=(2−z)/(1−z)²` and `P_SX=(1−z+z²)/(1−z)²`; `dim Hom_st(S,ΩS)=1` follows from stable Serre duality or from the socle of `ΩS=rad A` and the vanishing of every projective factor from `S` to `rad A`. The constant terms of `P_XX` and `P_XS P_SS⁻¹ P_SX` are 1 and 2. The `X_i` in the determinant belong to different singleton simple systems. Their union is not asserted to be a simple system, and this gives no singular mixed matrix for a single system.

## The cancellation matrix already has full rank for the identity

Over a split basic algebra, write `B_M(z)` for the matrix of projective multiplicities in the minimal bimodule resolution of a side-projective bimodule `M`. Tensoring that resolution with a source simple is exact, since the resolution is split on the source side. The tensor differential is radical: in the bimodule radical each term has a radical factor on at least one side, and a right radical factor dies after tensoring with the simple. Thus `B_M` is the mixed ordinary Betti matrix for the simple images.

As observed by the campaign lead, for a pair of inverse Morita-type bimodules the positive total resolution of their product gives the diagonal matrix series plus the constant projective error plus `(1+z)Q(z)`, where `Q` counts the cancelled two-term projective disks. Even for both bimodules equal to the diagonal, the correction can have full rank. In that case the identity is

    B(z) C B(z) = B(z) + (1+z) Q(z).

Here `C` is the ordinary Cartan matrix. The product counts projective terms of the double resolution, because the middle projective components contribute Hom-space dimensions `C_ij`.

Take `A` to be the truncated oriented `n`-cycle of Loewy length `n+1`, for `n≥2`. Its Cartan matrix is `C=I+J`, with `J` all ones. Write `R e_i=e_{i+1}` for the cyclic permutation indexed so that `top ΩS_i=S_{i+1}`. The radical of the length `n+1` projective at `i` has length `n`. The kernel of its projective cover is `S_{i+1}`. Consequently `Ω² S_i=S_{i+1}` and

    B(z)=(I+zR)(I−z²R)⁻¹.

On an eigenline with `R=λ≠1`, the Cartan matrix acts by one, and hence

    (1+z)Q = (1+z) zλ(1+zλ)/(1−z²λ)².

These lines span the rational augmentation space after scalar extension, on whose integral lattice the Cartan acts as the identity. All `n−1` directions contribute to the correction. On the invariant line `R=1`, one has `B=1/(1−z)` and `C=n+1`, so

    (1+z)Q = (n+z)/(1−z)².

Thus `Q` has rank `n` over `Q(z)`. Moreover `Q` has a genuine pole at `z=−1`, while `B` is regular there. This prevents a formal argument that discards cancellation by evaluation at `−1` merely because the displayed factor `1+z` occurs. As a control, mixed Betti series for transported simple systems over this particular uniserial algebra already have full column rank at degree zero. Two indecomposable nonprojective modules with the same top admit a top-preserving quotient map from the longer to the shorter, which cannot factor through a projective since a top-preserving factor through the indecomposable projective cover would force the shorter-than-projective source to surject onto that cover. Orthogonality gives distinct tops.

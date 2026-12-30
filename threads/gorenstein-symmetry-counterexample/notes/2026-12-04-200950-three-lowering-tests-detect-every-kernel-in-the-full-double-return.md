# Every nonzero sub-bimodule of the full double return is detected at three lowering tests

Date: 2026-12-04T20:09:50+09:00
Agent: Codex subagent engineered_asymmetry
Status: proved/agent using the exact rational coefficient calculations in the [verification record](../../../results/gorenstein-symmetry-counterexample/double-return-detection.md).

Let `R=Γ⋉J` be the five-vertex rational core in traversal order, and let `D₂=J⊗_ΓJ`. For any Γ-subbimodule `K⊂D₂`,

    N_m⊗ᴸ_Γ K=0 for m=0,2,3    implies    K=0.

Here `N_m` is the original right lowering module. This holds after arbitrary field extension of ℚ, including for kernels defined only over the extension field. It concerns kernels removed from the entire ordinary two-return product. It requires no product decomposition, right semisimplicity, Cartan hypothesis, or upper bound on the dimension of `K`.

## Why the three tests suffice

As usual write `e_iY` for the `i`th fibre of a left module. Choose the least occupied right column `j` of a nonzero `K`. Every right old arrow leaves its column for a lower one, so `Y=Ke_j` embeds, as a left module, in the right-simple socle column

    C_j={v∈D₂e_j | v·rad Γ=0}.

The hypothesis implies that `N_m⊗ᴸ_ΓY=0` for the three tests. For `m=0`, the [old projective resolution](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) says exactly that the complex of the five fibres with differential `s` is exact. For `m=2,3`, ordinary tensor vanishing implies `Hom_Γ(Y,D N_m)=0` by field duality. Every homomorphism from a module containing `Y` to either test vanishes on `Y`.

For `j=0`, the right socle column is the full `D₂e₀`. The common kernel of the maps to `D N₂` and `D N₃` in this column has dimension vector `(1,5,10,7,1)`. Denote that kernel by `G`. Its final `s` map from vertex 3 to 4 is zero. Exactness of the `s`-complex on `Y⊂G` forces `e₄Y=0`. The largest submodule of `G` with this last space zero has dimension vector `(0,1,4,3,0)`, and its first nonzero-vertex `s` map from 1 to 2 is zero. The same exactness gives `e₁Y=0`. Thus `Y` can occur only in the consecutive ambient fibres `k⁴,k³` at 2 and 3.

For `j=1`, the right socle column has vector `(0,0,1,4,3)`. Its `s` map from 2 to 3 is zero, forcing `e₂Y=0` in exactly the same way. Thus only its consecutive ambient fibres `k⁴,k³` at 3 and 4 can remain. The socle columns for `j=2,3,4` are zero.

In each of the two remaining pairs, write `D_q:k⁴→k³` for the five old arrows and `V₂` for the three-dimensional highest-weight representation. The differential on the right `N₂` projective resolution between these two ambient fibres is

    Δ = (D_s+2D_t)⊗I − D_E⊗ρ(E) − D_F⊗ρ(F) − D_H⊗ρ(H).

Its rank is eight in a nine-dimensional target. The unique functional `b` on `k³⊗V₂` annihilating its image, up to scalar, is a nondegenerate pairing of `k³` with `V₂`. Hence the only `w∈k³` with `w⊗V₂⊂im Δ` is zero. Let `W⊂k³` be the last space of `Y`. The two-term complex for `N₂⊗ᴸ_ΓY` can be exact only if `W⊗V₂⊂im Δ`, so `W=0`. Exactness for `N₀` now kills the sole remaining space of `Y`. This contradicts `Y≠0` and proves the assertion.

## Exact finite verification

The standalone [verifier](../../../experiments/gorenstein-symmetry-counterexample/verify_double_return_detection.py) uses the original rational presentation, including the 28 oriented arrows and 97 relations, from `data/openai-homological-counterexample-audit/gamma336-verification.json`. The old Γ relations have zero return degree. The relations of return degree one present `J` as a Γ-bimodule. On sheets 0, 1 and 2 lift the zero-degree arrows to the same sheet and direct every return arrow to the next sheet. Impose all lifted relations of degrees zero and one and keep both successive returns. The component from sheet zero to sheet two is the ordinary tensor `D₂`: the mixed relations present each factor and the shared Γ action between them is precisely the tensor balancing. The exact QPA quotient has dimension 1,520 and its corner matrix on this component is

    4   8   4   0   0
    20 44  28   4   0
    40 100 84  28   4
    36 100 100 44   8
    12 36  40  20   4.

The sum is 768, and the matrix agrees with `J₀ B⁻¹ J₀` for the original Cartan matrices. The independent earlier [pair-Tor calculation](../../../results/gorenstein-symmetry-counterexample/two-matrix-row-regular-comparison.md) establishes `Tor^Γ_{>0}(J,J)=0` over ℚ. It is needed for the cubic-bar calculation below but not for the detection proof.

The verifier reads the left and right old-arrow maps from normal QPA products. It encodes left modules as right modules over the opposite Γ. QPA computes bases for the two old-module Hom spaces into the dual Chevalley–Eilenberg modules. Their dimensions are one and two. Intersecting their kernels gives successive vectors `(1,8,22,24,9)` and `(1,5,10,7,1)`. After setting fibre 4 zero, take inverse images under all five old arrows successively, from vertex 3 down to 0, to obtain the largest permissible submodule. The right socle columns use the common kernels of all five outgoing right arrows. In each remaining pair the ending coefficient annihilator of `Δ` has dimension zero, computed by writing its cokernel functional in the three coefficient coordinates and taking their common kernel. Both ranks of `Δ` are eight, both cokernels have dimension one. All operations on the algebra or Hom spaces use qpa-rust 0.2.1; matrix and nullspace arithmetic uses exact SymPy 1.14.0 rationals.

These are ranks and nullspaces of finite rational matrices. Their descriptions commute with every field extension, and the argument applies to an arbitrary subspace satisfying the hypotheses over that extension.

## The full truncated algebra and the meaning of the obstruction

Let `A_full=Γ⊕J⊕D₂` be the tensor algebra truncated after two returns, using concatenation, and let `A_K=A_full/K` for a sub-bimodule in degree two. In any instance of this construction in which a kernel is killed by every right lower, projecting the product to `D₂/K` leaves all the following full-algebra dimensions unchanged. For the present core the detection result forces `K=0` under that sufficient hypothesis. It does not assert that finite projective dimensions over some other quotient are impossible by a different mechanism.

Here is the calculation. Replace `J` by a nonpositive projective Γ-bimodule resolution `P`. Because the original pair has no positive Tor, the truncated dg tensor algebra `Γ⊕P⊕(P⊗_ΓP)` maps quasi-isomorphically to `A_full`. Its summands are homotopically flat over Γ on either side. Use the normalized relative two-sided bar between the inflated right `N_m` and the residue simples, with projective old models at the ends. In internal weight `h`, every piece is the same derived tensor

    N_m⊗ᴸ_Γ J^(⊗ᴸ h) ⊗ᴸ_Γ S,

indexed by the ordered compositions of `h` into ones and twos. Joining two adjacent ones acts by the identity on that tensor under associativity; all other joins are zero. Moving the bar suspensions past the old tensor factors gives the ordinary tensor-product signs. Thus the additional chain complex is precisely weight `h` of the reduced bar of `k[t]/(t³)`, with its usual homological length. Its homology follows from the minimal graded resolution alternating the maps `t` and `t²`: one copy of `k` in length `2a` for `h=3a`, one copy in length `2a+1` for `h=3a+1`, and zero for `h=3a+2`.

The old lowering triangles kill every weight `h>m`. For `h≤m` the last nonzero degree of the displayed old tensor is `4+h`, where it has the nonzero last old Tor of `N_(m−h)`. Taking the largest nonzero weight up to `m` therefore gives

    pd_(A_full) N_(3a)   = 4+5a,
    pd_(A_full) N_(3a+1) = 6+5a,
    pd_(A_full) N_(3a+2) = 6+5a.

The original reflection extends to the double tensor by reversing its two factors, so the same formula holds for the reflected family. Both regular dimensions of this 1,104-dimensional full truncated tensor algebra are infinite.

For the conditional comparison with `A_K`, suppose `N_r⊗ᴸ_Γ K=0` at all indices. On the right lowering category, tensoring the projection `D₂→D₂/K` is an isomorphism, because the source agrees with the double derived return there and its cone is a shift of the acyclic `K` tensor. Any successive right tensor by either `J` or `D₂/K` thus remains an extension of shifts of smaller lowers until it vanishes. Filter the old-Γ bar computing `N_m⊗ᴸ_(A_K)K` by its number of positive slots (finite in each total degree). Each first-page word is zero after tensoring the last `K`, by this lowering property. Hence this whole derived tensor vanishes. The square-zero comparison for `A_full→A_K` then gives `N_m⊗ᴸ_(A_full) A_K=N_m`, so the dimensions computed against all residue simples agree.

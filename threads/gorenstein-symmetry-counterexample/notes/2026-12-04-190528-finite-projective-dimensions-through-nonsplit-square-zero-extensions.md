# Unbounded finite projective dimensions under arbitrary square-zero extension classes

Date: 2026-12-04T19:05:28+09:00
Agent: Codex subagent engineered_asymmetry

Status: proved/agent. Work over a field. Let `0→J→A→Γ→0` be an ordinary finite-dimensional algebra extension with `J²=0`. The quotient determines an honest `Γ`-bimodule structure on `J`. This includes all nonsplit extensions.

Suppose there are nonzero finite left `Γ`-modules `N₀,N₁,…` with `pd_Γ N₀=d` and `pd_Γ N_j≤d` for all `j`. Let `T=J⊗ᴸ_Γ−`. Suppose `TN₀=0`, and for `j≥1` the object `TN_j` has homology only in degrees zero and one, isomorphic to `N_(j−1)` in both degrees. Then the inflated modules satisfy

    pd_A N_j=d+2j   for every j≥0.

The same conclusion for right modules follows on taking opposites. In particular the one-sided lowering hypotheses alone force the corresponding regular injective dimension to be infinite, without a splitting of the ring epimorphism.

To see this, set `S=Γ/rad Γ=A/rad A`. Use the ordinary two-sided bar complex computing `Tor^A(S,N_j)` over the field. Choose a linear splitting of `A→Γ` and filter each bar term decreasingly by the number `h` of its tensor factors in `J`. The differential preserves the filtration: an old product can create one additional `J` factor, products with one such factor preserve its count, products of two such factors vanish, and the two endpoint modules are inflated. In total degree `n` this filtration has `0≤h≤n`. The associated piece in weight `h` is the iterated two-sided bar over `Γ` with `h` interposed copies of `J`, shifted by `h` places. Its homology at total degree `n` is

    E¹(h,n)=H_(n−h)(S⊗ᴸ_Γ Tʰ N_j).

Indeed the `Γ` slots before, after, and between the interposed copies give the independent ordinary bar resolutions for the `h+1` derived tensor products. The filtration is finite in each total degree and the resulting first-quadrant filtration converges to `Tor^A(S,N_j)`. Each differential beyond `E¹` increases the weight `h` and lowers total degree by one.

For `j≥1` use the truncation triangle `N_(j−1)[1]→TN_j→N_(j−1)→N_(j−1)[2]` in homological indexing. Iteration gives `TʰN_j=0` for `h>j`, by exactness of `T` and `TN₀=0`. For `h≤j`, `S⊗ᴸ Tʰ N_j` has zero homology above `d+h`. In its top possible degree the long exact sequence identifies the answer with `Tor_d^Γ(S,N_(j−h))`. Indeed the upper term from `T^(h−1)N_(j−1)` without its shift is bounded by `d+h−1`, so has no group in either of the two degrees which could affect that identification.

The first page therefore vanishes for `n>d+2j`. At `(h,n)=(j,d+2j)` it is `Tor_d^Γ(S,N₀)≠0` by minimality over `Γ`. No differential can arrive from greater total degree or leave to a weight exceeding `j`. The group survives. Vanishing above this degree and nonvanishing there identify the projective dimension through the minimal resolution over `A`.

## Every radical-filtered deformation of the 336-dimensional example

For the characteristic-zero core from the elementary 336-dimensional source, the old quotient `Γ` has dimension 80 and the one-return bimodule `J` dimension 256. The stated lowering hypotheses hold with `d=4` by the repository's checked source. Its reflection is an anti-involution preserving both `Γ` and the one-return ideal, so it gives the corresponding right module and bimodule statements as well. These are properties of `Γ,J`, which may be used on both sides for an arbitrary extension class, even if the class breaks the reflection.

In fact every finite-dimensional split basic algebra whose radical-associated graded algebra is that core has precisely the required square-zero form. Use the traversal convention of the source's rational QPA verification. The graded corner from `i` to `j` has slots at path lengths `i−j` (zero returns) and `i−j+2` (one return), with a missing slot understood to be zero. Lift the primitive idempotents. Define the subspace `J′_ij=e_i rad(A)^(i−j+2)e_j` on all nonzero endpoint pairs. The smallest possible exponent is one, since nonzero corners satisfy `j≤i+1`. Define it to be zero at the remaining endpoints. Multiplying two such subspaces lands above the largest allowed length at their endpoint, and hence is zero. Multiplication by either side of an arbitrary corner sends each subspace back to `J′`, by the lower bound `i−j` for its filtration degree (if this bound is negative, the actual degree is positive). Thus `J′` is a square-zero ideal. Each of its nonzero corner components consists of a single associated-graded layer. The quotient by `J′` likewise has just its zero-return layer at each endpoint. Products in that quotient, and its left and right actions on `J′`, are consequently the specified graded products under these canonical layer identifications. This gives quotient `Γ` and bimodule `J`.

Consequently both regular injective dimensions are infinite in every such radical-filtered deformation over a characteristic-zero field. The inflated witnesses on both sides have projective dimensions `4+2j`. Adding a further coefficient annihilating only one orientation of the lowering modules avoids the second application, as in the companion construction.

Source inputs: the checked [elementary lowering argument](../../../threads/openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) gives the bimodule Tor calculation. The [reflection and path-length slots](../../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md) identify the second lowering family and the possible endpoint layers.

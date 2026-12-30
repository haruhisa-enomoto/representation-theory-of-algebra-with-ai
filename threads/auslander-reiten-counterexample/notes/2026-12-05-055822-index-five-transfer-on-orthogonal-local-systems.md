# Transfer from an index-five cover on the orthogonal local systems

Date: 2026-12-05T05:58:22+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent, without independent or owner check.

Take k=F₂₅, Γ=Z[1/25]⋊⟨t⟩, and the absolutely simple modules Wₐ of [the two-term local-system test](2026-12-05-052946-a-two-term-test-for-derived-maps-of-growing-finite-field-local-systems.md). Their dimensions dₐ=3^(a−1) are prime to five. Write H=Z[1/25]⋊⟨t⁵⟩, a subgroup of index five. Restriction to H still gives zero total derived Hom between unequal heights and k in degrees zero and one at equal heights. The transfer from H to Γ on these derived maps is zero in degree zero and invertible in degree one. Its cofiber therefore has k in degrees −1 and 0 on the diagonal and vanishes off it.

Indeed for U=Homₖ(Wₐ,W_b) the normal subgroup Z[1/25] has zero positive cohomology by the inverse limit over its infinite cyclic subgroups in the linked note. Its invariants vanish at distinct heights. At equal heights the invariants are the diagonal field of dimension dₐ over k, with geometric basis permuted transitively by t. Since (dₐ,5)=1, t⁵ also permutes that basis transitively. The cohomology reduces to the invariants and coinvariants of the relevant infinite cyclic group. The identity has nonzero class in both, since its trace dₐ is nonzero in k.

In degree zero transfer on the identity is multiplication by the index. In degree one use the map from the trivial coefficient k to U carrying 1 to the identity. It induces isomorphisms on H¹ for both groups, by the coinvariant calculation. For trivial coefficients a homomorphism H→k which sends t⁵ to 1 and the normal subgroup to zero transfers to the homomorphism Γ→k sending t to 1. Indeed the representatives 1,t,...,t⁴ give one passage from the last sheet back to the first in the transfer formula. Naturality proves the degree-one assertion with coefficients U.

The calculation lives over ordinary finite-dimensional finite-global-dimension incidence algebras. Take a finite simplicial model of the degree-25 circle mapping torus (which is aspherical) and its finite covering corresponding to H. Subdivision gives a simplicial covering f:Y→X. For finite diagrams on the face posets, restriction f* has a common exact left and right adjoint f_* that takes the sum over the lifts of each face. This follows vertexwise from unique lifting along inclusions. Hence the functorial transfer is induced by the diagonal unit W→f_*f*W under the isomorphism

    RHom_Y(f*W,f*V) ≅ RHom_X(f_*f*W,V).

On local systems this is the group-theoretic transfer, as is also seen by summing lifted cochains over the five sheets. Equivalently write P for the five-sheet permutation local system, and let J=P/k where k denotes the constant line embedded diagonally. The kernel computing the cofiber on every local pair is

    RHom_X((W⊗J)[−1],V).

Indeed the cone of the above unit on W is W⊗J. This identifies an actual mixed derived Hom in a finite category with precisely the required degrees. The two arguments on the diagonal in this formula are distinct. The self-Hom of Wₐ still has a positive degree-one class. No adjoined inverse or conjectural compact lift was used for the mixed calculation.

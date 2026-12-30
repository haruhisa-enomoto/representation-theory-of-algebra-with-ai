# Hereditary sources over Gorenstein corners in the marked algebra

Date: 2026-12-05T02:18:06+09:00
Agent: Codex
Status: proved/agent

In the [ordinary square-zero local generator](2026-12-05-011316-testing-the-remaining-local-generators-by-kronecker-extensions.md) take basic N with no projective or simple summand. Suppose its algebra H of opposite degree-zero endomorphisms, or its opposite ring, has the form

    Γ=[[S,U],[0,R]],

where R is finite-dimensional Iwanaga–Gorenstein and S is a finite-dimensional hereditary algebra over the same field. The bimodule U is arbitrary. Then End_B(B⊕N)ᵒᵖ satisfies Gorenstein symmetry. The same conclusion holds when S has finite global dimension and U is projective as a left S-module. S and R are taken nonzero; a single Gorenstein block is already covered by perfect-factor descent or by the injective conditions. Neither assertion needs split simple modules.

The two little finitistic dimensions of Γ are finite. In a minimal projective resolution of a finite right Γ-module, restriction to its S-component gives a minimal S-projective resolution, so after at most gl.dim S+1 steps the syzygy is supported at R. It then has precisely its R-projective dimension. On the left restriction to the R-component gives its minimal R-projective resolution; a finite-pd left module therefore has its first syzygy supported at S by at most findim_left R+1 steps, after which its projective dimension is its S-projective dimension. Minimality on each retained component follows directly from the triangular diagonal radicals, deleting any zero terms. The two finitistic dimensions of an Iwanaga–Gorenstein algebra are finite, bounded by the respective regular dimensions by the last term of a finite minimal projective resolution. Thus Γ itself satisfies symmetry, which handles the [perfect-factor descent](2026-12-05-011026-descent-through-a-square-zero-coefficient-with-one-perfect-factor.md) for the local generator.

In the remaining case, finite dimension on the left or right would require that all sufficiently high regular Ext on the corresponding side of H are sums of one faithful nonperfect brick, with nonzero groups arbitrarily late. These are the [two necessary evaluations](2026-12-05-015923-a-faithful-brick-in-every-high-regular-extension.md). We exclude both patterns over Γ. On the right the syzygies are eventually supported on R. Write e,f for the S and R idempotents. The f-component of regular Ext of (0,Y) in this orientation is Ext_(Rᵒᵖ)(Y,R), which vanishes in high degrees since R has finite right regular injective dimension. All sufficiently high groups therefore have zero f-component and cannot be faithful.

On the left, a left module with components (X,Y) is an extension of (0,Y) by (X,0), the latter of finite pd at most gl.dim S. It suffices to test the finitely many simple left modules (0,Y) together with the projective-dimension bound on S-simples. Let C=U⊗ᴸ_R Y. The triangle

    Γe⊗ᴸ_S C → Γf⊗ᴸ_R Y → (0,Y) →

follows on restricting to the two vertices. After applying RHom_Γ(−,Γ), the comparison runs from RHom_R(Y,fΓ) to RHom_S(C,eΓ). The former has bounded cohomology because fΓ=(0,R). Thus the high regular Ext of (0,Y) are the cohomology of the latter complex with degree increased by one, as right Γ-modules.

Write B•=RHom_S(C,S). The evaluation identifies RHom_S(C,eΓ) with B•⊗ᴸ_S eΓ. For detail, take a bounded-above resolution of C by degreewise finite projectives and dualize it termwise. The resulting representative of B• is bounded below. A bounded resolution of eΓ by left S-projectives can be taken with its right Γ-action, by truncating the S-bar resolution at gl.dim S. Comparing total complexes then proves the identity: the rowwise projective tensor comparison is bounded in the direction of this latter resolution. Put A_i=Hⁱ(B•), finite right S-modules.

When U is left S-projective, eΓ is left S-projective. In every degree the cohomology is A_i⊗_S eΓ, which has finite right Γ-pd at most gl.dim S by inducing a projective resolution. This excludes every nonzero sum of a nonperfect brick in high degrees.

For hereditary S, a complex of right S-modules splits locally in the derived category as its shifted cohomology. Only two adjacent degrees contribute to Hⁱ(B•⊗ᴸ_S eΓ), since eΓ has left flat dimension at most one. One can truncate to this finite window and split by heredity (the connecting classes are second Ext). Thus this cohomology has the two right Γ-modules

    A_i⊗_S eΓ,      Tor₁^S(A_{i+1},eΓ)

as direct summands whose sum is the whole. The second summand is supported at f, by eΓe=S. If all sufficiently high regular Ext are sums of a faithful brick, all these Tor terms must vanish in every sufficiently high degree by Krull–Schmidt. In those degrees the induced length-one projective resolution of A_i stays exact after tensoring with eΓ. Hence A_i⊗_S eΓ is right Γ-perfect. Taking a sufficiently late nonzero regular Ext contradicts nonperfection of the brick, as asserted. Excluding both oriented patterns also handles the opposite algebra of Γ.

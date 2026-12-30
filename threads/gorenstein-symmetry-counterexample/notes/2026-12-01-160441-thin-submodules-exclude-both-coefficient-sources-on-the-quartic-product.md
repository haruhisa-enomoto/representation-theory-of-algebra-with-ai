# Thin submodules exclude all source changes for the two fixed quartic-product quotients

Date: 2026-12-01T16:04:41+09:00
Agent: Codex
Status: proved/agent. Independent audit and owner check are pending.

Keep the base, the two original coefficient sequences and the last two quotient modules of the [1,904-dimensional rational algebra](2026-12-01-153344-the-number-of-coefficients-needed-on-the-quartic-product.md). Both regular dimensions are infinite for every pair of ordinary epimorphisms onto those last two modules. This includes nonsplit maps and kernels with coupled actions of the two old factors.

## A family of thin submodules

Write C for the quartic algebra and D for the path algebra with arrows a:1→2, b:2→3 and c:1→3. Use the old radical m=M⊠R, with R given by three identity arrows, and the second new quotient K₂=W⊠S₃. One summand of W is Y, of dimension vector (6,2,0). Write q:Z→K₂ for the corresponding epimorphism and Z₀ for its restriction to C⊗D. Suppose that the left regular dimension is finite. By the [terminal and parity calculations](2026-12-01-155348-an-odd-source-space-is-forced-on-the-quartic-product.md),

    RHom(m,Z₀) ≅ ℚⁿ in degree zero,       n odd and positive.

Extend scalars to an algebraic closure. Substitute the [quartic family](2026-12-01-153205-a-quartic-base-and-a-growing-regular-resolution.md) Mₓ of thin modules for M in this test. The higher Ext groups vanish on an open neighborhood of M, by upper semicontinuity of the ranks defining cohomology. One can use the finite relative bar resolution over the vertex idempotents since the quiver is directed, and trivialize the universal kernel line locally. The Euler pairing is constant on the family. Thus Hom(Mₓ⊠R,Z₀) has dimension n on this open set.

Write A₁,A₂,A₃ for the three C-modules in Z₀, with D-arrow maps a,b,c. Any morphism Mₓ⊠R→Z₀ is determined by f:Mₓ→A₁ such that (c−ba)f=0. Its first component embeds into the C-module

    T = ker(d:A₁⊕A₂→A₃),        d=(c,b),

by f↦(f,−af). As Mₓ is generated at its first C-vertex, a nonzero such f restricts nontrivially to the first two C-vertices.

Finite left dimension also forces precomposition by q to be surjective in every degree into Y⊠S₃. Indeed a failure for that summand of K₂ would give a shift of K₂ as a direct summand of GK₂ by the [fiber test](2026-12-01-142549-cycles-of-quotient-modules-in-the-regular-resolution.md). Since RHom(L,Y⊠S₃)=0 and the target is inflated by zero at the sink, both sides of the precomposition map are computed on the old restriction. The standard two-term resolution of a representation of the acyclic D-quiver identifies this map with

    RHom_C(W,Y) → RHom_C(cone d,Y).

In fact the only arrow terms of this resolution seen by the target at vertex three are b and c. The map cone d→W factors through the ordinary cokernel of d because q₃d=0.

Restrict C to the four-arrow Kronecker quiver on its first two vertices, and denote restriction by a bar. Extension of Y by zero at the last vertex is right adjoint to this exact restriction, so the same calculation applies in the hereditary Kronecker category. There the truncation triangle of the restricted cone splits, its two terms being ker(d̄)[1] and coker(d̄). The splitting obstruction belongs to Ext². Since the comparison factors through the cokernel, surjectivity in every degree forces

    RHom(T̄,Ȳ)=0.

For a Kronecker module of vector (u,v), its Euler pairing with Ȳ is 2(v−u). Consequently T̄ has equal dimensions at the two vertices. Every submodule of T̄ of vector (u,v) satisfies v≥u, since Ext¹ from this submodule to Ȳ vanishes by heredity and the exact sequence for the submodule.

A module with these two dimension properties admits nonzero maps from only finitely many thin Kronecker modules of vector (1,1) with nonzero arrow tuple α, up to scaling. Indeed the image of a nonzero map from such a module must have dimension (1,1), since (1,0) is excluded by the submodule inequality and the source is generated at vertex one. The quotient by this image still has both dimension properties, by taking inverse images of submodules. Thin modules for different projective tuples have zero Hom between them. Induction on the common vertex dimension gives the asserted finiteness.

But the first arrow tuple of Mₓ defines a nonconstant morphism from the geometrically irreducible quartic to projective three-space. Its values at the three coordinate points already differ. Its image on any nonempty open set is therefore infinite. The maps into T̄ furnished above contradict the finiteness assertion. This proves infinite left dimension, and the right side is infinite by the original twist criterion.

## A restriction that depends only on the quotient classes

Even if the two additional quotient modules are replaced by other old-supported modules with the same dimension vectors, the second epimorphism cannot split in a successful example. For any such choice the class k₂ is cyclic on the nine old coordinates for the modified adjoint G, over ℚ. Indeed it is cyclic modulo two for the original matrix in the parity calculation. The k₁ correction vanishes there, and a correction with image in the line spanned by k₂ leaves every successive cyclic span unchanged.

More generally suppose J is a summand of the second source on which its epimorphism is zero. For finite left dimension one must have RHom(J,GʳK₂)=0 for all r≥0. Otherwise Gʳ⁺¹K₂ contains a shifted K₂ by the fiber formula, and successive iteration never terminates. The Euler functional of J therefore vanishes on the full old lattice by cyclicity. For a split epimorphism take J to be its whole kernel. Its effective old class must then be zero since the old Euler matrix is invertible. This makes the second source have the same effective class as K₂, contrary to the nonzero residue required by the [parity calculation](2026-12-01-155348-an-odd-source-space-is-forced-on-the-quartic-product.md). That residue follows from numerical nilpotence alone, which is required here since the original tested classes together with the two new quotient classes generate the full rational orbit span.

## Canonical implications

Changing the actual module structure of at least one of the two fixed quotients is necessary. Changing the second quotient while retaining its class removes the thin-submodule argument if the summand Y is lost, but any split second row is still excluded. A summand discarded by a nonsplit row is subject to the same Euler test whenever its quotient is cyclic.

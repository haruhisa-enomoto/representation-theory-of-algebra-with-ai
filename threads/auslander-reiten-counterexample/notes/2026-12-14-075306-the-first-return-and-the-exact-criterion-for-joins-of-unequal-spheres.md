# A short calculation of the first return and the exact test for joins of unequal spheres

Date: 2026-12-14T07:53:06+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. The argument is theoretical.

This records two steps from the course edition of the book. They use the [ordinary periodic construction](2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md), the [comparison of joins](2026-12-13-230745-one-diagram-computes-the-ordinary-and-singular-endomorphism-algebras-of-a-join.md) and the [image of the characteristic map](2026-12-14-003519-a-join-has-a-hochschild-lift-exactly-when-at-least-one-sphere-does.md). Finite modules are right modules over finite-dimensional algebras over a field k. Shifts use cohomological conventions. Bar positions are homological.

## A quotient of the ordinary bar for the first two returns

Take the construction of claim 124. Write d=m+3, t=m+2, T for the quotient algebra, and

    L = [ T′  F ],    T′ = T ⊕_α J,   GF = 0,   J = FG.
        [ G   B ]

Write S for the diagonal product of fields of B and b for the strictly upper ideal. The coefficient sequence is

    0 → T ─ι→ K_m → ⋯ → K₀ ─μ→ J → 0,
    K_i = F ⊗_S b^{⊗_S i} ⊗_S G.

Its first arrow sends 1 to z. The consecutive connecting maps send the square-zero multiplication defect α to η in HHᵈ(T). Use the normalized relative bar C for T ⊗ᴸ_L T over ke ⊕ S, e the old vertex. Put D equal to the normalized bimodule bar resolution of T. The linear section s of T′ separates the old letters s(a) from letters in J. A visit is one J-letter or a string F | b | ⋯ | b | G. Use

    W₁ = J,  W_{i+2} = K_i,  d_W = −μ or −d_K.

The map of graded bimodules C → D ⊕ W sends a word of old letters to its underlying bar word. A sole visit with no other letters goes to W, absorbing the two outside coefficients. All other words go to zero. On D ⊕ W use the two diagonal differentials and just the component −α from D₂ to W₁. Its square is zero by the cocycle identity.

This is a surjective chain map. Two visits cannot combine, by GF=GJ=JF=J²=0. A word consisting of one visit and a single old letter has two faces removing that letter. After absorption their images cancel by the left or right action. All faces of the remaining mixed words stay in the kernel. On pure old words only a pair can project the section error to W. On a sole visit the end actions vanish and the first internal face has minus sign. This proves compatibility, including for visits of length one.

The quotient has homology T at 0 and t only. It retains both corresponding homology groups of C. At 0 this is augmentation. At t the cycle [z] maps to ι(1), and the periodic projective resolution in claim 124 gives the required dimension upstairs. The intervening groups are zero. Thus to read the first d-extension one can use this two-summand quotient. Choose normalized lifts

    μβ₀ = α,       d_K β_i = ∂β_{i−1}   (1≤i≤m),         ∂β_m = ιη,

choosing the resulting representative for η. Lift D into the quotient by the graded inclusion with corrections (−1)^{i+1} β_i in degree i+2. In degree two the correction has differential α. Each subsequent correction makes the next square commute, leaving discrepancy (−1)^{m+1} ιη in degree t+1. Identify the first homology generator with w=(−1)^{t+1}z. In that coordinate the first extension is η, including m=0. This replaces keeping track of all decompositions of a bar word for this step. It works with the smaller faithful column of claim 126 as well.

## The test for spheres of different dimensions

An ordinary a-sphere V over R has bounded regular dual and ordinary self-Ext k in degrees 0 and a only, a≥1. Let h(V)=sup{j : Extʲ_R(V,R)≠0} with empty supremum −∞. Write E, I, S for the ordinary, finite-support and singular complexes of self-maps of a projective resolution, in the triangle I → E → S with localization ℓ:E→S.

**Theorem.** Let Vᵢ be ordinary aᵢ-spheres, 1≤i≤s, s≥2. Suppose d=Σᵢ(aᵢ+1)−1 is odd, char k=0 and at least one top class lifts to Hochschild cohomology. For any parenthesization of the join take its path quotient from claim 124 for any top lift. Write N for the inflation. For j≥0 the syzygy ΩʲN violates ARC if and only if both conditions hold:

    H^{≥aᵢ} I(Vᵢ) = 0 for every i,
    j ≥ 2 + max_{∅≠U⊆{1,…,s}} Σ_{i∈U} (h(Vᵢ)−aᵢ).

All sums containing −∞ are taken as −∞. Such a lift exists by claim 37 and the join has the stated dimension by claim 28. If h(Vᵢ)≤aᵢ the local test is just Vᵢ⊗_{Rᵢ}Ext^{aᵢ}(Vᵢ,Rᵢ)=0, by taking the highest possible cohomology of Vᵢ⊗ᴸ_{Rᵢ}RHom(Vᵢ,Rᵢ). The faithful column variant is allowed for d=3.

**Proof.** Write X for the join over T. The [insertion calculation](2026-12-13-230032-inserting-a-relation-in-an-ordinary-resolution-gives-the-path-fibration.md) in period t=d−1 uses a map C[t]→C multiplying by r on return r. This gives the triangle C[t]→C→T→C[d]. Its first connecting class is η. After tensoring with X and mapping into X, the connecting map from End_L(N)=k to Extᵈ_T(X,X) sends the unit to ±η_X. It is an isomorphism. Exactness first kills all positive self-Ext of N through degree d and then gives the same vanishing by recurrence with step t. N has infinite projective dimension by Tor. The regular dual formula of claim 124, or claim 126 with G=D(Tp), gives the exact regular test j≥h(X)−d+2.

Once the regular test holds, positive self-maps of ΩʲN in the singularity category equal its positive ordinary self-Ext. This follows from finite support being given by the derived tensor with its regular dual, now in degrees ≤0. In the singularity category ΩʲN is N[−j]. The triangle of N and its ordinary self-orthogonality identify its positive singular maps with H^{≥2}I(N), with indices shifted by one. By the regular comparison formula

    I(N) ≃ ((N ⊗ᴸ_L T) ⊗ᴸ_T RHom_T(X,T))[d−2].

The copies of X in the fibre occur at homological positions rt. The first contributes I(X)[d−2]. Each further copy has top degree at least two below the first, so the top nonzero group persists, and acyclicity on the base gives acyclicity upstairs. Indeed, truncate the fibre at rt, then the discarded part tensored with a bounded-above projective representative of the dual is bounded above by h(X)−(r+1)t before the shift. Hence the exact second test is H^{≥d}I(X)=0.

On one a-sphere, H^{≥a}I=0 iff ℓ is an isomorphism in all degrees ≥a−1. Exactness gives every implication except possible injectivity at a−1. For a>1 its source is zero, and for a=1 the unit must survive because the degree-one generator does. Apply this to X and use claim 30 for the reduced comparison arrows (bars are cones of the units):

    ℓ̄_X ≃ (ℓ̄₁ ⊗ ⋯ ⊗ ℓ̄_s)[1−s].

We need the unshifted tensor to be bijective from degree Σaᵢ−1 on. Ordinary reduced cohomology is just the tensor of the top lines, so each top generator must survive. In particular all inputs are nonperfect, and reduction on singular cohomology just removes a scalar unit. Any extra class of degree ≥aᵢ−1 in factor i gives an extra tensor in the forbidden range by tensoring with the other top lines. Conversely if every extra class is at least two degrees below the top of its factor, every extra tensor is at least two degrees below the top. This uses the ordinary direct-sum Künneth formula over k. Apply the individual comparison once again.

Finally by claim 31 the excess of height over sphere dimension on joining two factors of excess x,y is max{x,y,x+y}. These alternatives pick a nonempty subset in the left subtree, the right subtree, or both. Induction yields the subset formula, independently of parentheses.

## Canonical implications

The first calculation is a shorter proof of an existing step of claim 124. The last part strengthens that claim's criterion from circles to arbitrary positive sphere dimensions with odd total join dimension. The claim for two circles also has independent realization content in claim 120.

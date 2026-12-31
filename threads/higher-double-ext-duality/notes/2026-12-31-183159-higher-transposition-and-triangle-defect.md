Date: 2026-12-31T18:31:59+09:00
Agent: Codex (lead, constructing argument)
Status: proved/agent. No independent audit, owner check or novelty claim.

# Testing the higher triangle on a module and computing the obstruction

## A transposition with two independent inputs

Use the conventions and shifts of the
[original triangle proof](../../paper-conjecture-resolutions/notes/2026-08-07-001904-gelinas-higher-double-ext-triangle-identity.md).
For a two-sided Noetherian semiperfect ring take finite right modules on the
first side and finite left modules on the second, dualized into the regular
bimodule. Equally, take finite **left** Λ-modules and **right** Γ-modules over
Artin algebras, dualized into a faithfully balanced selforthogonal bimodule
`_Λ U_Γ` as in [the relative setup](2026-08-07-091115-relative-gorenstein-bimodule-purity.md).
Write D and D′ for the two derived duals, E_j and E′_j for their cohomology
functors. Grade is the least nonvanishing index for the appropriate dual,
or infinity if all groups vanish. Fix n ≥ 1.

For any M on the first side and L on the second **both of grade at least n**,
put N = E_n M. There is a natural additive bijection

    Hom(L,N)  ≅  Hom(M,E′_n L)
           h  ↦  E′_n(h) σ_n(M)
    E_n(f) σ_n(L)  ↤  f.                                      (1)

Indeed the first group equals Hom(L[−n], DM) in the derived category by
bottom truncation, the latter equals Hom(M, D′L[n]) by transposition of
the two Hom complexes, and bottom truncation identifies this last group
with the second group in (1). The truncation assertions follow from
orthogonality of the standard t-structure applied to the remaining higher
degrees and their shifts by −1. Explicitly let a : N[−n] → DM induce the
identity in degree n. The transpose of a is c = D′(a) δ_M with δ the unit.
Its degree-zero cohomology is σ_n(M). The identification with the usual
map follows from the truncated resolution in §2 of the original proof,
equations (8)–(9), which uses just grade M ≥ n. In the bimodule convention
this is the definition and the termwise argument still works by balance
and selforthogonality. Transposing a h[−n] now gives the stated forward
formula. Transposition on the other side gives the inverse in the same
shift convention.

In particular

    E_n(σ_n(M)) E_n(E′_n h) σ_n(L) = h.                        (2)

This holds **without any grade condition on N**. There need be no map
σ_n(N) defined by bottom cohomology. When h is monic and L ≠ 0, σ_n(L)
is monic, hence E′_n L ≠ 0 and the grade of L is exactly n. A simple L of
grade ≥ n embeds in N iff Hom(M,E′_n L) ≠ 0. In general the image of
E_n(σ_n(M)) contains the sum of the images of all these h, without any
assertion about the grade of the sum.

In the ordinary case the
[adjacent vanishing argument](2026-08-07-085757-ext-host-delooping-purity.md)
now applies unchanged. The sole other hypothesis for a nonzero embedded
L of grade ≥ n is E_{n−1} E′_n L = 0. Under it ΣⁿΩⁿL is torsionfree and
dell(L) ≤ n. For every positive-grade simple on the second side the same
test may therefore be made with just a nonzero Hom on the right in (1).
Assuming all simple grades finite, the inequalities and grade-zero case
in that note give the same depth, finitistic dimension and delooping level
equalities. The examples of
[strict hosted simples](2026-12-31-182332-strict-hosted-simples-in-every-lower-degree.md)
concern the individual test.

## A functorial calculation of the defect

Keep grade M ≥ n, and allow N arbitrary as above. Put

    Y = D′(N[−n]),    H = τ_{≤0}Y,    A = τ_{<0}Y,    K = H⁰Y = E′_n N.
    A → H ─b→ K → A[1],             j : H → Y.

Write c = j c₀ by the truncation adjunction, so b c₀ = σ_n(M). Put
P = Hⁿ D H. Define s : N → P by taking Hⁿ of D(j) δ′_{N[−n]}, and
π : P → N by taking Hⁿ of D(c₀). Then

    πs = 1,      g := E_n(σ_n(M)) = π i,    i := Hⁿ D(b).

Indeed D(c) δ′_{N[−n]} = a by transposition. Thus there is always a
canonical split map before replacing H by the single module K. Naturality
of truncation, applied to h[−n] in (1), gives

    s h = i E_n(E′_n h) σ_n(L).

Here the truncated object for L is E′_n L in degree zero, which accounts
for the last factor. All constructions are natural, using ordinary
truncation functors.

The exact row

    H^{n−1} D A ─d→ E_n K ─i→ P ─q→ Hⁿ D A

gives the following complete kernel and cokernel descriptions.

    0 → im d → ker g ─i→ ker q ∩ ker π → 0,
    coker g ≅ im q / q(ker π),      x ↦ [q s x].

Indeed ker i = im d and P/(ker π + im i) computes the cokernel. For any
proposed section t : N → E_n K the error is π(s − i t). More intrinsically
g admits a section iff there is u : N → ker π with q u = q s and the
pullback of

    0 → im d → E_n K → ker q → 0

along s − u splits. Necessity uses u = s − i t. Sufficiency is the lifting
criterion for the displayed extension. This keeps track of the possible
Ext¹ obstruction even when g is epic.

The factors in the finite Postnikov filtration of A are E′_r N[n−r] for
0 ≤ r < n. In D A their contributions in degrees n−1 and n are respectively
E_{r−1} E′_r N and E_r E′_r N (negative indices mean zero). Thus vanishing
of the latter family alone makes g epic. Vanishing of both families makes
i invertible, so i^{-1}s supplies a natural section on that class. These
are sufficient diagonal tests. The exact formulas above retain the
differentials and require no spectral sequence degeneration.

## A single surviving lower group can destroy surjectivity completely

Fix a field k and any 0 ≤ r < n. Let d = n−r. Use the radical-square-zero
algebra B of

    0 → 1 → ⋯ → d → z,     b → d

with paths read from left to right. The right simple at 0 has minimal
resolution along the chain ending at z. In the dual, the map B e_j →
B e_{j+1} sends e_j to the next arrow and kills exactly the span of
incoming arrows at j (use z after d). This span equals the previous image
up to degree d−1. At d the additional incoming arrow survives as the
left simple at b, which is projective since b is a source. At z the
preceding arrow spans the radical, and the degree d+1 cohomology is
irrelevant here.

Over C = k(1 → 2), the right simple at 1 has dual cohomology only in
degree one, the left simple at 2. Its opposite dual is likewise concentrated
in degree one with value the original simple, by the one-arrow resolution.
Over B ⊗ C^{⊗r} take M the external tensor product of the right simple at
0 with r copies of the right simple at 1. Tensoring the projective
resolutions and dualizing termwise is valid by finite-dimensionality and
the field Künneth formula. Thus M has grade n and N = E_n M is the
external product of the left simple at b with r left simples at 2.
Its opposite dual cohomology is concentrated in degree r with nonzero
value e_b B tensored with the r right simples at 1. In particular K = 0,
so g has zero source and nonzero cokernel N. The case r = 0 uses B alone.

Thus even a single omitted index in the list of lower vanishings can
prevent a section. Equation (2) explains precisely why this phenomenon
does not invalidate the argument on an embedded module of high grade.

## Canonical implications

Claims 1, 2 and 4 lose the whole-host grade hypothesis. The defect and the
sharp family settle the partial-vanishing calculation separately from
these applications.

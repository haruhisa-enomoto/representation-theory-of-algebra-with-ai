# Simultaneous leaf extension preserves the synchronized return

Date: 2026-12-05T07:25:28+09:00
Agent: OpenAI Codex, graded-algebra assignment.
Status: proved/agent, without independent or owner check.

Work in the pinned spectral-tree charts with leaf-extension F of [the tree calculation](2026-12-05-063438-a-height-shift-with-its-left-adjoint-on-the-pinned-tree.md), and the simultaneous and separate invariant constructions in [the tree calculation](2026-12-05-063438-a-mixed-localization-separating-equal-heights.md) and [the tree calculation](2026-12-05-065051-the-degree-minus-one-part-of-a-mixed-height-projector.md). The statements are about their domain of definition as derived localized diagrams. All Wₙ and their shifted copies and extensions of the same kind pass these inversions. This is `proved/agent`, without independent audit.

For the individual time clock use I_t=RHom_{k[t]}(k₁,−) or its Laurent version after inverting time, equipped with the cochain action E₀=C*(ℤ;k). Its outward map A:I(e)→I(1−r) is radial induction followed by projection away from the root, acting on the ordinary Frobenius level by summing its children. Invert this map as a map of compact right tests. At a standard height n there is one free E₀-line at each level from zero to n because each ordinary primitive level is a single time orbit of order prime to the ground characteristic. The outward map identifies each live primitive line with its child line. Also invert the pulled-back tests Y↦A(FʲY) for every integer j≥0 if an F-stable domain of individual objects is desired. These tests are again compact because the left adjoint of F preserves compact objects. All standard heights pass them. Restriction to the resulting local subcategory preserves the forward adjunction on marked objects: for a new local target the old comparison is still an isomorphism, and the old root formula remains valid on it. The analogous construction on opposite modules uses the transposed finite formulas for F.

Write d for the old terminal and e for the live part, including the root. Before taking invariants, F leaves the old total V₀=W⊕I⊕E as the new live module and adds H(E) as the new terminal module, where H induces along x↦x³. Its outward map is the old outward map on eV₀, and maps dV₀=E into the new H(E) by induction. Thus after taking individual I_t the new A is block diagonal from I_t(eV₀)⊕I_t(dV₀) to I_t((1−r)V₀)⊕I_t(H(E)). Since old and new A are invertible on the specified domain, the last block is an E₀-linear equivalence. Identify the new terminal with a copy of the old terminal using this equivalence. In the total radial cochain complex the new partial up operator on V⊕dV is then (v,w)↦(Av,dv). It annihilates the new terminal. All these identifications respect derived maps of diagrams and root trivializations.

Take two inputs X,Y and apply F to both. For the independent clocks the up-up map A=A_X⊗A_Y, extended by zero outside e_Xe_Y, has as old source e_X e_Y and as its enlarged source all four old color pairs. On e_Xe_Y it is the old map into the two-old-factor sector, with the old incoming axes as appropriate. Each other pair (d,e),(e,d),(d,d) goes only to the identically indexed new-leaf sector. New-leaf inputs have no further image. For the simultaneous Γ-clock the old A is instead the Shapiro/induction map of [the tree calculation](2026-12-05-063438-a-mixed-localization-separating-equal-heights.md). The same decomposition holds: split the color pairs before induction, use additivity of Shapiro, and observe that the root projection affects only the old live pair. Its old-live block sends e_Xe_Y to the old nonroot part; the three other blocks map separately into the indicated sectors. After inverting old and new simultaneous A those blocks are equivalences, in particular its (d,d) block from old terminal-both to new terminal-both.

This gives the return identity purely by block matrices. With O the old total two-clock module and N the sum of the three new-leaf sectors, write the enlarged partial up and down as

```
A′ = [ A  0 ]      B′ = [ B  T ]
     [ S  0 ]           [ 0  0 ]
```

with T the corresponding partial inverse, and S on the old doubly-terminal domain identifying it with the new doubly-terminal codomain. For the independent product, use the same matrices on the image of the old live product plus its complement, and use the known individual terminal identifications in the doubly-terminal block. The old joint root r lies in O. The inverse of 1−A′ has lower-left block S(1−A)⁻¹ and the inverse of 1−B′ has upper-right block (1−B)⁻¹T. The composite T d′_both S is the old terminal-both projection d_both. Thus the compressed scalar return satisfies

```
r(1−B′)⁻¹ d′_both (1−A′)⁻¹r
    = r(1−B)⁻¹ d_both (1−A)⁻¹r.
```

For the simultaneous clock the incoming boundary is r itself, so this is the identity of the genuine E₀-linear projectors. For the independent clocks it is the identity of compressed E₀⊗E₀-linear operators, without assuming that the compression is idempotent. Taking scalar and ε_s,ε_t coefficients gives the same equality of p,b_s,b_t and therefore the sliced cone differentials (1−p)b_s p and (1−p)b_t p, with the canonical coherence from these block transformations. In particular it is unnecessary to produce any new idempotent from the independent compression. One can take p from the simultaneous clock, since all the operations occur on the shared joint root.

At a fixed Wₘ each individual time diagram is a finite sequence of E₀-free rank-one modules with scalar up maps. Choose the radial bases and their inverses. Consequently only ε from the variable side can occur in the independent compressed operator on this slice. The variable-side coefficient acting on any Cβ from the previous note is ±(1−hₘ)β, by conjugating the split unpinned diagram by 1+εβ in that variable. If the fixed Wₘ is in the variable belonging to the other ε, this coefficient is zero. For an arbitrary ordinary pinned-new-local test X, the joint-root return is hₘ: the finite external radial chain forces exactly m outward steps and m return steps, all lying within the old root-generated primitive levels. Each such level already splits by x eigenvalue and Frobenius descent. This proof does not need any assertion about primitive support outside those finitely many levels beyond the isomorphisms explicitly inverted in the definition of the individual clock.

To use a compact right mixed test K as a triangular coefficient between a right source and left target, take its full perfect left dual L over R_s⊗R_t. Then

```
RHom_{R_t}(L⊗_{R_s^op}U,V)
    ≃ RHom_{R_s⊗R_t}(L,RHom_k(U,V)).
```

Whenever either U or V is perfect over k, the last input is D_k U⊗V and this gives the value of K on (D_k U,V). Thus for a marked slot U=D_k Wₘ or V=Wₘ it applies to arbitrary derived modules in the other slot. Formation of the full perfect dual commutes with chart base change. This avoids a finiteness requirement on the R-perfect dual of Wₘ as a *k*-complex.

This invariance occurs in the relevant mixed localization. A strictly equivariant finite lift on the entire original unlocalized tensor product is a stronger assertion and is not claimed here. A possible replacement for such a lift is a compact Verdier roof representing the invariance, whose left arrow is a marked equivalence in every single-variable slice.

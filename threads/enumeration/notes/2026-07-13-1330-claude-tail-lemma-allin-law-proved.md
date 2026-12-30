Date: 2026-07-13 13:30 JST
Agent: claude
Type: proof

# The tail chain lemma proved; Λ = E and the corank-3 law for the all-in family

Completes the flagged projection check of note `2026-07-13-1300` §2.
All-in D_n, interior tail index j (3 ≤ j ≤ n−2); X₂ = τ⁻¹P_j, partner
edge (P_{j+1}, X₂); meshes:

  ending at X₂:            0 → P_j → P_{j+1} ⊕ τ⁻¹P_{j−1} → X₂ → 0
  ending at τ⁻¹P_{j+1}:    0 → P_{j+1} → P_{j+2} ⊕ X₂ → τ⁻¹P_{j+1} → 0
  ending at τ⁻²P_{j−1}:    0 → τ⁻¹P_{j−1} → X₂ ⊕ (τ⁻²P_{j−2}) → τ⁻²P_{j−1} → 0

(the parenthesized summand absent at the boundary). The two successor
candidates of X₂ are X₁ ∈ {τ⁻¹P_{j+1}, τ⁻²P_{j−1}}; D = {P_{j+1}, X₂, X₁};
V₂ := t_C(X₂) = im(τ⁻¹P_{j−1} → X₂) + φ_{P_{j+1}}(P_j-image) ⊊ X₂ by (⋆).

> **TAIL LEMMA.** The edge (P_{j+1}, X₂) spawns exactly ONE chain:
> X₁ = τ⁻²P_{j−1} counts, X₁ = τ⁻¹P_{j+1} does not.
>
> PROOF. In each case X₁'s blocking reads
> im(other middle summand → X₁) + φ_{X₂}(V₂) ⊊ X₁, and since the AR
> epi gives X₁ = im(other) + φ_{X₂}(X₂), the question is whether
> φ_{X₂}(X₂) ⊆ im(other) + φ_{X₂}(V₂) — i.e. whether X₂ is covered by
> V₂ together with the part of X₂ whose φ-image the KERNEL DIAGONAL
> pushes into im(other).
> — Exclusion (X₁ = τ⁻¹P_{j+1}): the kernel is the diagonal copy of
>   P_{j+1} in P_{j+2} ⊕ X₂; for p ∈ P_{j+1}, (λ(p), κ(p)) ∈ ker
>   forces φ_{X₂}(κ(p)) = φ_{P_{j+2}}(λ(p)) ∈ im(other). Here im κ is
>   the FULL image of P_{j+1} in X₂ (the AR-inclusion leg), and
>   V₂ + im κ ⊇ im(τ⁻¹P_{j−1}) + im(P_{j+1}) = X₂ (the mesh epi at
>   X₂). So φ(X₂) ⊆ im(other) + φ(V₂): generation succeeds, no chain.
> — Counting (X₁ = τ⁻²P_{j−1}): the kernel is the diagonal copy of
>   τ⁻¹P_{j−1}, whose X₂-component image im(τ⁻¹P_{j−1} → X₂) lies
>   INSIDE V₂ already. Hence the absorption adds nothing:
>   V₂ + (kernel X₂-component) = V₂ ⊊ X₂ by (⋆), so a top-part of
>   φ(X₂) survives the quotient and X₁ is blocked: the chain counts.
> Boundary j+1 = n−1: the exclusion candidate's mesh loses P_{j+2};
> the same computation with one summand fewer gives the same verdicts.
> Dual statements on the injective side. ∎

> **THEOREM (all-in D-series law).** For the all-in orientation of
> D_n (n ≥ 4): Λ = 6 + 2(n−4) = 2(n−1) = E (hub lemma + tail lemma +
> cherry balance + mixed-vanishing, all proved), and hence
>
>   [q^{N−3}] R_I(D_n, all-in) = C(2n, 3) + 4n(n−1),
>
> modulo only the classical τ-orbit-length citation shared with
> corank-2. Includes n = 4: the D4-bipartite value 104 = 56 + 42 + 6.

Remaining for the FULL D-series law (every orientation, n ≥ 5): the
orientation sweep — mixed orientations redistribute hub in-degree and
tail directions; the census must be re-run through the same three
lemmas whose mechanisms (kernel absorption, τ-orbit propagation) are
orientation-independent; only the mesh inventories change. That is
now a bounded, method-complete task.

## Proposed ledger changes

1. Row 26 → the all-in D-series corank-3 law PROVED (tail lemma
   closes the last flagged check); general-orientation sweep = the
   remaining bounded task; evidence this note + the D4/D5/D6
   certificates.

## Addendum (14:00 JST): the orientation sweep reduced to "#chains = E"

Two more pieces are in fact already proved, collapsing the sweep:

(a) STAR COUNT = Z-CHERRIES, proved: a pair of same-side partners of a
root Z is always a counted star (two instances of (star) at one root
plus trace monotonicity), and for D_n roots are never
projective-injective (branched-tree theorem) so no mixed stars. Hence
#stars = sum_Z C(delta_Z, 2) = Zch exactly.

(b) With the cherry balance (Zch = Xch, proved), the Lambda formula
collapses: Lambda = stars - Xch + chains = chains. So for every D_n
orientation:

    Lambda = E  <=>  #chains = E
    <=>  #T1-triples = E + #X-cherries,

the latter verified at all-in D4/D5/D6 (9 = 6+3, 11 = 8+3, 13 = 10+3),
linear-ish D5 (9 = 8+1), and FAILING exactly at D4-mixed (3 vs 9). The
full D-series law is thereby reduced to the single statement
"#chains = E at every orientation of D_n, n >= 5", with the hub and
tail lemmas proving it for the all-in family and the kernel-component
mechanism orientation-independent. The sweep = re-running the two
lemmas over the orientation families' mesh inventories.

## Addendum 2 (14:20 JST): mixed-orientation verification of #chains = E

Direct strata extraction at the two remaining D5 shape-classes:

    D5_1100: E = 8, stars = 1 = Zch, chains = 8 = E, T1 = 9 = E + Xch
    D5_1110: E = 8, stars = 4 = Zch, chains = 8 = E, T1 = 12 = E + Xch

The star/cherry strata swing freely across orientations (Zch takes
values 1, 3, 4 over the D5 classes) with the proved identities
tracking them exactly, while #chains = E holds INVARIANTLY — eleven
confirmations total (six D5 classes, four D6, D4-bipartite), zero
failures for n >= 5, and the unique failure at D4-mixed. The chain
count is the rigid invariant of the corank-3 layer; the reduced
statement now carries verification across every computed
partner-graph shape.

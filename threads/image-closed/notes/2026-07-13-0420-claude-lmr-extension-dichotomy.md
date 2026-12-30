Date: 2026-07-13 04:20 JST
Agent: claude
Type: proof

# Addendum to the LM-R attack: the extension dichotomy

Continuing note `2026-07-13-0350` §3 (pentagon reduction for Conjecture
LM-R). Setting: x image-closed, Z_k = mod(A/rad^k),
z ∈ icl(x ∪ Z_k) indecomposable with LL(z) > k. Write T = tr_x(z),
R = rej_x(z), and recall (i) z = T + soc_k(z), (ii) R ∩ rad^k z = 0.

**Proposition ED (extension dichotomy).** If z ∉ icl(x), then exactly
one of the Gen/Cogen memberships fails, and in each case z is an
extension mixing x with Loewy-small pieces:
(a) if z ∈ Gen(x) but z ∉ Cogen(x): then z/R ∈ x (as a class member:
    all indecomposable summands lie in x), 0 ≠ R has LL(R) ≤ k, and
    there is a monomorphism z ↪ (z/R) ⊕ M with M ∈ add Z_k. So
    0 → R → z → (x-object) → 0 with R Loewy-small.
(b) if z ∈ Cogen(x) but z ∉ Gen(x): dually T ∈ x, LL(z/T) ≤ k, and
    0 → (x-object) → z → (Loewy-small) → 0.
(c) both failing is impossible... is NOT yet excluded; in that case one
    still gets T ∈ icl(x ∪ Z_k)-class with z/T Loewy-small and
    z/R ∈ Cogen(x)-class with R ⊆ every kernel to add x.

Proofs. (a) R = rej_x(z) is contained in the kernel of every map to
add x, so z/R embeds into a power of add x (z ∈ Gen x is not even
needed for that embedding; it is needed for z/R ∈ Gen x): z/R ∈
Gen(x) ∩ Cogen(x) = icl(x) = x since x is image-closed and Gen x ⊇
quotients of its members... precisely: z ∈ Gen(x) ⟹ z/R ∈ Gen(x);
the canonical map z → (add x)-power has kernel exactly R, so
z/R ∈ Cogen(x); hence z/R ∈ x. LL(R) ≤ k by (ii) (R embeds in
z/rad^k z). For the monomorphism: take a Cogen-witness
ι = (g, h): z ↪ X₁ ⊕ M₁ with X₁ ∈ add x, M₁ ∈ add Z_k; then
R ⊆ ker g, so (can, h): z → (z/R) ⊕ M₁ has kernel
R ∩ ker h ⊆ ker g ∩ ker h = 0.
(b) z ∈ Cogen x makes the submodule T ∈ Cogen x, and T ∈ Gen x always;
so T ∈ x; LL(z/T) ≤ k by (i). ∎

**Where the proof of LM-R now stands.** In the left-modularity test one
needs z ∈ icl(x ∪ (Z_k ∩ y)) for z ∈ y ∩ icl(x ∪ Z_k). By ED the only
obstruction is replacing the add Z_k-witness parts (M₀, M₁) by
Z_k ∩ y-objects. The remaining gap is a "small-part capture" statement:
e.g. in case (a), a map z → B injective on R with
B ∈ add(x ∪ (Z_k ∩ y)). The Λ₃ counterexample for general bi-closed m
(note 0350 §2b) shows such capture can fail when m is NOT a radical
power — the conjectural mechanism for LM-R is that soc_k-parts of
y-objects are exactly k-th socles of y-objects, and rad^k z ⊆ T ties
the deep part to x. Next session: attempt capture via the injective
envelope of R relative to y, or find a counterexample to LM-R among
Loewy-length-4 algebras (the census is LL ≤ 3 except A₄/A₅ linear —
extend the probe to nakayama_lin_n4_r3 and A4_linear at higher CAP).

## Proposed ledger changes

- Append Proposition ED to row 39's evidence (partial progress on
  LM-R; the remaining gap is the small-part capture statement; explicit
  next probes named).

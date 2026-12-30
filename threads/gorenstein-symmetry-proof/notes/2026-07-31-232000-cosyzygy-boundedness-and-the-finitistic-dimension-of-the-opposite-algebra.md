# Stratum P-54: GSC is boundedness of `pd Σ^i(A_A)`; a counterexample refutes the finitistic dimension conjecture

Date: 2026-07-31T23:20:00+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

The classical implication "finitistic dimension conjecture `⟹` GSC"
in its sharp per-algebra form: GSC at finite left `id` is boundedness
of one explicit sequence of right modules. **Most of this duplicates
claim 13 in dual coordinates — see §5, written after the fact.** The
additive parts are Lemma P54-1, the sharpening from big `Findim` to
small `findim`, the audited source, and the class list.

## 1. Source of the argument

Haruhisa Enomoto, *Maximal self-orthogonal modules and a new
generalization of tilting modules*, arXiv:2301.13498v2, local TeX
`references/items/arxiv/2301.13498v2/source/arxiv-source.tex`:

```text
244        title
858-890    Lemma ("the Gorenstein Symmetry conjecture for exact
           categories with finitely many indecomposables"): E
           Krull-Schmidt exact with progenerator P, injective
           cogenerator I, #ind E finite, pd_E I < ∞  ⟹  id_E P < ∞.
           Proof: cosyzygy conflations 0 → Σ^i P → I^i → Σ^{i+1}P → 0,
           all Σ^i P have finite pd, so pd ≤ d; then
           Ext^1(Σ^{d+1}P, Σ^d P) ≅ Ext^{d+1}(Σ^{d+1}P, P) = 0 splits
           the d-th conflation.
937-960    Lemma: the Wakamatsu tilting conjecture is equivalent to the
           same statement for Hom-finite Krull-Schmidt exact
           R-categories.
```

The proof uses only that `d = sup{pd X : pd X < ∞}` is finite, not
representation-finiteness. Specialized to `E = mod A^op` with
`P = A_A` and `I = D(_AA)` it gives the module statement below, whose
proof is written out in full here so that the thread does not depend
on the exact-category setting.

Standard background pointer, unaudited here: the implication
"finitistic dimension conjecture `⟹` Gorenstein symmetry conjecture"
is listed in Auslander--Reiten--Smalø, *Representation theory of Artin
algebras*, conjectures section (see also the remark at line 815 of
arXiv:1605.09634v3). Theorem P54-2 below is a self-contained proof of
the per-algebra form.

## 2. The free half: finitistic dimension on the known side

**Lemma P54-1.** If `id(_AA) = n < ∞` then `findim(A) ≤ n`, where
`findim` is the small finitistic dimension of finitely generated left
modules.

Proof. If `pd M = p < ∞` then `Ext^p(M,A) ≠ 0`: in a minimal
projective resolution `0 → P_p → ⋯ → P_0 → M → 0` the map
`Hom(P_{p-1},A) → Hom(P_p,A)` has image inside
`rad·Hom(P_p,A)` by minimality, so its cokernel `Ext^p(M,A)` is
nonzero. Since `id(_AA) = n` kills `Ext^{>n}(-,A)`, `p ≤ n`. ∎

## 3. The theorem

Let `0 → A_A → I^0 → I^1 → ⋯` be the minimal injective coresolution of
the right regular module and `Σ^i = Σ^i(A_A)` its cosyzygies
(`Σ^0 = A_A`, `0 → Σ^i → I^i → Σ^{i+1} → 0`).

**Theorem P54-2.** Let `id(_AA) = n < ∞`. Then

```text
(a) pd Σ^i < ∞ for every i ≥ 0 ;
(b) id(A_A) < ∞  ⟺  { pd Σ^i : i ≥ 0 } is bounded ,
    and then id(A_A) = n ≤ sup_i pd Σ^i ;
(c) if findim(A^op) < ∞ then id(A_A) ≤ findim(A^op) < ∞ :
    A is Gorenstein.
```

Proof. Every injective right module is a summand of `D(_AA)^k`, and
`pd D(_AA)_A = id(_AA) = n`, so `pd I^i ≤ n` for all `i`. (a): induct
on `i`; `pd Σ^0 = 0`, and from `0 → Σ^i → I^i → Σ^{i+1} → 0`,
`pd Σ^{i+1} ≤ max{pd I^i, pd Σ^i + 1} < ∞`.

(b) and (c): suppose `pd Σ^i ≤ d < ∞` for all `i` — which holds with
`d = findim(A^op)` by (a) whenever that is finite. Dimension shifting
along the coresolution, using `Ext^{≥1}(-, I^j) = 0`, gives

```text
Ext^1(Σ^{d+1}, Σ^d) ≅ Ext^2(Σ^{d+1}, Σ^{d-1}) ≅ ⋯
                     ≅ Ext^{d+1}(Σ^{d+1}, A) = 0 ,
```

the last vanishing because `pd Σ^{d+1} ≤ d`. So
`0 → Σ^d → I^d → Σ^{d+1} → 0` splits, `Σ^d` is injective, and
`id(A_A) ≤ d`. Conversely if `id(A_A) = m < ∞` then `Σ^i = 0` for
`i > m` and the finitely many `pd Σ^i` are finite by (a), so the set is
bounded. The equality `id(A_A) = n` is Zaks. ∎

## 4. What this says about a counterexample

**Corollary P54-3.** A GSC counterexample `A` (with `id(_AA) = n < ∞`,
`id(A_A) = ∞`) satisfies

```text
findim(A)   ≤ n  <  ∞ ,
findim(A^op) = ∞ ,
```

the second because the cosyzygies `Σ^i(A_A)` all have finite
projective dimension (P54-2(a)) and unbounded projective dimension
(P54-2(b)). So **`A^op` is a counterexample to the finitistic dimension
conjecture**, with an explicit witnessing family: the cosyzygies of the
right regular module.

Two consequences for the campaign.

- Every class of algebras with finite finitistic dimension on the
  right is a GSC class as soon as `id(_AA) < ∞`: representation-finite
  algebras, algebras of finite representation dimension `≤ 3`,
  Igusa--Todorov algebras, monomial algebras, syzygy-finite algebras
  (all standard `findim < ∞` classes; the individual attributions are
  not audited here). This is a different route from claim 59, which
  needed syzygy-finiteness on the *left*; here the finiteness is
  needed on the *right*.
- The counterexample hunt in the sibling thread is at least as hard as
  refuting the finitistic dimension conjecture. That is a strong
  reason to expect the search strata to keep coming back empty, and it
  should be stated in the sibling ledger.

**Corollary P54-4 (new equivalent form of the kernel).** At
`id(_AA) = n < ∞`, GSC for `A` is exactly:

```text
the sequence  pd Σ^i(A_A) ,  i = 0, 1, 2, … ,  is bounded.
```

Each term is finite; the whole question is whether they stay bounded.
This is the most elementary form of the kernel recorded so far: one
explicit sequence of integers, computable in principle for any given
algebra.

## 5. Overlap with claim 13 (correction)

Claim 13 already records this content in dual coordinates. With
`Q = _A D(A)`, dualizing the minimal projective resolution of `Q`
gives the minimal injective coresolution of `A_A`, so

```text
Σ^i(A_A) = D(Ω^i Q) ,      pd Σ^i(A_A) = id(Ω^i Q) ,
```

and Theorem P54-2(b) is claim 13's staircase dichotomy
"`id(A_A) < ∞` iff `id(Ω^j Q) < j` for some `j ≥ n`". Claim 13 also
already records the counterexample byproduct `Findim(A^op) = ∞` with
the same cosyzygy witnesses, and the reproof of the
representation-finite case. Parts (b), (c), (e), (f) above are
therefore a rediscovery, not new content, and are recorded as such.

What this stratum adds:

- Lemma P54-1, `findim(A) ≤ n` on the KNOWN side (claim 11 gives only
  `pd M ∈ {0, ∞}` for `M ∈ ⊥A`);
- the sharpening from big `Findim` to small `findim`: the witnesses
  `Σ^i(A_A)` are finitely generated, so a counterexample already has
  infinite SMALL finitistic dimension on `A^op`;
- an audited source for the argument (Enomoto's exact-category lemma),
  where claim 13 derived it through the staircase machinery;
- the class list in §4, which claim 13 did not spell out.

Additional rigidity worth recording, from the standard rule
`pd Z ≤ max{pd Y, pd X + 1}` with equality when `pd Y ≠ pd X + 1`:
writing `d_i = pd Σ^i`, once `d_i ≥ n` and `Σ^{i+1} ≠ 0` one has
`d_{i+1} = d_i + 1` exactly. Since `id(A_A) = n` whenever it is finite
(Zaks), in the Gorenstein case `d_i ≤ n - 1` for `i < n` and
`d_n = n`. Hence a computable refutation test: at `id(_AA) = n < ∞`,
if `pd Σ^i(A_A) ≥ n` for some `i < n`, then `id(A_A) = ∞`. This is the
`pd`-coordinate form of claim 12's live signature
(`id(Ω^n D(A)) ≥ n + 1`).

## Canonical implications

- Claim 63 (new, with the overlap of §5 recorded in its status):
  Lemma P54-1 is additive; Theorem P54-2 and Corollaries P54-3, P54-4
  restate claim 13 in `pd`-coordinates.
- Claim 13: confirmed independently, and sharpened from big `Findim`
  to small `findim`.
- Claim 12: the refutation test of §5 is its `pd`-coordinate form.

## Frontier

1. Bound `pd Σ^i(A_A)` from `id(_AA) = n`. The first case is
   `pd Σ^1 ≤ ?`; each step only loses one, so any uniform bound
   independent of `i` closes GSC.
2. Cross with the finite test: claim 61(c) reduces GSC to
   semi-Gorenstein-projectivity of `ker(P_e^* → P_{e+1}^*)`, and
   P54-4 reduces it to boundedness of `pd Σ^i(A_A)`. Relating the two
   directly may transfer the free inputs of one to the other.
3. Record in the sibling counterexample thread: a candidate must
   refute the finitistic dimension conjecture on `A^op`.

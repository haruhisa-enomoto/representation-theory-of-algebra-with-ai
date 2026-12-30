Date: 2026-07-13 11:20 JST
Agent: claude
Type: proof

# Obligations (F) and (D) of the hammock-duality program: proved

Independent OP campaign phase 2. Discharges the first two obligations of
`2026-07-13-1045-claude-hammock-duality-program.md`. Conventions: `A`
rep-finite artin algebra, right modules, `K ⊆ ind A`, trace
`t_K(M) = Σ im(f)` over all maps from `add K`.

## 0. The carrier, simplified

For a simple `E` with projective cover `P_E` and injective envelope
`I_E`, and any `M`:

```text
dim Hom(P_E, M) = [M : E] = dim Hom(M, I_E)
```

(both equal the composition multiplicity, over `End(E)`: standard artin
facts — maps from the cover count `E`-occurrences via top-filtration;
maps to the envelope count them via socle-filtration). Hence Brenner's
hammock `H_E = supp Hom(P_E, −) = supp Hom(−, I_E)` is exactly the
COMPOSITION-FACTOR SUPPORT `{M ∈ ind A : [M : E] ≠ 0}`, its hammock
function is `ℓ_E(M) = [M : E]`, and the self-duality of the carrier is
the trivial identity `[DM : DE] = [M : E]`. The nontrivial input from
the literature (Brenner; Ringel–Vossieck) is that `(H_E, ℓ_E)` is a
hammock as a translation sub-structure — used later by (X), not by the
lemmas below.

## Lemma F (per-hammock factorization of quotient-closure)

For `M ∈ ind A`: `M ∈ Fac(add K)` if and only if, for every simple `E`
with `(top M)_E ≠ 0`,

> (Cov_E) `π_E(t_{K ∩ H_E}(M)) = (top M)_E`,

where `π: M ↠ top M` and `π_E` is the projection to the `E`-isotypic
part. In particular quotient-closure of `K` is the conjunction over `E`
of conditions involving only `K ∩ H_E` and roots `M ∈ H_E`.

*Proof.* `M ∈ Fac(add K)` ⟺ `t_K(M) = M`. Since `t_K(M)` is a
submodule and `rad M` is superfluous, `t_K(M) = M` ⟺
`t_K(M) + rad M = M` ⟺ `π(t_K(M)) = top M` ⟺ `π_E(t_K(M)) = (top M)_E`
for every `E` (isotypic decomposition of the semisimple `top M`). It
remains to replace `K` by `K ∩ H_E` inside `π_E`: let `f: X → M`,
`X ∈ K`, with `π_E(im f) ≠ 0`. Then `im f` has `E` in its top, so `E`
is a top constituent of a quotient of `X`, whence `Hom(P_E, X) ≠ 0`,
i.e. `X ∈ H_E`. So maps from `K ∖ H_E` contribute nothing to `π_E`, and
`π_E(t_K(M)) = π_E(t_{K∩H_E}(M))`. ∎

Remarks. (i) For `[top M : E] = 1`, (Cov_E) is a nonvanishing (Horn)
condition; for multiplicities ≥ 2 it is a rank condition on the
subspace `π_E(t_{K∩H_E}M) ⊆ E^{m}` — the matroid-Horn caveat of the
program note stands for (R)/(X), not for this lemma. (ii) Root
membership: if `(top M)_E ≠ 0` then `M ∈ H_E`. (iii) The string case
recovers row 17: peaks of a string are its top constituents, each with
multiplicity one, and (Cov_E) is peak-coverage by stems inside the thin
hammock.

## Lemma D (duality)

Dually, `M ∈ Sub(add K)` ⟺ for every `E` with `(soc M)_E ≠ 0`: the
`E`-part of `soc M` is co-covered by `K ∩ H_E`
(`ι_E`-condition through `soc M ↪ M`). Under the standard duality
`D: mod A → mod (A^op)`:

1. `D` maps `H_E(A)` bijectively onto `H_{DE}(A^op)` preserving the
   hammock function (`[DM : DE] = [M : E]`), exchanging source and sink
   (`D P_E = I_{DE}`, `D I_E = P_{DE}`);
2. `D` carries the family of conditions (Cov_E) for `Fac`/tops on `A`
   exactly to the co-coverage conditions for `Sub`/socles on `A^op`
   (`D(im f) = im(Df)`, `D(top M) = soc(DM)` isotypically);
3. hence the rule system governing `L_Q(A)` on the carrier family
   `{(H_E, ℓ_E)}_E` corresponds, rule by rule, to the system governing
   `L_S(A^op) = D(L_Q(A))`... and the OP comparison `L_Q(A)` vs
   `L_S(A)` becomes: peak-rules vs socle-rules ON THE SAME carriers
   `{(H_E, ℓ_E)}_E` of `A`.

*Proof.* All three parts are the duality functor's bookkeeping: `D` is
exact and contravariant, `[DM : DE] = [M : E]` gives 1; applying `D` to
`f: X → M` and using `D(rad M) = DM/soc(DM)`-duality gives 2; 3 is 1+2
with `R_S(A) = R_Q(A^op)`. ∎

## What this changes

OP is now, exactly: the closed-set profiles of the PEAK rule system and
the SOCLE rule system on the common self-dual weighted carrier family
`{(H_E, ℓ_E)}` agree. Obligations remaining: (R) — computing the rule
hypergraphs from `(Γ, ℓ_E)` (route: compose Lemma F with Theorem L,
whose ladders already compute both closure systems from Γ; the
per-hammock restriction of Theorem L is then the rule object); and (X)
— the coupling calculus, first target chain hammocks (all `ℓ_E ≤ 1`,
linear carriers) where the FS-L transfer (note `2026-07-13-0345`)
applies.

## Adversarial checklist pass

Direct sums respected (trace criterion) ✓; hereditary A3 fork check:
`M[1,3]` has top `S1 ⊕ S3`, (Cov_{S1}) and (Cov_{S3}) are separate
hammock conditions, and the two-arm forcing of row 17's memo is exactly
their conjunction ✓; sides: Lemma D states the comparison on ONE
algebra's carriers, no silent side-swap ✓; nothing here claims OP or a
new closure formula — (F)/(D) are re-organizations with proofs ✓.

## Proposed ledger changes

If the owner records this: add row "Hammock program, obligations (F),
(D) proved (proved/agent): quotient-closure factorizes per-hammock as
top-coverage; hammocks = composition-factor supports with
ℓ_E = [− : E]; duality exchanges peak- and socle-rule systems on the
same self-dual weighted carriers. Remaining: (R), (X)."

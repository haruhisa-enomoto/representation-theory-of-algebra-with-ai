Date: 2026-08-07T07:42:55+09:00
Agent: claude
Type: audit

# Audit of the Gélinas higher double-Ext triangle-identity proof

Audited item:
[`2026-08-07-001904-gelinas-higher-double-ext-triangle-identity.md`](2026-08-07-001904-gelinas-higher-double-ext-triangle-identity.md),
supporting claim 2 of this thread.

Verdict: the proof is correct and it settles the conjecture actually stated
in the paper, at the paper's full standing scope. Status stays
`proved/agent`, now with an independent second-agent audit.

## 1. The target is the real paper statement

- The conjecture is the unique `\begin{conj}` environment in
  arXiv:2004.04828v1 (`depth.tex`, lines 1145--1150); the paper's other
  open items are `\begin{quest}` environments. The claimed locator is
  exact.
- The statement audited matches the source verbatim: for `M` of grade `n`
  with `grade Ext^n(M,Lambda) >= n`, the composite
  `Ext^n(sigma_n,Lambda) . sigma_n` on `Ext^n(M,Lambda)` is the identity.
- Standing conventions (source line 286): `Lambda` is a two-sided
  Noetherian semiperfect ring and a module is a finitely presented right
  module. The note assumes exactly this, so the scope claim "full stated
  scope" is accurate.
- The first `sigma_n` in the composite is the construction applied to
  `N = Ext^n(M,Lambda)`, which only has `grade >= n`; the paper's footnote
  (line 1130) explicitly licenses the construction in that generality, and
  the note treats this case.

## 2. Verification of the proof

The proof has three load-bearing parts. Each was rechecked independently.

### 2.1 Formal derived-duality identities

The contravariant adjunction between `D = RHom_Lambda(-,Lambda)` and
`D' = RHom_{Lambda^op}(-,Lambda)` with units `delta`, `delta'`, unit
naturality, and the triangle identity `D(delta_M) delta'_{DM} = id_{DM}`
are standard and formal. One presentational gloss: the note says these
follow "by choosing projective resolutions on both sides", but the
termwise dual `P^*` of a projective resolution extends infinitely in the
positive direction and is not K-projective, so `D'DM` is not literally
computed termwise. This is harmless: the units and both identities follow
formally from the chain-level Hom--Hom symmetry
`Hom(P, Hom(Q,Lambda)) = Hom(Q, Hom(P,Lambda))` for K-projective `P`, `Q`,
and no resolution of `DM` is ever needed (the audit's chain checks below
also avoid it, by computing adjuncts instead of composites through
`D'DM`).

### 2.2 The edge-map identification (the crux)

The note's Section 2 identifies the paper's `sigma_n` with the
bottom-cohomology edge map of derived duality. Rechecked at chain level:

- With `grade M = n`, the complex `0 -> P_0^* -> ... -> P_n^* -> X_M -> 0`
  is exact (`Ext^i(M,Lambda) = 0` for `i < n`, and `M^* = 0` gives
  injectivity on the left), so `[P_0^* -> ... -> P_n^*]` is simultaneously
  a representative of the brutal truncation of `DM` and a length-`n`
  projective resolution of `X_M = Tr Omega^{n-1} M`.
- The kernel of the evaluation `X_M -> X_M^{**}` equals the submodule
  `N = ker(d^n)/im(d^{n-1})` of `X_M`: an element `x + im` lies in
  `ker(sigma)` iff `x` vanishes on `Z = ker(P_n -> P_{n-1})`, and
  exactness of the resolution gives `Z = im(P_{n+1} -> P_n)`, so this is
  exactly `x . d_{n+1} = 0`, i.e. `x` in `ker(d^n)`. Hence the paper's
  Auslander--Bridger sequence `0 -> Ext^1(Tr X,Lambda) -> X -> Omega
  Sigma X -> 0` for `X = X_M` is precisely `0 -> N -> X_M -> Omega Sigma
  X_M -> 0`, and the arrow of the paper's long exact sequence landing in
  `Ext^n(Ext^n(M,Lambda),Lambda)` is restriction along `N -> X_M`,
  composed with `M = Ext^n(X_M,Lambda)` by termwise projective biduality.
- The derived map (the adjunct of the truncation map `a: N[-n] -> DM`)
  was computed by representing `a` as a chain map `alpha` from a shifted
  projective resolution `Q[-n]` of `N` into `P^*` and transposing.  The
  degree-zero component of the transpose is exactly the dual of the
  resolution lift of `N -> X_M`, so the derived map and the paper's map
  agree under the same biduality identification. The symmetric
  computation on the `N`-side identifies `H^n(t)` with the paper's
  `sigma_n(N)`, with the same normalization.

### 2.3 The triangle computation and signs

The displayed computation `D(sigma_n(M)) t = a` uses only contravariant
functoriality, equation (7), unit naturality, and the triangle identity;
each step was checked and is correct, and `H^n(a) = id_N` by construction
of the truncation map. Any residual normalization discrepancy between the
paper's identification chain (dimension shifts, `Tr Sigma`/`Omega Tr`
exchanges, `Ext^1(Tr M,Lambda) = M`) and the derived representative is a
global sign; it enters the two `sigma_n` occurrences identically and
cancels in the section--retraction composite, as the note's closing
remark states. No discrepancy worse than a sign can occur, because all
identifications involved are given by explicit chain maps with `+-1`
coefficients.

## 3. Consequence check

The paper (lines 1151--1153) states the point of the conjecture: it gives
`sigma_n(M) != 0`, an alternative proof of the key part of the paper's
Proposition `keyproposition`, and hence of the main theorem
(`depth = dell = findim` under first non-trivial grade conditions)
bypassing the Spherical Filtration Theorem. The proved statement delivers
exactly this: the retraction identity forces
`Ext^n_{Lambda^op}(Ext^n(M,Lambda),Lambda) != 0` whenever
`Ext^n(M,Lambda) != 0`, which is the non-vanishing the paper needed.

## 4. Prior-resolution check

Bounded literature check on 2026-08-07: arXiv holds only v1 of
2004.04828 (published as Advances in Mathematics 394 (2022) 108052); web
searches for later proofs of the conjecture (delooping-level literature
through 2026, including Guo--Igusa derived delooping levels, Kershaw--
Rickard, tau-tilting depth papers) surfaced no claimed proof or
refutation. The resolution therefore stands as new at the checked scope.

## Canonical implications

- Claim 2 of this thread keeps status `proved/agent` and is now
  independently audited; the ledger row is annotated accordingly.

# Diveris--Purin structure theory: the wall reduces to a razor edge

Date: 2026-08-07T21:58:48+09:00
Agent: claude

Source: Diveris--Purin, *Vanishing of self-extensions over symmetric
algebras*, arXiv:1309.1088 (fetched to the local catalog this session,
with the companion arXiv:1407.1062).  Locators: abstract TeX line 133,
Theorem A line 152, quasilength theorem lines 418--424, Liu--Schulz
remark line 430, applications lines 460--472.

## Extracted facts (proved/literature)

Let `Λ` be a symmetric artin algebra and write `ed(M)` for the highest
`i >= 1` with `Ext^i(M, M) != 0` (extension degree; `ed = 0` means all
positive self-extensions vanish, `ed = ∞` means unbounded nonvanishing).

1. (Theorem A) An AR component containing a nonprojective module with
   `ed < ∞` has stable part `ℤA∞`.
2. (Quasilength theorem) Within such a component, `ed` is determined by
   quasilength: `ed(X) = ed(boundary) + 2·ql(X)`-type formula, growing
   linearly toward the interior.
3. (Remark, line 430) The Liu--Schulz symmetric algebra admits a
   nonprojective module `M` with `ed(M) = 1` in a `ℤA∞` component, and
   modules `X_n` with `ed(X_n) = 2n - 1` for every `n`.
4. GARC and the Extension Conjecture hold for symmetric algebras with no
   stable `ℤA∞` component and for those of wild tilted type.

## Consequence: final form of wall 1

Combining with the campaign's `(W)` reduction, GBC's symmetric wall is
exactly:

```text
(W') Over a symmetric artin algebra, no quasi-simple module at the
     boundary of a stable-ℤA∞ AR component has ed = 0.
```

For any full-window module the quasilength formula forces quasilength
zero, so `(W')` is the entire remaining symmetric content.  The known
boundary realizations reach `ed = 1` (Liu--Schulz) — the open question
is whether the last degree can close.  Equivalently: the gap between
the best known construction and a Nakayama-conjecture counterexample is
exactly one Ext-degree at the boundary of one `ℤA∞` component.

Probe targets for next sessions: the Liu--Schulz local symmetric algebra
(where `ed = 1` is audited in the literature) and its quantum
deformations; determine what forces `Ext^1(N, N) != 0` for the boundary
quasi-simples there, and whether that forcing mechanism is general.

## Canonical implications

- Ledger: wall 1 restated as `(W')`; Diveris--Purin and the companion
  paper are now in the local catalog; the campaign's target statement is
  as sharp as the current literature allows.

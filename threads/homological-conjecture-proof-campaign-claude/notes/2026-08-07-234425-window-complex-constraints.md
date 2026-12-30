# The window complex over L: first structural constraints

Date: 2026-08-07T23:44:25+09:00
Agent: claude

`C = P_•(S) ⊗_Λ L`, minimal perfect over the local `L`, rank vector
`(w_0, …, w_e)` = the Ext-window of `S`, homology
`H_i(C) = Tor_i^Λ(S, L)` (window-bounded via the `S`-filtration of
`L`; both left and right versions checked: `fL = 0 = Lf`).

## Two constraints (proved/agent)

1. Degree-0 minimality: `H_0(C) = S` forces `im ∂_1 = rad L`, so the
   entries of `∂_1` generate `rad L` as a right ideal; consistently,
   `w_1 = dim Ext¹(S,S) = #loops at v = dim rad L/rad² L` — the window
   complex begins exactly like the minimal free resolution of `S_L`
   over `L`.  Eventual rigidity therefore asserts: the infinite
   minimal `L`-resolution of `S_L` can be REPLACED by a finite minimal
   free complex with the same start, `H_0 = S`, at the price of
   window-bounded higher homology.  REG (noncommutative) says this
   trade is impossible; the campaign's task is to prove it for
   `L`-realizable window complexes.
2. The rank-one sanity check: total rigidity (`w_{≥1} = 0`) dies
   immediately — `C = [L]` has `H_0 = L ≠ S` whenever a loop exists.
   The mechanism (dimension gap between rank data `w_i·dim L` and
   window-bounded homology) is the quantitative handle: minimality
   forces `dim H_e(C) ≥ w_e·dim soc_l(L)`, while the `S`-filtration
   caps `dim H_i(C)` — the next session should push this
   socle-versus-filtration squeeze through all degrees (the campaign's
   Lemma-O style counting, now over `L`).

## Canonical implications

- Ledger: round 38; REG restated as a finite-replacement impossibility
  for minimal resolutions over local algebras; the socle/filtration
  squeeze is the concrete attack recorded for next session, ahead of
  the QPA pincer test.

Date: 2026-07-16T13:29:26+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# A defect identity for the general knitting converse

Setting: `A` representation-finite over an algebraically closed field;
`E` not quotient-closed with `H_EE` unimodular and all trace columns
`u_V = H_EE^{-1} H_(E,V) >= 0`; `Y` a first-round violation (`Y` a
quotient of an `add E`-sum, `Y notin E`); `T_V := (+)_X X^(u_V(X))` the
numerical traces; `D(V) := [., T_V] - [., V]` the defect functions
(extended additively).  Let `g: E' -> Y` be the minimal right
`add E`-approximation (an epimorphism since `Y in Fac(add E)`), with
kernel `N = N_E (+) N'` split into its `add E`-part and the rest, and
`delta_Z := dim coker([Z, E'] -> [Z, Y]) >= 0` (zero on `E`).

## 1. Multiplicity decomposition (proved)

Applying `[X, -]`, `X in E`, to `0 -> N -> E' -> Y -> 0` (exact on
`E`-homs by the approximation property) and solving with the unimodular
`H_EE`:

    m_(E') = u_Y + m_(N_E) + sum over indecomposable summands W of N'
             of u_W.

The approximation's multiplicities decompose into the numerical trace of
`Y`, the `add E`-part of the kernel, and the numerical traces of the
non-`E` kernel summands.

## 2. The defect identity (proved)

Applying `[Z, -]` for arbitrary `Z` and substituting 1:

    D(Y)_Z + D(N')_Z = -delta_Z    for every Z.            (*)

Both defects are `<= 0` under the full Schur hypothesis (which states
exactly `D(V) <= 0` off `E` for EVERY `V notin E`), so (*) is a
conservation law splitting the lifting obstruction `delta` between the
violation's defect and the kernel's defect.

## 3. Base case `N' = 0`: forced structure

If the kernel lies in `add E`, then by 1 and unimodular multiplicity
determination `E' ~= T_Y (+) N`, so the approximation sequence reads

    0 -> N -> T_Y (+) N -> Y -> 0.

Consequences: `dvec T_Y = dvec Y` (equal dimension vectors — no
projective correction!); `T_Y <=_deg Y` (Riedtmann/Zwara from the
sequence); `T_Y != Y` forces `dim End Y > dim End T_Y`; and the
saturation `[T_Y, T_Y] = [T_Y, Y]` (from the `E`-equalities) plus
`h_YY = [Y, T_Y] + delta_Y` (evaluate (*) at `Z = Y`) pin every quantity.
The remaining clash to extract: the strict-degeneration End-growth
against the sequence's own End-bookkeeping — a single Ext/End
computation on the displayed sequence (candidates: apply `Hom(-, N)` and
the AR formula, or use Zwara's extension-chain description of minimal
degenerations to an indecomposable).  The general case then reduces
along (*) by induction on the kernel's non-`E` part, whose summands `W`
satisfy the same `E`-equalities and feed the same identity.

## Status

Items 1-2 are proved (elementary exact-sequence and unimodularity
arguments as displayed); item 3's forced structure is proved, its final
clash open.  This turns the general knitting converse into: (i) close
the `N' = 0` clash; (ii) run (*) as an induction over `N'`-summands.

## Proposed ledger changes

- Record identities 1-2 and the base-case forced structure under
  O14/claim 93 at `proved/agent`; the two-step plan (i)-(ii) replaces the
  bare column-overshoot target as the exact remaining gap of the general
  knitting converse.

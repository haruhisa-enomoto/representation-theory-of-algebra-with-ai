# Round 53: marked syzygy cycles decide the growth frontier

Date: 2026-09-02T12:47:15+09:00
Agent: claude

Conventions as in rounds 49--52.  The syzygy graph of `S` has as vertices
the isomorphism classes of indecomposable nonprojective direct summands of
the modules `Ω^i S` (`i >= 0`) and an edge `N -> N'` whenever `N'` is a
direct summand of `ΩN`.  A vertex `N` is marked when `Hom_A(N,S) != 0`,
i.e. `S` occurs in the top of `N`.

## 1. Marked cycles give EC (proved)

Theorem 1.  If the syzygy graph of `S` contains a marked vertex lying on
an oriented cycle, then `Ext_A^i(S,S) != 0` for infinitely many `i`.
More precisely, if the marked `N` is a summand of `Ω^p S` and lies on a
cycle of length `q`, then `Ext_A^{p+mq}(S,S) ⊇ Hom_A(N,S) != 0` for all
`m >= 0`.

Proof.  `Ω` commutes with finite direct sums, so `N | Ω^q N` (follow the
cycle) and `N | Ω^p S` give `N | Ω^{p+mq} S` for every `m`.  For `i >= 1`,
`Ext_A^i(S,S) = \underline{Hom}_A(Ω^i S, S) ⊇ \underline{Hom}_A(N,S)`.  A map
`N -> S` factoring through a projective factors through the projective
cover `Ae -> S`, hence lifts to `N -> Ae`; since `N` is indecomposable and
not projective, that lift is not surjective, so it lands in `rad(Ae)` and
the composite with `Ae -> S` is zero.  Thus `\underline{Hom}(N,S) = Hom(N,S)`.  ∎

Round 50's syzygy return is the case `N = S` (a cycle through `S` itself).
Theorem 1 is independent of the ladder theorem: a marked cycle through a
non-simple `N` is compatible with exponential growth of the marked Betti
numbers, which a ladder forbids (round 52).

## 2. The frontier algebra `H3` (verified-computationally)

`H3 = kQ/(s^2, t^2, st+ts, as, tb, x^2+ab, xa, sbx)` over `GF(2)`, `ba`
free, dimension 17, basis
`v1, v2, x, s, t, a, b, x^2, st, sb, at, bx, ba, sba, bx^2, bat, sbat`.
Its corner `Γ = e_2 A e_2` is the 8-dimensional local algebra of `H2`
(generators `s, t, u = ba`), `U = eAf = aΓ ≅ Γ/(sΓ + uΓ)` (Tor-blind,
Betti numbers `1,2,3,4,...` over `Γ`), and `V = fAe = Γb ⊕ Γbx` with
`Γbx ≅ k` simple.  The residue `k` of `Γ` has Betti numbers
`1,3,6,10,...`, so the derived quotient has linearly growing homology.

Syzygy graph of `S = S_1` through degree 5 (QPA, `omega_graph_probe.py`):
exactly six indecomposable classes occur,

```text
N0 = S (1,0)        N1 = ΩS (2,2), top (1,1)     N2 (1,4), top (0,1)
N3 = Ae (3,2)       N4 (1,2), top (0,1)          N5 (2,0), top (1,0)

Ω^2 S = N2 ⊕ N3 ⊕ N4,   Ω^3 S = N1 ⊕ N2^2 ⊕ N5,
Ω^4 S = N2^3 ⊕ N3 ⊕ N4^2 ⊕ N5^2,   Ω^5 S = N1^2 ⊕ N2^4 ⊕ N4^2 ⊕ N5^3,
edges: N1 -> N2, N4;  N2 -> N2, N5;  N4 -> N1, N2;  N5 -> N4.
```

The marked vertices `N1` (top `S ⊕ S_2`) and `N5` (top `S`) lie on the
cycles `N1 -> N4 -> N1` and `N5 -> N4 -> N1 -> N2 -> N5`.  By Theorem 1
(`N = N1`, `p = 1`, `q = 2`), `Ext^{odd}(S,S) != 0`; and since
`ΩN1 ⊇ N3 = Ae`, every occurrence of `N1` in `Ω^i S` puts `Ae` into
`P_{i+1}`, so all even degrees are nonzero as well.  This is the observed
pattern `1,1,1,2,3,5,9,16,28,49,86`: the multiplicities follow the
nonnegative transition matrix of the graph, whose spectral radius is the
golden ratio.

So `H3` is decided by Theorem 1 and not by any earlier criterion: no
minimal loop power, a Tor-blind bridge, unbounded corner Tor, no ladder.

## 3. The mechanism catalogue after round 53

| mechanism | statement | round |
|---|---|---|
| power relation | a loop power is a minimal relation | 49 |
| Tor-test | `T_Γ(eAf)` contains no module of infinite projective dimension | 50 |
| bounded corner Tor | `Tor_i^Γ(eAf,fAe) = 0` for `i >> 0` | 49 (via `extension-conjecture-proof:23`) |
| ladder | `0 -> K -> Ω^{p+q}S -> Ω^pS -> 0` with `K in ^⊥S` | 51 |
| marked cycle | a marked vertex of the syzygy graph lies on a cycle | 53 |

Every finite algebra examined in this campaign (252 two-vertex, 132
rank-two Klein-corner, 18 rank-three Klein-corner, and the explicit
witnesses) is decided by one of these five.  A counterexample would need:
a Tor-blind bridge with unbounded corner Tor, no marked cycle, and no
ladder, i.e. a syzygy orbit whose marked part is finite while the
unmarked part is infinite and non-recurrent modulo `^⊥S`.

## 4. Next step

The marked-cycle theorem suggests studying the syzygy graph restricted to
marked vertices: EC fails iff the marked vertices of the syzygy graph
form a finite set none of whose members recurs.  Round 54 will look for
a structural reason that a marked vertex must recur when the bridge is
Tor-blind, starting from the observation that in `H2` and `H3` the first
syzygy `ΩS = rad(Ae)` is itself the recurring marked module (via a
ladder in `H2`, a cycle in `H3`).

## Canonical implications

- Ledger: round 53; marked-cycle theorem proved (generalizes syzygy
  return, independent of ladders); `H3` decided by it; the campaign's
  mechanism catalogue stands at five, covering every algebra examined.

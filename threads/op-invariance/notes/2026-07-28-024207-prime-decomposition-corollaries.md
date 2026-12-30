# Prime-decomposition corollaries for the remaining nested cases

Date: 2026-07-28T02:42:07+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-023710-fiber-collision-projection.md` (Section 3:
prime decomposition of states).

## 1. Every hard Lemma-8 instance has both tower descents

In the hard adjacent-letter exchange (base `(x,y)`, trade `s`,
`t`-crossing at `(x.s, y)`, `r`-crossing at `(x, y.s)`, `s` adjacent
to both, `t` orth `r`), section transport gives
`tau_t = alpha_t + alpha_s in x` and `tau_r = alpha_r + alpha_s in y`.
Prime decomposition with the base readability `alpha_s notin x cup y`
forces:

```text
alpha_t in x      and      alpha_r in y .
```

Hence, by the tower calculus of the fiber-collision note
(`alpha_s in p <=> alpha_t in x`), BOTH crossings admit same-side
realizations through towers: `x.s = p.t` with `alpha_s in p` and
`tau_t in p`, and `y.s = zeta.r` with `alpha_s in zeta` and
`tau_r in zeta`.  Consequently `M_t` contains the member
`(p_0, y.s)` (via `p = p_0.s` and the trade at base `(p_0, y)`) and
`M_r` contains `(x.s, zeta_0)` — members sharing a full coordinate
with the OPPOSITE crossing's member.  The no-clean bridge should be
built from these realizations; the candidate first crossing
`(p_0, zeta) -> (p_0, y.s) in M_t` is blocked-valid exactly when the
height-3 tower `alpha_t + alpha_s + alpha_r` lies in `x` (the next
membership to resolve).  Also note `alpha_t, alpha_r in x cap y`: the
base member itself carries both letters' crossings.

## 2. Status

Together with the closures already proved, the consistency half of O2
now rests on: (i) the no-clean sub-case of Lemma 8 (Section 1 gives
the realization structure), (ii) Lemma 9 excursions of length >= 2,
(iii) the general link-graph connectivity (stuck-shape escapes, to be
re-derived against the corrected move repertoire).  All are exact on
the census; prime decomposition is the expected common engine.

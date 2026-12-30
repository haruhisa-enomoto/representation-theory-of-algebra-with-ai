# Rank-three dimension-33 pair frontier

Date: 2026-07-25T15:16:19+09:00
Agent: codex
Status: proved/agent (necessity of the pair screens);
verified-computationally (exact pair census)

## Result

The exact loopless strongly connected rank-three dimension-33 pair census has
`8,391,749` orbits, representing `100,660,836` labeled Cartan/arrow pairs
after the two-sided second-syzygy and length-three-capacity screens. Claim
116's profile-independent pair relay leaves exactly `5,190` canonical pairs.

Consequently, every split basic algebra over an arbitrary field with three
simple modules, dimension `33`, determinant `-1`, global dimension at most
three, and strongly connected ordinary quiver has one of those `5,190`
Cartan/arrow pairs up to vertex permutation and opposition.

This does not close dimension 33. The radical-layer profile stage remains
open. Its hardest bounded cost samples were censored, so the D32-scaled
`4.3`-hour eight-worker figure is only a scheduling prior.

The full census, computation boundary, verifier scope, and remaining work are
recorded in
[`rank-three-dimension33-gldim3-pair-frontier.md`](../../../results/cartan-determinant-counterexample/rank-three-dimension33-gldim3-pair-frontier.md).

## Canonical implications

- Record the exact pair reduction as Claim 179.
- Keep the certified rank-three `gldim<=3` no-counterexample frontier at
  dimension 32.
- Use the `5,190` stored pairs as the only input to a future dimension-33
  profile stage.

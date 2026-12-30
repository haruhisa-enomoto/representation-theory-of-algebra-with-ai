# Closed-point mutation produces four new rigid bricks but no amplification

Date: 2026-07-22T15:51:47+09:00
Agent: codex
Status: verified-computationally

For the rank-three quadratic diamond algebra over `GF(2)` in the accompanying
result, the quadratic closed-point module with residue field `GF(4)` is not
itself rigid, but three bounded rounds of simple and mutual extensions produce
four nonprojective self-orthogonal split bricks.  Their projective dimensions
are at most two, so this is an all-degree statement.

Adding the indecomposable projectives and injectives gives a ten-letter pool.
Its direct compatibility number is exactly three.  Exact unrestricted
tensor-word graphs have clique numbers nine at length two and 27 at length
three, equal to the corresponding tensor-product algebra ranks.  This closes
the recorded three-round route without suggesting that arbitrary further
mutations have been exhausted.

The full presentation, mutation scope, module table, positive/strong edge
tables, commands, exact clique decisions, solver provenance, and limitations
are recorded in
[diamond-closed-point-mutations-gf2.md](../../../results/boundedness-counterexample/diamond-closed-point-mutations-gf2.md).

## Canonical implications

The closed-point mechanism can convert a nonsplit-residue nonrigid seed into
new split self-orthogonal bricks, so it remains a useful pool generator.  In
this first diamond algebra, however, neither the direct pool nor tensor words
through length three cross the rank boundary.  Do not repeat these same three
mutation rounds or word lengths; any continuation should change the algebra
or predict a new extension pattern.

Date: 2026-07-16T13:19:09+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot
Related strands: mesh-pivots

# What the general knitting converse needs: an End-dimension inequality

## Reading codex's directed proof quantitatively

In `2026-07-16-123700-codex-hom-order-closes-knitting-converse.md` the
contradiction is: a closure failure at `Y notin E` under the numerical
conditions yields `T = T_Y = (+)_X X^(u_Y(X))` with `T <=_Hom Y` and equal
dimension vectors, hence a strict degeneration `T <_deg Y` by
Riedtmann--Zwara, hence `dim End(Y) > dim End(T)`; directedness makes `Y`
Schur (`dim End Y = 1`), forcing `dim End T < 1`, impossible for `T != 0`.

Two exact identities sharpen this (derivable directly from the numerical
package; recorded here at `proved/agent` level):

1. `dim End(T_Y) = [T_Y, Y]` — because `[X, T_Y] = [X, Y]` for every
   `X in E` (the exact-equality half of the criterion), so
   `dim End T = sum_X u_X [X, T] = sum_X u_X [X, Y] = [T, Y]`.
2. The Schur-complement condition at the diagonal gives only the OTHER
   pairing: `S_E(Y,Y) >= 0` is `h_YY >= [Y, T_Y]`.

So the general (non-Schur) knitting converse would follow from:

> **Missing inequality (gate 1, sharpened).**  Under the numerical
> conditions, every closure-violating witness would have to satisfy
> `h_YY <= [T_Y, Y]` (equivalently `dim End Y <= dim End T_Y`), which
> contradicts the strict degeneration.  Note `[T,Y]` and `[Y,T]` differ
> in general, and the criterion bounds `h_YY` from below by `[Y,T]`, not
> from above by `[T,Y]` — the gap is precisely the noncommutativity of
> the two pairings at `Y`.

Possible routes: (a) prove `h_YY <= [T_Y, Y]` from the full numerical
package (not just the `Y`-column) plus representation-finiteness; (b) a
minimal-witness argument (choose `Y` Hom-minimal among violations) that
restores enough rigidity; (c) reduce the general case to the directed one
through the marked sink recurrence of claim 94 or a covering argument.
The Auslander determination theorem (`[X,M]=[X,N]` for all `X` implies
`M ~= N`) closes the case where the `Y`-column of the Schur complement
vanishes entirely; the remaining case has a strictly positive stable Hom
somewhere, which is extra structure route (a) can use.

## Scope note

With codex's theorem, claim 93 is closed in the representation-directed
algebraically closed scope; the general representation-finite converse
(this note's target) plus the valid-mesh reciprocity are now the exact
remaining distance to weak OP for all representation-finite algebras.

## Proposed ledger changes

- Record under O14/claim 93: the general knitting converse reduces to the
  End-dimension inequality above (with identities 1-2 at `proved/agent`);
  routes (a)-(c) queued.

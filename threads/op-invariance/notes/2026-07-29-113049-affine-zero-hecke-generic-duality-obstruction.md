# Generic 0-Hecke duality already fails in affine A2

Date: 2026-07-29T11:30:49+09:00
Agent: codex
Type: refutation and route correction
Strand: cyclic covering and signed 0-Hecke transfer
Campaign: universal OP resolution

## Outcome

Reversal invariance is not a formal property of every finite-dimensional
module over an infinite-Coxeter 0-Hecke algebra.  It already fails for a
two-dimensional simple module of affine type `A2`.

Consequently claim 19 cannot be finished by saying that all finite-dimensional
simple 0-Hecke modules are one-dimensional or self-dual.  The uniform target
must use the special structure of the canonical automaton exterior modules
(or only their alternating virtual sum).

## Explicit module

Over any field, put

```text
A = [ 1  0 ]   B = [ 0  0 ]   C = [ 0  1 ].
    [ 0  0 ]       [-1  1 ]       [ 0  1 ]
```

These are the projections onto the three distinct lines

```text
L_A=<e_1>,  L_B=<e_2>,  L_C=<e_1+e_2>
```

along `L_B`, `L_C`, and `L_A`, respectively.  Thus

```text
A^2=A,  B^2=B,  C^2=C.
```

Moreover `AB=BC=CA=0`, so for every pair the length-three braid relation
holds with both sides zero:

```text
ABA=BAB=0,
BCB=CBC=0,
CAC=ACA=0.
```

Hence `A,B,C` define a representation of the affine-`A2` 0-Hecke algebra.

The only invariant lines of a rank-one projection are its image and kernel.
The three pairs are

```text
{L_A,L_B}, {L_B,L_C}, {L_C,L_A},
```

whose intersection is empty.  The two-dimensional representation is
therefore simple.

Direct multiplication gives

```text
ABC=0,
CBA=[-1  0]
    [-1  0],
```

and hence

```text
tr(ABC)=0 != -1=tr(CBA).
```

There is equivalently no nonzero matrix `J` satisfying
`JA=A^T J`, `JB=B^T J`, and `JC=C^T J`.

## Consequence for the active route

For a canonical exterior module `V_k`, the desired per-degree theorem says
that its character is fixed by the anti-involution reversing words.  The
exact block pairings and symmetric kernel chains of claim 20 prove this by
showing self-duality at the level of the Grothendieck group, block by block.
The example above shows that this fixedness is a special theorem about the
automaton modules, not about the ambient affine 0-Hecke category.

For OP itself, only the alternating virtual class

```text
sum_(k>=1) (-1)^(k+1) [V_k]
```

must be fixed.  A future uniform proof may exploit cancellations between
degrees rather than the stronger degreewise fixedness proved on the six
census graphs.

## Canonical implications

- The generic-simple-module shortcut to claim 19 is refuted.
- The uniform cyclic target remains special automaton-exterior self-duality,
  with alternating-degree cancellation still available as a weaker route.

Date: 2026-07-11 22:19 JST
Agent: codex
Type: correction

# Second correction: the explicit A2 transpose uses `b -> x -> a`, so `Tr(T_x)=L_a`

## Correction

The handedness correction
`2026-07-11-2216-transpose-shadow-handedness-correction.md` incorrectly said
that equations (3.1)--(3.4) of
`2026-07-11-2203-transpose-coordinate-shadow-obstruction.md` were unchanged.
Their **noncoordinate verdict** is unchanged, but their vertex labels used the
quiver of `End_A(G)` rather than the convention of these notes

```text
Gamma=End_A(G)^op.                                    (0.1)
```

This note gives the corrected calculation and supersedes only those four
equations and the sentence in the 2216 note declaring them unchanged.  The
support-tau-tilting theorem, corrected projective supports `C` and
`{}^perp C`, trace-filtration collapse, and corrected battery table all stand.

## Correct A2 calculation

Let `A=k(1->2)` and write

```text
a=S1,   b=S2,   x=(k -> k),
```

so the nonidentity irreducible maps are

```text
b -> x -> a,
```

and their composite is zero.  Since

```text
e_u Gamma e_v isomorphic to Hom_A(u,v),
```

the Auslander algebra in the convention (0.1) is

```text
Gamma = k(b -> x -> a)/(the length-two path).         (1.1)
```

Equivalently, with old numerical labels `1=a,2=b,3=x`, the arrows are
`2->3->1`, not `1->3->2`.

Let `P_u=e_uGamma`, let `Q_u=Gamma e_u`, and write `T_u,L_u` for the right
and left simples.  For the quotient-closed state

```text
C={a,b},
```

the coordinate quotient is `B_C=T_x`, with minimal right-projective
resolution

```text
0 -> P_a -> P_x -> T_x -> 0.                          (1.2)
```

Dualizing gives

```text
Tr(T_x)=coker(Q_x -> Q_a)=L_a.                        (1.3)
```

Therefore the AIR dagger is

```text
(B_C,P_a+P_b)^dagger=(L_a+Q_a+Q_b,0).                (1.4)
```

This is still not a coordinate-quotient pair.  A coordinate pair with zero
projective-pair component has empty killed coordinate and hence module
component the left regular module

```text
Q_a+Q_b+Q_x.
```

In (1.4), the nonprojective simple `L_a` occurs instead of `Q_x`.  Thus the
full transpose leaves the coordinate locus already in A2 exactly as claimed;
only the side labels in the first note were wrong.

## Proposed ledger changes

None without owner instruction.  If the A2 transpose obstruction is recorded,
use (1.1)--(1.4) here, not equations (3.1)--(3.4) of the 2203 note.

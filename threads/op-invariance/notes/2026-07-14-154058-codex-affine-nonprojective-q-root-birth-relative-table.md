Date: 2026-07-14T15:40:58+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry

# The eight-cell root-birth relative table at nonprojective Q

## 1. Outcome

The affine nonprojective-Q residual

```text
Omega_npQ=(I_B-s_B)+(I_Z-s_Z)-I_BZ,
kappa(Omega_npQ)=5/6
```

from
`2026-07-14-153533-codex-affine-double-wall-projective-q-closure-and-nonprojective-residual.md`,
read through its 15:36 correction, is exactly a projective-root-toggle
commutator on one fixed five-support.

On

```text
P0={A,Q,U,X,Z},                                      (1.1)
```

compare the actual nonprojective-Q factor family `G^-` with the family
`G^+` obtained when the same induced contact has `Q` projective.  The
relative localized current `kappa(G^+)-kappa(G^-)` has eight actual base
labels and total `5/6`.  Under the clean role anti-involution, those eight
labels map bijectively to the eight nonzero cells of the terminal overlap
`R0`.

Thus every terminal positive and negative cell has a precise relative
root-birth antecedent.  The remaining obstruction is no longer missing
cell ownership; it is that `G^+` is counterfactual when the actual `Q` is
nonprojective.  A sigma/contact theorem must supply the projective-root
toggle rather than silently identify the two families.

## 2. The two factor families and their weights

If `Q` is projective, the exact family is

```text
G^+={
 empty;
 A,Q;
 AQ,AU,QU;
 AQU,AUZ,QUZ;
 AQUZ
}.                                                    (2.1)
```

The nonzero localized weights are

| base | available extensions in `P0` | weight in `G^+` |
|---|---|---:|
| `A` | `Q,U` | `-1/6` |
| `Q` | `A,U` | `-1/6` |
| `AQ` | `U` | `+1/6` |
| `AU` | `Q,Z` | `-1/6` |
| `QU` | `A,Z` | `-1/6` |
| `AQU` | `Z` | `+1/2` |
| `AUZ` | `Q` | `+1/2` |
| `QUZ` | `A` | `+1/2` |

Their sum is one.

If `Q` is nonprojective, the exact family is

```text
G^-={empty,A,AU,AUZ}.                                (2.2)
```

Here `A` has the unique available extension `U`, `AU` has the unique
available extension `Z`, and `AUZ` has none.  Thus its only nonzero
localized weight is

```text
w^-(AU)=+1/6.                                        (2.3)
```

The value of `tau(Q)` is irrelevant to (2.2): every subset containing `Q`
is internally unrooted.  In particular `tau(Q)=Z` remains allowed in the
W2 source template.

## 3. Complete relative table

Subtract the weight functions of Sections 2.1 and 2.2 on their union.  The
result is

| base | `w^+-w^-` | relative role |
|---|---:|---|
| `A` | `-1/6` | first root singleton |
| `Q` | `-1/6` | toggled root singleton |
| `AQ` | `+1/6` | double-root base |
| `AU` | `-1/3` | old seat base changes `N_(2,1)->N_(2,2)` |
| `QU` | `-1/6` | second principal base |
| `AQU` | `+1/2` | common upper base |
| `AUZ` | `+1/2` | first principal upper base |
| `QUZ` | `+1/2` | second principal upper base |

Therefore

```text
kappa(G^+)-kappa(G^-)
 =-1/6-1/6+1/6-1/3-1/6+1/2+1/2+1/2
 =5/6.                                                (3.1)
```

The `-1/3` at `AU` is load-bearing.  It is not one new curvature cell: the
same actual base has weight `+1/6` before root birth and `-1/6` after root
birth because its available degree changes from one to two.  Any contact
complex which retains only appearing/disappearing bases misses this weight
jump.

## 4. Cellwise identification with the terminal overlap

The clean anti-involution restricts on these labels as

```text
A   -> B,
Q   -> Z,
AQ  -> BZ,
AU  -> BU,
QU  -> ZU,
AQU -> BUZ,
AUZ -> BUQ,
QUZ -> ZUQ.                                          (4.1)
```

These are exactly the eight nonzero terminal cells in the once-only
ownership table of the 15:27 affine note.  For every label except `AU`, the
relative weight in Section 3 equals the terminal cell's own weight.  At
`AU->BU`, the terminal cell has weight `-1/6` and the actual source seat
base has weight `+1/6`; their difference is the displayed `-1/3`.

Consequently (4.1) gives the exact decorated identity

```text
terminal R0 current - actual nonprojective-Q P0 current
 = projective-root-toggle relative current.           (4.2)
```

Equation (4.2) is the cell-level form of `Omega_npQ`.  It simultaneously
contains

```text
the lower root nerve:       -1/6,-1/6,+1/6;
the two principal charts:   BU,ZU,BUQ,ZUQ;
the common upper base:       BUZ;
the incoming-seat weight jump at AU/BU.               (4.3)
```

No terminal cell is discarded, selected twice, or assigned by a scalar
matching rule.

## 5. Exact limitation

This table does not prove cancellation of `Omega_npQ`.  In the actual
nonprojective-Q packet, `G^+` is not an actual good-base family: it is the
family on the other side of the missing projective-root wall.  The exact
contact commutator is therefore the eight-cell relative current (3.1),
including the availability jump at `AU`.

To close it, sigma must pair one of the following actual events with the
toggle:

```text
- Q reaches a projective wall;
- a direct projective root of Q appears;
- a two-step projective stem becomes good;
- a contact changes the q-free lower family or the AU availability degree.
```

The strict root-pair Cech theorem resolves duplicate direct roots once such
roots are actual.  It does not create the missing root, so it cannot by
itself erase (3.1).  Likewise the exterior affine return cap changes none
of the eight weights; it only decorates the returned branch.

## Proposed ledger changes

- Refine the nonprojective-Q affine residual from its scalar `5/6` to the
  eight-cell root-birth relative table in Section 3.
- Record the cellwise anti-role identification (4.1) with every terminal
  overlap cell and the load-bearing `AU` weight jump `+1/6 -> -1/6`.
- Replace “principal ownership” by the sharper remaining gate: transport
  the projective-root-toggle contact commutator, including base-weight
  changes, to an actual projective wall/direct-root/two-step-root event.

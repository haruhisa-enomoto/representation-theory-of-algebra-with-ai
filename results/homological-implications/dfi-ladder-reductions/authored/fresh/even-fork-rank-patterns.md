# Exact generic-rank classification of the even-fork selections

Constructing author: `/root/fresh_candidates`, 2026-09-27.
Status: an original finite integer-lattice argument, taking the general
rank obstruction in `root/generic-rank-obstruction.md` as a supplied lemma.
This does not audit that lemma or prove the DFI conjecture. No QPA or other
computational algebra operation is used.

## Input and notation

The supplied necessary condition for finite global dimension is that the
selected indecomposable rank vectors generate `Z^P`, where P is the set of
branches on which their direct sum has nonzero generic rank. We classify
this lattice condition exactly; it is NOT asserted sufficient for finite
global dimension.

Write the nonfork rank types as

```
E=(1,0,0), represented by A;
H=(1,1,1), represented by R or X_i or Y_i;
U=(0,1,1), represented by B or M_i;
V=(2,1,1), represented by N_i.
```

Presence means that at least one selected indecomposable of that rank type
occurs. Multiplicities do not affect the generated lattice. Write

```
K = [E is present] OR [H is present AND (U or V is present)].
```

The four supplied fork vectors, with the published rank-table signs, are

```
C+=(1,0,1), C−=(1,1,0), D+=(0,0,1), D−=(0,1,0).
```

The result below first uses actual selected subsets of these four symbols,
so it does not depend on a choice of AR arm labels.

## Complete label-independent table

Simultaneously exchanging + and − preserves every condition. Accordingly
one representative of each symmetric fork subset is sufficient:

| Selected fork subset | Exactly when its lattice is `Z^P` |
|---|---|
| At least three of the four fork symbols | Always |
| `{C+,D+}` or `{C−,D−}` | Always |
| `{C+,D−}` or `{C−,D+}` | E, U or V is present |
| `{C+,C−}` | E or H is present |
| `{D+,D−}` | E or H is present, or V is absent |
| `{C+}` or `{C−}` | K |
| `{D+}` or `{D−}` | K, or all nonfork types present belong to `{U}` |
| No fork symbols | The nonzero module has only type E summands |

In the singleton-D row the set of nonfork types is allowed to be empty. In
the two-D row, if E and H are absent and V is absent, all selected summands
have first rank coordinate zero; saturation is required only on the two
tangent branches. Thus this exception must not be discarded by treating
all modules as having full support.

## Proof

Let `e=(1,0,0)`, `y=(0,1,0)`, `z=(0,0,1)`, and `f=y+z`. The nonfork types
are `e,e+f,f,2e+f`.

Any three fork vectors generate `e,y,z`: a triple contains both D vectors,
which give y and z, or both C vectors and one D vector, from which e and the
remaining coordinate vector are obtained by subtraction. This also proves
the four-vector case.

The same-sign pair `C+=e+z,D+=z` generates e and z. If another selected
vector has a nonzero y coordinate, every such nonfork vector has y coordinate
one, and subtraction of integer multiples of e and z gives y. If none does,
only e and z belong to the support, and they are already generated. This
proves the same-sign row, and the other sign is symmetric.

The opposite-sign pair `C+=e+z,D−=y` has full support and spans a primitive
rank-two lattice. Its quotient in `Z^3` is Z, with coordinate map
`(x,y,z) -> x−z`. The images of E,H,U,V are respectively `1,0,−1,1`.
Thus the quotient is generated precisely when E, U or V is present.

The pair `C+=e+z,C−=e+y` again has full support and primitive rank-two span.
The quotient coordinate is `x−y−z`; the images of E,H,U,V are `1,−1,−2,0`.
Their gcd is one exactly when E or H is present. Otherwise the generated
lattice has rank two or has index two, and is not saturated to `Z^3`.

For the pair `D+=z,D−=y`, only the first coordinate remains. If E or H is
present, a first coordinate one generates the missing e. If neither occurs
but V does, the support is all three branches and the first coordinates of
all generators are even, giving index two. If E,H,V are all absent, only
U may occur; the support is the two tangent branches and y,z already form
its entire integer lattice.

For the singleton `C+=e+z`, first suppose E is present. We obtain z by
subtraction, and any selected nonfork type besides E has y coordinate one,
so it supplies y if that branch is supported. Hence the condition is
satisfied. If H and U are present, `H−U=e`; if H and V are present,
`V−H=e`. Both give the same argument. This proves sufficiency of K.
For necessity, assume K fails. If H is present, it is the only nonfork type
present: E is absent, and neither U nor V can occur. The two generators
C+,H have full support but span rank two. If H is absent as well, the
nonfork set lies in `{U,V}`. With at most one of these types the rank is
less than the support size. With both, the determinant of C+,U,V has
absolute value two. The no-nonfork case has rank one on its two supported
branches. Every case fails. The C− case is symmetric.

For singleton `D+=z`, if K holds, the same subtractions produce e, and any
other supported branch is supplied by a type with its y coordinate one;
when E alone is present the support is just e,z. If only type U occurs,
possibly not at all, z together with U=y+z generates exactly the supported
coordinate lattice. Conversely suppose K fails and a nonfork type outside
`{U}` occurs. If H occurs, it is the sole nonfork type and gives only two
generators on three supported branches. Otherwise V occurs and E,H do not.
With V alone there is again a rank defect. With U as well, the first
coordinate of every generator is even, so the full-support lattice has
index two. This proves the singleton-D row.

Finally, with no fork symbols every rank vector has equal last two
coordinates. If any nonfork type other than E occurs, both tangent branches
are supported and this equality prevents the full coordinate lattice.
If only E occurs and the module is nonzero, E generates its one-branch
lattice. These cases exhaust every subset of the four fork vectors and
complete the classification.

## Translation to the four AR arm-selection types

The signs in the supplied rank table must not be treated as names of the
τ-pairs. The supplied almost-split middle at a fork vertex is a terminal
strip module of type H, hence rank `(1,1,1)`. Rank additivity therefore forces

```
τ-pairs: (C+,D−) and (C−,D+),
```

since `rank(C+)+rank(D−)=rank(C−)+rank(D+)=(1,1,1)`.
This translation uses the supplied almost-split incidence and rank data;
if alternative source labels are used, the label-independent table above
remains authoritative.

For each of these two τ-pairs let arm type B mean both selected, C only its
C-coordinate selected, D only its D-coordinate selected, and N neither
selected. Up to swapping the two arms, the ten cases are consequently:

| Arm types | Exactly when the rank condition holds |
|---|---|
| BB | Always |
| BC | Always |
| BD | Always |
| CC | E or H is present |
| CD | Always |
| DD | E or H is present, or V is absent |
| BN | E, U or V is present |
| CN | K |
| DN | K, or all nonfork types belong to `{U}` |
| NN | Nonzero E-only module |

For modules of full support the DD condition simplifies to E or H present;
its other cases have no transverse support. The E-only NN case is the
separately supplied smooth-branch case of global dimension one. Every
other NN case is excluded by the rank obstruction. More generally, failure
of any table condition rules out finite global dimension, whereas passing
the table is only a necessary test.

Date: 2026-07-14T15:01:24+09:00
Agent: codex
Type: theory
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry

# The affine double wall has no single canonical split cell in localized curvature

## 1. Independent verdict

The terminal opposite-core role maps in
`2026-07-14-145724-codex-affine-wall-terminal-s-seats-and-split-gate.md`
are correct, including the one-return decoration and the W2 translations.
Thus one injective wall leaf gives one genuine terminal S seat of weight
`+1/6`, and its scalar endpoint charge matches the single initial Q seat.

When both wall leaves are injective, the numerical expression

```text
2(1/6)-1/6=1/6                                      (1.1)
```

is valid only after choosing one negative split token.  The induced
good-deletion geometry does not supply a unique such token.  On the literal
five-support obtained by adjoining both injective roots to the three common
terminal roles, there are two `N_(1,2)` bases and two `N_(2,2)` bases,
together with additional positive cells.  Its full local curvature is `1`,
not `-1/6`.

The clean-versus-returned labels select a plausible oriented
`N_(1,2)->N_(2,2)` strip, but both endpoints are separately counted by the
established curvature and no differential identifies the strip with one
negative cell.  Hence (1.1) is not yet an exact Euler balance in the
coefficient current.  A new occurrence allocation is still required.

## 2. Terminal role maps

Use the strict core notation

```text
D0={A,U,B,X,Z},       Y=tau(U),       Q=tau(Y),

A->U, U->B,Z, B,Z->X, X->U,
U->Y, Y->A,X,Q, Q->U.                                (2.1)
```

If `B` is injective, reversal gives the strict S roles

```text
(A_S,U_S,B_S,X_S,Z_S)=(B,U,A,Y,Q).                  (2.2)
```

The six required arrows and translate relations are present and there is no
extra internal arrow.  The feasible chain and seat are

```text
empty < {B} < {B,U} < {B,U,Q},
{B,U}->{B,U,Q}.                                      (2.3)
```

If `Z` is injective, the roles are

```text
(A_S,U_S,B_S,X_S,Z_S)=(Z,U,X,Y,Q).                  (2.4)
```

The old arrow `Z->X` reverses to the unique allowed return
`B_S->A_S`; every other internal arrow is the strict skeleton.  The return
enters the S-projective root and does not change

```text
empty < {Z} < {Z,U} < {Z,U,Q}.                       (2.5)
```

In W2, two simultaneous mesh rotations give exactly

```text
s_b injective: (s_b,z,t_b,x,u),  clean;
s_z injective: (s_z,z,t_z,x,u),  return t_z->s_z,     (2.6)
```

with seats `{s_b,z}->{s_b,z,u}` and
`{s_z,z}->{s_z,z,u}`.  The second return is the translate of `X->Z` in
(2.4).  All other vertices of each five-set are noninjective, so the stated
injective leaf is the unique S-projective root.  This independently verifies
the four terminal seats and their `+1/6` charges.

## 3. The literal double-wall overlap

The W0 terminal supports (2.2) and (2.4) have common roles `{U,Y,Q}`.
If both `B,Z` are injective, the unique five-set obtained by adjoining both
roots to this literal intersection is

```text
R0={B,Z,U,Y,Q}.                                      (3.1)
```

In the opposite AR quiver its induced arrows and translates are

```text
B,Z,Y -> U -> Q -> Y,
tau_S(Q)=Y,       tau_S(Y)=U,
tau_S(U)=X outside R0.                               (3.2)
```

Both `B,Z` are S-projective.  Any subset containing `Y` is unrooted unless
it also contains `U,Q`; in the latter case `(U,Q,Y)` is a marked hook and
the subset is killed.  On the remaining four vertices, goodness is exactly
rooted access along

```text
B,Z -> U -> Q.
```

Therefore the complete induced feasible family is

```text
empty;
B, Z;
BZ, BU, ZU;
BUZ, BUQ, ZUQ;
BUZQ.                                                 (3.3)
```

Its available-degree data are

```text
N_(1,2)=2,
N_(2,1)=1,       N_(2,2)=2,
N_(3,1)=3,                                        (3.4)
```

with `N_(0,2)=1`, `N_(4,0)=1`, and no other relevant entry.  Hence

```text
kappa_5(R0)
 =3/2+1/6-2/6-2/6
 =1.                                                   (3.5)
```

At W2 the literal common support is

```text
R2={s_b,s_z,z,x,u}.                                   (3.6)
```

Substitution

```text
(B,Z,U,Y,Q) -> (s_b,s_z,z,x,u)
```

identifies its opposite arrows, translates, feasible family, and every
number in (3.3)--(3.5).  Thus the multiplicity obstruction is identical in
W0 and W2.

## 4. Why the apparent split strip is not yet one Euler cell

The affine roles do distinguish the clean `b` leaf from the returned `z`
leaf.  On `R0` this selects the feasible edge

```text
{B}->{B,U}.                                           (4.1)
```

At its source, `Z,U` are the two available extensions, giving one actual
`N_(1,2)` base.  At its target, `Z,Q` are the two available extensions,
giving one actual `N_(2,2)` base.  The edge activates `Q` while the second
root `Z` stays available.  At W2 the identical strip is

```text
{s_b}->{s_b,z}.                                       (4.2)
```

Thus there is a genuine role-labelled transition between two cells, each
of curvature weight `-1/6`.  This is a useful candidate for the missing
split transport.  It does not prove that the pair is a single cell:

1. `N_(1,2)` and `N_(2,2)` are distinct summands of the established
   supportwise curvature and both occur in (3.4);
2. the returned-root versions based at `Z` and `ZU` (or at `s_z` and
   `s_z z`) are equally real;
3. (3.3) also contains one positive `N_(2,1)` and three positive
   `N_(3,1)` bases; and
4. no proved sigma-compatible differential partitions these cells among
   neighboring occurrence packets.

Choosing one endpoint of (4.1) as the unique `-1/6` correction makes the
scalar arithmetic (1.1) work, but is an allocation convention, not a
consequence of the current defined so far.  The clean/return decoration can
orient a future differential; it does not remove the other actual cells.

## 5. The translated Q cores supply no hidden seats

In W2 the inverse translates of the initial five-core are

```text
D1={B,X,t_b,Z,t_z},
D2={t_b,Z,s_b,t_z,s_z}.                               (5.1)
```

Every displayed vertex has a defined original `tau`:

```text
tau(B)=A, tau(X)=U, tau(t_b)=B, tau(Z)=X, tau(t_z)=Z,
tau(s_b)=t_b, tau(s_z)=t_z.
```

Thus neither `D1` nor `D2` contains an original projective, even when
`s_b` or `s_z` is injective.  No nonempty subset of either support is
Q-rooted, so their induced Q-good families contain only `empty` and their
local Q curvature is zero.  They cannot be inserted as translated Q seats
to repair (1.1).

## 6. Exact remaining gate

The affine terminal result is now:

```text
one injective leaf:
  one Q seat and one S seat have equal endpoint charge +1/6;

two injective leaves:
  two S seats exist, but the natural overlap has four negative bases,
  not one canonical negative cell.                    (6.1)
```

To complete the double-wall compactification one must construct a
sigma-compatible occurrence differential which makes one oriented strip
such as (4.1) the wall boundary and assigns every other cell in (3.3)
exactly once.  Until then, “two seats minus one split cell” is a correct
formal Euler mnemonic but not an exact localized-curvature identity.

## Proposed ledger changes

- Retain the proved W0/W2 terminal role maps and one-return decorations from
  the 14:57 note; they pass this independent audit.
- Sharpen the double-injective split gate by the exact overlap family
  (3.3): it contains two `N_(1,2)` and two `N_(2,2)` bases and has local
  curvature `1`, so no unique `-1/6` cell is supplied by restriction alone.
- Record the clean-root strip (4.1)--(4.2) as a canonical candidate
  transition, not yet a single Euler cell.
- Record that translated `D1,D2` have no nonempty Q-rooted subsets and
  cannot provide missing quotient seats.
- Keep the sigma differential, split-cell allocation, affine wall current,
  and universal corank five open.

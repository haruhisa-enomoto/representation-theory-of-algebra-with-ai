Date: 2026-07-14T14:57:24+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry; mechanism-guided realization/refutation

# Terminal S seats of the affine wall and the exact split gate

## 1. Outcome

The forced seven-vertex contact around every strict `R=b+z` occurrence core
contains an exact terminal dual core at each injective wall.  If the first
outer leaf is injective the dual core is clean; if the second outer leaf is
injective it carries exactly one additional return into the dual projective
root and no other extra arrow.  The return does not alter the restricted
good family or its localized curvature seat.

Consequently the affine wall transports the initial quotient-side seat

```text
{A,U} -> {A,U,Z},       local kappa weight +1/6        (1.1)
```

to one or two terminal submodule-side seats of the same weight.  With exactly
one injective wall leaf the endpoint seat charges match one-for-one.  With
both leaves injective, one initial seat has two terminal seats; the remaining
wall-current problem is precisely one negative `-1/6` split/overlap cell of
the localized formula, in either its `N_(2,2)` or `N_(1,2)` realization.

This note does **not** assert that such a negative cell has already been
identified.  It proves the wall role maps, the exact induced nonarrows, and
the endpoint feasible chains.  Sigma compatibility through the internal
replicas and the double-wall split cell remain open.

## 2. The exact seven-vertex contact

Write a strict occurrence core as

```text
D={A,U,B,X,Z},       Y=tau(U),       Q=tau(Y),

A->U, U->B,Z, B,Z->X, X->U,
tau(B)=A, tau(X)=U, tau(Z)=X.                         (2.1)
```

The Four-Term/q-contact and clean affine-section theorems give the complete
induced arrow set on

```text
E={A,U,B,X,Z,Y,Q}:

A->U,
U->B,Z,Y,
B,Z->X,
X->U,
Y->A,X,Q,
Q->U.                                                (2.2)
```

There are no other arrows inside `E`.  Indeed, the strict core is full, the
affine section on `{Y,X,Q,A,B,Z}` is full, the `u` and `x` meshes are closed,
and the clean `q`-contact theorem excludes the remaining pairs involving
`Q`.  The formerly optional `B->A` return is excluded by its proved
sectional bypass.

The quotient-side induced good family on `D` is

```text
empty, {A}, {A,U}, {A,U,Z}.                           (2.3)
```

This follows directly from the strict-core factor ladders.  The `B` branch
has the dying hook `A->U->B` with `tau(B)=A`; adding `X` exposes the analogous
translated hook; and the full core is the established hookless killed set.
The `Z` branch reaches the projective wall in `{A,U,Z}`.  Thus (2.3) is the
same four-element feasible chain as the strict endpoint chain in the local
curvature theorem, and its unique seat is (1.1).

## 3. An injective B wall gives a clean dual core

Assume `B` is injective.  Put

```text
(A_S,U_S,B_S,X_S,Z_S)=(B,U,A,Y,Q).                   (3.1)
```

On the five-set

```text
T_B={B,U,A,Y,Q},                                     (3.2)
```

the arrows from (2.2) are exactly

```text
U_S->A_S,
B_S,Z_S->U_S,
X_S->B_S,Z_S,
U_S->X_S.                                            (3.3)
```

These are the reversals of the six strict-core arrows, with no extra arrow.
The translate relations also reverse correctly:

```text
tau(A_S)=B_S,       tau(U_S)=X_S,
tau(X_S)=Z_S.                                         (3.4)
```

Hence, viewed in the opposite AR quiver, (3.1) is a clean strict rooted core
with projective root `A_S` (equivalently injective root `B` on the S side).
Dualizing (2.3) gives

```text
G_S|_(T_B)={empty,{B},{B,U},{B,U,Q}},                 (3.5)
```

and the terminal S seat is

```text
{B,U} -> {B,U,Q},       local kappa weight +1/6.      (3.6)
```

## 4. An injective Z wall has one inert root return

Assume instead that `Z` is injective and put

```text
(A_S,U_S,B_S,X_S,Z_S)=(Z,U,X,Y,Q).                   (4.1)
```

The induced set

```text
T_Z={Z,U,X,Y,Q}                                      (4.2)
```

again has all six arrows (3.3).  It has one additional arrow and only one:

```text
Z->X,       equivalently B_S->A_S in the opposite.    (4.3)
```

Thus (4.3) is a return into the dual projective root.  It does not create
outward root access and it is encountered only after the factor ladder has
reached that root.  The strict feasible-family proof is unchanged:

```text
G_S|_(T_Z)={empty,{Z},{Z,U},{Z,U,Q}},                 (4.4)

{Z,U} -> {Z,U,Q},       local kappa weight +1/6.      (4.5)
```

The return is inert for (4.4)--(4.5), but it is not erased from a fully
decorated occurrence current.  Any sigma chain map must carry this bit.

## 5. W0 and W2 terminal-seat tables

For W0, use the original core

```text
D0=(a,u,b,x,z),       Y0=y, Q0=q.                    (5.1)
```

The exact endpoints are therefore

| injective wall | terminal S roles | terminal seat | decoration |
|---|---|---|---|
| `b` | `(b,u,a,y,q)` | `{b,u}->{b,u,q}` | clean |
| `z` | `(z,u,x,y,q)` | `{z,u}->{z,u,q}` | one return `z->x` |

For W2, the terminal translated occurrence core is

```text
D2=(t_b,z,s_b,t_z,s_z),       Y2=x, Q2=u.             (5.2)
```

Recall that `D2` is not itself Q-rooted: its first role `t_b` is
nonprojective.  It is used only to locate the terminal injective wall.  The
terminal S table is

| injective wall | terminal S roles | terminal seat | decoration |
|---|---|---|---|
| `s_b` | `(s_b,z,t_b,x,u)` | `{s_b,z}->{s_b,z,u}` | clean |
| `s_z` | `(s_z,z,t_z,x,u)` | `{s_z,z}->{s_z,z,u}` | one return `s_z->t_z` |

These are literal substitutions into Sections 3--4; all required arrows and
nonarrows follow from the full replicated sections.

## 6. The split/merge obstruction in localized curvature

The supportwise curvature theorem is

```text
kappa_5(S)
 =N_(4,1)+(1/2)N_(3,1)+(1/6)N_(2,1)
  -(1/6)N_(2,2)-(1/6)N_(1,2).                        (6.1)
```

The initial Q core contributes one `N_(2,1)` seat of weight `+1/6`.  If
exactly one wall leaf is injective, Sections 3--5 produce exactly one
terminal S seat of the same weight.  This is an exact endpoint charge match,
although a sigma-compatible transport through all internal decorations is
still required.

If both wall leaves are injective, Sections 3--5 produce two distinct
terminal S five-sets and hence two `+1/6` seats.  Relative to the one initial
Q seat, the wall has a single `+1/6` split surplus.  Formula (6.1) shows that
one genuine double-availability cell in either

```text
N_(2,2) or N_(1,2)                                   (6.2)
```

has exactly the required `-1/6` weight.  The terminal role maps do not by
themselves decide which support contains (6.2).  The two terminal supports
intersect in the three roles `{U,Y,Q}` (or `{z,x,u}` at W2), making that
literal overlap the first canonical merge candidate.  Exterior contacts may
enlarge the merge state, and goodness and available degree must in either
case be checked by the factor-ladder criterion.

This is the exact remaining affine-wall current gate:

```text
single injective wall:
  prove sigma transport of one return-aware +1/6 seat;

double injective wall:
  identify the literal -1/6 N_(2,2)/N_(1,2) overlap cell
  and prove the split/merge sigma identity.            (6.3)
```

No freely generated pair cell and no unverified good base is used here.

## 7. Scope audit

- The induced-arrow/nonarrow claims use the actual-AR strict-core, affine
  fullness, and q-contact theorems; no synthetic realization is assumed.
- The extra `Z->X`/`s_z->t_z` return is retained in the decorated state even
  though it is inert for the restricted feasible chain.
- The translated cores `D1,D2` are occurrence replicas, not additional
  quotient-rooted seats.
- Equality of endpoint `+1/6` charges is not yet a current chain map.  The
  support-Cech correction warns that sigma compatibility is load-bearing.
- The double-wall negative cell in (6.2) is predicted by the exact local
  coefficient, not asserted to exist without a factor-ladder check.

## Proposed ledger changes

- Add the clean `B`-wall and one-return `Z`-wall dual role maps, with their
  exact terminal S feasible chains and `+1/6` seats, as `proved/agent`.
- Record the analogous W2 terminal maps at `s_b,s_z`, while explicitly
  keeping `D1,D2` as nonrooted occurrence replicas.
- Refine the affine current gate to (6.3): a one-seat sigma transport for a
  single injective leaf, and one literal negative `N_(2,2)`/`N_(1,2)` merge
  cell when both leaves are injective.
- Keep identification of that overlap cell, full decoration transport,
  global occurrence-to-set assembly, and universal corank five open.

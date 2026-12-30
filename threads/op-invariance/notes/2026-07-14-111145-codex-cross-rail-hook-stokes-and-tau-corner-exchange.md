Date: 2026-07-14T11:11:45+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: factor-tau ladder death geometry; boundary-moment current

# Cross-rail hook Stokes and the exact tau-corner exchange

## 1. Outcome and correction

Section 6 of
`2026-07-14-104641-codex-five-hook-overlap-and-second-current-gate.md`
isolated a length-five cross-rail return `rho` as a new obstruction to
transporting the scalar triple-strip count.  The scalar statement is true,
but the conclusion about the full current is not: `rho` is already absorbed
by the faces-minus-edges-plus-corner hook current

```text
W_1-C_5-R_5+W_3.                                      (1.1)
```

The real adjacent boundary is the conversion of an exact spaced hook pair
into a hookless middle-feeder diamond.  This note proves that conversion as
an actual-AR tau-corner exchange.  On every nonfixed cyclic occurrence
component, and in the interior of every nonfixed chain component, it pairs
the state in (1.1) with the corresponding hookless corridor state.

This does **not** exhaust all nonfixed hookless persistence.  A general
one-hook middle-feeder or endpoint branch can have a longer ordered ladder
which is not the clean diamond considered here.  Section 8 states that
remaining class exactly.  Thus this note corrects the purported `rho` gate
without claiming the universal corank-five identity.

## 2. The complete five-window hook table

Take a five-vertex directed window

```text
A -> B -> C -> D -> E
```

and retain the three possible consecutive hook occurrences

```text
h_0=(A,B,C),       h_1=(B,C,D),       h_2=(C,D,E).
```

Let `epsilon_i` be the visibility indicator of `h_i`.  On this occurrence
window the consecutive-pair, spaced-pair, and triple terms are

```text
C=epsilon_0 epsilon_1+epsilon_1 epsilon_2,
R=epsilon_0 epsilon_2,
T=epsilon_0 epsilon_1 epsilon_2.                       (2.1)
```

The complete table is

| hook word | `W_1` | `C` | `R` | `W_3` | `W_1-C-R+W_3` |
|---|---:|---:|---:|---:|---:|
| `000` | 0 | 0 | 0 | 0 | 0 |
| `100` | 1 | 0 | 0 | 0 | 1 |
| `010` | 1 | 0 | 0 | 0 | 1 |
| `001` | 1 | 0 | 0 | 0 | 1 |
| `110` | 2 | 1 | 0 | 0 | 1 |
| `011` | 2 | 1 | 0 | 0 | 1 |
| `101` | 2 | 0 | 1 | 0 | 1 |
| `111` | 3 | 2 | 1 | 1 | 1 |

Equivalently,

```text
epsilon_0+epsilon_1+epsilon_2
 -(epsilon_0 epsilon_1+epsilon_1 epsilon_2)
 -epsilon_0 epsilon_2
 +epsilon_0 epsilon_1 epsilon_2
 =1_[epsilon != 000].                                  (2.2)
```

This is the five-point specialization of the occurrence-cube Stokes law.
It is also the local form of the already proved identity
`W_2=C_5+R_5`.

## 3. The cross-rail return is an internal edge/corner move

In the orientation above, a return

```text
rho_Q: E -> B
```

adds a predecessor only at `B`.  It therefore destroys `h_0` and preserves
`h_1,h_2`:

```text
111 -> 011.
```

The four changes are

```text
Delta W_1=-1,   Delta C=-1,   Delta R=-1,   Delta W_3=-1,
```

and hence

```text
Delta(W_1-C-R+W_3)=0.                                 (3.1)
```

After reversal, the dual return destroys `h_2` instead and gives
`111 -> 110`; the same calculation proves (3.1).  Thus the return which
looked like a new scalar `W_3` blocker is exactly one face, two pair-edge
changes in total, and the triple corner.  No separate `rho` charge is
needed once all four terms are retained.

In the sigma-chain convention

```text
O=(y_0,...,y_L),   beta_e=(y_(e+1)->y_e),
tau y_e=y_(e+2),
```

the length boundary is consequently:

| chain length | possible hook-current boundary |
|---|---|
| `L<=2` | no wall hook window |
| `L=3` | one hook face only |
| `L=4` | two consecutive faces and their `C` edge; no `W_3` corner |
| `L>=5` | all three faces, two `C` edges, the `R` edge, and the `W_3` corner |

For a cyclic occurrence word the simultaneous shift is read modulo the
period, so it has no wall face.  For folds, occurrence labels are retained.
If two labelled positions carry the same underlying vertex, the associated
five-set indicator is multiplied by the shift-invariant collision factor
`1-[x_f=x_g]`; the lost term lies on its indicated edge or corner, rather
than producing an interior defect.  A full rooted triple strip cannot live
entirely on a wall-free cyclic word, because its unique entrance vertex is
projective, but the occurrence identity (2.2) still applies before the
rooted-set projection.

## 4. Consecutive-core extension and contact table

Let

```text
c=(a_0,a_1,a_2,a_3)
```

be a bare consecutive core carrying the hooks

```text
h_0=(a_0,a_1,a_2),       h_1=(a_1,a_2,a_3).
```

For a fifth vertex `s`, preservation of both hooks is exactly

```text
s notin N^-(a_1) union N^-(a_2) union N^-(a_3).        (4.1)
```

Subject to (4.1), rootedness has the following two disjoint forms.

```text
a_0 projective:
  s is projective, or s receives an arrow from the core;

a_0 nonprojective:
  s is projective and s -> a_0.                         (4.2)
```

This is the contact form of the exact extension formula (5.2) in the
earlier five-hook note.  The incoming blocker table is

| fifth-vertex contact | hook word after adjoining `s` | signed hook state | occurrence role |
|---|---|---:|---|
| none of `s->a_1,a_2,a_3` | `11` | 1 | preserving spectator, exit, or root feeder as in (4.2) |
| `s->a_1` | `01` | 1 | first-face blocker |
| `s->a_2` | `00` | 0 | shared-middle feeder; possible hookless corridor |
| `s->a_3` | `10` | 1 | second-face endpoint branch |

Adjacent simultaneous contacts are impossible: `s->a_1->a_2` together
with `s->a_2`, or `s->a_2->a_3` together with `s->a_3`, is a forbidden
transitive triangle.  The nonadjacent pair `s->a_1,s->a_3` contains, after
meshing `s->a_3` across `tau a_3=a_1`, the 2-cycle
`s<->a_1`; it belongs to the fixed/cyclic contact sector.  Thus the four
rows above are the complete strict nonfixed single-contact table.

The first and last blocker rows need no new hook-union charge, because one
face survives.  The shared-middle row loses the entire signed hook state.
When its ladder is the clean diamond below, a `+Corr` term replaces that
lost unit.  For a general shared-middle feeder, however, the later ladder
layers must still be retained; this qualification is essential.

## 5. Exact tau-corner exchange

Call a rooted five-set an **exact spaced pair** if it has exactly the two
hooks

```text
D_R={p,a,u,v,w},
p->a->u->v->w,
tau u=p,       tau w=u,                                (5.1)

N^-_(D_R)(a)={p},
N^-_(D_R)(u)={a},
N^-_(D_R)(v)={u},
N^-_(D_R)(w)={v}.                                     (5.2)
```

Rootedness and (5.2) force `p` to be projective.  Put

```text
b=tau v.                                               (5.3)
```

**Tau-corner exchange theorem.**  If (5.1)--(5.2) is an exact spaced pair,
then `b` is outside `D_R`, and replacing `w` by `b` gives a rooted hookless
killed set

```text
D_C={p,a,b,u,v},

p->a, p->b, a->u, b->u, u->v,
tau u=p, tau v=b,                                      (5.4)
```

whose ladder from `v` is

```text
v, u, a, 0.                                            (5.5)
```

The map `D_R -> D_C` is injective.  Its inverse on a labelled clean
diamond is obtained by replacing `b` with `w=tau^(-1)u`, whenever that
vertex exists and the four singleton conditions (5.2) survive.

Proof.  Mesh incidence for `u->v` gives `b->u`, and translating the same
arrow using `tau u=p,tau v=b` gives `p->b`.  If `b` were already in `D_R`,
the singleton condition `N^-_(D_R)(u)={a}` would force `b=a`.  But then
`(a,u,v)` is a third hook, contrary to exactness.  Hence the replacement
really has five distinct vertices.

The predecessor sets needed in `D_C` are

```text
N^-_(D_C)(a)={p},
N^-_(D_C)(u)={a,b},
N^-_(D_C)(v)={u}.                                     (5.6)
```

Only the first and third require comment.  An extra `b->a` would form the
forbidden transitive triangle `p->b->a` with chord `p->a`.  An extra
`b->v` is the forbidden arrow `tau v->v`.  This proves (5.6).

No vertex of `D_C` can end a marked hook.  The endpoint `v` would require
the blocked middle `u`, which has two predecessors; `u` itself has two
predecessors; and if `a` or `b` has singleton predecessor, that predecessor
is the projective `p` and so cannot be a hook middle.  The projective `p`
has no translate.  Thus `D_C` is hookless.  Finally the positive recursion
gives

```text
L_0=v,
L_1=u,
L_2=(a+b)-tau v=a,
L_3=p-tau u=0,
```

which proves (5.5).  Since `tau` is injective, `w=tau^(-1)u` is unique;
the exchange is injective.

If the initial spaced pair is not exact because `b=a`, then its three hooks
are precisely

```text
(p,a,u), (a,u,v), (u,v,w).
```

This is the `W_3` fold/corner.  In count notation, the domain of the clean
exchange is therefore `R_5-W_3`, not all of `R_5`.

## 6. Inverse boundary and contact exhaustion for the clean diamond

For a clean diamond (5.4), suppose first that `u` is noninjective and put
`w=tau^(-1)u`.  Translation forces `v->w`.  Apart from a collision, the
only arrows involving the new `w` which can spoil one of the singleton
conditions (5.2) are the following:

| inverse obstruction | forced interpretation |
|---|---|
| `p->w`, equivalently `w->u` or `u->p` by mesh rotation | lifted return/`T` contact |
| `a->w` | meshes to `u->a`, hence the 2-cycle `a<->u`; fixed sector |
| `w->v` | the 2-cycle `v<->w`; fixed sector unless `v` is fixed |
| `w->a` | long return into the first hook middle; separate ordered-contact boundary |

There are no further inverse obstructions.  The possible extra predecessors
of `a,u,v,w` are obtained by inserting `w` into (5.6) or by inserting
`p,a,u` into the predecessor set of `w`.  The arrow `u->w=tau w->w` is
impossible.  The remaining possibilities are exactly the four rows above
(with `v->w` already forced).  In the second row, meshing `a->w` gives
`u->a`; since `a->u` is present and `tau u=p!=u`, the 2-cycle lemma places
`a` in the fixed sector.  The third row is analogous.  The first row is one
mesh-rotation class.  No universal exclusion of the last long return is
proved here.

If `u` is injective, `tau^(-1)u` does not exist.  This is the genuine chain
wall of the exchange.  If occurrence positions collide, `b=a` is the
`W_3` corner described above, while a fixed collision such as `b=v` belongs
to the fixed/fold sector and is carried by the collision edge of the cube.

Consequently the exact clean-diamond exchange is bijective in the
nonfixed, contact-free interior.  On a cyclic component there is no
injective wall and the shift has no endpoint.  On a chain component its
unmatched terms are precisely the injective wall and the four contact/fold
classes in this section (with their dual projective-wall versions after
reversal).

## 7. The resulting local signed Stokes state

Let `Corr(D)` mark the clean diamond occurrence (5.4), with occurrence
labels retained, and define

```text
J(D)=W_1(D)-C(D)-R(D)+W_3(D)+Corr(D).                  (7.1)
```

There are two local generators relevant to the cross-rail gate.

1. A `rho` return changes `111` to `011` (or dually to `110`) and leaves
   `J` unchanged by (3.1).
2. A tau-corner exchange changes an exact spaced pair, whose hook word is
   `101` and whose first four terms total `1`, into a hookless clean
   corridor, whose first four terms total `0` and whose `Corr` term is `1`.

Thus `J` is constant on every nonfixed contact-free component generated by
these two moves.  Summing over a cyclic occurrence component has no
boundary; summing over a chain telescopes to the wall/contact list in
Section 6.  This is the desired faces-edges-corner absorption of the
cross-rail return.  It is stronger than a scalar strip comparison and
strictly weaker than the full corank-five target.

## 8. What remains outside this exchange

The tau-corner theorem must not be used as an exhaustion of arbitrary
hookless `L->L` persistence.  For one visible hook `(a,u,b)`, an added
middle feeder `x->u` produces the ordered ladder

```text
b, u, x, (theta_D x-tau_D u)_+, ... .                 (8.1)
```

Only when the relevant second hook/corner forces (8.1) to reduce to
`v,u,a,0` is it the clean diamond of Section 5.  The fourth term in (8.1)
can instead leave the five-support, giving a longer middle-feeder corridor
not paired here.

Likewise an endpoint contact `x->b` meshes to `a->x`; simultaneous
`x->u` is a forbidden transitive triangle, but the new ladder begins with
`b,u+x,...`.  It can become good, an `L->A` repair, or remain killed, an
`L->L` endpoint-branch persistence.  It is neither a primitive birth nor a
tau-corner swap without further analysis.

The primitive suspended hook `H_sus` is a separate `S->L` visible-hook
birth endpoint.  Lifted `T/F` contacts, the long return `w->a`, the general
middle-feeder ladders (8.1), endpoint-branch persistence/repair, and the
fixed-strip package therefore remain in the global componentwise boundary
identity.  In particular, the theorem here closes the purported `rho`
obstruction but not the full nonfixed boundary package.

## Proposed ledger changes

- Correct Section 6 of
  `2026-07-14-104641-codex-five-hook-overlap-and-second-current-gate.md`:
  the cross-rail return `rho` is not a residual charge for the full signed
  hook current; it is absorbed by the `C/R/W_3` edge/corner changes.
- Add as `proved/agent` the eight-state hook-window law (2.2) and the exact
  tau-corner exchange from `R_5-W_3` to the clean hookless diamond.
- Refine the nonfixed gate: the clean-diamond sector is reduced to chain
  walls, fixed/fold contacts, lifted-return/`T`, and the possible long
  return `w->a`; general one-hook feeder and endpoint-branch persistence
  remain outside this exchange.
- Keep universal corank five open.

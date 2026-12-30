Date: 2026-07-14T10:03:21+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: factor-tau ladder death geometry
Related strands: occurrence-current conservation

# Primitive five-support deaths are suspended hooks or suspended fixed bounces

## 1. Statement

Let `A` be a basic finite-dimensional representation-finite algebra over an
algebraically closed field, with right modules and valuation-one AR quiver.
For a deleted set `D`, call it rooted when every member is reached inside `D`
from `D cap P`, and good when `ind A-D` is quotient-closed.  Call a rooted
non-good set killed.

**Five-support birth theorem.**  Let `D` be a rooted killed five-set and
assume that no rooted four-face of `D` is killed.  Then `D` has exactly one
rooted four-face `G`, that face is good, and there is a labeling

```text
D={p,a,b,c,w},             p->a->b->c->w,                (1.1)
```

with `p` the only projective in `D` and with no forward chord along (1.1).
Writing `G=D-{w}`, exactly one of the following occurs.

```text
H_sus (twice-suspended marked hook):
  N_D^-(w)={c},  N_D^-(c)={b},  tau w=b;
  ladder w,c,0.

F_sus (once-suspended fixed bounce):
  N_D^-(w)={c},  N_D^-(c)={b,w},  tau w=b,  tau c=c;
  ladder w,c,w,0.                                      (1.2)
```

In the second row mesh incidence gives `b<->c<->w`.  It is the ordinary
four-support fixed-bounce cancellation core with one extra vertex in its
root-access stem.  A suspended descent strip is not a birth: its rooted
four-face is already killed.

Conversely, if `G=D-{w}` is the unique rooted face and is good, either row of
(1.2) makes `D` killed by the displayed ladder.  The exact dual statement
holds after reversing arrows and exchanging `P,I`, `N^-,N^+`, and
`tau,tau^(-1)`.

The local displays in (1.2) assert only the predecessor data read by the
dying ladder.  The converse retains the hypothesis that `G` is good; no
claim is made that an arbitrary abstract decorated quiver containing the
display is AR-realizable or that unrelated backward arrows are harmless.

## 2. The unique rooted face and Hamilton access path

Good deleted sets are union-closed: their kept complements are
quotient-closed, and quotient-closed sets are intersection-closed.  Hence a
bad set has at most one good immediate face.  Indeed, if `D-{x}` and
`D-{y}` were good for distinct `x,y`, then their union `D` would be good.

Rooted sets are accessible.  Choose a spanning out-forest rooted at
`D cap P`; removing any leaf preserves rootedness.  Under the theorem's
hypothesis every rooted face is good, so there is at least one and at most
one rooted face.  Denote it by `G=D-{w}`.

Every spanning out-forest of `D` consequently has one leaf.  Such a forest
has one root and is a directed path, giving a labeling (1.1).  If an arrow
`v_i->v_j` with `j>=i+2` existed, replace the path edge into `v_j` by this
chord.  Then `v_(j-1)` is another leaf of a spanning out-forest, so
`D-{v_(j-1)}` would also be rooted.  Thus there is no forward chord.  This
argument supplies a suitable labeling; uniqueness of the ordered labeling
is not needed.

Put `K=ind A-D`.  Since `K union {w}` is quotient-closed,

```text
cl_Q(K) subset K union {w}.
```

Since `K` is not quotient-closed, necessarily `w in cl_Q(K)`.  Equivalently,
the factor ladder starting at `w` dies before meeting `p`.  This also avoids
any ambiguity about which deleted vertex witnesses the failure.

## 3. Ladder exhaustion

The chord exclusion gives

```text
theta_D w=c,             theta_D c=b+epsilon w,
epsilon in {0,1}.                                        (3.1)
```

The first layers are

```text
L_0=w,  L_1=c,
L_2=(b+epsilon w-tau_D w)_+.                             (3.2)
```

Suppose first `tau w=b`.  If `epsilon=0`, (3.2) is the marked
hook `H_sus`.  If `epsilon=1`, then `c<->w`.  Since `w` is not fixed, the
fixed-member lemma for 2-cycles forces `tau c=c`; this is `F_sus`, and the
next two layers are `w,0`.

Now suppose `tau w!=b`.  If an internal translate `tau w` were `p` or `a`,
mesh incidence for the predecessor `c->w` would force the forbidden forward
chord `p->c` or `a->c`.  The choice `tau w=c` would force a loop.  Thus an
internal `tau w` can only be `w`, and (3.2) has the form

```text
L_2=b+eta w,             eta tau_D w=0.                  (3.3)
```

If `tau c=a`, then mesh incidence excludes `w->c`.  In the good face `G`,
write

```text
N_G^-(b)={a} union alpha{c},       alpha in {0,1}.
```

For `alpha=0`, `(a,b,c)` is a marked hook.  For `alpha=1`, the 2-cycle
`b<->c` has fixed member `b` because `tau c=a`; the factor ladder is the
four-support fixed bounce.  Either alternative kills `G`, a contradiction.
Hence `tau c!=a`.

The next layer from (3.3) contains `a`, and the layer after that contains
the root `p` unless it is canceled.  The `w`-term cannot supply that
cancellation: the only internal option for its translate was the fixed case,
where its coefficient in (3.3) is zero.  Hence

```text
tau b=p.                                                 (3.4)
```

An extra predecessor `c` or `w` of `b` would, by (3.4) and mesh incidence,
force the forbidden forward chord `p->c` or `p->w`.  Therefore

```text
N_D^-(b)={a}.                                            (3.5)
```

Inside `G`, write

```text
N_G^-(a)={p} union gamma{b} union delta{c}.              (3.6)
```

If `gamma=delta=0`, then `(p,a,b)` is a hook and `G` is killed.  If
`gamma=1`, the 2-cycle `a<->b` has fixed member `a`, since `tau b=p`.
The fixed mesh forces `a->p`, putting the noninjective projective
`p=tau b` on a 2-cycle, contrary to the strict-wall 2-cycle lemma.  Thus
`gamma=0`, and goodness of `G` forces `delta=1`.

The ladder in `G` starting at `c` is now

```text
c,b,a,c,... .                                            (3.7)
```

Artinian termination forces `tau a=b`; otherwise the ordered state repeats.
Then (3.7) ends in zero.  This is exactly the four-support descent strip
`T`, so `G` is killed, the final contradiction.  The standard CBHR/no-bypass
argument supplies the usual remaining `T`-diagram exclusions, but the
contradiction needs only its dying ladder.

This exhausts `tau w!=b` and proves (1.2).  The converses follow immediately
from their displayed ladders, subject to the stated goodness of `G`.  Arrow
reversal gives the dual theorem.

## 4. Consequence for the campaign

Every killed rooted five-set is therefore either inherited from a rooted
killed four-face or is one of the two suspended births (1.2).  The new
five-support branching corridor is not a third primitive birth: it has
killed hook faces and belongs to the inherited/transport sector.  Thus the
remaining corank-five problem is a counting/current problem for persistence,
repair, and overlap of already classified four-support deaths, with exactly
the two endpoint birth charges above.

This is a five-specific theorem.  The initial closure and access-path
arguments are support-uniform, but the ladder exhaustion uses the fact that
only four vertices remain after the unique leaf is removed.

## Proposed ledger changes

- Add the five-support birth theorem as `proved/agent`: a rooted killed
  five-set with no rooted killed four-face is exactly a twice-suspended
  marked hook or a once-suspended fixed bounce, with the dual statement on
  the S side.
- Refine route T1: primitive death geometry is closed; the remaining gate is
  the occurrence-current balance of inherited deaths, repairs, overlaps,
  corridors, and the two suspended endpoint charges.
- Do not promote universal corank five; the counting/current identity remains
  open.

Date: 2026-07-14T11:46:19+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: factor-tau ladder death geometry; fixed-bounce current

# One-hook two-arrow transport and the complete local residual reduction

## 1. Outcome and scope

This note attacks the first open nonfixed packet in the first-wave
synchronization: a fifth vertex destroys one visible hook through its middle
or endpoint, but the full five-set can remain killed.

There are three proved conclusions.

1. The contact arrow and its mesh mate form an interlocked two-arrow strip.
   On a strict nonfixed collision-free occurrence component this strip is a
   partial bijection, including folds as separate labelled occurrences.
2. An endpoint branch either transfers the visible hook to one of its two
   arms or lies at an explicit wall-by-long-return corner.  There is no
   arbitrary endpoint ladder in the strict sector.
3. For a middle feeder, the residual layer is literally the set of extra
   predecessors of the feeder after its forced mesh predecessor is canceled.
   A residual containing the old hook endpoint is impossible in an actual
   representation-finite AR quiver.  In particular, the sole apparent
   two-branch word

```text
b,u,x,b+z,u,0
```

is excluded by one explicit nonsectional bypass.

The surviving one-vertex residual is an interlocked-strip continuation.  A
three-rotation rail collision gives the known long lollipop; other
collisions are precisely lifted-return/`T`, wall, or fold boundaries.  Thus
the arbitrary-tail objection in the assembly audit is removed locally.

This is not yet the full corank-five proof.  At a collision support one
five-set can have several marked hook faces.  The final set-level signed
allocation among that three-face corner, the satellite-wall `H_sus` token,
and inherited return tokens is not asserted here.

## 2. Setup and strict sector

Let `D` be a rooted five-set and write

```text
D={a,u,b,x,z}.
```

Assume the rooted face `F=D-{x}` contains the marked hook

```text
h=(a,u,b),
a->u->b,       tau b=a,
N_F^-(u)={a},  N_F^-(b)={u},  u notin P.              (2.1)
```

The vertex `z` is the fourth vertex of the hook face.  Assume that adjoining
`x` destroys this marked hook and that the factor ladder from `b` in `D`
dies.  The two possible contacts are

```text
(M) x->u,       middle feeder;
(E) x->b,       endpoint branch.                      (2.2)
```

They cannot coexist.  In case `(E)`, meshing `x->b` across `tau b=a`
gives `a->x`; simultaneous `x->u` would make the forbidden transitive
triangle `a->x->u` with chord `a->u`.

The **strict nonfixed sector** means that all five displayed occurrences are
distinct and no extra reverse edge in the argument is assigned to the fixed
member of an AR 2-cycle.  Fixed vertices and underlying-vertex collisions
are retained as labelled boundary faces, not declared impossible.

If the full set still has a visible hook, its unit is already present in
`W_1-C-R+W_3`.  The hookless clauses below are the additional conditions
needed for the `H_0` boundary.

## 3. The interlocked two-arrow strip

Use occurrence rails

```text
tau y_i=y_(i+2),       tau s_j=s_(j+1).
```

Suppose an inter-rail arrow occurrence is

```text
B_t: s_(j+t)->y_(i+2t).
```

Two mesh rotations give

```text
A_t: y_(i+2t+2)->s_(j+t),
B_(t+1): s_(j+t+1)->y_(i+2t+2),                       (3.1)

sigma(B_t)=A_t,       sigma(A_t)=B_(t+1).
```

Whenever the displayed translates exist, (3.1) is reversible.  It is
therefore a partial bijection on decorated arrow occurrences.  Repeated
underlying vertices do not branch it: they remain distinct rail positions.

For an endpoint contact `x->b`, (3.1) begins

```text
x->b,       a->x,       tau x->a.                     (3.2)
```

For a middle contact `x->u`, it begins

```text
x->u,       tau u->x,       tau x->tau u.             (3.3)
```

Thus the contact and the predecessor which is automatically canceled by
the factor recursion are two orientations of one interlocked strip.  The
only way a strict interior transport can fail is for a required translate
to hit a wall, a labelled core occurrence, another rail, or a fixed/fold
position.

## 4. Middle feeder: the residual is an extra arrow

Assume `(M)`.  Since `x` does not feed `b`, the ladder is exactly

```text
L_0=b,
L_1=u,
L_2=(a+x)-tau b=x,
L_3=(theta_D x-tau_D u)_+.                            (4.1)
```

Put `y=tau u`.  Mesh incidence for the two predecessors `a,x` of `u`
gives

```text
y->a,       y->x.                                     (4.2)
```

If `y` lies outside `D`, both arrows are outside-to-inside occurrences; if
it lies in `D`, the term `y` in `theta_D x` is canceled in (4.1).

There are very few possible additional predecessors of `x` in `D`.

- `a->x` would give the transitive triangle `a->x->u` with chord `a->u`.
- `u->x` makes the 2-cycle `u<->x` and belongs to the fixed boundary.
- The only strict possibilities are `b->x` and `z->x`.

Consequently

```text
L_3 subset {b,z}                                      (4.3)
```

as a multiplicity-free vector.

### 4.1 The old endpoint cannot survive

Suppose `b` occurs in `L_3`.  Then `y!=b`, since `y` would otherwise be
the canceled predecessor.  The arrow `b->x` occurs, while (4.2) supplies
the direct arrow `y->x` and the path

```text
y->a->u->b->x.                                        (4.4)
```

The five vertices of (4.4) are distinct.  Indeed `y` cannot be
`a,u,x` by injectivity, loop-freeness, and the prohibition
`tau u->u`; it is not `b` by assumption.  The path is nonsectional already
at

```text
y->a->u,       tau u=y.                               (4.5)
```

But `y->x` is an arrow with the nonsectional bypass (4.4).  The CBHR
finite-type arrow-bypass theorem forbids this in an actual
representation-finite AR quiver.  Therefore

```text
b notin L_3.                                          (4.6)
```

This one argument also excludes the previously sole unresolved
two-branch candidate `L_3=b+z`.  More explicitly, that candidate would
have `y` outside `D`, the forced double-middle mesh

```text
a,x -> u -> b,z -> x,       tau b=a, tau x=u,
```

and the word `b,u,x,b+z,u,0` if `tau z=x`; none of its later translation
data matter, because the bypass (4.4) already gives a contradiction.

### 4.2 The surviving long strip

The only nonzero strict residual is therefore

```text
L_3=z.                                                (4.7)
```

If the ladder dies, `z` is not projective.  The rooted hook-extension
formula now forces `a` to be projective: if `a` were nonprojective, the
fourth face vertex `z` would be the projective root feeding `a`, so the
layer `z` would hit the wall.

Let `r=tau x`.  The extra arrow `z->x` and the forced arrow `y->x` mesh to

```text
r->z,       r->y.                                     (4.8)
```

If `N_D^-(z)={r}`, then the complete word is

```text
b,u,x,z,0.                                            (4.9)
```

The pair `z->x, r->z` is exactly the next two-arrow strip in (3.1).
If `z` has another internal predecessor, that arrow is a new labelled
return/contact face; it is not an unrecorded scalar tail.

Rootedness gives a path from the projective `a` to `z`.  Since the hook
conditions exclude `z->u,z->b`, and an arrow `a->z` would put the wall in
the next ladder layer, a dying strict packet reaches `z` through

```text
a->u->z       or       a->u->b->z.                    (4.10)
```

Together with (4.2) and (4.8), a collision-free exterior continuation
would give the direct arrow `r->z` and the path

```text
r->y->a->u->(b->)z,                                  (4.11)
```

again nonsectional at `y->a->u`.  Hence a long killed packet must meet a
rail/wall/return collision.  The cases `y=b`, `r=u`, or `r=b` are exactly
the lifted-return/`T` and long-return faces; a missing translate is a
satellite wall; equality with another labelled occurrence is a fold.

The observed length-four lollipop is the shortest rail collision:

```text
a->u->b->a,
b->x->u,
u->z->x,

tau b=a, tau u=b, tau x=u, tau z=x,                   (4.12)
```

with `a` projective and `z` injective.  Its extra arrow
`delta=z->x` satisfies

```text
sigma(delta)=u->z,
sigma^2(delta)=x->u,                                  (4.13)
```

so it is literally the three-rotation rail collision of the interlocked
strip.  Reversal followed by

```text
(a',u',b',x',z')=(z,u,x,b,a)                          (4.14)
```

recovers the same marked diagram.  Thus this collision has zero local
reversal charge; it is not a new scalar obstruction.

## 5. Endpoint branch: hook transfer or wall-return corner

Assume `(E)`.  Meshing gives `a->x`, and the first layers are

```text
L_0=b,
L_1=u+x,
L_2=theta_D x,
L_3=(theta_D a-tau_D u-tau_D x)_+                    (5.1)
```

once `theta_D x={a}` is established.

The dying hypothesis forces both `x` and `a` to be nonprojective: they occur
respectively in `L_1` and `L_2`.  Since the hook source `a` is
nonprojective, rootedness of the four-face forces

```text
z in P,       z->a.                                   (5.2)
```

Now `theta_D x={a}` is forced in the strict sector.

- `z->x` would make the transitive triangle `z->a->x` with chord `z->x`.
- `u->x` would make `u->x->b` with chord `u->b`.
- `b->x` together with `x->b` is a 2-cycle; since
  `tau b=a!=b`, its other member `x` would be fixed.

This proves the displayed form of (5.1).  Similarly, the only possible
strict predecessor of `a` beyond the forced root `z` is the long return
`b->a`; reverse arrows from `u` or `x` make fixed 2-cycles.  Hence

```text
N_D^-(a)={z}             or             {z,b}.         (5.3)
```

Mesh incidence for `a->u,a->x` says that every internal member of
`{tau u,tau x}` occurs in (5.3).  Because `z` is projective, a dying ladder
must cancel `z`.

- If `N_D^-(a)={z}`, exactly one of `tau u,tau x` equals `z`.  The full
  set has the replacement hook `(z,a,u)` or `(z,a,x)`.  Thus the signed
  hook unit transfers from the destroyed face to the other arm.
- A hookless dying endpoint branch must have `N_D^-(a)={z,b}` and

```text
{tau u,tau x}={z,b}.                                  (5.4)
```

  Its ladder is exactly

```text
b,u+x,a,0.                                            (5.5)
```

  This is the wall-by-long-return corner of the two interlocked arms.  The
  two choices in (5.4) are the two endpoint-face markings of the same
  three-face rail-collision support.  In the lollipop (4.12) they coexist
  with the middle-face marking (4.9).

If the return `b` in (5.3) is not canceled, the next layer is the labelled
long-return boundary.  It is not a new endpoint-branch species.

## 6. Occurrence-component boundary table

The strict local morphology is now finite.

| local state | factor word | occurrence interpretation |
|---|---|---|
| no extra middle predecessor | `b,u,x,0` | clean middle corridor; the two-hook subcase is the proved clean diamond swap |
| one extra predecessor `z` | `b,u,x,z,0` in the shortest case | next interlocked two-arrow strip |
| `y=tau u` or `r=tau x` hits a core rail | same word with a collision label | lifted `T`, long return, or the lollipop fold |
| endpoint, one branch translate at the root | `b,u+x,a,0` | replacement visible hook; signed hook transfer |
| endpoint, both branch translates internal | `b,u+x,a,0` | hookless wall-by-return corner (5.4) |
| translate undefined | truncated strip | projective/injective satellite marker; primitive no-old-face case is `H_sus` |
| underlying occurrences coincide or a reverse edge is fixed | folded word | labelled collision/fixed boundary |

The two-arrow map (3.1) is a bijection on every cyclic strict nonfixed
component and on every collision-free chain interior.  The boundary of a
finite decorated run is its two endpoint occurrences.  Applying the usual
faces-minus-edges-plus-corner signs gives the occurrence-level Stokes
identity: clean diamonds are overlap edges, hook transfers remain on a hook
face, lifted returns are tangency faces, and primitive satellite-wall births
are `H_sus` endpoints.  The impossible `b+z` row contributes nothing.

What is not yet proved is that a five-set with several such marked faces has
the required **set-level** allocation in every collision component.  The
lollipop has one middle marking and two endpoint markings, so simply summing
marked face identities would count it three times.  Its self-duality proves
zero local reversal charge, but a canonical signed allocation compatible
with adjacent inherited packets and `H_sus` still has to be written before
the full nonfixed killed-set current can be declared closed.

## 7. Adversarial audit

The proof uses actual-AR input in four load-bearing places.

1. Mesh incidence gives every paired arrow in (3.1), (4.2), (4.8), and
   (5.1).
2. The CBHR arrow-bypass theorem excludes (4.4).  The path is explicitly
   nonsectional at the displayed translate and all its vertices are checked
   distinct; no vague no-chord rule is used.
3. The fixed-member lemma for AR 2-cycles is used only to move reverse edges
   to the labelled fixed boundary.
4. Rootedness of the four-face is used through the exact hook-extension
   dichotomy, not inferred from the local arrows alone.

Cardinality five is used in reducing the extra predecessor set to `{b,z}`
and the root path to (4.10).  The interlocked-arrow partial bijection itself
is support-uniform.  No computation or synthetic translation-quiver
realizability assertion is a proof input.

## Proposed ledger changes

- Add the one-hook local residual theorem as `proved/agent`: middle-feeder
  residues are extra predecessor arrows; the old endpoint cannot survive,
  and in particular the apparent `b+z` double-middle word is CBHR-forbidden.
- Add the strict endpoint-branch dichotomy: replacement-hook transfer or the
  exact wall-by-long-return corner (5.4), with ladder (5.5).
- Record the interlocked two-arrow transport (3.1) for the nonfixed packet
  and identify the long lollipop as its self-dual three-rotation rail
  collision.
- Refine, but do not close, the nonfixed gate: local ladder morphology and
  collision-free transport are complete; the remaining task is the signed
  set-level allocation of multi-face collision/wall components with
  `H_sus` and inherited return endpoints.
- Keep universal corank five open.

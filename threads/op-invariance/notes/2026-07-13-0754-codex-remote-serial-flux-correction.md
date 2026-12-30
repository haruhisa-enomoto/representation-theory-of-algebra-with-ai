Date: 2026-07-13 07:54 JST
Agent: codex
Type: correction

# Remote serial rails carry no nonlinear two-fan flux

This corrects the last paragraph of Section 5 in
`2026-07-13-0750-codex-reduced-two-branch-core-and-third-motif.md` in light of
the branch-source lemma proved independently in
`2026-07-13-0752-codex-two-branch-flux-propagation-and-fourth-moment.md`.

## 1. What remains correct

The reduced-core topological classification, the seven-vertex third motif,
Theorem ST1, and the adjacent-interface flux formula remain unchanged.

At an adjacent serial interface

```text
b_1=tau(b_2),                                              (1.1)
```

the nonzero connector state is exactly

```text
(epsilon,lambda,J)
 =(1_(b_1 selected), |S|-1, pi^(-1)S),                    (1.2)
```

and the coefficient vector entering the first fan is

```text
epsilon ((|S|-1)1_T-1_J)_+.                               (1.3)
```

This is the setting of Theorem ST1 and the alternating double fan.

## 2. The correction for a remote connector

The cited note incorrectly suggested that the nonlinear state `(1.2)` is
transported unchanged through an arbitrarily long singleton interval between
two fans.  Exactness and the assumption of exactly two branching meshes rule
this out.

If a branch ends at `b`, put `a=tau(b)` and `N=pred(b)`.  For every
nonprojective arm `y in N-P`, exactness gives

```text
tau(y) -> a.                                               (2.1)
```

Distinct arms give distinct predecessors of `a`.  Hence, if `a` is
nonprojective and `a` is not the other branch endpoint, then

```text
|N-P|<=1,                                                  (2.2)
```

or the mesh ending at `a` would be a third branching mesh.  With at most one
wall-free arm, the positive fan coefficient `(|T|-1)a` is zero.  If `a` is
projective, the wall has already been reached.  Therefore a remote serial
connection carries only a direct-wall Boolean condition; it carries no
nonlinear two-fan coefficient.

Consequently the reduced core must retain one additional length flag:

```text
adjacent interface:  use the nonlinear state (1.2),
remote interface:    collapse to the ordinary Boolean wall channel.      (2.3)
```

Singleton contraction remains valid only with this flag; it must not identify
the two channels.

## 3. The bounded adjacent state

At an adjacent interface, an immediate successor of a distinguished outer
rail evaluates `(1.3)` after deleting that rail.  A sufficient symmetric
aggregate state is therefore

```text
(k,ell,q; distinguished-rail membership),                (3.1)
```

not only `(k,ell,q)`.  Its first new contribution is the fourth moment
`12 binom(h,4)` exhibited in the 07:52 note.  Vertices farther down an
ordinary singleton string cancel before producing a fifth moment.

Thus exactly-two-branch nonlinear transfer is both local and finite:

```text
endpoint layer:              moments through order 3,
first immediate successor:   moments through order 4,
remote singleton tail:       Boolean cancellation.         (3.2)
```

This is the corrected necessary flux transfer.  Its aggregate reversal
identity for every decorated adjacent packet remains open.

## Proposed ledger changes

None.

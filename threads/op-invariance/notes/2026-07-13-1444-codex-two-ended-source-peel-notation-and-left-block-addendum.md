Date: 2026-07-13 14:44 JST
Agent: codex
Type: correction

# Two-ended source peel: visible-set notation and left-block addendum

## 1. Mandatory notation correction

The proof note
`2026-07-13-1435-codex-two-ended-source-peel-and-three-line-op.md`
uses `B_t` twice: first for the visible subset of `ind H_t`, and later for
the residual algebra at side `t`.  Read the notation as follows throughout.

```text
G_t=ind H_t-D_t                         (visible overlap objects),
mathcal B_t                              (the residual algebra on side t),
B=mathcal B_L times mathcal B_R.                                  (1.1)
```

With this correction, the continuation hypotheses in Section 3 are

```text
Hom(D_t,X)=0,
X ->> Q_X with Q_X in add(G_t),
every map X -> H_t factors through Q_X,                            (1.2)
```

for `X in ind mathcal B_t-ind H_t`.  States `E,E'` must agree on `G_t`,
and

```text
Sigma_t(E)={T subset ind mathcal B_t-ind H_t:
            E union T in L_Q(mathcal B_t)}.                        (1.3)
```

Thus the occurrence `Q_X in add(B_t)` in display `(3.3)` of the 14:35
note is not the intended, tautologically weak statement.  It must be read
as the stronger `Q_X in add(G_t)` in `(1.2)` above.  The proof immediately
following `(3.3)` already uses this stronger visible-quotient condition.
No extension-closed hypothesis on `H_t` is needed; only the exact induced
quotient-closure system and the gluing hypotheses stated there are used.

Under `(1.1)--(1.3)`, every formula and both the simultaneous peel and the
three-line OP theorem in the 14:35 note are unchanged.

## 2. Why the left value block is exactly the parabolic component

There is a minor coordinate point hidden in the proof of the left-hand
source-deletion inclusion.  The one-ended SDL notes put the retained
terminal path on the right and hence retain a terminal block of large wire
values.  For `H_L=[1,l]` in the two-ended note, the retained block consists
instead of the small values `{1,...,l+1}`.

This is not an inverse or right-parabolic projection.  Apply the type-A
diagram involution

```text
sigma(s_i)=s_(n+1-i)                                        (2.1)
```

to reverse the path.  It sends the low-value block for `H_L` to the
terminal high-value block.  The one-ended left parabolic component of
`sigma(w)` is the standardized high-block subword.  Applying `sigma` back
gives exactly the low-block subword

```text
u_L=(the letters of w belonging to {1,...,l+1})             (2.2)
```

with its original relative order.  Diagram involution preserves Coxeter
length, the ORT complement grading, interval support, and the distinction
between the outgoing-cut and visible rows.  Hence the reversed one-ended
SDL is precisely the first inclusion in `(2.2)` of the 14:35 note.

Equivalently, one may pull the exterior pseudolines out from the right.
The same AR-triangle argument says that a retained crossing changes only
when its boundary-side cut is outgoing.  The surviving conditional input
is its relative order on values `{1,...,l+1}`, again `(2.2)`.  This direct
form also makes clear that no transformation of `w` survives in the final
statement.

The right component is the usual high-value block

```text
u_R=(the letters of w in {r,...,n+1})-(r-1).                (2.3)
```

Together `(2.2)--(2.3)` are exactly the left component in

```text
W_J=S_(l+1) times S_(n-r+2).
```

## 3. Status

This addendum repairs notation and exposes the diagram-involution step; it
does not change the theorem.  The exact certificate uses precisely the two
block maps `(2.2)--(2.3)` and has zero visible-state failures on all
`421224` checked label/configuration pairs.

## Proposed ledger changes

None without owner instruction.  If the theorem is later recorded, cite
this addendum with the 14:35 proof note so that the visible quotient
hypothesis is read as `Q_X in add(G_t)` and the left-block convention is
unambiguous.

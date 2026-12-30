Date: 2026-07-13 12:20 JST
Agent: codex
Type: correction

# Endpoint sigma normalization does not require the first middle vertex to be a wall

## Correction

Section 2 of
`2026-07-13-1205-codex-two-branch-sigma-endpoint-normalization.md`
contains the sentence

```text
Full Q coverage makes p projective.
```

That assertion is not needed and should not be used.  The safe statement is
that the hook

```text
tau(a)=q,                 pred(a) contains p,
q -> p -> a                                               (0.1)
```

belongs to the finite ordinary sigma string through `a`.  The vertex `p`
need not be declared an old projective in the normalization argument; if it
is not a wall, the string is followed farther.  The proof uses the rooted-star
factor only at the actual old wall endpoint of the complete string.

This note supplies the missing arrow-level decoupling and replaces only that
sentence.  The normalized cancellation and the applications in the 12:05
note remain unchanged.

## 1. The external sigma orbit cannot enter the nonlinear fan

Assume `a` is the translation source of the first adjacent branching mesh,
and `a` is nonprojective.  Full coverage gives the status implication used in
the 12:05 note:

```text
a notin P  => every first-fan arm x_j is projective.      (1.1)
```

Thus every nonlinear fan arrow leaving `a` has the form

```text
a -> x_j,                     x_j in P.                   (1.2)
```

Recall that `sigma(u->v)` is defined only when its target `v` is
nonprojective.  Therefore none of the arrow copies `(1.2)` belongs to the
domain of `sigma`.  In particular, no sigma orbit arriving at the vertex
`a` through the external hook `(0.1)` can continue into one of the fan
arrows.  The orbit may share the vertex `a` with the branch packet, but it
shares **no sigma arrow copy** with either nonsingleton mesh.

Every mesh encountered after leaving that boundary occurrence is singleton,
because the two displayed adjacent meshes are the only branching meshes.
Exactness therefore continues `(0.1)` uniquely as an ordinary sigma string
in either direction whenever the next translate exists.  Finiteness and
acyclicity make it a finite string.  It ends only when the appropriate old
projective/injective wall is reached; no claim about the status of the first
middle vertex `p` is required.

The right-end statement is the literal reverse.  If the terminal central
vertex `z` is noninjective, every second-fan arm is injective.  In the
reversed TQ those arms are projective, so the same argument shows that the
external sigma orbit through `z` shares no sigma arrow copy with the
nonlinear fan.

## 2. Coefficientwise separation after peeling

On the Q side, condition `(1.1)` makes every first-fan test depend only on
which projective arms are selected.  The selection bit of `a` does not occur
in the branch endpoint predicate or in any distinguished successor retest.
Hence the wall-completed central tensor has the literal form

```text
F_Q^wc=r C_Q,                                             (2.1)
```

where `C_Q` is independent of the coordinate `a`.  Peeling `a` means that
its two choices are now summed as part of the complete external sigma
string, rather than as the formal wall factor `r`.  Since Section 1 proves
that this string has no sigma arrow in a nonlinear mesh, fixing all other
central choices leaves exactly the ordinary singleton-string selection
problem.  Thus separation holds coefficient by coefficient in every
central state; it is not merely an identity after specializing the packet
polynomial.

Dually, at a noninjective `z` the wall-completed S tensor is

```text
F_S^wc=r C_S,                                             (2.2)
```

with the free `z` coordinate peeled into its reversed ordinary string.

## 3. Root-degree pairing for a string incident at `a`

Follow every external arrow copy under `sigma`.  At an actual Q-projective
root `P`, let `d(P)` be the number of singleton leaves belonging to these
ordinary strings.  Once `P` is selected, those leaves are independent; if it
is absent none is selectable.  Its complete factor is

```text
A_(d(P))(t)=1+t(1+t)^(d(P)).                             (3.1)
```

Reversing a finite sigma string exchanges its projective and injective wall
ends without changing its set of arrow occurrences.  Hence it preserves the
number of singleton leaves incident with the corresponding root.  For a PI
root the factor pairs with itself.  For a non-PI root, two or more outgoing
ordinary leaves would make the mesh at its translate branching; since all
external meshes are singleton, its positive degree is one, and it pairs with
the degree-one root at the other end.  Therefore the multiset

```text
{d(P): P an external positive Q root}
```

is the same as the corresponding external S-root multiset.

The fact that the string contains the vertex `a` does not alter this count:
by `(1.2)` none of the `h` fan arrows out of `a` belongs to that sigma orbit.
On Q, the occurrence of `a` is included among the ordinary leaves after
`(2.1)` is divided by `r`; on the reverse side the same arrow occurrence is
read from the other end of the string.  No central vertex is counted twice,
because the peeled occurrence is absent from `C_Q`, while the unpeeled
reverse endpoint remains in `C_S`.  The normalized wall powers record this
one-coordinate change:

```text
(F_Q^wc/r)/r^(w-1)=F_Q^wc/r^w
                  =F_S^wc/r^w.                          (3.2)
```

After the common positive factors `(3.1)` are restored, the degree-zero
roots balance by `|P|=|I|`, exactly as in equations `(1.7)`--`(1.8)` of the
12:05 note.

Thus an endpoint string of any finite length is absorbed by the normalized
sigma-root multiset.  Its first middle vertex may or may not already be a
wall.  This repairs the stated sentence without changing the adjacent
`h=1` or `h=3` conclusions.

## Proposed ledger changes

None.  Always cite this correction with
`2026-07-13-1205-codex-two-branch-sigma-endpoint-normalization.md`.

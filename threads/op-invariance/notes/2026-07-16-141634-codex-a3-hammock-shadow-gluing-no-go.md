Date: 2026-07-16T14:16:34+09:00
Agent: codex
Type: counterexample
Campaign: representation-directed-op
Strand: framed-tau-transport
Related strands: source-deletion, hammocks, one-point-extension

# The full hammock plus unary old shadows still does not determine closure

## Outcome

The positive full-hammock LDU decomposition does not yield a two-block
closure theorem using only:

1. a quotient-closed old state in `mod B`;
2. a fixed closure state in the Ringel--Vossieck hammock category; and
3. containment of the largest-old-quotient shadows `q(Y)`.

Already on inward hereditary `A_3`, the same selected hammock objects have
zero old quotient shadows over two quotient-closed old bases, but the union
is quotient-closed over one base and not the other.  The extra old object
participates jointly with a hammock projective in an epimorphism onto a new
hammock object.  Thus the internal packet hypergraph genuinely depends on
the old trace map, not merely on the factor hammock and the unary adjoint
boundary.

This refutes a tempting strengthening considered after
`2026-07-16-140425-codex-four-adjoint-wall-pullback-correction.md`.  It does
not refute the positive LDU theorem, the four-adjoint wall description, or
OP.  It confirms that the next transport must retain Scheuer's pullback and
Iyama's state-dependent factor ladder.

## Exact inward `A_3` witness

Use the fixed inward `A_3` labels

```text
projectives={0,1,2},       injectives={3,4,5},
tau(3)=2, tau(4)=1, tau(5)=0,
```

and delete the simple injective `z=3`.  As computed in
`2026-07-16-134315-codex-a3-subclosure-fiber-witness.md`, the old and hammock
parts are

```text
O={1,2,5},                  R={0,3,4}.                  (1.1)
```

The positive LDU interface matrices, with these orders, are

```text
U = [1 0 0]                V = [0 0 0]
    [0 0 1]                    [0 0 0]
    [0 0 0],                   [0 0 1].                (1.2)
```

Thus the largest old quotient shadows of hammock vertices `0` and `3` both
vanish:

```text
q(0)=0=q(3).                                           (1.3)
```

Take the fixed hammock subset

```text
T={0,3}                                                (1.4)
```

and the two old states

```text
D_0={5},                D_1={2,5}.                     (1.5)
```

Both `D_0` and `D_1` are quotient-closed in `mod B`; this is visible in the
permanent `B` list of the cited `A_3` note.  Both contain the full supports of
the unary quotient shadows (1.3), namely the empty set.  Nevertheless

```text
C_0=D_0 union T={0,3,5}             is quotient-closed,
C_1=D_1 union T={0,2,3,5}           is not.             (1.6)
```

Indeed the permanent capped-Q table there contains `{0,5}` but not
`{0,2,5}` after suppressing the always-present `z=3`.  The smallest repair is
to add the remaining hammock object `4`: the table contains
`{0,2,4,5}`.

The failure in `C_1` cannot have an old target.  The old state `D_1` is
already quotient-closed, and every map from `0` or `3` to an old target
factors through the largest old quotient, which is zero by (1.3).  Therefore
the missing quotient is the hammock object `4`.  Equivalently the actual
ambient quotient Horn system has a mixed clause supported by the old object
`2` and the hammock projective `0`, forcing `4`.  Removing `2` destroys this
clause even though neither the hammock subset nor its unary old quotient
shadows changes.

## What the additive hammock forgets

Let

```text
F=Hom_A(P_i,-): mod A -> mod A/[mod B].                (2.1)
```

The Ringel--Vossieck equivalence determines the quotient vector-space
category, its Hom matrix `G`, and its AR hammock.  It forgets, however, which
factor morphisms become ambient epimorphisms after adding maps from a chosen
old state.  In (1.6), the old component supplied by `2` completes the
hammock map from `0` to an ambient epimorphism onto `4`.  Passing to (2.1)
annihilates that completing component.

This is why a closure system intrinsic to the additive hammock cannot be
combined with only `supp q(T)` to reconstruct ambient quotient closure.  In
the terminology of the general rejective-packet theorem
`2026-07-13-1255-codex-general-rejective-packet-trace-horn-theorem.md`, the
base trace `tr_D(4)` changes between `D_0` and `D_1`, so the internal packet
hyperedge changes.  The full-hammock LDU matrices retain the objects
`q(Y),t(Y)` but not this selected-base trace subspace by themselves.

The same targeted scratch audit found no base dependence on the S side of
this particular `A_3` cut and found complete unary gluing on the linear and
radical-square-zero `A_3` controls.  Those positive rows are not promoted:
the single exact inward-fork witness is enough to refute the universal
gluing statement.

## Correct active state

The full source-deletion frame now has three distinct levels of data:

1. `H_B` and the full hammock Hom matrix `G`;
2. the unary adjoint shadows `q(Y),t(Y)`, equivalently the LDU factors `V,U`;
3. the state-dependent maps from the selected old base into or out of each
   hammock object.

Levels 1--2 are positive, integral, and number-free, but (1.6) proves that
level 3 is essential.  Scheuer's coinduction pullback identifies the ambient
AR extension at every crossed translation; Iyama's factor ladder carries its
state-dependent trace/radical layers.  The exact remaining objective is to
transpose those decorated maps in aggregate.  Any proof using only hammock
objects, Hom dimensions, or unary old-shadow supports will repeat (1.6).

Correctness status:

- the displayed closure witness is `verified-computationally` from the
  permanent exact inward-`A_3` principal-cone table;
- the deduction that the missing target is `4` and that unary hammock-shadow
  gluing fails is `proved/agent`;
- OP and the decorated map-level transport remain open.

## Proposed ledger changes

1. Under full-hammock source deletion, record that `H_B`, the hammock block,
   and the unary LDU shadows do not determine closure; cite the two-base
   inward-`A_3` witness (1.4)--(1.6).
2. Retain the state-dependent old trace/joint-kernel maps in the framed
   characteristic.  The full-hammock interface cannot be compressed to an
   intrinsic hammock closure state plus boundary supports.
3. Keep Scheuer pullback/Iyama ladder transport active; the witness explains
   exactly why their map-level information is necessary.

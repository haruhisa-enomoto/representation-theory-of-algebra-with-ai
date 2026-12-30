Date: 2026-07-16T06:47:26+09:00
Agent: codex
Type: proof
Campaign: representation-directed-op-algebraically-closed
Strand: realizable-first-contact
Related strands: hammocks, literature, counterexample-search

# Faithful-diamond first contact and the algebraically closed Tits screen

## Outcome

There is a small but exact representation-directed OP theorem at the first
possible size.

> **Theorem.** Let `k` be algebraically closed and let `A` be a connected
> basic representation-directed `k`-algebra with four simple modules.  If
> `A` has a faithful diamond (an indecomposable faithful module with simple
> top and simple socle), then `A` is either the incidence algebra of the
> four-element chain or the incidence algebra of the four-element diamond.
> In particular `A` is isomorphic to its opposite and satisfies graded OP.

The chain has ten indecomposables.  The diamond has eleven.  Consequently,
among four-simple faithful-diamond algebras, the `n=11` first-contact case is
uniquely the commutative-square incidence algebra already used in the
campaign.

The literature audit also tightens the realizable-search protocol.  For a
representation-directed algebra over an algebraically closed field, dimension
vectors of indecomposables are in bijection with the nonnegative roots
`q_A(x)=1` of the Tits form.  Hence a finite-field QPA computation with an
acyclic AR quiver is not by itself a certificate for either directedness or
the number of indecomposables after passage to the algebraic closure.  The
Tits-root count and dimension-vector injectivity are now mandatory early
screens for this campaign's candidate search.

## 1. Checked literature input

The source is Peter Dräxler, *Representation-Directed Diamonds*, LMS J.
Comput. Math. **4** (2001), 14--21.  The public published PDF and its complete
permanent text derivative are

```text
references/items/papers/draexler-representation-directed-diamonds/original/paper.pdf
references/derived/text/draexler-representation-directed-diamonds.txt
references/derived/text/draexler-representation-directed-diamonds.metadata.json.
```

The exact checked statements are:

1. for representation-directed `A`, the Tits form is weakly positive and
   dimension vector gives a bijection from indecomposable modules to the
   nonnegative `1`-roots of the Tits form (text lines 77--101);
2. an indecomposable over a representation-directed algebra is faithful iff
   sincere, and the existence of such a module puts `A` in the incidence-
   quotient form `kS/J` (lines 107--123); and
3. Dräxler's Proposition 1: if `kS/J` is representation-directed and has a
   sincere diamond, then `J=0`, `S` has a unique minimum and a unique maximum,
   the diamond is the indicator module of all of `S`, and it is the only
   sincere indecomposable (lines 124--140).

These statements, including the algebraically closed and representation-
directed hypotheses, are recorded here at `proved/literature`.  No OP result
is attributed to Dräxler.

## 2. Four-simple classification and OP

Let `A` satisfy the theorem.  Its faithful diamond is sincere.  By the checked
literature statement, `A=kS` for a four-element poset `S` with a unique
minimum `0` and a unique maximum `1`.

Write the remaining elements as `u,v`.  Both lie strictly between `0` and
`1`.  There are only two possibilities.

- If `u,v` are comparable, `S` is the four-element chain.
- If `u,v` are incomparable, the only relations are
  `0<u<1` and `0<v<1`, so `S` is the four-element diamond.

Both posets are isomorphic to their order duals.  Thus their incidence
algebras are isomorphic to their opposite algebras.  Vector-space duality
sends a quotient-closed additive subcategory of `mod A` to a submodule-closed
additive subcategory of `mod A^op`, preserving its number of indecomposable
objects.  Composing with `A^op ~= A` gives a rank-preserving bijection and
therefore graded OP.

This proof is independent of the finite-field control computations.

## 3. Why eleven forces the commutative square in this subclass

For the chain, the Tits roots are the ten interval roots of type `A_4`.

For the diamond, label the arrows

```text
0 -> u,  0 -> v,  u -> 1,  v -> 1
```

and impose equality of the two length-two paths.  Its Tits form is

```text
q(x)=x_0^2+x_u^2+x_v^2+x_1^2
     -x_0 x_u-x_0 x_v-x_u x_1-x_v x_1+x_0 x_1.
```

The nonnegative `1`-roots are exactly

```text
(0,0,0,1), (0,0,1,0), (0,0,1,1),
(0,1,0,0), (0,1,0,1), (0,1,1,1),
(1,0,0,0), (1,0,1,0), (1,1,0,0),
(1,1,1,0), (1,1,1,1).
```

Thus the diamond has eleven indecomposables by the dimension-vector theorem,
and the asserted first-contact uniqueness follows.

## 4. Correction to the scratch candidate search

A bounded GF(2) probe produced several acyclic finite AR quivers with apparent
sizes `11`, `12`, or `13`.  They are not accepted as algebraically closed
representation-directed controls.  The smallest warning is the quiver

```text
0 -> 1,  0 -> 2,  1 -> 2,  2 -> 3
```

with all three composable length-two paths killed.  QPA over `GF(2)` returned
eleven indecomposables and an acyclic AR-arrow graph, but it also returned two
nonisomorphic modules with dimension vector `(1,1,1,0)` and modules whose
dimension vectors have Tits value `2`.  Its Tits form has only eight
nonnegative `1`-roots.  Therefore the finite-field count and acyclicity cannot
be transported as an `n=11` certificate over the algebraic closure.

No result from the incomplete four-vertex scratch sweep is used.  In
particular, time-capped presentations are not treated as excluded, and the
positive GF(2) profiles found there are not recorded as campaign evidence.

## 5. Scope and remaining gap

The theorem covers the faithful-diamond part of four-simple first contact.  It
does not show that every representation-directed algebra with `n=11` and at
least three decomposable almost-split middles has a faithful diamond.  The
remaining first-contact classification problem splits cleanly into:

1. prove that the three-middle threshold forces a sincere diamond; or
2. classify the no-sincere-diamond Tits-root configurations at total root
   count eleven and check OP there by a structural theorem.

The first statement is not assumed.  Dräxler's paper classifies the faithful-
diamond side, not all small representation-directed algebras.

## Proposed ledger changes

1. Add at `proved/agent` the four-simple faithful-diamond theorem and its
   `n=11` commutative-square corollary, with Dräxler's Proposition 1 and the
   dimension-vector/Tits-root theorem at `proved/literature` in their exact
   scope.
2. Refine the representation-directed realizable-search gate: before using a
   finite-field QPA candidate, require the algebraically closed Tits-root count
   and dimension-vector injectivity expected for a representation-directed
   algebra; AR-arrow acyclicity over `GF(2)` alone is insufficient.
3. Keep the no-faithful-diamond `n=11` configurations open.  Do not record the
   incomplete scratch sweep or its routine positive profiles.

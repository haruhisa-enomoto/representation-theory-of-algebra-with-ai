# Nondeep contour corrections propagate by exact endpoint units

Date: 2026-08-27T04:46:41+09:00
Agent: codex
Status: proved/agent

## Statement

Write products from left to right and fix a zero-detecting arrow
presentation of `A`.

1. Let `v=qα` and `w=q'β` be arrow paths with the same nonzero ray `s`, and
   suppose the target `y` controls `s`.  If the arrow `β` occurs exactly once
   in the two displayed words, namely in the terminal position of `w`, then a
   unit `u∈End_A(y)×` can be chosen so that replacing the arrow value `β` by
   `βu` makes the two path values literally equal.  The other terminal arrow
   may be used under the analogous single-occurrence hypothesis.
2. If a corrected arrow `f` is the first arrow of a literal singular zero
   pair `fg=0`, then

   ```text
   f↦fu,                    g↦u⁻¹g                       (0.1)
   ```

   preserves that zero product exactly.  Since singular pairs are
   arrow-disjoint, this repair introduces no branching among zero relations.
3. The left unit on `g` may enter a source-controlled contour through `g` as
   an initial arrow.  Separately, whenever a correction crosses a bitransit
   arrow, Claim 11 transports its unit uniquely to the other endpoint.
   Therefore any finite acyclic network made from contour-unit equations,
   singular-pair inverse equations, and bitransit transport equations has an
   exact simultaneous solution, found by choosing one root unit in each tree
   and propagating outwards.

Nonsingular zero pairs stay zero under arbitrary same-ray changes.  Since
every zero path contains a singular adjacent pair, the simultaneous tree
correction preserves full zero detection.

Thus compatibility on distinct occurrences is reduced to closed port
networks.  A literal repetition of one arrow-port is excluded from the tree
statement and remains the fold case.  No linearization, infinitesimal
integration, or characteristic assumption is involved in the distinct-port
tree part.

## 1. One contour is one endpoint-unit equation

Put

```text
V=ε(v),                 W=ε(w).
```

These are representatives of the same ray `s`.  Target control says

```text
U(W)=End_A(x)WEnd_A(y)=W End_A(y).                        (1.1)
```

Hence `V=Wc` for some element of the effective target corner.  Because `V`
and `W` lie in the same ray rather than a lower endpoint layer, the residue
of `c` in that effective local corner is nonzero.  Lift `c` to a unit
`u∈End_A(y)×`.  Then

```text
V=Wu.                                                     (1.2)
```

The arrow value `βu` is in the same arrow ray as `β`.  Because `β` has no
other occurrence in either displayed word, the global arrow change affects
only the displayed terminal factor, and

```text
ε(q'(βu))=Wu=V.                                          (1.3)
```

This proves the first assertion.  Interchanging `v,w` uses `u⁻¹` whenever
the other terminal arrow also satisfies the single-occurrence hypothesis.
If only the source controls `s`, the left--right dual argument uses an
initial arrow which occurs only in that displayed position.

If `β` occurs elsewhere in `v` or `w`, the substitution changes all of those
occurrences simultaneously.  Formula `(1.3)` is then false in general.  The
Fox expansion contains one summand per occurrence; equal transported
occurrences can add to an integer coefficient.  This is exactly the repeated
port case isolated in Claims 5, 11, 20, and 21, not part of the present tree
lemma.

## 2. Exact passage through a singular pair

Suppose `fg=0` and replace `f` by `fu`, where `u` is a unit of the middle
corner.  The element `u⁻¹g` is a representative of the same ray as `g`, and
associativity gives

```text
(fu)(u⁻¹g)=fg=0.                                          (2.1)
```

This is stronger than a first-order correction: it is an exact identity for
the complete unit.  Claim 24 says a singular pair is inward, so the right
side of `f` and the left side of `g` are precisely their controlling ports.
Claim 33 says distinct singular pairs share no arrow.  Thus an imposed unit
passes through at most one zero edge at a time and cannot split there.

Claim 24 actually says that the second arrow `g` of a singular pair has only
its source port.  Thus the unit in `(2.1)` can continue directly through a
source-controlled contour in which `g` is an initial arrow, but it does not
cross `g` to its target.

Bitransit transport arises on the intervening stable chains isolated by
Claim 11.  For such a morphism `h`, Claim 11 supplies the unital algebra
isomorphism between its two effective endpoint corners.  It transports a
left unit `a` uniquely to a target unit `a'` with

```text
ah=ha'.                                                   (2.2)
```

Equations `(2.1)` and `(2.2)` are the exact zero and transport edges of the
port network.

## 3. Forest propagation

After choosing a single-occurrence correction port for each nondeep contour,
every edge equation in a distinct-port component has one of the forms

```text
u_t=c_e φ_e(u_s),
u_t=φ_e(u_s⁻¹),                                           (3.1)
```

in effective truncated-corner unit groups.  Here `c_e` is the contour ratio
from `(1.2)` and `φ_e` is either the identity at a common endpoint or the
bitransit transport isomorphism.  Quotient maps from a full corner unit group
to an effective unit group are surjective, so propagated effective units may
always be lifted to actual arrow changes.

The same arrow-port may occur in several different contour equations; those
incidences are represented by one common network vertex.  What is excluded
is a second occurrence of that port in one equation, since that produces a
repeated edge rather than an ordinary edge of `(3.1)`.

On a finite tree choose an arbitrary root value.  Each edge of `(3.1)` then
determines the value at the next vertex uniquely.  There is no consistency
condition because a vertex is reached by one path from the root.  Induction
on the number of edges gives an exact simultaneous solution on the whole
tree.

Every singular pair remains zero by `(2.1)`.  A nonsingular zero pair is zero
for all representatives of its two rays by definition.  Finally, Claim 34
says every zero-ray path contains a singular adjacent pair, so every such
path still evaluates to zero.  Nonzero ray paths cannot become zero under
same-ray unit changes because their leading ray is unchanged.  Zero detection
is preserved.

## Remaining compatibility theorem

This note does not assert that every contour has a single-occurrence port or
that the complete distinct-port correction network is a forest.  The
finite-type step still has to prove the dichotomy

```text
closed distinct-port network  ⇒  forbidden thin occurrence,
repeated minimal port         ⇒  order-two fold.          (4.1)
```

Claims 37--40 supply the finite ray-table and binary-row interfaces for that
proof.  Claim 5 clears the second case when the repeated exponent is two and
`char(k)≠2`.

## Canonical implications

- An individual nondeep contour with a single-occurrence endpoint port needs
  no shape classification: one endpoint unit corrects it exactly.
- Singular zero relations transmit, rather than obstruct, a correction unit.
- All acyclic distinct-port compatibility components normalize exactly and
  preserve zero detection; only the closed/repeated carrier theorem remains
  local.

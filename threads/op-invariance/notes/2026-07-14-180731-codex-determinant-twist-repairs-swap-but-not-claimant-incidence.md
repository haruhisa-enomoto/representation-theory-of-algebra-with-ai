Date: 2026-07-14T18:07:31+09:00
Agent: codex
Type: theory
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: exterior cap-complete relative simplex; degree-two occurrence cube; mesh modulation

# The determinant twist repairs root swap, but neither creates the bridge nor canonically contracts mesh lines

## 1. Verdict

The unordered-orientation obstruction in
`2026-07-14-175923-codex-cap-complete-three-exit-relative-simplex-and-orientation-obstruction.md`
has an exact partial repair.

For a fixed fully rail-labelled exterior wall, let `D_PR` be the sign line of
the unordered selected pair `{P,R}`.  The cap-simplex orientation and `D_PR`
both change sign under `P<->R`; therefore their tensor is invariant.  The
rail bijection

```text
P -> c_P=tau^(-2)(P),       R -> c_R=tau^(-2)(R)    (1.1)
```

is equivariant under the swap and gives a coherent isomorphism of the source
and exit determinant lines.  This works identically for the D4 extra-contact
cap and the `loop_two_exits` internal cap, and it is independent of arrow
scalars when the determinant is built from **discrete rail occurrences**.

This repairs only the local `S_2` sign.  It does not produce an actual chain
whose boundary is

```text
(1/6)([c_Pc_R]-[qa]),                               (1.2)
```

does not supply the mixed wall/exit faces, and does not make a many-to-one
claim projection into once-only support ownership.  Declaring an interval
from the determinant-line isomorphism would merely rename the forbidden
formal edge.

Using determinants of actual irreducible-morphism spaces does not repair
this gap.  Three consecutive AR mesh pairings transport a source arrow line
to the dual exit-arrow line only after tensoring by a product of
one-dimensional almost-split extension lines.  For the two selected rails,
the resulting twist is

```text
E_(u_P) E_(c_P) E_(u_R) E_(c_R) E_d^(-2).           (1.3)
```

There is no canonical scalar trivialization of (1.3).  Algebraic closedness
makes the relevant division rings equal to `k`; it does not choose bases of
irreducible spaces or generators of the almost-split extension lines.  D4
allows a normalization along its interval after choices.  In the loop cap,
closing through the own rail requires a compatible cyclic product, so the
same choice becomes a mesh-holonomy condition.  Neither normalization is
part of the AR-quiver/`tau` data used by the coefficient theorem.

Thus the determinant idea yields a genuine occurrence-level sign local
system, but not a globally glueable scalar claimant differential.  The open
gate remains incidence and ownership, not root-pair orientation alone.

## 2. The discrete determinant-line theorem

Let `C` be the set of fully labelled claims consisting of a fixed wall,
its own rail, and an unordered pair of distinct selected satellite rails.
Let `C_tilde` be the ordered-pair double cover.  Define the rational sign
line

```text
D_PR=C_tilde times_(S_2) sgn.                       (2.1)
```

Equivalently, for an ordering `(P,R)`, write its generator as `P wedge R`,
with

```text
R wedge P=-(P wedge R).                             (2.2)
```

This is the determinant of the free two-dimensional vector space on the
two **rail labels**.  It is not a wedge of the underlying modules, which do
not lie in one common vector space, and it is not a choice of nonzero
irreducible maps.

For the cap-complete six-role set

```text
U={c_P,c_R,c_t,d,q,t},                              (2.3)
```

let `O_U` be its top orientation line with the four roles
`c_t,d,q,t` held in the displayed order.  Interchanging the first two
vertices reverses `O_U`.  Therefore

```text
O_U tensor D_PR                                     (2.4)
```

has trivial `S_2` action.  Concretely,

```text
[P,R; orient(c_P,c_R,c_t,d,q,t) tensor (P wedge R)] (2.5)
```

is unchanged when the ordered representative is replaced by `(R,P)`: both
factors acquire a minus sign.  This is a canonical descent from ordered to
unordered **claims**, not an arbitrary choice of which root comes first.

The full rails recover their endpoints uniquely, and partial `tau` is
injective.  Hence (1.1) gives an `S_2`-equivariant bijection of ordered
pairs and induces

```text
det_tau2:D_PR -> D_(c_Pc_R),
P wedge R |-> c_P wedge c_R.                        (2.6)
```

The maps (2.4)--(2.6) prove that the sign twist is coherent under reversal
of the two selected labels and under the fixed depth-two rail transport.
No arrow scalar enters their definition.

## 3. What this gives at the two endpoints

The source cell is more accurately decorated as

```text
[qa; P,R:A,d:L] tensor D_PR,                         (3.1)
```

and the endpoint cell as

```text
[c_Pc_R;d:A,q,t:S] tensor D_(c_Pc_R).               (3.2)
```

Equation (2.6) identifies their coefficient lines.  It therefore supplies
a legitimate local-system transport **if a bridge cell already exists**.
It does not imply that the difference of (3.1) and (3.2) is a boundary.
An isomorphism between coefficient fibers is data needed to orient a
1-cell; it is not the 1-cell itself.

The distinction is visible in the cap-complete calculation.  Tensoring the
identity

```text
B_U=partial H_U+(1/6)[c_Pc_R]                       (3.3)
```

with `D_PR` makes the chosen cap orientation descend to an unordered claim.
It leaves the terminal charge in (3.3) unchanged and supplies no occurrence
containing `qa`.  Likewise, tensoring the three-coordinate wall/exit cube
does not turn its two scalar-equal mixed faces into the missing decorated
face maps.

Thus the determinant twist corrects the precise sign problem isolated in
the 17:59 note, but (3.3) still reduces to (1.2).

## 4. Claimant ownership is a separate obstruction

Let

```text
pi:C -> {unlabelled support cells}                  (4.1)
```

forget the wall, cap, and rail provenance.  For one fixed labelled wall and
selected pair, full rails make the source/endpoint correspondence reversible.
They do not imply that a fiber of `pi` has size one: the same support may
admit another wall decomposition, another omitted triple `(d,q,t)`, or
another cap provenance.  The synchronized-exit hypotheses do not exclude
these alternatives.

The determinant descent occurs separately on each unordered claim.  If a
fiber of `pi` contains `r` claims, pushing (2.4) forward gives `r` copies of
the same scalar support cell, not one copy.  No determinant identity selects
one claim or gives the alternating Cech relations among them.  In particular:

```text
root-swap descent        != once-only ownership;
determinant transport    != claimant differential. (4.2)
```

The displayed D4 and loop packets happen to have one endpoint claim with
their complete roles fixed.  This is a control fact.  It does not prove
singleton fibers in an ambient wall with more roots or in a support carrying
several cap/contact decompositions.

## 5. Actual irreducible lines and the mesh-extension twist

There is a second, more geometric interpretation of “determinant,” but it
does not produce a scalar contraction from the current hypotheses.

For one selected rail write

```text
P -> q -> u -> d -> c                              (5.1)
```

and let

```text
L_0=Irr(P,q),  L_1=Irr(q,u),
L_2=Irr(u,d),  L_3=Irr(d,c).                        (5.2)
```

Let `E_v` denote the one-dimensional line spanned by the almost-split
extension ending in `v`.  The three successive mesh pairings are naturally
line-valued perfect pairings

```text
L_0 tensor L_1 -> E_u,
L_1 tensor L_2 -> E_d,
L_2 tensor L_3 -> E_c.                              (5.3)
```

Consequently

```text
L_1 = E_u L_0^*,
L_2 = E_d E_u^* L_0,
L_3 = E_c E_d^* E_u L_0^*,                         (5.4)
```

and the source/exit arrow lines satisfy

```text
L_0 tensor L_3 = E_u E_c E_d^*.                    (5.5)
```

For the P and R rails, taking determinants gives exactly the twist (1.3).
Thus AR mesh transport canonically produces a pairing **valued in (1.3)**,
not a number.

This formulation cleanly separates two kinds of choices.

- Rescaling bases of the one-dimensional arrow spaces changes the displayed
  coordinate matrices, but cancels in the line identity (5.5).  The
  line-valued transport is basis-free.
- Replacing `E_v` by `k` requires choosing a generator of each almost-split
  extension line, equivalently choosing scalar normalizations of the mesh
  relations.  Algebraic closedness does not make those generators canonical.

Therefore a formula using actual arrow vectors without retaining the
`E_v` factors is not invariant under the allowed mesh normalizations.  A
valid geometric repair would have to carry the extension-line local system
through every side face and prove that its total twist canonically cancels.
No such cancellation follows from the six-role predecessor table.

## 6. D4 and loop cap audit

For hereditary D4 the selected rails are

```text
1 -> 0 -> 9  -> 8 -> 5,
2 -> 0 -> 10 -> 8 -> 6,                             (6.1)
```

and the own rail continues through `3,0,11,8,7` to the extra common
injective contact `4`.  The discrete determinant map is

```text
1 wedge 2 -> 5 wedge 6.                             (6.2)
```

The morphism-space transport is instead valued in

```text
E_9 E_5 E_10 E_6 E_8^(-2).                         (6.3)
```

Because the displayed component is an interval, one may choose mesh
generators successively and identify (6.3) with `k`.  Changing those choices
rescales the identification; the interval supplies no canonical value.

For `loop_two_exits` the corresponding rails are

```text
1 -> 0 -> 8 -> 7 -> 4,
2 -> 0 -> 9 -> 7 -> 5,                              (6.4)
```

and `4,5` cap into `t=6`; the own rail

```text
6 -> 0 -> 10 -> 7 -> 3 -> 6                        (6.5)
```

closes.  The same discrete construction gives

```text
1 wedge 2 -> 4 wedge 5                              (6.6)
```

with no scalar dependence.  The morphism-space twist is

```text
E_8 E_4 E_9 E_5 E_7^(-2).                          (6.7)
```

Attempting to use the internal cap and own rail to turn (6.7) into a scalar
closes a chain of mesh pairings.  Its value is a product of chosen
almost-split generators around (6.5).  Rescaling one of those generators
changes the product, so the AR quiver and `tau` alone do not give a canonical
holonomy-one condition.  The loop therefore exposes, rather than repairs,
the missing mesh-line trivialization.

The cap-type distinction does not affect the combinatorial sign line; it is
load-bearing only when one tries to promote that sign line to a scalar
morphism-space contraction or to glue the neighboring source/cap faces.

## 7. Exact closed/open boundary

```text
PROVED:
  O_U tensor D_PR descends canonically from ordered to unordered claims;
  tau^(-2) gives an S_2-equivariant determinant-line transport to exits;
  this discrete transport is independent of arrow scalars and works in
    both the D4 and loop cap controls;
  actual Irr-line transport is valued in the explicit extension-line twist
    (1.3), with arrow-basis dependence cancelled but mesh normalization
    retained.

NOT PROVED / PRECISE OBSTRUCTION:
  no actual bridge cell follows from an isomorphism of determinant fibers;
  the mixed wall/exit face maps and partial^2 audit remain absent;
  determinant descent does not resolve multiple claimant ownership;
  the extension-line twist has no canonical scalar trivialization;
  the loop cap requires an additional mesh-holonomy theorem;
  qa<->c_Pc_R and universal corank five remain open.
```

## Proposed ledger changes

- Refine the untwisted root-swap no-go: a sign determinant of the selected
  rail pair cancels the local simplex-orientation sign and descends to an
  unordered **claim**.
- Record that this does not construct `W` or once-only ownership; it only
  supplies coefficient-line transport for a bridge that is still missing.
- Record the actual mesh-line formula (1.3).  Over an algebraically closed
  field, arrow-basis changes cancel in the line-valued transport, but scalar
  mesh normalizations/extension-line generators remain noncanonical; the
  loop cap turns their compatibility into a holonomy condition.

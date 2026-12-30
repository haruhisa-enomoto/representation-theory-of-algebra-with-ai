Date: 2026-07-11
Agent: codex
Type: counterexample

# Two Dynkin forests do not force a rejection leaf

## 0. Outcome

Let `A` be a basic finite-dimensional representation-finite algebra, put
`J=rad A`, and write

```text
Omega = {z in J : Jz=0=zJ} = soc_{A^e}(J).
```

There are now two separated valued forests attached to the first and last
radical layers:

1. `G_rad(A)`, with edge bimodules `e_r(J/J^2)e_s`; this is the standard
   separated radical graph of `A/J^2`.
2. `G_soc(A)`, with edge bimodules `e_r Omega e_s`; this is a Dynkin forest by
   `2026-07-11-1901-separated-socle-dynkin-cage.md`.

The simultaneous two-forest condition is a real restriction, but it does **not**
force a Drozd--Kirichenko/Iyama rejection leaf.  The exact positive statement is
instead the following.

> A one-object complement in `mod A` is simultaneously quotient-closed and
> submodule-closed exactly when the deleted indecomposable is
> projective-injective.  A `(1,1)` socle edge produces such an object if it is
> exposed in the full one-sided socles on both sides, not merely if its vertices
> are leaves in `G_rad` and `G_soc`.

There are two precise obstructions.

- The two-vertex lollipop has `G_rad=G_soc=A3 disjoint-union A1`, yet has no
  projective-injective indecomposable at all.  Thus even coincident Dynkin
  forests with leaf vertices do not force a one-object simultaneous rejection.
- A five-vertex quotient of hereditary `D5` has an **isolated** `(1,1)` edge
  `i+--j-` in `G_soc`, with both endpoints leaves in both forests, but its
  projective `P_i` has an extra simple in its one-sided socle.  Thus even the
  strongest naive local leaf test fails.

The missing invariants are the one-sided leakage modules

```text
L_i^R = soc(e_i A) / e_i Omega,
L_j^L = soc(_A A e_j) / Omega e_j.                 (0.1)
```

Neither separated forest records the multiplication through intermediate
Loewy layers which creates (0.1).

## 1. Exact one-object rejection criterion

For `X in ind A`, set

```text
C_X = add(ind A minus {X}).
```

### Proposition 1.1

For every finite-dimensional algebra `A` and every `X in ind A`:

1. `C_X` is closed under factor modules if and only if `X` is projective.
2. `C_X` is closed under submodules if and only if `X` is injective.
3. Consequently, `C_X` is simultaneously quotient- and submodule-closed if
   and only if `X` is projective-injective.  In that case it is a cosemisimple
   rejective subcategory, hence a one-object Drozd--Kirichenko rejection step.

#### Proof

Suppose first that `X` is not projective.  Its projective cover
`P ->> X` has `P in C_X`: otherwise `X` would be a direct summand of the
projective module `P`.  Hence `C_X` is not factor-closed.

Conversely, let `X` be projective and take an epimorphism `M ->> N` with
`M in C_X`.  If `X` were a summand of `N`, composition with the projection
`N ->> X` would give an epimorphism `M ->> X`.  Projectivity of `X` would split
it and make `X` a summand of `M`, a contradiction.  Thus `N in C_X`.

The submodule statement is dual, using the injective envelope `X -> I(X)` in
one direction and splitting any monomorphism from an injective `X` in the
other.  This proves (1) and (2).

For a projective-injective `X`, every noninvertible endomorphism of `X` factors
through its proper image, which belongs to `C_X`.  Therefore the radical of
the one-object quotient category `(mod A)/[C_X]` is zero.  This is the
cosemisimplicity assertion.  It is also exactly the artin-algebra case of
Iyama's one-point rejection proposition in
`references/items/papers/iyama-rejective-subcategories/source/CHAIN.tex`,
lines 668--681; the same source explicitly identifies Drozd--Kirichenko
rejection with simultaneous left and right cancellation at lines 824--828.

Notice that the proof uses arbitrary factor modules of objects in the additive
subcategory, so it respects the campaign convention that `Fac` means quotients
of finite direct sums.

## 2. The valid two-sided-exposure lemma

Let `e_i,e_j` be primitive idempotents and put

```text
U = e_i Omega e_j.
```

Assume that the valued edge `U` has valuation `(1,1)`, so `U` is one copy of
the simple right module at `j` and one copy of the simple left module at `i`.

### Proposition 2.1 (two-sided exposure)

If

```text
soc(e_i A) = U = soc(_A A e_j),                    (2.1)
```

then

```text
e_i A is isomorphic to D(A e_j).                   (2.2)
```

In particular, deleting `e_i A` is a cosemisimple one-object rejective step
which is simultaneously quotient- and submodule-closed.

#### Proof

Put `P_i=e_i A` and `I_j=D(Ae_j)`.  The first equality in (2.1) says that
`P_i` has simple socle `U`, isomorphic to the simple at `j`.  A simple socle of
an indecomposable finite-length module is essential.  Choose an embedding of
`U` as the socle of `I_j`, and extend it across `U -> P_i` using injectivity of
`I_j`.  The resulting map

```text
P_i -> I_j                                             (2.3)
```

is injective: its kernel misses the essential socle `U`.

The second equality in (2.1) gives

```text
top(I_j) = D(soc(_A A e_j)) = D(U),
```

which is the simple right module at `i`.  Therefore the projective cover of
`I_j` is an epimorphism

```text
P_i ->> I_j.                                           (2.4)
```

The injection (2.3) and epimorphism (2.4) give opposite finite-length
inequalities, so the lengths are equal and both maps are isomorphisms.  Now
apply Proposition 1.1.  QED.

### Why graph leaves are weaker

An isolated edge `i+--j-` in `G_soc` says only

```text
e_i Omega = U = Omega e_j.                            (2.5)
```

There are always inclusions

```text
e_i Omega  subseteq  soc(e_i A),
Omega e_j  subseteq  soc(_A A e_j),                   (2.6)
```

but (2.5) does not make either inclusion in (2.6) an equality.  A leaf at
`i+` in `G_rad` only controls arrows leaving `i`; it does not stop that unique
arrow from reaching a later branch.  Dually, a leaf at `j-` only controls the
last arrow entering `j`.  Relations and surviving products between those two
layers decide the leakage quotients (0.1).

Thus Proposition 2.1 is a usable sufficient criterion; replacing (2.1) by
forest-degree conditions is invalid.

## 3. Smallest battery obstruction: the lollipop

Let

```text
A = k(1 -a-> 2, x:2->2)/(a x, x^3)                   (3.1)
```

over an arbitrary field, with paths composed left-to-right.  This is a
representation-finite string algebra.  Up to inversion its seven strings are

```text
1_1, 1_2, a, x, xx, a x^{-1}, a x^{-1}x^{-1};
```

there is no band.

The path basis of `J` is `a,x,x^2`, and `J^2=kx^2`.  Hence

```text
G_rad:  1+ -- 2- -- 2+, with 1- isolated.             (3.2)
```

Direct multiplication gives

```text
Omega = k a direct-sum k x^2.                         (3.3)
```

The two socle corners in (3.3) have the same supports as the two arrows in
`J/J^2`, so

```text
G_soc = G_rad = A3 disjoint-union A1.                 (3.4)
```

In particular, `1+` and `2+` are leaves in both forests.  Nevertheless the
indecomposable right projectives and injectives have dimensions

```text
dim(P_1), dim(P_2) = 2,3,
dim(I_1), dim(I_2) = 1,4.                             (3.5)
```

Indeed

```text
P_1=<e_1,a>,       P_2=<e_2,x,x^2>,
Ae_1=<e_1>,        Ae_2=<e_2,a,x,x^2>.
```

The two dimension sets in (3.5) are disjoint, so there is no
projective-injective indecomposable.  By Proposition 1.1 there is no
one-object simultaneous quotient/submodule rejection anywhere in `mod A`.

This witness also separates the other proposed extremal structures:

- `A` is not selfinjective, by (3.5).
- `A` is not a Nakayama algebra: the indecomposable left projective `Ae_2` has
  nonsimple socle

  ```text
  soc(_A Ae_2)=k a direct-sum k x^2.
  ```

- Deleting the source vertex `1` leaves the selfinjective local algebra
  `B=k[x]/(x^3)`, but the attaching right `B`-module `ka` is the simple module
  killed by `x`, not an injective `B`-module.  Thus the standard
  simple-injective one-point peel does not apply.

The exact failure at the plus-leaves is left leakage: both `ka` and `kx^2`
land in the same left socle `soc(_A Ae_2)`.  This information is absent from
the coincident forests (3.4).

The path-basis, graph, socle, and dimension calculation is independently
reproducible from

```text
bash tools/uv-run python experiments/op-invariance/two_forest_leaf_obstruction.py
```

with certificate
`data/op-invariance/two_forest_leaf_obstruction.json` and readable summary
`results/op-invariance/two_forest_leaf_obstruction.md`.

## 4. Strong local obstruction: an isolated edge with four leaf incidences

The lollipop has plus-side leaves, but its common minus vertex has degree two.
The following representation-finite witness rules out the stronger inference
from two leaf endpoints.

Take the Dynkin `D5` quiver

```text
h -b-> i -u-> v -a-> j
               |
               c
               v
               k
```

where the final display means that `v -c-> k`, and impose the one monomial
relation

```text
b u a = 0.                                             (4.1)
```

Call the resulting algebra `A_D`.  It is representation-finite over every
field because it is a quotient of the representation-finite hereditary path
algebra of Dynkin type `D5`.

The nonzero positive paths are

```text
b,u,a,c, bu,ua,uc,buc.
```

Thus `J/J^2` has basis `b,u,a,c`, and

```text
G_rad has edges
h+--i-,  i+--v-,  v+--j-,  v+--k-.                   (4.2)
```

It is a forest.  The paths killed by every possible extension on both sides
are exactly

```text
Omega = k(ua) direct-sum k(buc),                      (4.3)
```

so `G_soc` is the disjoint union of the two isolated edges

```text
i+--j-  and  h+--k-.                                  (4.4)
```

Focus on `U=k(ua)`.  Its endpoints `i+` and `j-` have degree one in **both**
(4.2) and (4.4), and its component in `G_soc` is an isolated `(1,1)` edge.
But

```text
P_i=e_iA_D=<e_i,u,ua,uc>,
soc(P_i)=k(ua) direct-sum k(uc),                      (4.5)
```

whereas

```text
A_D e_j=<e_j,a,ua>,
soc(_A A_D e_j)=k(ua),
dim D(A_D e_j)=3.                                    (4.6)
```

The extra path `uc` is killed on the right but is not in `Omega`, because its
left extension `buc` survives.  Therefore

```text
L_i^R = k(uc) != 0,
L_j^L = 0,
dim P_i=4 != 3=dim I_j.                               (4.7)
```

So `P_i` is not `I_j`; the selected edge gives no rejection step despite the
four leaf incidences.

For clarity, this algebra does have a different exposed edge: for `k(buc)` one
checks

```text
soc(P_h)=k(buc)=soc(_A A_D e_k),
dim P_h=4=dim D(A_D e_k).
```

Proposition 2.1 correctly detects `P_h isomorphic to I_k`.  Thus the witness is
not being used to claim that `A_D` has no rejection anywhere; its role is
sharper and purely local: an isolated socle edge whose endpoints are leaves in
both forests need not be the exposed/rejectable edge.

The same paired experiment/certificate cited in Section 3 verifies every path,
edge, degree, and one-sided socle in (4.2)--(4.7).

## 5. Consequence for a dimension-minimal OP counterexample

The two-forest cage survives as a necessary condition: a dimension-minimal OP
counterexample has Dynkin valued forests at both `J/J^2` and `Omega`.  What does
not survive is the proposed automatic induction step from a forest leaf.

A usable extremal argument now has to establish at least one of the following
by information beyond the two graphs:

1. **No leakage:** prove (2.1) for some `(1,1)` edge, hence obtain a genuine
   projective-injective rejection by Proposition 2.1.
2. **Control leakage:** retain the modules (0.1), or equivalent intermediate
   multiplication data, in a state-dependent boundary comparison.
3. **Use a different extremal object:** a source/sink or Nakayama/selfinjective
   block must satisfy its actual module-theoretic peel hypotheses, not merely
   a graph-degree proxy.

Even in case (1), rejection is only a categorical reduction.  It does not by
itself supply a scalar recurrence for the OP rank profile.  The existing
minimal-ideal probe
`results/op-invariance/minimal_ideal_peel_probe.md` already warns against such
universal scalar peeling: the lollipop totals change from `20` to `12`, a
nonintegral ratio `5/3`.  A profile proof still needs an exact comparison of
the boundary states containing the rejected object.

The smallest precise obstruction is therefore not a non-Dynkin graph.  It is
one-sided socle leakage through an intermediate Loewy layer, already present in
the two-vertex lollipop and isolated cleanly by the `D5` witness.

## 6. Adversarial audit

1. **Not an OP counterexample.**  These algebras are counterexamples only to a
   proposed structural inference from two forests to a rejection leaf.  No
   claim that `R_Q != R_S` is made.
2. **Arbitrary field.**  All path calculations are monomial and
   field-independent.  The lollipop has no band; `A_D` is a quotient of
   hereditary `D5`.
3. **Direct-sum closure.**  Proposition 1.1 proves closure for every factor or
   submodule of every object in the additive complement, not merely for a
   single indecomposable source.
4. **Valuations.**  Proposition 2.1 explicitly needs valuation `(1,1)`.
   A valued `B2` or `G2` leaf can have a nonsimple one-sided socle and does not
   satisfy the lemma as stated.
5. **No hidden global claim from `D5`.**  The exposed `h+--k-` edge and its
   projective-injective object are disclosed above.  Only the local
   `i+--j-` leaf inference is refuted there.
6. **No scalar recurrence claim.**  Categorical rejection and profile peeling
   are kept separate.

## Proposed ledger changes

1. Record Proposition 1.1 as the exact one-object rejection criterion; its
   projective-injective/rejectable equivalence matches Iyama's Proposition
   1.6.5, while the short closure proof above verifies the OP conventions.
2. Record Proposition 2.1 as `proved/agent`: a two-sided exposed `(1,1)` socle
   edge yields `P_i isomorphic to I_j` and a cosemisimple simultaneous
   rejection step.
3. Add to Dead ends: neither a leaf of `G_soc` nor even an isolated `(1,1)`
   socle edge whose endpoints are leaves in both `G_rad` and `G_soc` forces the
   associated projective-injective/rejection object.  Cite this note and the
   paired `two_forest_leaf_obstruction` artifacts.
4. Refine the minimal-counterexample cage by recording the one-sided leakage
   modules (0.1) as the exact data missing from the simultaneous two-forest
   constraint.

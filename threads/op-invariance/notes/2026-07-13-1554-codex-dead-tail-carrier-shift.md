Date: 2026-07-13 15:54 JST
Agent: codex
Type: proof

# The dead-tail carrier shift: a trace-level `Y`-smoothing and its dual

## 0. Outcome

There is a literal carrier move behind the previously experimental positive
cap identity.  It is not the naive relabeling `4 -> u`, and it is not a
consequence of the compressed `18`-state table.

Let a clean string core meet a boundary vertex `w` through one arrow

```text
P -- ... --> v --> w,
```

where `P` denotes any left string ending at `v`.  Attach the dead tail

```text
4 --f--> w --g--> 5,                 fg=0.                 (0.1)
```

In the quotient boundary sector

```text
S_4,M_f selected;       S_w,S_5,M_g absent,                (0.2)
```

remove the two fixed selected objects from the grading.  Replace `(0.1)` by
the positive tail

```text
w --> 5 --> u                                             (0.3)
```

and require the quotient-closed system on the terminal `A_3`

```text
J=(w,5,u)
```

to be empty.  Then the assignment

```text
P-w-4  |--> P-w,
P-w    |--> P-w-5,
P-w-5  |--> P-w-5-u                                      (0.4)
```

and the identity on every string avoiding `w` induce a rank-preserving
bijection between the two relative quotient-closure systems.  It preserves
every prescribed exposed state in the core.  The proof below compares
**targetwise traces**, so quotients of arbitrary direct sums are included.

For the equioriented through-arm double fork this proves the scalar positive
cap identity in every length:

```text
Y_r(q)=[6]_q[r+6]!_q/[4]!_q,
[4]!_q Y_r(q)=[6]_q[r+6]!_q=T_4(r).                        (0.5)
```

There is an exact dual statement for submodule-closed systems.  At the left
dead tail `2->v->3`, `bc=0`, its fixed/absent sector is

```text
S_3,M_c selected;       S_v,S_2,M_b absent,                (0.6)
```

and, for every right string `Q` beginning beyond `v`, the carrier is

```text
3-v-Q |--> v-Q,
v-Q   |--> 2-v-Q,
2-v-Q |--> x-2-v-Q.                                      (0.7)
```

This is the reflected packet needed to compute `Q(A^op)` via
`R_S(A)=R_Q(A^op)`; it does not use self-oppositeness.

The remaining all-length OP assembly also uses the bordered-square
`X,Y,Z` cancellation.  This note proves the load-bearing `Y` carrier and its
dual, but does not promote an all-length OP theorem merely from the bounded
square tables.

## 1. The relative closure systems

Let `L` be a clean gentle tree on the left of `v`, and suppose every
indecomposable which crosses the boundary arrow `v->w` is a thin string.
This includes every serial through-arm double fork.  Write `mathcal P` for
the left strings ending at `v`, including the one-vertex string `S_v`.

Let `A^-` be obtained by attaching `(0.1)`.  Its indecomposables split into
four disjoint kinds:

```text
(i)   strings avoiding w;
(ii)  S_4, M_f;
(iii) S_w, S_5, M_g;
(iv)  P-w-4, P-w, P-w-5,              P in mathcal P.      (1.1)
```

There is no string `4-w-5` because `fg=0`.  Let `B^+` be obtained instead by
attaching `(0.3)`.  Its indecomposables are

```text
(i)   the same strings avoiding w;
(ii)  the six intervals in J=(w,5,u);
(iii) P-w, P-w-5, P-w-5-u,            P in mathcal P.      (1.2)
```

Put

```text
F={S_4,M_f},              D={S_w,S_5,M_g}.                 (1.3)
```

The two relative families are

```text
L_Y(A^-)= {C in L_Q(A^-): F subset C, C intersection D=empty},
L_empty(B^+)= {E in L_Q(B^+): E intersection ind J=empty}. (1.4)
```

For `C in L_Y(A^-)`, define

```text
Phi(C)=phi(C-F),                                           (1.5)
```

where `phi` is `(0.4)` and is the identity on kind `(i)`.
The two variable universes in `(1.1),(1.2)` now have the same cardinality,
and `(1.5)` satisfies

```text
|Phi(C)|=|C|-2.                                            (1.6)
```

The subtraction by two is exactly the normalization used by the `Y` column:
the exposed state `{S_4,M_f}` is not counted in the open tensor weight.

## 2. Targetwise trace lemma

For a family `X` of modules and a target `N`, write

```text
tr_X(N)=sum_(X in X) sum_(h:X->N) im h.                    (2.1)
```

Then `N in Fac(add X)` if and only if `tr_X(N)=N`.  Hence it is enough to
compare `(2.1)` for every indecomposable target.

Relabel the three crossing layers of `A^-` by

```text
layer 0 = P-w-4,       layer 1 = P-w,
layer 2 = P-w-5.                                           (2.2)
```

The corresponding layers of `B^+` are `P-w`, `P-w-5`, and
`P-w-5-u`.  The only morphism equations which change under `phi` are those
on `f`, `g`, and the new arrow `5->u`.  They give the following carrier rule.

> **Carrier trace rule.**  Let a crossing source have layer `j` and a
> crossing target have layer `i`.  A morphism can be nonzero at `v`, and
> hence on the carrier of the target, only when
>
> ```text
> j>=i.                                                     (2.3)
> ```
>
> Subject to `(2.3)`, its restriction to the left core is governed by the
> same morphism equations before and after `phi`.  If `j<i`, every morphism
> vanishes at `v`; its possible image strictly inside the left core is again
> unchanged by `phi`.

For `B^+`, `(2.3)` is the usual endpoint rule on the directed tail
`w->5->u`: a target extending farther than its source forces the scalar at
the last common vertex, and hence at `v`, to vanish.

For `A^-`, the pairs involving layers `1,2` have the same directed-tail
calculation.  A layer-`0` source `P-w-4` mapping to a layer-`1` or layer-`2`
target is killed at `w` by the equation on `4->w`, exactly as `j<i`
requires.  Conversely, a layer-`1` or layer-`2` source can reach the left
part and `w` of a layer-`0` target, but it cannot cover the endpoint `4`.
The fixed module `M_f` has image precisely the carrier submodule on
`4->w`, so

```text
tr_(F union X)(P-w-4)=P-w-4
```

exactly when the corresponding sources under `phi` generate `P-w` in
`B^+`.  This supplies the missing endpoint and proves `(2.3)` also for
target layer `0`.  The fixed simple `S_4` is required because it is the
quotient of `M_f`; it introduces no additional trace beyond this carrier.

We now check all target kinds.

### 2.1 Targets avoiding `w`

The fixed family `F` has zero trace in such a target.  A map from a crossing
source to a core target satisfies exactly the same equations on the core for
all three layers: the target has zero space at `w`, so the equation on
`v->w` introduces no layer-dependent condition.  Thus

```text
tr_(F union X)(N)=N  iff  tr_(phi X)(N)=N                  (2.4)
```

for every core target `N`.

### 2.2 Crossing targets

Maps from a core-only source to a crossing target vanish at `v`, because the
target map on `v->w` is the identity while the source map is zero.  For
crossing sources, `(2.3)` identifies both the possible left-core images and
the carrier coverage after the fixed trace of `F` is included in layer `0`.
Sums of those images therefore cover the target on one side exactly when
they cover its image under `phi` on the other side:

```text
tr_(F union X)(P_i)=P_i
  iff tr_(phi X)(phi(P_i))=phi(P_i).                        (2.5)
```

This is a statement about the sum of all images, not a comparison of
single-source quotients.  In particular, the sink-mesh joint epimorphisms
are retained.

### 2.3 Forbidden carrier targets

No selectable source has nonzero trace onto a member of `D`.  At `S_w` and
`M_g`, the incoming equation on `v->w` kills the component at `w`; at `S_5`
the equation on `w->5` kills the component at `5`.  The same boundary
equation on `v->w` kills every map from a selectable `B^+` source onto a
module supported entirely in `J`.  Hence the forbidden conditions in both
families in `(1.4)` are automatic once the displayed boundary sector is
fixed.

Equations `(2.4),(2.5)` and the forbidden-target check prove

```text
tr_(F union X)(N)=N
  iff tr_(phi X)(phi N)=phi N                              (2.6)
```

for every selectable target, with no forbidden target generated on either
side.  Consequently `Phi` and its inverse preserve quotient closure under
`Fac(add -)`.  This proves the claimed bijection.  Since `phi` fixes every
core module, it also proves the relative statement after an arbitrary
exposed core state has been prescribed.

## 3. Evaluation of the empty terminal fiber

Specialize to the equioriented `b`-through family.  Attach `r` arrows before
`2`, all directed toward `2`, and keep

```text
b:2->v, c:v->3, e:v->w, f:4->w, g:w->5,
bc=fg=0.                                                    (3.1)
```

The positive smoothing `B_r` has two maximal hereditary lines

```text
L_0=x_r-...-2-v-w-5-u,             word R...RRRR,
L_1=3-v-w-5-u,                     word LRRR,               (3.2)
```

with common `A_4` overlap `H=(v,w,5,u)`.  Put `J=(w,5,u)`.

For every quotient state on `H`, the normalized ORT extension fiber along
the equioriented line `L_0` is the parabolic factor

```text
[r+6]!/[5]!.                                               (3.3)
```

For every quotient state on `J`, the fixed `A_5` line `L_1` has normalized
fiber

```text
[6]!/[4]!=[5][6].                                         (3.4)
```

Equation `(3.4)` is the finite `S_6/S_4` terminal parabolic calculation for
the word `LRRR`; the induced sorting order on `J` is `5,4,3`, and
complement length is additive.  Both statements retain the literal common
state.  Therefore compatible pairs on `(3.2)`, conditioned on any fixed
`E in L_Q(kJ)`, have normalized generating function

```text
G_r(E)
 =([r+6]!/[5]!)([6]!/[4]!)
 =[6][r+6]!/[4]!,                                         (3.5)
```

independent of `E`.  The direct-sum-safe inverse limit is valid here: every
cross-map image lies on the common string `H`, and agreement of the two line
systems on `H` transfers all image summands before the target-line closure
is applied.

The carrier bijection identifies the normalized original `Y` slice with
`G_r(emptyset)`.  This proves `(0.5)`.  Summing `(3.5)` over the `24`
terminal states, whose profile is `[4]!`, gives the ordinary two-walk
profile `T_4(r)=[6][r+6]!`.

The negative/deletion cap is simpler.  If `S_4` is absent, quotient closure
also excludes `M_f` and every string through the `4` branch.  Deleting that
branch leaves the two-walk algebra with common tail `(v,w,5)`.  Its empty
terminal-`A_2` fiber is

```text
X_r=[5][r+5]!/[3]!,              [3]!X_r=T_3(r).           (3.6)
```

Thus both carrier evaluations in the desired square skein are now proved in
this unbounded equioriented through-arm family.

## 4. The dual/reflected carrier

Apply vector-space duality to Sections 1--2 and relabel

```text
5 |-> 2,        w |-> v,        4 |-> 3.                   (4.1)
```

The reversed dead relation becomes `2->v->3=0`.  Quotient closure becomes
submodule closure, and `(1.3)` becomes precisely `(0.6)`:

```text
F^vee={S_3,M_c},             D^vee={S_v,S_2,M_b}.          (4.2)
```

If `Q` is a string beginning in the right core beyond `v`, dualizing `(0.4)`
gives `(0.7)`.  The proof is again targetwise, now using intersections of
kernels instead of sums of images; equivalently it follows exactly from
the already proved trace statement under the contravariant exact duality.
It therefore includes submodules of arbitrary direct sums.

For the `b`-through algebra `A_r`, this is the packet seen by `L_S(A_r)`.
Since

```text
L_S(A_r) anti/dual-corresponds to L_Q(A_r^op),              (4.3)
```

and `A_r^op` is the reflected `g`-through serial extension, `(4.2),(0.7)`
give an explicit opposite-side carrier.  This avoids both the false claim
that the asymmetric algebra is self-opposite and the rank-obstructed claim
that its unrearranged exposed square has an invertible gauge.

## 5. Exact controls and remaining assembly

The carrier was independently reconstructed by exact closure-family
incidence isomorphism in the minimal packet.  For every nontrivial exposed
row family, the variable permutation recovered by graph isomorphism was
exactly `(0.4)`.  Direct checks for through-arm lengths `r=0,1,2` then gave:

```text
* 18,72,360 exposed row states respectively;
* all 24 normalized terminal-A3 fibers equal after each row is fixed;
* J_Y(row) equals the empty-J fiber for every row;
* zero carrier-image failures.
```

These finite controls support the proof but are not used as interpolation.
The proof is the targetwise trace calculation of Section 2 plus the
parabolic product in Section 3.

To complete the advertised all-length OP formula one must also insert the
bordered-square `X,Y,Z` cancellation, and its dual, at the appropriate
aggregate level.  The known finite identity is

```text
q^2 Z+[2]X-[3]Y=0,
q R_Q=[4]!Y-[3]!X.                                         (5.1)
```

The carrier result proves both evaluations on the right of `(5.1)` whenever
that aggregate cancellation is available.  It does not by itself prove that
the compressed `18`-state identity propagates through every serial strand.
That propagation, or an independent global derivation of `(5.1)`, remains
the precise assembly point before an unbounded OP theorem should be
recorded.

## Proposed ledger changes

- None without owner instruction.  Record the dead-tail carrier shift and
  its dual as `proved/agent` only if the owner chooses to consolidate this
  campaign.  Keep the all-length double-fork OP theorem open until the
  aggregate `X,Y,Z` assembly is proved independently of bounded tables.

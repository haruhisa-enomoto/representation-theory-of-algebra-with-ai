Date: 2026-07-13 15:51 JST
Agent: codex
Type: proof

# The positive double-fork cap is a literal AR-ladder shift: an all-arm proof of `[4]! Y=T_4`

## 0. Result

The open cap identity isolated in
`2026-07-13-1533-codex-iyama-bordered-square-and-q-ladder-dictionary.md`
has an explicit proof.  It is not an objectwise identification before the
hidden `w`-extensions are summed.  It is an isomorphism of the resulting
quotient-closure systems.

Let `P` run through **all distinct left interval strings ending at `v`**,
from either of the two left arms; the trivial interval `P=S_v` is included
once.  On the original double fork, after fixing the `Y` boundary, shift the
three through-`w` modules by

```text
P-w-4  |->  P-w,
P-w    |->  P-w-5,
P-w-5  |->  P-w-5-u.                                      (0.1)
```

Every module avoiding `w` is fixed.  The two boundary modules `S_4,M_f`
are fixed present on the original side and are removed before `(0.1)` is
applied.  The target is the two-walk smoothing with common tail

```text
v -> w -> 5 -> u,                                         (0.2)
```

in the fiber in which all six modules supported on the terminal `A3`
`J=(w,5,u)` are absent.

The map `(0.1)` is a cardinality-preserving bijection

```text
{Y-sector quotient-closed categories, with S_4,M_f removed}
       ~=
{quotient-closed categories of the smoothing with J-state empty}.  (0.3)
```

It fixes every exposed left-boundary module.  Moreover the quotient-closed
system of the smoothing is the literal product of its empty-`J` fiber with
`L_Q(kJ)`.  Hence, for every exposed row state and for arbitrary lengths and
orientations of the two left arms,

```text
T_4(row;q)=[4]!_q J_Y(row;q).                              (CAP4)
```

For the serial `r`-extension this gives

```text
Y_r(q)=[6]_q[r+6]!_q/[4]!_q,
Y_r(q)=[r+6]_q Y_(r-1)(q).                                 (0.4)
```

The proof is over any field.  All modules involved are thin string modules,
all relevant graph-map spaces and top tests are field-independent, and the
tree has no band.

## 1. The two module universes

Use finite-dimensional right modules and the path labels from the
double-fork notes.  The local arrows and relation at the right fork are

```text
e:v->w,       f:4->w,       g:w->5,       fg=0.            (1.1)
```

The `Y` column is the fixed pair of `A2` states

```text
C intersect ind(w->5)=empty,
C intersect ind(4->w)={S_4,M_f}.                            (1.2)
```

Thus

```text
S_4,M_f in C,
S_w,S_5,M_g notin C.                                       (1.3)
```

There is no string through `4-w-5`, because of `fg=0`.

Let `L` be the set of indecomposable interval strings contained in the left
two-arm core and hence avoiding `w`.  Let `P` run through the distinct
members of `L` whose support ends at `v`.  For each such `P`, the remaining
free original modules are exactly

```text
F_P=P e f^{-1}=P-w-4,
E_P=P e       =P-w,
G_P=P e g     =P-w-5.                                     (1.4)
```

Shared strings are identified; in particular `P=S_v` occurs once, not once
per maximal line.  Consequently the original free universe is

```text
L disjoint-union {F_P,E_P,G_P : P ends at v}.              (1.5)
```

Now remove `f` and its endpoint `4`, add `h:5->u`, and retain the left dead
turn.  This gives the positive two-walk smoothing `B`.  Its terminal
subcategory `J=(w,5,u)` has six indecomposable intervals.  In the empty
`J` fiber, the free universe is

```text
L disjoint-union {E'_P,G'_P,H'_P : P ends at v},           (1.6)

E'_P=P-w,       G'_P=P-w-5,       H'_P=P-w-5-u.
```

Define `Phi` by the identity on `L` and

```text
Phi(F_P)=E'_P,       Phi(E_P)=G'_P,
Phi(G_P)=H'_P.                                           (1.7)
```

This is visibly a bijection `(1.5)->(1.6)`.

## 2. The relative trace-order lemma

Put

```text
T=M_f direct-sum S_4.                                     (2.1)
```

The summand `S_4` is redundant for generation because it is already a
quotient of `M_f`, but retaining it matches the fixed state `(1.2)`.

> **Relative trace-order lemma.**  For free indecomposables `M,N` on the
> original side,
>
> ```text
> N in Fac(M direct-sum T)
>       iff
> Phi(N) in Fac(Phi(M)).                                  (2.2)
> ```
>
> Furthermore, if `S` is any set of free indecomposables, then
>
> ```text
> N in Fac(add(S union {T}))
>       iff there is M in S with N in Fac(M direct-sum T). (2.3)
> ```
>
> On the smoothed side,
>
> ```text
> Phi(N) in Fac(add Phi(S))
>       iff there is M in S with Phi(N) in Fac(Phi(M)).    (2.4)
> ```

### Proof

Every object is a thin interval string.  A graph map is determined by its
nonzero connected overlap, and whether it meets the top is decided only at
the two endpoints of that overlap.

First consider a target which avoids `w`.  The two algebras, the modules,
and all graph maps on the left core are identical.  A map from `M_f` to such
a target is zero on its top and does not affect generation.  Thus `(2.2)` is
immediate in this case.

For a target meeting `w`, fix its left interval `P`.  The only new
top-spanning relations between the three right layers are

```text
original relative to T:       G_P => E_P => F_P,
smoothed:                      H'_P => G'_P => E'_P.        (2.5)
```

The first arrow on the original side is the ordinary terminal quotient
`G_P ->> E_P`.  The second is the sink-mesh epimorphism

```text
E_P direct-sum M_f ->> F_P.                                (2.6)
```

On the smoothed side both arrows are ordinary terminal quotients.  This is
exactly the one-step ladder shift `(1.7)`.

If the source and target have different left intervals, the same graph-map
endpoint test is applied on their common left substring.  The right-layer
condition is still one of the three cases in `(2.5)`, while the condition on
the left substring is unchanged by `Phi`.  Hence every top-spanning graph
map on the smoothed side corresponds either to the identical graph map on
the original side or to that map together with the fixed `M_f` component in
`(2.6)`.  This proves `(2.2)` for all `M,N`.  Equivalently, `Phi` identifies
the ordinary quotient preorder in `(1.6)` with the quotient preorder in
`(1.5)` computed relative to `T`.

It remains to audit arbitrary direct sums.  Every free original target has
only one top simple outside the fixed `f` packet.  For `F_P`, the possible
second top is precisely the `S_4` top supplied by the fixed summand `M_f` in
`(2.6)`.  If maps from a direct sum of free sources together with `T` span
the target, one free component already meets its one-dimensional nonfixed
top.  That component together with `T` is epic by Nakayama's lemma.  This is
`(2.3)`.

Every free smoothed target has one-dimensional top outside `J`.  If a trace
from a direct sum is the whole target, one component hits that top and is
already epic, again by Nakayama.  This gives `(2.4)` and completes the proof.

This top argument is the direct-sum guard.  It is why the map is valid for
`Fac(add -)`, not merely for quotients of a single interval.

## 3. Isomorphism of the two closure systems

Let `C` satisfy the fixed `Y` state `(1.2)` and put

```text
C_free=C-{S_4,M_f}.                                       (3.1)
```

The full free universe together with `T` is quotient-closed and does not
force any of `S_w,S_5,M_g`: at the three relevant endpoints all maps from
free sources miss the required top.  Hence a subset of the free universe
gives a valid category in the `Y` sector exactly when it is a lower set for
the relative preorder `(2.2)`.

Similarly, the full universe `(1.6)` is quotient-closed and forces no object
of `J`; its quotient-closed subsets are exactly the lower sets for the
ordinary quotient preorder.  The Relative trace-order lemma therefore gives

```text
C |-> Phi(C_free)                                          (3.2)
```

as a bijection between the two closure systems.  Its inverse applies
`Phi^{-1}` and restores the fixed pair `S_4,M_f`.

The map removes exactly two selected modules and otherwise sends one free
indecomposable to one free indecomposable.  Thus

```text
|Phi(C_free)|=|C|-2.                                      (3.3)
```

It fixes `L`, which contains every module exposed on the two left row
boundaries.  Consequently `(3.2)` preserves the complete exposed row state,
not merely its cardinality.  It is allowed to change the hidden full row
states through `w`; this explains why conditioning on those full states gave
the false pointwise smoothing test.

## 4. The terminal `A3` is a free quotient-closure factor

Let `D` be a set of free smoothed modules and `E` a set of modules supported
on `J`.

For a target supported on `J`, every graph map from a free source misses its
top; hence

```text
target in Fac(add(D union E))
  iff target in Fac(add E).                                (4.1)
```

For a free target, every map from a `J`-supported source lands in its
radical.  Since its top outside `J` is one-dimensional,

```text
target in Fac(add(D union E))
  iff target in Fac(add D).                                (4.2)
```

Equations `(4.1)`--`(4.2)` give a literal product of closure systems,

```text
L_Q(B)=F_empty times L_Q(kJ),                              (4.3)
```

where `F_empty` is the empty-`J` fiber.  The bijection is union, and the
grading is additive because the two indecomposable universes are disjoint.
It also preserves any condition imposed only on exposed left modules.

Since `J` is a hereditary `A3` line,

```text
sum_(E in L_Q(kJ)) q^|E|=[4]!_q.                           (4.4)
```

Combining `(3.2)`--`(4.4)`, for every exposed row state `R`, gives

```text
T_4(R;q)
 = [4]!_q sum_(C in Y(R))q^(|C|-2)
 = [4]!_q J_Y(R;q).                                       (4.5)
```

This proves `(CAP4)` for arbitrary left arms.  No bounded computation and no
uniform-fiber assumption are used in the proof; the stronger literal product
`(4.3)` supplies the factor.

## 5. Relation to Iyama's ladder and rejection language

The three rows in `(2.5)` are the concrete AR ladder behind the calculation.
The fixed `M_f` supplies the missing middle-term component of the sink mesh,
and rejection of the fixed terminal packet shifts

```text
F_P, E_P, G_P   to   E'_P, G'_P, H'_P.                    (5.1)
```

This is precisely the kind of source-map shift encoded by Iyama's ladder and
rejection constructions.  The proof above does not appeal to an abstract
existence theorem: it identifies the objects, the mesh epimorphism `(2.6)`,
the arbitrary-direct-sum trace test, and the grading effect explicitly.

In the terminology of `CHAIN.tex`, the fixed factor-closed packet is right
rejective and its trace supplies the component in `(2.6)`.  The terminal
packet in the smoothing is trace-decoupled as in `(4.1)`--`(4.2)`, which is
why its `[4]!` profile becomes a free factor.  Iyama's theory predicts the
shape; `(1.7)` and the top audit are the additional enumerative content.

## 6. Opposite/reflected audit

Module duality sends the proof to a **submodule-closed** ladder: tops become
socles, epimorphisms become monomorphisms, and `(1.7)` reverses.  Therefore
there is a literal dual cap identity for the corresponding `S` sector.

This does not by itself prove the reflected `Q` cap needed after taking the
literal opposite algebra.  In the exposed opposite square the short fork is
seen through five row classes rather than the three `X,Z,Y` column classes;
the rank-two aggregate must first be reorganized into the dual boundary
sector.  Thus `(CAP4)` is closed, but the reflected/opposite cap transfer
remains a separate task.  No invertible state-space transpose is being
claimed.

## Proposed ledger changes

None without owner instruction.  If this result is recorded, upgrade the
positive `Y` smoothing `(CAP4)` from bounded/open to `proved/agent`, citing
this note.  Keep the reflected/opposite cap and the resulting serial
double-fork OP theorem open until their boundary-sector identification is
proved.

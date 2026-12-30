Date: 2026-07-13 15:55 JST
Agent: codex
Type: correction

# Scope correction and cross-trace audit for the positive double-fork cap

## 0. Corrected verdict

The AR-ladder bijection in
`2026-07-13-1551-codex-y-cap-ar-ladder-isomorphism.md` proves the missing
positive cap identity for the **equioriented serial double-fork family**

```text
2 -> v -> 3 -> x_1 -> ... -> x_r,
     v -> w,
4 -> w -> 5,

(2 -> v -> 3)=0,                 (4 -> w -> 5)=0,          (0.1)
```

for every `r>=0`.  In particular,

```text
[4]!_q J_Y(R;q)=T_4(R;q)                                  (0.2)
```

for every exposed row state `R` in this family.  This closes the
strand-stability gap isolated in
`2026-07-13-1537-codex-serial-double-fork-audit-strand-stability-correction.md`:
the proof is a ranked closure-system isomorphism, not a composition of the
compressed finite boundary tensor.

The phrases "arbitrary lengths and orientations of the two left arms" and
"arbitrary left arms" in the 15:51 note are an overclaim.  Its direct-sum
guard uses that each free through target has only one nonfixed top.  A
zigzag interval can have several nonfixed top simples, and several source
traces can then jointly span it without any one source being epic.  The
15:51 proof does not treat that case.  Every all-orientation assertion in
that note must therefore be read with the scope `(0.1)`.  CAP4 for genuinely
zigzag arms remains open unless a multi-top trace lemma is added.

The proof is valid over every field for `(0.1)`: the modules are thin
interval strings on split bound quivers, the relevant maps have coefficients
`0,1`, and the top and trace tests used below do not require algebraic
closure.

## 1. What the serial hypothesis supplies

Fix the `Y` boundary state on the right fork:

```text
S_4,M_f selected,              S_w,S_5,M_g absent.         (1.1)
```

For every distinct serial interval `P` ending at `v`, including `S_v` once,
the free through modules occur in three layers

```text
F_P=P-w-4,             E_P=P-w,             G_P=P-w-5.    (1.2)
```

On the positive smoothing with common terminal walk

```text
v -> w -> 5 -> u,                                         (1.3)
```

the corresponding empty-terminal-fiber layers are

```text
E'_P=P-w,             G'_P=P-w-5,            H'_P=P-w-5-u.
                                                               (1.4)
```

The ladder shift is

```text
Phi(F_P)=E'_P,        Phi(E_P)=G'_P,         Phi(G_P)=H'_P,
                                                               (1.5)
```

and `Phi` fixes every interval avoiding `w`.  On the original side the fixed
summand `M_f` supplies the second component of the sink-mesh epimorphism

```text
E_P direct-sum M_f ->> F_P;                               (1.6)
```

the other step is `G_P ->> E_P`.  On the smoothed side the corresponding
steps are the ordinary serial quotients

```text
H'_P ->> G'_P ->> E'_P.                                  (1.7)
```

The graph-map endpoint condition along the serial interval `P` is unchanged
by `(1.5)`; `(1.6)` is the only altered right-end condition.  This identifies
the single-source quotient relation relative to the fixed packet
`M_f direct-sum S_4` with the ordinary single-source quotient relation after
smoothing.

For `(0.1)`, every free target has a one-dimensional top outside the fixed
packet.  If maps from arbitrary free sources and the fixed packet generate
the target, some free component is nonzero on that top.  For `F_P` the
fixed `M_f` supplies its other top through `(1.6)`; for every other target
there is no other top to supply.  Nakayama's lemma then makes that one free
component, together with the fixed packet where needed, epic.  The same
argument applies to the smoothed serial target.  Thus arbitrary-direct-sum
trace closure reduces to the relative unary quotient relation on both sides,
and `(1.5)` is an isomorphism of quotient-closure systems.  It removes
exactly `S_4,M_f` and fixes all exposed row modules, so it preserves the
normalized grading and the complete exposed row state.

This paragraph is precisely where the equioriented serial hypothesis is
used.  It is not presently replaceable by the same argument for an arbitrary
zigzag prefix.

## 2. Terminal `A_3` product: the missing cross-trace check

Let

```text
J=(w -> 5 -> u)                                           (2.1)
```

inside the smoothed algebra `B_r`.  Call an indecomposable **free** if it is
not supported entirely on `J`.  Every free indecomposable meeting `J`
contains `v` and the identity segment from `v` through as much of `J` as it
supports.

There are two possible cross-trace directions.

First,

```text
Hom_B(free,J)=0.                                          (2.2)
```

Indeed, a free source avoiding `w` is disjoint from `J`.  For a through
source, the target has zero space at `v`; commutativity at `v->w`, whose
source map is the identity, forces the `w` component of a morphism to be
zero.  Commutativity along `w->5->u` then forces every later component to be
zero.  Thus free sources cannot help generate any `J`-supported target.

Second, every image of a map

```text
J-supported source -> free target                         (2.3)
```

misses `v` and hence lies in the radical of the serial free target.  More
concretely, a subrepresentation of a free target which contains its
nonfixed top propagates along the identity arrows and is already the whole
target, including its complete outgoing segment in `J`.  Hence sources
supported on `J` cannot jointly fill a missing terminal tail: if the trace
of the free sources meets the top, that trace is already the whole target;
if it misses the top, all `J`-source images miss it as well.  Nakayama's
lemma gives

```text
N in Fac(add(D union E)) iff N in Fac(add D)              (2.4)
```

for every free target `N`, every free set `D`, and every `J`-supported set
`E`.  Together with `(2.2)`, this also gives

```text
K in Fac(add(D union E)) iff K in Fac(add E)              (2.5)
```

for every `J`-supported target `K`.

Consequently union is a literal isomorphism of ranked closure systems

```text
L_Q(B_r) = F_empty  times  L_Q(kJ),                       (2.6)
```

where `F_empty` is the fiber selecting no `J`-supported indecomposable.
The indecomposable universes are disjoint, so ranks add.  Since `J` is the
hereditary `A_3` line,

```text
R_Q(kJ;q)=[4]!_q.                                         (2.7)
```

The exposed row conditions involve only free modules, so `(2.6)--(2.7)`
hold row by row.  Composing this product with the ladder isomorphism `(1.5)`
proves `(0.2)` for every `r`.

## 3. Consequence and remaining boundary

For the direct serial family `(0.1)`, the square null relation and deletion
cap now give the exact skein

```text
q R_Q(A_r;q)=[6]_q[r+6]!_q-[5]_q[r+5]!_q.                (3.1)
```

Equivalently,

```text
R_Q(A_r;q)
 =[r+5]!_q ([6]_q[r+5]_q+q^4).                           (3.2)
```

This correction proves only the direct quotient-closed profile.  Duality
transports the ladder to a submodule-closed statement, not automatically to
the quotient-closed profile of the literal opposite algebra.  The reflected
boundary packet needed for `R_Q(A_r^op;q)` remains a separate problem.

## Proposed ledger changes

None without owner instruction.  If the direct serial cap is later recorded,
cite this correction together with
`2026-07-13-1551-codex-y-cap-ar-ladder-isomorphism.md`, and state its scope as
the equioriented serial family `(0.1)`.  Do not record the arbitrary-orientation
claim.  Keep the literal-opposite/reflected cap open until its boundary-sector
identification is proved.

Date: 2026-07-11 15:53 JST
Agent: codex
Type: proof

# AR-mesh lattice interface and four-channel growth obstruction

## Outcome

This is the second-wave AR-MESH-INTERTWINER route of the OP campaign.  The
almost-split sequence does give an exact local interface on the middle term.
For

```text
0 -> Y=tau X --a--> E --b--> X -> 0,
A_X=im(a)=ker(b),
```

and a boundary class `C` omitting `X,Y`, the two omitted-root tests are

```text
X not forced on the Q side <=> Tr_C(E)+A_X != E,
Y not forced on the S side <=> Rej_C(E) intersect A_X != 0.       (0.1)
```

Thus Q is join-to-top and S is meet-to-zero relative to the same AR kernel.
The selected-root branches retain outgoing witness characters controlled by
the adjacent meshes.

There is no compositional two-channel intertwiner.  On the hereditary `A3`
mesh, the Moebius transform diagonalizes the scalar migration defect into two
channels.  A single unary arm attachment mixes them.  Allowing an attachment
independently on the two arms generates the full four-dimensional matrix
space, with determinant certificate

```text
-q^14(2q+1) != 0.
```

The next adjacent `A3` mesh acts invertibly on this space, so it cannot shrink
back to two channels.  The smallest safe compositional state is therefore the
full four-state joint boundary lattice (and, in general, the actual
trace/reject state plus outgoing characters).  The bowtie is exactly the
first nonzero excitation of these channels.  A sealed mesh has a special free
boundary vector that annihilates them, explaining the certified chiral
Auslander factor migration without extending it to attached meshes.

## 1. Exact middle-term interface

Let `A` be a representation-finite finite-dimensional algebra over an
arbitrary field.  Fix an almost-split sequence of right modules

```text
0 -> Y=tau X --a--> E --b--> X -> 0,                         (1.1)
```

where `X` is indecomposable nonprojective.  Put `A_X=im(a)=ker(b)`.  For a set
`C` of indecomposable isomorphism classes disjoint from `{X,Y}`, define

```text
T_C(E) = Tr_C(E)
       = sum_{U in C, f:U->E} im(f),

R_C(E) = Rej_C(E)
       = intersection_{U in C, g:E->U} ker(g).                (1.2)
```

`R_C(E)` is the joint kernel, not the kernel of a map to one selected module.
All maps and all copies allowed by `add C` are included.

### Proposition 1 (AR trace/reject interface)

For every such `C`,

```text
Tr_C(X) = b(T_C(E)),
Rej_C(Y) = a^(-1)(R_C(E)).                                   (1.3)
```

Consequently

```text
X in Fac(add C) <=> T_C(E)+A_X=E,                            (1.4)
Y in Sub(add C) <=> R_C(E) intersect A_X=0.                  (1.5)
```

#### Proof

For an indecomposable `U in C`, every map `U -> X` is a non-retraction,
because `U` is not isomorphic to `X`.  Right almost-splitness of `b` says it
factors as `b g` for some `g:U->E`.  Conversely every composite `b g` is a map
to `X`.  Summing the images over all `U`, all maps, and all copies proves the
first equality in (1.3).  Since `b` is epic,

```text
b(T_C(E))=X <=> T_C(E)+ker(b)=E,
```

which gives (1.4) by the trace/Nakayama generation criterion.

Dually, every map `Y -> U` is a non-section, because `U` is not isomorphic to
`Y`.  Left almost-splitness of `a` writes it as `g a` for some `g:E->U`.
Intersecting all kernels gives the second equality in (1.3).  Since `a` is
monic,

```text
a^(-1)(R_C(E))=0 <=> A_X intersect R_C(E)=0.
```

The joint evaluation `Y -> add C` is monic exactly when its kernel is zero,
giving (1.5).

This proof permits repeated indecomposable summands in `E`: it never replaces
`E` by a set of summand labels.  It also handles generation/embedding by
direct sums exactly.  The exclusions of `X,Y` are essential for invoking the
non-retraction/non-section factorization without a split identity component.
If `tau X` is isomorphic to `X`, the exclusion is one ground-set exclusion and
the proposed two-root local pairing degenerates; (1.3)-(1.5) themselves still
hold for boundary objects nonisomorphic to that root.

## 2. Exact signed conditional transfers

Use the Moebius witness normal form proved in
`2026-07-11-1523-horn-witness-mobius-transfer.md`.  Fix a partial boundary
state: selected objects `C`, omitted objects `O`, and a proper top/socle
witness `h_W` for every `W in O`.  Suppress the already imposed compatibility
conditions among boundary objects.

On the Q side define the outgoing character

```text
chi_X^Q(O,h) = product_{W in O} 1[Q_{X,W} <= h_W],            (2.1)
```

where `Q_{X,W}` is the trace image of `X` in `top W`.  Splitting according to
whether `X` is selected or omitted gives the exact local bracket

```text
Xi_X^Q = q chi_X^Q + 1[T_C(E)+A_X != E].                     (2.2)
```

On the S side, with the socle-detection submodules `S_{Y,W}` from that note,
put

```text
chi_Y^S(O,h) = product_{W in O} 1[S_{Y,W} <= h_W].            (2.3)
```

Then

```text
Xi_Y^S = q chi_Y^S + 1[R_C(E) intersect A_X != 0].            (2.4)
```

Equations (2.2)-(2.4) are the exact conditional Q-at-`X` and S-at-`tau X`
transfers.  The omitted terms are (1.4)-(1.5).  In the selected terms the root
has weight `q`, while its trace/detection into every omitted boundary object
must lie below that object's witness.

This exposes a necessary guardrail.  The present mesh controls maps **into**
`X` and maps **out of** `Y`; it does not control the outgoing character of a
selected `X` or the outgoing S-character of a selected `Y`.  Those use maps
`X->W` and `W->Y`, respectively, and belong to adjacent AR meshes.  A
compositional state must export (2.1)/(2.3); dropping them turns the selected
branch into an invalid scalar recurrence.

## 3. What finite lattice Moebius duality does and does not give

For fixed `E`, the reachable trace states

```text
T(E)={T_C(E): C subset ind A-{X,Y}}
```

form a finite join-closed family because
`T_{C union C'}=T_C+T_C'`.  The reachable reject states form a finite
meet-closed family because
`R_{C union C'}=R_C intersect R_C'`.  Finiteness follows from the finite
number of boundary subsets, not from finiteness of the full submodule lattice.

In a finite lattice `L`, Weisner's identities say, for `0<a<1`,

```text
sum_{x join a=1} mu(0,x)=0,
sum_{x meet a=0} mu(x,1)=0.                                  (3.1)
```

For example, the first follows by grouping `mu(0,x)` according to `x join a`:
for every `z>=a`, the cumulative sum over groups below `z` is
`sum_{x<=z}mu(0,x)=0`; inversion on `[a,1]` makes every group sum, including
the top group, zero.  The second identity is dual.

This formally matches (1.4)-(1.5), but it does not produce an intertwiner:

1. `A_X` need not be a reachable trace or reject state.
2. The trace family is not generally closed under ambient intersections, and
   the reject family is not generally closed under ambient sums.  Their
   internal finite-lattice meet/join therefore need not be the operations in
   (0.1).
3. Adjoining `A_X` and closing under both ambient operations has no general
   finite-state guarantee over an infinite field.  The full submodule lattice
   can be infinite.
4. Weisner cancellation uses the specific Moebius weight vector on every
   element of one finite lattice.  Actual boundary weights are supported on
   reachable states and also carry the outgoing characters (2.1)/(2.3).
   Almost-split factorization supplies no theorem making those weights a
   Weisner vector or identifying the Q trace family anti-isomorphically with
   the S reject family.

The hereditary `A3` mesh already shows points 1-3 concretely.  Its middle term
is `E=x+y=M12+M23`, and `A_X=a(S2)` is the diagonal copy of `S2` in
`soc(E)=S2+S2`.  With only middle-summand selections, the reachable states are

```text
C          empty   {x}   {y}   {x,y}
T_C(E)       0       x     y      E
R_C(E)       E       y     x      0.                          (3.2)
```

The diagonal `A_X` belongs to neither row.  Moreover `x+A_X` and `y+A_X` are
proper new submodules outside the trace row, while `A_X intersect x` and
`A_X intersect y` are zero.  Over an infinite `k`, the semisimple submodule
`soc(E)=S2+S2` already has a projective line of simple submodules, so the full
submodule lattice is infinite.  The four reachable states alone therefore do
not support the ambient relative join/meet required by Weisner.

## 4. Mandatory `A3` tensor recovery

For `1->2<-3`, write

```text
x=M12, y=M23, X=t=M123, Y=b=S2,
a=S1, c=S3.
```

From (3.2), `T_C(E)+A_X=E` only when both `x,y` are selected, while
`R_C(E) intersect A_X=0` as soon as at least one of `x,y` is selected.  Adding
the selected-root outgoing consequences gives the two exact conditional
tensors, with rows indexed by membership of `x` and columns by membership of
`y`:

```text
K_P = [[(1+q)^2+q^3, q(1+q)+q^3],
       [q(1+q)+q^3,   q^3]],

K_V = [[1+q,          q],
       [q,             q(1+q)]].                              (4.1)
```

Here `K_P` is the Q peak fragment on internal `{a,c,X}` and `K_V` is the S
valley fragment on internal `{Y,X}`.  Thus the AR interface recovers exactly
the four-state tensor in `2026-07-11-1523-horn-witness-mobius-transfer.md`,
not merely its scalar profile.

Put

```text
D=K_P-(1+q)K_V
 = [[q^3,q^3],[q^3,-q-2q^2]].                                (4.2)
```

For the one-bit chain `0<1`, use the Moebius change-of-basis matrix

```text
M=[[1,-1],[0,1]].
```

Then

```text
M^t D M = B = diag(q^3, -q(1+q)^2).                           (4.3)
```

So Moebius transformation does not make the local defect vanish.  It exposes
two nonzero channels.  A free arm has ordinary weight vector `f=(1,q)^t` and
Moebius/zeta coordinates

```text
fhat=M^(-1)f=(1+q,q)^t.
```

The sealed contraction vanishes because

```text
fhat^t B fhat
 = q^3(1+q)^2-q(1+q)^2 q^2=0.                                (4.4)
```

This is exactly why the empty-interface identity
`R5=(1+q)P4` in
`2026-07-11-1535-chiral-mesh-refutation-wave.md` works inside the certified
chiral Auslander decomposition.  That note proves the dependency component is
sealed.  Equation (4.4) explains the Boolean-factor migration but does not
extend it past a nonempty interface.

There is already no independent arm-gauge repair.  If
`K_P(i,j)/K_V(i,j)` factored as a left gauge times a right gauge (an overall
scalar is harmless), its `2x2` multiplicative cross-ratio would vanish.  In
fact

```text
K_P00 K_P11 K_V10 K_V01 - K_P10 K_P01 K_V00 K_V11
 = -q^3(q^6+3q^5+7q^4+8q^3+7q^2+4q+1) != 0.                 (4.5)
```

Thus even before attachment there is no product of one-arm changes of basis
that turns one conditional tensor into the other.

## 5. Minimal repair through unary arms and the bowtie

Attach one predecessor `u->x` to an arm.  Conditional on `x=0`, `u` must be
absent; conditional on `x=1`, `u` is optional.  Hence the ordinary boundary
weight vector is multiplied by

```text
A_arm=diag(1,1+q).
```

In Moebius coordinates the exact unary transfer is

```text
U=M^(-1) A_arm M = [[1,q],[0,1+q]].                           (5.1)
```

This is a closed `2x2` transfer for one arm, but the **two diagonal defect
channels are not closed under attachment**.  Attaching independently on the
left and right sends `B` to one of

```text
B,  B U,  U^t B,  U^t B U.                                  (5.2)
```

Vectorize these matrices in entry order `(00,01,10,11)`.  The determinant of
the matrix having the four vectors as columns is

```text
-q^14(2q+1).                                                  (5.3)
```

This is nonzero in `Q(q)`.  Therefore the orbit of the two diagonal channels
under independent legal unary attachments spans the full four-dimensional
matrix space.  No linear two-channel or three-channel compositional quotient
can remember all attachment choices.  Equivalently, the full joint four-state
boundary tensor is minimal among exact linear transfer interfaces.

This is also contextual, not merely a statement about a chosen matrix
encoding.  The two legal terminal vectors

```text
fhat=(1+q,q)^t,
U fhat=(1+q+q^2,q+q^2)^t
```

are linearly independent: the determinant of the matrix with these columns is
`q^2`.  Choosing zero or one further unary attachment independently on the
left and right therefore gives four tensor-product boundary functionals
spanning the dual of the full matrix space.  Every one of the four channels
can be distinguished by an allowed continuation.

For reference, attaching one predecessor on both sides gives

```text
U^t B U =
 [[q^3, q^4],
  [q^4, -q(2q+1)(2q^2+2q+1)]].                               (5.4)
```

The off-diagonal `q^4` is the first new mixed channel.  Contracting (5.4)
against the free vector `fhat=(1+q,q)^t` gives

```text
-q^4(2q^2+3q+2) = -2q^4-3q^5-2q^6.                          (5.5)
```

The extended peak fragment is exactly the seven-object bowtie component.
Thus the stateful transfer survives the bowtie as an exact calculation, but
the proposed two-channel **intertwiner** does not: its vanished sealed
contraction has become the scalar-replacement defect (5.5).  This is the
difference from the analogously extended valley fragment, not an OP failure
for the self-opposite bowtie algebra.

## 6. Passage through the next adjacent mesh

One might hope the next AR mesh projects the four channels back to the two
diagonal ones.  It does not even in the smallest serial `A3` laboratory.  In
the same Moebius basis,

```text
Khat_P=M^t K_P M
 = [[q^3+q^2+2q+1, -(q+1)],
    [-(q+1),          1-q^2]],

Khat_V=M^t K_V M
 = [[q+1, -1],
    [-1,   q^2+1]].                                          (6.1)
```

Their determinants are

```text
det(Khat_P)=-q^2(q+1)(q^2+1),
det(Khat_V)= q(q^2+q+1),                                     (6.2)
```

both nonzero in `Q(q)`.  Serial attachment to another such two-leg mesh acts
on a defect matrix by left and/or right multiplication by these matrices.
Assigning the shared boundary object's weight to one side inserts only the
invertible matrix obtained from `diag(1,q)` by the same basis change.  Thus
the serial action is invertible on the four-dimensional matrix space.  The
full span proved in (5.3) remains full after the second mesh; no universal
two-channel projection is created there.

This is the promised minimal growth obstruction.  A safe AR-mesh calculus
must carry:

1. the actual trace state `T_C(E)` or reject state `R_C(E)` relative to
   `A_X`;
2. the full joint boundary tensor when separate middle-term arms can attach
   outside the mesh; and
3. the outgoing witness characters (2.1)/(2.3) into adjacent meshes.

For an `r`-arm Boolean mesh with independently completable arms, the safe
coverage state is the full Boolean join state; quotienting it requires a
separate contextual indistinguishability proof.  Repeated or non-coordinate
middle summands require the actual finite reachable trace/reject states, not
only an `r`-bit summand mask.

## 7. Verdict and scope

The almost-split sequence supplies a real common local object: the submodule
`A_X` inside the middle term and the relative join/meet predicates (0.1).  It
does not supply the missing equality of weighted boundary-state vectors.

The strongest natural repairs have now been separated precisely:

- scalar sealed-mesh migration is proved only at an empty interface;
- Weisner cancellation lacks a common finite reachable lattice and the
  required Moebius boundary weights;
- independent one-arm gauges are refuted by (4.5);
- the two diagonal Moebius channels grow to the full four-state tensor under
  the bowtie attachments, and invertible adjacent meshes do not shrink them.

No candidate intertwiner survived the mandatory bowtie attachment as an
equality, so the D4/crossing test was not triggered.  Merely carrying the full
state is exact bookkeeping, not an OP proof; asserting that its final boundary
contraction always vanishes would be target-strength.

## Proposed ledger changes

1. Add a `proved/agent` AR-interface lemma: for an almost-split sequence and
   boundary `C` omitting the roots,
   `X in Fac C <=> Tr_C(E)+im(a)=E` and
   `tau X in Sub C <=> Rej_C(E) intersect im(a)=0`, together with the exact
   selected/omitted brackets (2.2)/(2.4).
2. Record the local-intertwiner obstruction: the `A3` Moebius defect has two
   diagonal channels, but independent unary arm attachments generate the
   full `2x2` matrix space, certified by determinant `-q^14(2q+1)`; a second
   adjacent `A3` mesh acts invertibly and cannot compress it.
3. Record the scope of the chiral Boolean migration: its scalar identity is a
   sealed-interface specialization annihilating the defect channels, not a
   compositional AR-mesh theorem.
4. Refine the AR/string frontier: retain actual middle-term trace/reject
   states, the full joint arm tensor when arms attach independently, and the
   outgoing witness characters.  Any smaller state requires a proved
   contextual quotient; final equality of the full-state contraction remains
   open.

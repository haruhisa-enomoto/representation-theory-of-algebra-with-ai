Date: 2026-07-13 08:30 JST
Agent: codex
Type: proof

# Nonadjacent two-branch assembly: separated packets, shared PI walls, remote wall cuts, and endpoint hooks

## 0. Outcome

This note closes the three nonadjacent topologies in the reduced two-branch
classification:

```text
separated packets,
packets coupled only by shared PI wall roots,
remote uniformly ordered serial rails.                    (0.1)
```

The scope throughout is a finite acyclic exact multiplicity-free marked
translation quiver, every nonprojective mesh nonempty, full Q/S coverage,
and exactly two branching meshes.  The remote proof uses the ordinary
singleton-sigma contraction proved in the one-branch assembly; an elementary
A5 argument given below shows that, on the actual-AR locus, no longer remote
interval survives before the first wall.

> **Nonadjacent two-branch theorem.**  If the reduced interaction of the two
> branching meshes is one of `(0.1)`, then the factor-ladder profile is
> invariant under reversal, for arbitrary legal one-sided wall types and
> ordinary singleton boundary decorations.

The mechanism differs in the three cases.

1. Separated packets are a product of the normalized one-branch tensors.
2. A shared PI root is not an independent product variable, but the
   one-branch tensor is affine in PI activation.  Its two affine
   coefficients are separately normalized-symmetric, so the coupled
   nonempty-activation sector also closes.
3. A remote common rail necessarily hits an old projective wall before
   entering the downstream fan and an old injective wall after leaving the
   upstream fan.  The crossing translation term is never read before the
   ladder either hits that wall or dies.  The two one-branch Boolean systems
   therefore factor after the ordinary singleton interval is contracted.

This also resolves the endpoint-wall issue left implicit in the adjacent
packet theorems.  If the outer source of the first fan is nonprojective, the
one-branch boundary implication says that every first-fan arm is projective,
so the branch clauses do not use that endpoint bit.  Moving the wall across
one ordinary two-vertex hook multiplies both profiles by

```text
H=1+t+t^2.                                                (0.2)
```

The dual statement holds at the last endpoint.  Thus the fixed outer-wall
convention in the adjacent theorems loses no full-coverage case.

The note does not re-audit the reciprocal-overlap theorem and therefore does
not, by itself, claim a complete theorem for every exactly-two-branch TQ.

## 1. The coefficientwise content of the one-branch theorem

For one branching mesh, use the notation and closed form of
`2026-07-13-0711-codex-normalized-one-branch-tensor-identity.md`:

```text
L_Q=X K_Q+t R_Q,                                         (1.1)
```

where `X` is the product of the activation factors of the PI arms.  If

```text
q_Q=e+c+p,                 q_S=f+c+i                     (1.2)
```

are the central Q/S wall counts, the proof of `(NT)` establishes the two
identities separately:

```text
K_Q/r^q_Q=K_S/r^q_S,
R_Q/r^q_Q=R_S/r^q_S.                                     (1.3)
```

This is stronger than equality after substituting a particular value of
`X`.  When `e=f=1`, `(1.3)` is equations `(4.2)`--`(4.3)` of the cited
note.  If one endpoint is not an old wall, the boundary implications

```text
e=0 => i=n=0,                   f=0 => p=n=0              (1.4)
```

reduce `(1.3)` to the two separate equalities in its equation `(4.4)`.
When both flags vanish all one-sided counts vanish.  Thus no generic-
coefficient argument is being inferred from a single specialization:
coefficientwise normalized symmetry is part of the proved calculation.

Every ordinary sigma string disjoint from a branching packet contributes
the already paired root factor

```text
A_d=1+t r^d.                                              (1.5)
```

Degree-zero wall roots supply powers of `r`.  The global normalization uses
only `|P|=|I|`.  We use this exact assembly repeatedly below.

## 2. Separated packets

Suppose the two branch packets have no common arm, no common sigma string,
and no common wall variable after singleton intervals are suppressed.  Put

```text
L_(j,Q)=X_j K_(j,Q)+tR_(j,Q),             j=1,2,          (2.1)
```

and define `L_(j,S)` dually.  All remaining positive root factors pair by
sigma and give a common product `M`.  If `h_0` is their number, the complete
polynomials have the form

```text
F_Q=M r^(|P|-q_(1,Q)-q_(2,Q)-h_0)L_(1,Q)L_(2,Q),
F_S=M r^(|I|-q_(1,S)-q_(2,S)-h_0)L_(1,S)L_(2,S).          (2.2)
```

There is no double-counted wall root in `(2.2)`.  Multiply the two instances
of `(1.3)` and use `|P|=|I|`; this gives `F_Q=F_S`.

An inert connection through arrows which no factor ladder reads belongs to
`M`; it does not change the product argument.  This proves the separated
case with arbitrary legal boundary flags, not only the minimally completed
packet.

## 3. Shared projective-injective wall data

Now suppose the packets share a nonempty PI arm set `C_0` but no sigma rail.
The reduced-core proposition proves that every common arm is PI.  Give each
shared root `gamma` its complete one-branch activation weight

```text
w_gamma=t r^(d_gamma),
S=product_(gamma in C_0)(1+w_gamma),                      (3.1)
```

where the ordinary leaves counted by `d_gamma` are already summed.  Let
`E_j` be the product of the exclusive PI-arm activation factors of packet
`j`.

The two branch packets are independent when no shared root is selected.  In
that sector their local contributions are

```text
A_j=E_jK_j+tR_j.                                         (3.2)
```

If at least one shared root is selected, it reaches the old wall in both
fans.  Both packets are then in their PI-active bulk sector; after the shared
root weight is stripped, their contributions are `E_jK_j`.  Therefore the
complete coupled central sum is

```text
A_1A_2+(S-1)E_1E_2K_1K_2

=S E_1E_2K_1K_2
 +t(E_1K_1R_2+E_2K_2R_1)
 +t^2R_1R_2.                                             (3.3)
```

This is the exact correction to an illegal product of two independently
selected copies of the shared roots.  Every term of `(3.3)` is invariant
after dividing packet `j` by `r^q_j`, by `(1.3)`.  If `s=|C_0|`, the two
local normalizations count those wall roots twice while the global wall set
contains them once.  The global outside factor is consequently

```text
r^(|P|-q_(1,Q)-q_(2,Q)+s-h_0)                            (3.4)
```

on Q and the analogous expression on S.  The same `s` occurs on both sides,
and `|P|=|I|`.  Equations `(1.3)`--`(3.4)` prove the shared-wall case.

Notice why the affine form is load-bearing.  A pointwise shared-arm matching
is neither asserted nor needed; the only common states are “none active” and
“at least one active,” and their complete aggregate coefficients are the
separately symmetric `R` and `K` channels.

## 4. Remote serial rails hit opposite old walls

Let branch 1 precede branch 2 along one or more uniformly ordered common
sigma strings.  Write

```text
tau(b_1)=a_1,                 tau(b_2)=a_2.               (4.1)
```

Choose a common rail.  Its arm at branch 1 is noninjective, since the rail
continues after `b_1`.  Thus it belongs to
`pred(b_1)-I`.  If `b_1` were not injective, the dual boundary implication
in `(1.4)` would force `pred(b_1)-I` to be empty.  Hence

```text
b_1 in I.                                                 (4.2)
```

At branch 2 the common rail enters through a nonprojective arm: otherwise
the inverse sigma orbit would stop there and could not contain the first fan
occurrence.  If `a_2` were not projective, the first implication in `(1.4)`
would force `pred(b_2)-P` to be empty.  Therefore

```text
a_2 in P.                                                 (4.3)
```

Equations `(4.2)`--`(4.3)` are consequences of full coverage, not extra
wall hypotheses.  They are the remote Boolean channel identified in
`2026-07-13-0754-codex-remote-serial-flux-correction.md`.

### 4.1 A5 makes the remote interval minimal

On the actual-AR/A5 locus, the part of a common rail between the two walls is
necessarily

```text
x_j -> b_1 -> s_j -> a_2 -> y_j,                         (4.4)
```

with

```text
tau(s_j)=x_j,                 tau(y_j)=s_j.               (4.5)
```

Indeed the singleton mesh ending at `s_j` gives

```text
f(x_j)+f(s_j)=f(b_1),                                   (4.6)
```

so `f(s_j)<f(b_1)`.  If another nonprojective vertex `t`
occurred before the first projective wall, exact sigma incidence would give

```text
tau(t)=b_1,                  pred(t)={s_j},
f(b_1)+f(t)=f(s_j),                                       (4.7)
```

contradicting positivity.  Thus `(4.4)` is the only A5 remote cell.

For an abstract exact TQ without A5, the proved singleton recurrence does
the same job combinatorially: after the first successor layer the translate
cancels, so the remaining interval carries no branch coefficient.  Suppress
it with the ordinary factors `(1.5)`, retaining the remote/adjacent length
flag as required by the 07:54 correction.  Hence it suffices in either scope
to analyze `(4.4)`.

### 4.2 Factorization at the wall

Allocate `s_j` to the first one-branch packet and `y_j` to the second.  The
first packet already treats `s_j` as the immediate successor of its
noninjective arm `x_j`.  In the second packet, `y_j` is a nonprojective arm
with singleton predecessor `a_2` and outside translate `s_j`.

The selection of `s_j` never enters a downstream Q coverage predicate.  For
the ladder starting at `y_j`, either `a_2` is selected and the old
projective wall is reached in the first layer, or the layer is zero and the
ladder fails.  For a ladder starting at `b_2` or an immediate successor of
one of its arms, the positive coefficient reaches `a_2` or becomes zero
before `tau(y_j)=s_j` could be read.  This is exactly the one-branch fan
predicate `(1.6)`--`(1.7)`: it depends on the arm and `a_2` selection bits,
not on the selection bit of the outside translate.

Conversely, every Q ladder in the first packet uses predecessors and cannot
see `y_j`, which lies after the projective cut.  Thus the Q Boolean system is
the product of the two one-branch systems.  Formal reversal gives the same
argument at the injective wall `b_1`, so the S Boolean system is the product
of their reverse one-branch systems.

After the paired ordinary factors are removed, the normalized form is again
`(2.2)`.  The remote rails introduce no common vertex and hence no `+s`
correction as in `(3.4)`.  Multiplying the two normalized identities `(1.3)`
proves `F_Q=F_S`.

This factorization is aggregate.  Conditioning on the selection of the
intermediate projective wall need not give matching Q/S polynomials; the
one-branch correction channel `R` redistributes those conditional states.
What factors is the complete Boolean system after the wall absorption, not
a pointwise boundary bijection.

## 5. Endpoint ghost walls and the factor `H`

The adjacent packet theorems
`2026-07-13-0815-codex-adjacent-two-fan-order-four-identity.md` and
`2026-07-13-0822-codex-adjacent-full-boundary-enumerator-and-h1-theorem.md`
declare the first outer endpoint `a` projective and the last endpoint `z`
injective.  Full coverage removes this apparent restriction.

Suppose first that `a` is nonprojective.  The boundary implication `(1.4)`
says that every arm in the first fan is projective.  The complete first-fan
clauses therefore reach a selected arm directly and do not depend on the
selection bit of `a`.  Formally declaring `a` to be a free old wall would
contribute a factor `r`.

At the first available projective completion, the actual singleton hook is

```text
q -> p -> a,                   tau(a)=q,                  (5.1)
```

with `q,p` old projective wall roots.  The root `q` is free.  The allowed
choices of `(p,a)` are

```text
empty,               {p},               {p,a},           (5.2)
```

of weights `1,t,t^2`; a selected `a` without `p` has no path to the old
wall.  Since the adjacent branch clauses ignore `a`, the hook changes the
local factor from

```text
r                         to                         r(1+t+t^2).
```

Thus moving the projective wall across `(5.1)` multiplies the whole profile
by the common factor

```text
H=1+t+t^2.                                                (5.3)
```

Formal reversal gives the identical three-state calculation at a terminal
injective hook.  Longer ordinary singleton tails decompose into these
degree-one root factors `A_1=H`, possible degree-zero factors `r`, and their
sigma-paired translates exactly as in Section 2 of the 07:11 one-branch
assembly.  Hence the same total factor occurs on Q and S.

In particular, if the A5 pruning theorem
`2026-07-13-0820-codex-a5-adjacent-two-branch-pruning.md` leaves an adjacent
`h=1` or `h=3` core with `a` nonprojective, one may move to the wall-completed
packet, apply the adjacent theorem, and restore the factors `(5.3)`.  The
case `z` noninjective is dual.  This rigorously reconciles the endpoint
conventions of the pruning and packet theorems.

As a control, the fourteen-vertex central-hook extension of the hereditary
`D_4` packet has profile equal to the twelve-vertex `D_4` profile multiplied
by `H`; its coefficient list is

```text
[1,5,14,29,48,67,81,86,81,67,48,29,14,5,1].             (5.4)
```

Equation `(5.4)` is a consequence of the hook calculation, not proof input.

## 6. Campaign consequence and remaining scope

The successful mechanisms now divide the two-branch topologies as follows:

```text
separated:            product of normalized one-fan tensors;
shared PI wall:       coupled affine K/R activation, formula (3.3);
remote serial:        product after opposite-wall absorption;
adjacent serial:      ATF, plus A5 pruning and the h=1 full-boundary theorem;
outer nonwall tails:  common H and ordinary sigma factors.               (6.1)
```

Thus no nonadjacent topology leaves a new transfer state.  The only
nonlinear two-fan transfer is the already solved adjacent one.  Integrating
the reciprocal-overlap theorem, including whatever boundary completion its
exact scope permits, is a separate bookkeeping step before promoting
`(6.1)` to a theorem for every exactly-two-branch AR quiver.

## Proposed ledger changes

None without owner instruction.  If later recorded, the nonadjacent
two-branch theorem and endpoint-hook lemma are `proved/agent`.  General OP
remains open.

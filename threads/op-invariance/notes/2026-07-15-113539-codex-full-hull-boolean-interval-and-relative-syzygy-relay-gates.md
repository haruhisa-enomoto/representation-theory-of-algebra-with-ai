Date: 2026-07-15T11:35:39+09:00
Agent: codex
Type: theory
Campaign: universal-op-algebraically-closed
Strand: active-defect-exchange
Related strands: auslander-coordinates, rewriting-confluence, relative-exact-structures

# Full hull fibers are Boolean layers; genuine relays have two separate categorical gates

## Outcome

The fixed-full-hull relay problem has a clean set-theoretic solution before
hereditary legality and complementary approximations are imposed.

For every realized hull pair

```text
H=(F,S)=(Fac(Inj B union R), Sub(Proj B union tau^-R)),
```

there are canonical coordinate subsets `M_H subset U_H subset Omega` such
that **all** coordinate sets, without a heredity restriction, realizing `H`
are exactly the Boolean interval

```text
[M_H,U_H].                                                   (0.1)
```

Consequently its rank-`k` layer is a Johnson graph and is connected by
one-coordinate swaps.  The interval is obtained by taking the union of the
two extreme-point bases, after pulling the submodule basis back along
`tau^-`, and intersecting the two allowed hull grounds.

This does not prove a genuine plateau relay.  It separates that problem into
two exact categorical gates:

1. the required intermediate Boolean generators must remain hereditary
   coordinate states;
2. a chosen adjacent swap must be realized by a complementary-approximation
   exchange sequence.

The second gate has an exact relative-syzygy test.  For adjacent states

```text
R=T union {Z},       R'=T union {Y},
C_T=add(Proj B union tau^-T),
Q=tau^-Z,            L=tau^-Y,
```

let `Omega_T(Q)` be the kernel of the minimal right `C_T`-approximation of
`Q`.  Once `R,R'` are hereditary and have the same full hull, the swap
`R -> R'` is a genuine one-object hull-plateau pivot if and only if

```text
supp(Omega_T(Q))-ind(C_T)={L}.                               (0.2)
```

Thus the live relay graph is an explicit relative-syzygy subgraph of the
Johnson graph, not the Johnson graph itself.  The mandatory Nakayama and
diamond controls have only singleton hereditary hull classes.  On the two
nontrivial lollipop classes, (0.2) gives exactly the certified relays
`97->49` and `99->51`, joining the strict entry representatives to the strict
exit representatives.

Neither categorical gate is proved universally.  In particular, equal hulls
do not by themselves prove corner-amplitude heredity or the two-complement
syzygy property.  These are the exact new gaps; the OP-equivalent strength of
the eventual all-hull connectivity statement is not a reason to discard this
formulation, because (0.1)--(0.2) expose convex-geometry exchange and relative
syzygy tools absent from the original boundary count.

## 1. Extreme-point generator intervals

Let `(X,cl)` be a finite convex geometry.  For a closed set `C`, write
`ex(C)` for its extreme-point set.  The standard unique-basis property gives

```text
cl(ex(C))=C.                                                 (1.1)
```

The following useful form includes nonminimal generators.

### Lemma 1.1

For every `A subset X`,

```text
cl(A)=C  iff  ex(C) subset A subset C.                        (1.2)
```

### Proof

If `cl(A)=C`, then extensivity gives `A subset C`.  If an extreme point
`x in ex(C)` were absent from `A`, then `A subset C-{x}` and hence

```text
C=cl(A) subset cl(C-{x}),
```

contradicting extremality of `x`.  Thus `ex(C) subset A`.

Conversely, if `ex(C) subset A subset C`, then (1.1) and monotonicity give

```text
C=cl(ex(C)) subset cl(A) subset cl(C)=C.
```

Hence `cl(A)=C`.  QED

The proof uses only the unique extreme-point basis of a finite convex
geometry.  Both quotient closure and submodule closure on `ind B` have this
established property.

## 2. The full-hull Boolean-interval theorem

Fix a representation-finite module category `B` and put

```text
Omega=ind B-Inj B.
```

Use the Auslander--Reiten bijection

```text
tau^-: Omega -> ind B-Proj B,
```

with inverse denoted `tau`.  For a realized quotient hull `F` and submodule
hull `S`, define

```text
M_Q(F)=ex_Q(F)-Inj B,             U_Q(F)=F intersect Omega,
M_S(S)=tau(ex_S(S)-Proj B),       U_S(S)=tau(S-Proj B),

M_H=M_Q(F) union M_S(S),          U_H=U_Q(F) intersect U_S(S).
                                                               (2.1)
```

All differences and intersections are on basic indecomposable isomorphism
classes.  Realizability guarantees `M_H subset U_H`.

### Theorem 2.1 (full-hull interval)

For every coordinate set `R subset Omega`, with no hereditary assumption,

```text
(Fac(Inj B union R), Sub(Proj B union tau^-R))=(F,S)
  iff M_H subset R subset U_H.                                (2.2)
```

### Proof

Apply Lemma 1.1 to quotient closure.  Since the fixed injective wall already
lies in the realized closed set `F`, one has

```text
Fac(Inj B union R)=F
  iff ex_Q(F) subset Inj B union R subset F
  iff M_Q(F) subset R subset U_Q(F).                           (2.3)
```

Apply the same lemma to submodule closure:

```text
Sub(Proj B union tau^-R)=S
  iff ex_S(S) subset Proj B union tau^-R subset S.             (2.4)
```

Remove the fixed projective wall and transport the remaining inclusions
through the bijection `tau^-`.  Equation (2.4) becomes

```text
M_S(S) subset R subset U_S(S).                                (2.5)
```

Intersecting (2.3) and (2.5) gives (2.2).  QED

### Corollary 2.2 (unrestricted Johnson layer)

At coordinate rank `k`, the unrestricted full-hull fiber is

```text
{M_H union T:
 T subset U_H-M_H, |T|=k-|M_H|}.                              (2.6)
```

Its one-coordinate-swap graph is the Johnson graph on the optional ground
`U_H-M_H`, hence is connected whenever the fiber is nonempty.

This is the strongest conclusion available from convex geometry alone.  The
hereditary fixed-hull class used in the long-pivot construction is the
induced subset

```text
B_H(k)={R in (2.6): E_R is hereditary}.                       (2.7)
```

There is presently no proof that (2.7) is the whole Johnson layer or even
connected.  Corner heredity is the amplitude condition

```text
pd_(e_R Gamma e_R)(e_R Gamma)<=1,
```

and Theorem 2.1 does not make this condition hull-invariant.

## 3. Relative-syzygy realization of an adjacent swap

Let `R,R' in B_H(k)` be adjacent in the unrestricted Johnson layer, and write

```text
R=T union {Z},       R'=T union {Y},       Z distinct from Y.  (3.1)
```

Set

```text
C_T=add(Proj B union tau^-T),
Q=tau^-Z,            L=tau^-Y.                               (3.2)
```

Because `C_T` contains an ambient projective generator, the minimal right
`C_T`-approximation

```text
f_Q:C_Q -> Q                                               (3.3)
```

is epic.  Put `Omega_T(Q)=ker f_Q`.

### Proposition 3.1 (adjacent plateau criterion)

Under (3.1)--(3.2), assume `R` and `R'` are hereditary and have the same full
hull.  Then the corrected one-object complementary-approximation construction
gives a genuine plateau edge `R -> R'` exactly when

```text
supp(Omega_T(Q))-ind(C_T)={L}.                                (3.4)
```

Multiplicities of `L` in the kernel do not matter; (3.4) is a statement about
basic support.

### Proof

The complementary wall obtained by deleting `tau^-Z=Q` from `P_R` is exactly
`C_T`.  By definition, a one-object approximation-kernel pivot exists when
the kernel of (3.3) has precisely one new nonprojective basic support `L'`,
and the inserted coordinate is `tau L'`.  Since the proposed target differs
from `R` only by inserting `Y`, it equals `R'` precisely when `L'=tau^-Y=L`.
This is (3.4).

All remaining legality conditions are automatic under the hypotheses.  The
target is hereditary by assumption and has the same rank.  Since its quotient
hull is `F` and `Z in R subset F`, one has

```text
Z in Fac(Inj B union R'),
```

so the hull-admissibility condition holds.  Equality of both full hull
coordinates says that the resulting legal move is a plateau.  Conversely,
every genuine one-object plateau from `R` to `R'` has (3.4) by the defining
kernel-support calculation.  QED

### The exact relay graph

Define `Sigma_H(k)` on the hereditary states (2.7).  Join adjacent Johnson
states `R,R'` weakly when (3.4) holds in at least one orientation.  Proposition
3.1 identifies `Sigma_H(k)` with the weak graph generated by all genuine
one-object hull-plateau pivots inside this full-hull class.

Therefore a strict entry representative can relay to a strict exit
representative exactly when they lie in the same component of
`Sigma_H(k)`.  Two independent sufficient gates are now visible:

```text
Gate A: choose a Johnson swap path whose vertices all remain hereditary;
Gate B: on every chosen adjacency, (3.4) holds in at least one orientation.
                                                               (3.5)
```

It is enough to verify (3.5) on a connecting spanning subgraph; neither every
intermediate generator nor every possible swap has to be legal.  A classical
almost-complete-tilting-style two-complement theorem would prove Gate B, but
no such theorem has been established for these relative walls.  Minimal
approximation universality constructs `Omega_T(Q)`; it does not force its
support to be the other complement.

## 4. Mandatory controls

The existing exact `GF(2)` artifacts give the following precise checks.

### Asymmetric Nakayama and commutative diamond

The Nakayama control has `11` hereditary states and `11` fixed-rank full hull
classes.  The diamond has `70` hereditary states and `70` classes.  Hence all
their hereditary hull classes are singleton and both categorical relay gates
are vacuous.  Their previously certified strict quotients remain complete and
locally (co)confluent on boundary-relevant components.

### Lollipop

For

```text
k(0 -a-> 1, x:1->1)/(ax,x^3)
```

the only nontrivial hereditary full-hull classes are

```text
{49,97},       {51,99}.                                      (4.1)
```

They differ by the same coordinate swap, deleting `Z=6` and inserting `Y=4`.
For the common complementary wall, the exact minimal approximation has

```text
Q=tau^-6=5,
C_Q=1 direct-sum 3 direct-sum 4,
Omega_T(Q)=1 direct-sum 6.                                   (4.2)
```

The summand `1` is already in the common wall and `6=tau^-4` is the unique
new basic support.  Thus (3.4) holds and gives exactly

```text
97 -> 49,       99 -> 51.                                    (4.3)
```

These are not decorative edges: the strict entry and exit representatives
are different,

```text
112 -> 97 --plateau--> 49 -> 81,
114 -> 99 --plateau--> 51 -> 83.                              (4.4)
```

Hence the lollipop verifies both categorical gates on the first necessary
relay classes and illustrates why the relative syzygy, rather than an
arbitrary choice of a hull representative, is the correct construction.

The supporting permanent calculations remain

```text
experiments/op-invariance/long_approximation_pivot_audit.py
experiments/op-invariance/long_pivot_full_hull_quotient_audit.py
data/op-invariance/long_approximation_pivot_audit.json
data/op-invariance/long_pivot_full_hull_quotient_audit.json.
```

No new permanent computation is required for Theorem 2.1 or Proposition 3.1.

## 5. Abandoned discriminator and exact status

A scratch-only probe replaced the lollipop relation `ax=0` by `ax^2=0`, while
retaining `x^3=0`, to look for failure of Gate A on a deeper natural hull
layer.  The resulting exact algebra has `14` indecomposables over `GF(2)` and
many nontrivial unrestricted hull fibers.  The all-state heredity-kernel batch
did not complete within the capped run, and a smaller follow-up batch was
stopped at the coordinator's synchronization boundary.  It produced no
certified hereditary fiber, disconnected relay, or counterexample.  No result
from that probe is used here, and no permanent artifact is retained.

What is proved at general scope is:

1. the full-hull Boolean-interval theorem and unrestricted Johnson
   connectivity;
2. the exact relative-syzygy criterion (3.4) for an adjacent hereditary
   equal-hull swap;
3. the reduction of genuine entry-to-exit relay to Gates A and B on an
   explicit graph `Sigma_H(k)`.

What remains open is:

1. hereditary connectivity inside every boundary-relevant Boolean layer;
2. a two-complement/exchange theorem forcing enough relative syzygies to
   realize a connecting subgraph;
3. existential strict-quotient completeness and (co)confluence after the
   relay step;
4. fixed-algebra boundary alignment, weak OP, and graded OP.

The last package is still OP-strength when required in every hull.  The
rephrasing remains active because it isolates two categorical statements with
independent tools and an exact constructive test rather than treating full
hull contraction as formal representative transport.

## Proposed ledger changes

- Add the full-hull Boolean-interval theorem at `proved/agent`: after pulling
  the submodule extremes and allowed ground back along `tau^-`, all
  unrestricted generators of a realized hull pair form `[M_H,U_H]`, and every
  fixed-rank layer is a connected Johnson graph.
- Refine O8's genuine relay gap into two separate categorical gates:
  hereditary connectivity inside that Johnson layer and relative-syzygy
  realization of enough adjacent swaps.
- Record Proposition 3.1 at `proved/agent`: for adjacent hereditary equal-hull
  states, a directed one-object plateau exists exactly when the minimal
  complementary approximation kernel has the other complement as its unique
  new basic support.
- Keep the existing three-control status: Nakayama and diamond are vacuous
  singleton fibers; the lollipop's two necessary relays satisfy the syzygy
  criterion and connect their strict entry and exit representatives.
- Keep universal hull relay, strict-quotient completeness/(co)confluence,
  fixed-algebra alignment, weak OP, and graded OP open.  Do not record the
  abandoned deeper-lollipop scratch probe as evidence.

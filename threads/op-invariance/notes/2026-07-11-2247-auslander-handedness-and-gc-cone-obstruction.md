Date: 2026-07-11 22:47 JST
Agent: codex
Type: correction

# Auslander handedness correction and the exact g/c-cone obstruction

## Outcome

There are two separate conclusions.

First, several recent coordinate-ideal notes reversed left and right after
putting

```text
Gamma = End_A(G)^op.
```

With this convention, quotient-closed subcategories correspond to
**left-projective** coordinate ideals and submodule-closed subcategories to
**right-projective** coordinate ideals.  Hereditary A2 gives a complete hand
certificate, including a quotient-only and a submodule-only state.  This
swaps the Q2/S2 labels in the grade-defect package and the right/left labels
in several later obstruction notes.  The numerical Q/S computations remain
valid when they were performed natively from Fac and Sub closure.

Second, the coordinate pair

```text
T_C = (Gamma/Gamma e_C Gamma, e_C Gamma)
```

is a support-tau-tilting pair for **every coordinate subset** `C`; quotient
closure is not needed.  Its g-matrix has an exact block form and is an
involution.  Its inverse transpose adds only the minimal-generator matrix of
the full trace ideal.  Consequently the open g-cone remembers precisely the
original sign pattern `C`, while the c-matrix has unit positive columns off
`C` and full-trace negative columns on `C`.

This does not produce a native S-state.  On A2, for every positive choice of
cone weights, both the positive and negative coordinate supports of the
inverse-transpose vector either fail S-closure or collide after taking native
S-closure.  The positive/negative g-cone labels reduce to `C` and its
complement; their individual native closures collapse already in A2, and
even the ordered pair collapses on the A3 fork, D4, and the `x^3` lollipop.
The standard Bongartz and co-Bongartz completions of the distinguished
module/projective halves return the source pair, an extremal pair, or a
noncoordinate full-support module.  Thus none supplies the missing injection
to `L_S(A)`.

No weak-OP theorem or counterexample is claimed.

## 1. The two projective equivalences and the correct sides

Let `A` be a finite-dimensional algebra, use right A-modules, let `G` be a
basic additive generator, and put

```text
E = End_A(G),                 Gamma = E^op.
```

For indecomposable summands `X,Y` of `G`, the corner convention is

```text
e_X Gamma e_Y = e_Y E e_X isomorphic to Hom_A(X,Y).       (1.1)
```

There are two different projective equivalences; suppressing the variance is
what caused the reversal:

```text
Hom_A(G,-)  : add G       -> Gamma-proj,     X |-> Gamma e_X,
Hom_A(-,G)  : (add G)^op  -> proj-Gamma,     X |-> e_X Gamma.       (1.2)
```

Let `C subset ind A`, `e=e_C`, and `I_C=Gamma e Gamma`.  The left component

```text
I_C e_Y subset Gamma e_Y isomorphic to Hom_A(G,Y)
```

is the subspace of maps `G->Y` which factor through `add C`.  It is the Hom
image of the trace of `C` in `Y`.  Thus the standard trace/rejective
criterion, transported through the first equivalence in (1.2), gives

```text
C in L_Q(A)  <=>  _Gamma I_C is projective.                 (Q-side)
```

Dually, the components `e_X I_C` record maps `X->G` factoring through `C`,
and the second equivalence gives

```text
C in L_S(A)  <=>  (I_C)_Gamma is projective.                 (S-side)    (1.3)
```

Equivalently, for `B_C=Gamma/I_C`,

```text
C in L_Q(A)  <=>  pd(_Gamma B_C) <= 1,
C in L_S(A)  <=>  pd((B_C)_Gamma) <= 1.                       (1.4)
```

If Ext is written only for right modules, the Q test in (1.4) is an
`Ext^2` test over `Gamma^op`, while the S test is over `Gamma`:

```text
C in L_Q(A) <=> Ext^2_(Gamma^op)(B_C,Gamma)=0,
C in L_S(A) <=> Ext^2_Gamma(B_C,Gamma)=0.                     (1.5)
```

The usual global-dimension-at-most-two argument justifies the last
equivalences.  Formula (1.5) states only the handedness; module structures on
both arguments are the corresponding regular left/right structures.

## 2. A2 hand certificate on both sides

Let `A=k(1->2)` and write

```text
a=S1,        b=S2,        x=(k -> k),
```

so `x` has quotient `a` and submodule `b`.  The nonidentity irreducible maps
are

```text
b -> x -> a
```

and their composite is zero.  By (1.1),

```text
Gamma = k(b -> x -> a)/(the length-two path).                  (2.1)
```

Let `P_y=e_y Gamma`, `Q_y=Gamma e_y`, and let `L_y` be the left simple at
`y`.  The right and left projectives have bases

```text
P_b={e_b,b->x},       P_x={e_x,x->a},       P_a={e_a},
Q_b={e_b},            Q_x={e_x,b->x},       Q_a={e_a,x->a}.
```

Three ideals settle the side without inference from a single state.

### The bi-closed state `{b}`

The ideal is spanned by `e_b` and `b->x`.  Hence

```text
I_{b} isomorphic to P_b                  as a right module,
I_{b} isomorphic to Q_b direct-sum Q_b   as a left module.
```

It is projective on both sides, in agreement with `{b}` being both quotient-
and submodule-closed.

### The Q-only state `{a,x}`

This ideal is spanned by `e_a,e_x,b->x,x->a`.  On the left and right,

```text
_Gamma I_{a,x} isomorphic to Q_x direct-sum Q_a,
(I_{a,x})_Gamma isomorphic to P_x direct-sum P_a direct-sum S_x.
```

Here the final `S_x` is the right simple spanned by `b->x`, and is not
projective.  Thus the ideal is left-projective but not right-projective,
exactly as required: `{a,x}` contains the quotient `a` of `x`, but omits the
submodule `b`.

### The S-only state `{b,x}`

This ideal is spanned by `e_b,e_x,b->x,x->a`.  Now

```text
(I_{b,x})_Gamma isomorphic to P_b direct-sum P_x,
_Gamma I_{b,x} isomorphic to Q_b direct-sum Q_x direct-sum L_x.
```

The left simple `L_x` spanned by `x->a` is nonprojective.  Thus the ideal is
right-projective but not left-projective, exactly as required: `{b,x}`
contains the submodule `b` of `x`, but omits its quotient `a`.

This simultaneously verifies both arrows in (1.3), not merely one failed
kernel.

## 3. Exact effect on the recent coordinate packages

The following are corrections of labels or hypotheses, not retractions of
the symmetric obstruction mechanisms.

1. In `2026-07-11-1533-grade-defect-a2-obstruction.md`, (1), (2), (Q2), and
   (S2) have Q and S reversed.  The algebra displayed there as
   `1->3->2`, with `1=a,2=b,3=x`, is `Gamma^op`, not `Gamma`; the actual
   `Gamma` is `2->3->1`.  Interpreting its displayed algebra as `Gamma^op`
   salvages the A2 double-Ext calculation exactly: it is the left-Gamma,
   hence Q-side, defect.  The collapse of the two differently weighted
   coordinates remains valid.
2. In `2026-07-11-2203-transpose-coordinate-shadow-obstruction.md`, (1.1)
   has the wrong side, and `0->I_C->Gamma->B_C` need not be a projective
   right presentation for a Q-state.  The support-tau-tilting conclusion is
   nevertheless valid, for the stronger side-free reason proved in Section
   4 below.  The corrections in the 2216/2219/2220/2224 notes did not address
   this separate issue.
3. In `2026-07-11-1617-projective-trace-flag-obstruction.md`, the Q/S counts
   are arithmetically native and remain valid, but the words left and right
   are swapped.  In particular the D4 Q count `110880` belongs to the
   left-projective coordinate ideals, while the S count `103464` belongs to
   the right-projective ideals.  Their inequality, hence the no-poset-duality
   conclusion, is unchanged.
4. In `2026-07-11-1940-gaussian-coordinate-pivots-frozen.md`, Theorem 1 is a
   correct one-sided ring theorem.  Its Q application must use the left-hand
   analogue of the coordinate complex; after dualizing, the target is the
   right-projective/S side.  The frozen pivot support `D(C)=C`, the A2 wall,
   and the bi-closed success locus remain unchanged.
5. The projectivity dictionary in
   `2026-07-11-1518-faithful-duality-boundary-obstruction.md` is similarly
   reversed.  Its trace-rigidity lemma is side-symmetric: as written for a
   right-projective ideal it starts on the S side; applying the opposite
   version starts on Q.  The obstruction to moving the coordinate trace by
   plain Hom duality remains valid.
6. In `2026-07-11-1515-coordinate-serre-obstruction.md`, the Cartan columns
   `Hom_A(G,M_j)` are left-Gamma projectives.  Thus its Q-side calculation is
   naturally a left-Gamma (equivalently right-`Gamma^op`) calculation; the
   prose identifying it with right-projective coordinate quotients must be
   switched.  The displayed coordinate-subspace failures themselves are not
   changed by this relabelling.

The experiment behind
`2026-07-11-2152-ringel-eta-and-coordinate-transpose-obstructions.md`
already selected Q states by the left-projective test internally; its Q/S
tables are therefore numerically aligned with (1.3), despite the surrounding
campaign shorthand.

## 4. Every coordinate quotient gives a support-tau-tilting pair

The following fact is purely ring-theoretic and requires no one-sided
projectivity.

### Proposition 4.1

Let `R` be a basic finite-dimensional algebra, `e` a sum of primitive
idempotents, `I=ReR`, and `B=R/I`.  Then

```text
(B,eR)
```

is a basic support-tau-tilting pair in `mod R`.

### Proof

First,

```text
Fac B = {N in mod R : NI=0}.                                  (4.1)
```

If `NI=0`, every right-linear map `f:I->N` is zero.  Indeed `I^2=I`, so an
element `z in I` is a sum of products `x_r y_r` with `x_r,y_r in I`, and

```text
f(z)=sum f(x_r)y_r=0.
```

Apply `Hom_R(-,N)` to the short exact sequence

```text
0 -> I -> R -> B -> 0.
```

Since `Hom_R(I,N)=0=Ext^1_R(R,N)`, one gets

```text
Ext^1_R(B,N)=0 for every N in Fac B.                            (4.2)
```

The Auslander-Smaloe criterion gives tau-rigidity of `B`.  Also
`Hom_R(eR,B)=Be=0`.  The regular `B`-module has one indecomposable summand at
every primitive vertex not in `e`, while `eR` supplies the remaining
projectives.  Thus the pair is basic with the full number of summands.  QED.

For the campaign convention `R=Gamma`, this proves the asserted pair for all
`2^n` coordinate subsets.  Membership in `L_Q` is the additional **left**
projectivity condition in (1.3); membership in `L_S` is the additional
**right** projectivity condition.  The existence of the pair itself detects
neither condition.

## 5. Exact g- and c-matrices

Label the columns of the pair in Proposition 4.1 by the primitive vertices.
For `j notin C`, put `B_j=e_jB`.  Its minimal projective presentation begins

```text
P_1^j -> e_jR -> B_j -> 0,                                  (5.1)
```

where `P_1^j` is the projective cover of `e_jI`.  Since

```text
e_jI=e_jReR,
```

this kernel is generated as a right module by `eR`; therefore

```text
P_1^j is in add(eR).
```

Write

```text
P_1^j = direct-sum_(c in C) (e_cR)^(m_cj).                    (5.2)
```

The integer matrix `M_C=(m_cj)` is the relative-top/minimal-generator matrix
of the **full trace ideal**.  It is not merely an AR-arrow or one-step
boundary matrix: all Hom spaces, compositions, relations, and factorizations
through `C` enter the projective cover of `e_jI`.  If `I_R` is projective,
then (5.2) is the actual projective decomposition of `e_jI`; otherwise it is
only its first projective cover and higher syzygies are discarded by the
g-vector.

Order rows and columns first by `U=ind A-C` and then by `C`.  The module
columns of (5.1) and the shifted-projective columns of the pair give

```text
G_C = [ I_U    0  ]
      [ -M_C  -I_C].                                           (5.3)
```

In particular,

```text
G_C^2=I,             C_C=G_C^(-t)=G_C^t
                    = [ I_U   -M_C^t ]
                      [  0      -I_C ].                         (5.4)
```

Thus the positive c-columns are exactly the coordinate units `e_j` for
`j notin C`, while the c-column labelled by `c in C` is

```text
-e_c - sum_(j notin C) m_cj e_j.                               (5.5)
```

This formula is valid for every coordinate subset.  In particular the
right-hand g/c matrix in the 2203 construction cannot by its existence or
block sign pattern recognize Q-closure.  Under `Gamma=End_A(G)^op`, a Q-side
pd-one construction must instead be made for left Gamma-modules (equivalently
right `Gamma^op`-modules).  Formulae (5.3)--(5.5) remain valid after that side
switch, with the corresponding left trace pieces.

## 6. The g-cone and inverse-transpose sign maps fail

Let `u>0` and `v>0` be arbitrary positive coordinate vectors on `U` and `C`.
Equations (5.3)--(5.4) give

```text
G_C (u,v)       = (u, -M_C u-v),
C_C (u,v)       = (u-M_C^t v, -v).                             (6.1)
```

Therefore every interior point of the g-cone has positive support exactly
`U` and negative support exactly `C`.  Passing to a native S-state gives only

```text
cl_S(ind A-C),              cl_S(C).                            (6.2)
```

The first individual map fails already on A2: for the Q-state `C={b}`, its
positive label is `{a,x}`, which is not S-closed because `b` is a submodule
of `x`; its S-closure is all of `ind A`, the same output as `C=empty`.
The second individual map fails on `C={a,x}`: its S-closure is all of
`ind A`, the same output as the full state.

The inverse-transpose vector in (6.1) has a little more information, but not
enough.  The same A2 algebra gives a weight-independent obstruction.

- For `C={b}`, the trace-generator matrix on the right is zero, so the
  positive (and nonnegative) support of `C_C(u,v)` is `{a,x}`.  It is not
  S-closed, and its native S-closure is the same full state obtained from
  `C=empty`.
- For `C={a,x}`, the sole surviving vertex is `b`, and the projective cover
  of `e_bI_C` contains `e_xR` once.  Hence the `b` coordinate is `u_b-v_x`,
  while the `a,x` coordinates are strictly negative.  If `u_b>=v_x`, the
  strict negative support is `{a,x}`, which is not S-closed; if `u_b<v_x`,
  it is all of `ind A`.  In either case its native S-closure is the full
  state, colliding with `C=ind A`.  The nonpositive convention has the same
  conclusion when equality occurs.

Thus, for **every** positive weighting, none of the four standard strict or
weak positive/negative support projections of `G_C^{-t}` gives an injective
map to `L_S(A)`.  Combining the positive and negative native closures by
join also collapses the empty and full inputs to the full state; combining
them by meet collapses those two inputs to the empty state.  Retaining the
ordered pair is not a map to one S-state.

The supports of the individual c-columns do not repair this.  For `C={a}`,
the negative column (5.5) has support `{a,x}`, which is not S-closed and
closes to the full state, again colliding with the full input.  The positive
columns merely recover the complement labels.

### Mandatory controls for both sign labels

The exact verifier

```text
experiments/op-invariance/gc_coordinate_half_probe.py
```

uses the native arbitrary-direct-sum Fac closure and independent joint-kernel
Sub closure over `GF(2)`.  It tests the two shadows in (6.2) and, as a richer
diagnostic only, their ordered pair:

| case | #L_Q | `cl_S(C)` image/max fiber | `cl_S(C^c)` image/max fiber | ordered pair |
|---|---:|---:|---:|---:|
| A2 | 6 | 5/2 | 4/2 | 6/1 |
| A3 fork | 24 | 13/8 | 9/6 | 17/2 |
| D4 center source | 192 | 35/104 | 25/32 | 51/32 |
| `x^3` lollipop | 20 | 11/6 | 8/10 | 16/4 |

The ordered pair is an A2 false positive and already loses states on the
first branching control, as well as D4 and the nonhereditary lollipop.  Exact
rows and collision masks are in
`data/op-invariance/gc_coordinate_half_probe.json`, with the compact report
in `results/op-invariance/gc_coordinate_half_probe.md`.

## 7. Bongartz and co-Bongartz endpoints add no coordinate transport

There are only a few completion operations intrinsic to the distinguished
halves of `T_C`.

1. The full pair `T_C` is already support-tau-tilting, so either completion
   of the full pair is itself.
2. For the projective face `(0,eR)`, the Bongartz completion has torsion
   class

   ```text
   (eR)^perp = {N:Ne=0} = Fac B,
   ```

   and is exactly `T_C`.  Its co-Bongartz completion has zero torsion class
   and is the bottom pair `(0,R)`, independent of `C`.
3. For the module face `(B,0)`, the co-Bongartz completion is again `T_C`.
   Its Bongartz completion has zero projective-pair component, hence is a
   tau-tilting module of full vertex support.  It is generally noncoordinate;
   retaining only its coordinate support gives the same full set for every
   `C`.

After applying the AIR dagger, the analogous completions either retain the
full noncoordinate transpose or reduce to the projective support/Hom-
orthogonal shadows already isolated in the corrected 2203 package.  A
different result requires choosing a proper face from the nonprojective
transpose in a state-dependent way and then proving independently that its
completion is a coordinate S-state.  Standard Bongartz/co-Bongartz theory
does not choose such a face.

## 8. Route verdict

The corrected support-tau-tilting embedding is real but too broad: it embeds
the entire Boolean coordinate cube, not specifically `L_Q`.  Its g-matrix
records the first projective covers of the trace pieces; Q or S closure is
the additional assertion that the appropriate one-sided trace ideal itself
is projective.  On the side where the ideal is not known projective, higher
syzygy information is precisely what the g-vector omits.

The exact inverse transpose recovers the full relative-top matrix `M_C`, so
it is not vacuous.  But its canonical ways of producing one coordinate set—
orthant labels, positive/negative weighted supports, individual-column
support unions, and lattice join/meet—fail at A2 before any larger
representation theory enters.  Standard completions do not force the AIR
output back into the coordinate locus.

A surviving g/c route would need a new nonlinear operation which uses the
full trace-generator matrix together with the one-sided pd-one condition,
outputs one S-closed set, and has an independent injectivity theorem.
Merely choosing a state-dependent face or closure so that this occurs is the
weak-OP inequality itself, not a supplied silting mechanism.

## Proposed ledger changes

- Correct the coordinate-ideal handedness under
  `Gamma=End_A(G)^op`: Q is left-projective/left-pd-one and S is
  right-projective/right-pd-one.  Swap the Q2/S2 labels, projective-flag side
  labels, and Gaussian application side in the notes listed in Section 3;
  retain their symmetric obstruction conclusions at their actual scope.
- Add Proposition 4.1 as `proved/agent`: every idempotent coordinate quotient
  gives a support-tau-tilting pair; quotient closure is an additional
  one-sided projectivity condition, not a hypothesis for the pair.
- Add the universal block formula (5.3)--(5.5) as `proved/agent`, explicitly
  identifying `M_C` as the minimal-generator matrix of the full trace ideal,
  not merely an AR boundary.
- Record the A2 hand obstruction to every positive-weight g/c sign-support
  projection, and the exact four-case coordinate-half certificate, as a
  blocked standard cone/completion route rather than weak-OP progress.

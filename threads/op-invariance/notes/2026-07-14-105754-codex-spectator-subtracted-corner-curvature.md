Date: 2026-07-14T10:57:54+09:00
Agent: codex
Type: theory
Campaign: universal corank five
Strand: boundary-moment current
Related strands: occurrence-current conservation; factor-tau ladder death geometry

# The spectator-subtracted corner curvature for corank five

## 1. Outcome

The four reduced boundary-diagonal terms can be eliminated completely in
favor of six local Hasse-corner moments.  Let `D` be a good deleted set,
let `a(D)` be its number of available one-point extensions, and let `b(D)`
be its number of unavailable extensions.  Put

```text
X[e,k]=sum_(D good, |D|=e) a(D) binom(b(D),k).          (1.1)
```

Thus `X[e,k]` counts a good `e`-base, a marked available extension, and an
unordered `k`-set of unavailable distinguished ladder starts.  Define

```text
kappa_5
 =X[4,0]+(1/2)X[3,1]+(1/3)X[2,2]+(1/4)X[1,3]
  -(n-4)/12 (X[1,2]+X[2,1]).                           (1.2)
```

**Corner-curvature theorem.**  For the Q and S antimatroids of a basic
representation-finite algebra over an algebraically closed field,

```text
[q^(n-5)]R_Q-[q^(n-5)]R_S
 =kappa_5(Q)-kappa_5(S).                               (1.3)
```

The first four terms of (1.2) are five-support corners.  The last two are
four-support corners multiplied by the number `n-4` of possible fifth
spectators; they subtract the lift already forced by the proved lower
diagonals.  Formula (1.3) is the requested local weighted edge/corner normal
form.

It is not a proof of corank five.  Equality `kappa_5(Q)=kappa_5(S)` is
equivalent to the target after the known lower coefficients are imported.
The useful content is the exact local state (1.1), its canonical split into
death-persistence and genuine repair, and the identification of the smallest
remaining AR-occurrence gates.

## 2. Algebraic elimination

Work first in an arbitrary finite antimatroid `G` on `n` elements.  Retain
the notation

```text
U(D)={y notin D : D+y notin G},
b(D)=|U(D)|,
B[e,k]=sum_(D in G_e)binom(b(D),k).                     (2.1)
```

The available degree is

```text
a(D)=n-|D|-b(D).                                       (2.2)
```

Using `b binom(b,k)=k binom(b,k)+(k+1)binom(b,k+1)` in
(1.1) gives

```text
X[e,k]
 =(n-e-k)B[e,k]-(k+1)B[e,k+1].                        (2.3)
```

Equivalently,

```text
(k+1)B[e,k+1]=(n-e-k)B[e,k]-X[e,k].                   (2.4)
```

This is the Hasse recurrence of
`2026-07-14-103952-codex-canonical-basis-fibers-and-activation-current.md`
after its incoming and activation terms are recombined.

Let `Delta` mean Q minus S and abbreviate

```text
x[e,k]=Delta X[e,k].                                   (2.5)
```

The empty-basis moments cancel because
`b_Q(empty)=n-|P|=n-|I|=b_S(empty)`.  Also
`Delta B[e,0]=0` for `0<=e<=4` by the proved universal coranks.  The lower
diagonal identities, successively inserted into (2.4), give

```text
x[1,0]=0,
x[2,0]=-(1/2)x[1,1],
x[3,0]=(n-3)/12 x[1,1]-(1/3)x[1,2]-(1/2)x[2,1].       (2.6)
```

For transparency, before using (2.6) the fifth-coefficient defect is

```text
Delta g_5
 =x[4,0]
  +(n-4)/2 x[3,0]+(1/2)x[3,1]
  +(n-3)(n-4)/6 x[2,0]+(n-4)/6 x[2,1]+(1/3)x[2,2]
  +(n-2)(n-3)(n-4)/24 x[1,0]
  +(n-3)(n-4)/24 x[1,1]
  +(n-4)/12 x[1,2]+(1/4)x[1,3].                       (2.7)
```

Substitution of (2.6) cancels `x[1,0],x[1,1],x[2,0],x[3,0]` and leaves

```text
Delta g_5
 =x[4,0]+(1/2)x[3,1]+(1/3)x[2,2]+(1/4)x[1,3]
  -(n-4)/12 (x[1,2]+x[2,1]),                          (2.8)
```

which is (1.3).

The derivation uses cardinality five only in selecting the displayed
diagonal and in stopping after the spectator correction.  The corner
definition and recurrence (2.3)--(2.4) are support-uniform.

## 3. Persistence versus activation

For a feasible edge `D -> D+x`, let

```text
C_D(x)=U(D)-U(D+x)                                    (3.1)
```

be its activation hyperedge.  Availability monotonicity gives
`U(D+x) subset U(D)`.  Define

```text
I[e+1,k]
 =sum_(D->D+x, |D|=e) binom(b(D+x),k),

J[e,k]
 =sum_(D->D+x, |D|=e)
    (binom(b(D),k)-binom(b(D+x),k)).                   (3.2)
```

Then

```text
X[e,k]=I[e+1,k]+J[e,k].                                (3.3)
```

This has an exact corner interpretation.

- `I[e+1,k]` counts `(D,x,T)` with `T subset U(D+x)`: all selected dying
  starts remain dying after the available extension.  This is the
  **death-persistence** sector.  It is not merely a geometric spectator
  sector: the new vertex can destroy a visible hook while its ladder death
  persists as a middle-feeder corridor.
- `J[e,k]` counts `(D,x,T)` with `T subset U(D)` and
  `T cap C_D(x)` nonempty: at least one selected ladder death is genuinely
  repaired.  Vandermonde gives the local collision charges

```text
J edge, k=1: c,
J edge, k=2: b_after c+binom(c,2),
J edge, k=3: binom(b_after,2)c+b_after binom(c,2)+binom(c,3). (3.4)
```

Correspondingly, write

```text
kappa_5=kappa_5^pers+kappa_5^act,                      (3.5)
```

where

```text
kappa_5^pers
 =I[5,0]+(1/2)I[4,1]+(1/3)I[3,2]+(1/4)I[2,3]
  -(n-4)/12(I[2,2]+I[3,1]),

kappa_5^act
 =(1/2)J[3,1]+(1/3)J[2,2]+(1/4)J[1,3]
  -(n-4)/12(J[1,2]+J[2,1]).                           (3.6)
```

The split is canonical, but neither summand is reversal-invariant.  Demanding
separate equality would discard the exact persistence/repair compensation
which already occurs in hereditary type `D4`.

## 4. Bridge to the hook cube

Let `R_5` and `K_5` be the rooted and killed-rooted five-set counts.  The
support-uniform rooted/corooted theorem gives `Delta R_5=0`, while

```text
g_5=R_5-K_5.                                           (4.1)
```

The concurrent actual-AR hook-overlap proof in
`2026-07-14-104641-codex-five-hook-overlap-and-second-current-gate.md`
and
`2026-07-14-104651-codex-degree-two-occurrence-cube-and-fixed-strip-residue.md`
gives

```text
K_5=W_1-W_2+W_3+H_0,                                  (4.2)
```

where the `W_j` are hook-occurrence inclusion-exclusion and `H_0` counts
hookless killed rooted five-sets.  Combining (1.3), (4.1), and (4.2) yields
the exact bridge

```text
Delta(kappa_5+W_1-W_2+W_3+H_0)=0.                     (4.3)
```

This bridge explains how the two state spaces meet.

- The face-edge-corner signs `W_1-W_2+W_3` are the visible-hook part of the
  occurrence cube.
- Death-persistence corners contain hook-preserving extensions, but also
  hook-to-corridor conversions and lifted `T/F` persistence.  They therefore
  cannot be identified termwise with `W_1`.
- Activation corners are genuine endpoint/middle repair contacts.  Pair and
  triple activation terms in (3.4) carry the same collision provenance which
  the cube records as `W_2,W_3`.
- The primitive suspended hook `H_sus` is already in the visible-hook face
  term.  The primitive suspended fixed bounce `F_sus` is hookless and belongs
  to the fixed-strip part of `H_0`; there is no primitive suspended `T`.

Thus the corner curvature does not replace the hook decomposition.  It
provides canonical weights and prevents the occurrence proof from counting
the same killed support through several good faces or dying starts.

## 5. Smallest non-target-strength AR package now visible

Several tempting “identities” are circular:

```text
Delta kappa_5=0,
Delta kappa_5^pers=-Delta kappa_5^act,
Delta(W_1-W_2+W_3+H_0)=0.                              (5.1)
```

Each line is equivalent to corank five after the already proved inputs are
used.  None may be promoted as a remaining lemma.

To be genuinely weaker and representation-theoretic, the cancellation must
be established locally on AR occurrence components.  The smallest currently
defensible package is:

1. **Corner-to-occurrence allocation.**  Decompose the rationally weighted
   corners in (3.6) into occurrence-labelled cube faces, edges, and corners,
   retaining the distinguished dying start, feeder, and incoming removable
   basis element.  The allocation must total `H_0` without choosing one of
   several killed faces.  This is a bookkeeping theorem, not an equality of
   Q/S totals.
2. **Nonfixed boundary identity.**  For each nonfixed hook orbit together
   with its one/two satellite occurrence components, prove reversal balance
   of the cross-rail boundary package: hook persistence, consecutive/spaced
   pair and triple overlap, middle-feeder corridor persistence, endpoint
   repair, lifted `T`, and the `H_sus` endpoint.  The first uncovered contact
   is the cross-parity return `rho_Q` in Section 6 of the five-hook note.
3. **Fixed-strip identity.**  For each fixed center, partner orbit, and wall
   chain, prove the already isolated equation

```text
Phi_F^pers+Phi_F^repair+Phi_F^sus=0.                   (5.2)
```

   The actual-AR isolated-one theorem has removed arbitrary long weighted
   runs; (5.2) is the remaining persistence/repair/suspended-birth endpoint
   law.

The interior cube Stokes law and the hook-overlap signs are already proved.
If items 1--3 are proved componentwise, summing the components gives (4.3)
with zero killed defect and therefore corank five.  A single global scalar
version of items 2--3 would again be target-strength; the occurrence-component
form is the independent content.

## 6. Mandatory-control obstruction

The targeted verifier

```text
uv run python experiments/op-invariance/c5_corner_curvature_battery.py
```

uses only four existing controls: hereditary `D4`, the commutative square,
`loop_two_exits`, and `star_tail`.  It regenerates the exact Q/S Horn closures
over `GF(2)` and verifies (1.3).  The persistence/activation defects are

```text
case              pers    act    total
D4                  10    -10      0
comm_square           0      0      0
loop_two_exits        6     -6      0
star_tail            17    -17      0.                 (6.1)
```

The paired artifacts are

```text
data/op-invariance/c5_corner_curvature_battery.json
results/op-invariance/c5_corner_curvature_battery.md.   (6.2)
```

On `D4`, the six total corner defects

```text
(x[4,0],x[3,1],x[2,2],x[1,3],x[1,2],x[2,1])
 =(2,12,-60,-24,-24,-3)                                (6.3)
```

are all nontrivial except none; their weighted combination is zero.  Thus
fixed-rank corner equality, individual moment equality, separate
persistence invariance, and separate activation invariance are all refuted
on the first mandatory branching control.  The arithmetic supports exactly
the coupled split/merge state demanded by items 1--3, without extending any
closed census.

## 7. Strength and generality audit

The corner recurrence, the persistence/activation split, and the
activation-hyperedge collision formulas are support-uniform.  The curvature
(1.2), spectator coefficient `(n-4)/12`, hook cube truncation, and endpoint
list are five-specific.

No full-OP escalation is triggered.  Formula (1.3) is an equivalent local
normal form, not a solution; the missing componentwise AR boundary identities
remain independent work.  Universal corank five stays open.

## Proposed ledger changes

- Add the corner-curvature theorem (1.1)--(1.3) as `proved/agent`: after the
  established lower coefficients, the corank-five defect is the six-term
  spectator-subtracted Hasse-corner defect.
- Record the canonical split `X=I+J` into death-persistence and genuine
  activation/repair corners, with the warning that neither sector is
  separately Q/S invariant.
- Cross-link the exact bridge (4.3) to the proved hook cube
  `K_5=W_1-W_2+W_3+H_0` and the primitive-birth placement
  `H_sus in W_1`, `F_sus in H_0`.
- Refine route T2 to the three local gates in Section 5: corner allocation,
  nonfixed cross-rail boundary cancellation, and the isolated fixed-strip
  equation.  Record that their global scalar sum is target-strength.
- Add the four-case first-contact battery as `verified-computationally` in
  its exact `GF(2)` scope; do not interpret it as a new census.
- Keep universal corank five open.

# Factor-order depth-transfer target

Date: 2026-08-31T09:16:20+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Claims 72--74 leave one global obstruction: a deficient network may alternate
between monic and epic factor orders through the mixed bridges at
three-middle meshes.  This note records the sharp rank theorem suggested by
the exact factor-order probe and the remaining equality case.

The rank theorem below is **open**.  The numerical profile is an exploratory
scratch diagnostic, not a promoted durable computational claim.  No part of
the magnitude inequality is declared proved here.

## 1. Factor-order depth

For a nonsimple fixed cokernel `C`, orient Claim 31's finite total order of
irreducible-monomorphism quotients toward its canonical one-middle anchor and
define

```text
depth(q)=number of strict factor-order covers from q to the anchor.
```

For a nonsimple fixed kernel, use the analogous depth of the kernel inclusion
from its canonical one-middle anchor.  Claim 73 says that every cover counted
by this rank is an actual two-middle smoothing unless its nearer occurrence
is at a three-middle mesh or the AR boundary.

Suppose a nonlocal monic cover has the form

```text
q'=qs,                         depth(q')=depth(q)+1,
```

where `q` is the quotient at a lower monic port of a three-middle mesh.
Claim 74 gives one or more actual upper epic escape ports through whose mixed
bridge `q'` factors.  The proposed **depth-transfer lemma** is

```text
(DT_m) Some actual epic escape port e satisfies depth(e)<=depth(q').
```

Dually,

```text
(DT_e) Some actual lower monic escape port m satisfies depth(m)<=depth(i'),
```

for every nonlocal fixed-kernel cover `i'` away from its anchor.

The useful point is that `(DT_m)` and `(DT_e)` compare two different charge
orders.  Claim 73 alone ranks only moves within one order, and Claim 74 alone
only proves existence of a colour switch.

## 2. Exact diagnostic pattern

The scratch verifier

```text
.research-scratch/magnitude-module-categories/factor_order_cover_gap_probe.py
```

constructs the complete quotient and kernel-inclusion orders by exact Hom
factorization and tests every actual bridge factorization.  In the established
748 terminal `GF(2)` states it found

```text
factor-order covers realized by two-mesh smoothings       30,128
nonlocal covers                                            3,620
nonlocal covers having an actual Claim 74 switch           3,620
switches with minimum depth strictly below departure       3,374
switches with minimum depth equal to departure               246
depth increases                                                 0
nonlocal covers crossing hook-cut branching blocks             0.
```

Thus `(DT_m)` and `(DT_e)` have no failure in this scope.  The equality cases
are much more rigid than the inequality suggests.  In every one, the near
occurrence is the anchor itself:

```text
depth(near)=0,              depth(far)=depth(switch)=1.
```

On the monic side its three-mesh type is `01`, `02`, or `03`; on the epic
side it is `03`, `13`, or `23`.  These are exactly the types on the two outer
edges `p=0` and `q=3` of the admissible type diagram.  This profile is a
candidate theorem, not a consequence of the finite run.

The exact probe uses the source-faithful `qpa` Python binding, `GF(2)`, right
modules, left-to-right path composition, and uncapped AR knitting.  The QPA
preflight passed in the recording session.  Since the probe remains scratch,
the displayed counts serve route selection and handoff only.

## 3. Proposed proof mechanism

The mixed bridge

```text
eta: 0 -> K --l-> B --h-> C -> 0
```

defines cuts in both total orders.  For every irreducible-monomorphism
quotient `q_t` with cokernel `C`, Auslander--Reiten--Smalø Proposition V.5.6
compares `q_t` with `h`.  Dually, every irreducible-epimorphism kernel
inclusion with kernel `K` is comparable with `l`.  The expected proof of
`(DT)` is an order-reversing comparison between these two cuts, induced by
the pullback--pushout diagrams of `eta`.

Equivalently, one may use the functorial duality attached to `eta`:

```text
Coker Hom(l,DTr(-))  is dual to  Coker Hom(-,h).
```

The factor-order classes are waists in the relevant Hom modules by Krause's
Proposition 1.3.  A proof must show that crossing one waist on the kernel
side forces a distinct crossed waist on the cokernel side.  This would give
the depth inequality.  It is not enough merely to compare the two ambient
Hom-space dimensions.

## 4. Conditional route to the boundary-leaf inequality

For a minimal deficient broad anchor--hook network, follow factor-order covers
away from every occupied anchor.  Claims 73--74 say that each step is a
two-mesh move, a recorded hook exit, or a three-mesh colour switch.  If there
is no free anchor or hook leaf, finiteness produces a closed alternating
walk.

Under `(DT)`, depth cannot increase at a colour switch, while ordinary cover
moves have their fixed unit change.  A closed no-exit walk must therefore use
only depth-preserving switches.  The equality classification would then
reduce the obstruction to an anchor-adjacent word alternating between the
edge types

```text
p=0                         and                         q=3.
```

The final secondary lemma is that such an equality word either uses a free
one-mesh anchor, crosses a mixed-hook boundary, or meets a positive reserve
unit at type `02`, `03`, or `13`.  Proving this secondary lemma and the
standard minimal-deficiency extraction would give Claim 71's injection and
`(BL)`.

## Canonical implications

- Use `(DT_m)` and `(DT_e)` as the next exact proof targets.
- Do not record the 748-state rank profile as a universal result.
- If `(DT)` is proved, treat only the anchor-adjacent equality word as the
  remaining block-capacity obstruction; do not reopen broad no-second-fork.

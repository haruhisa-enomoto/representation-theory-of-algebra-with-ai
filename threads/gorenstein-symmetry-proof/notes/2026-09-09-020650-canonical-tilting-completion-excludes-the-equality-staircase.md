# A canonical tilting completion excludes the equality staircase

Date: 2026-09-09T02:06:50+09:00
Agent: /root/gsc_n2; independently audited by /root and
/root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent; independently audited. No GSC counterexample is asserted.

Let A be a finite-dimensional algebra over any field. Modules are
finite right modules unless explicitly indicated. Write T=D(A),
n=pd_A T=id(_A A)≥1, Z₀=A, and

```text
0→Z_j→I^j→Z_(j+1)→0,
I^j=E(Z_j),
```

for the minimal right injective coresolution. The zero module is
injective and has projective dimension −∞.

## 1. The equality case forces actual tilting completion

**Theorem.** For every j≥n, if pd Z_j≤j, then Z_j is injective.
Consequently Gorenstein symmetry holds for A, with id(A_A)=n.

**Proof.** Put U=T⊕Z_j. Every injective has projective dimension
at most n, and pd Z_j≤j, so U has finite projective dimension.
Dimension shifting in the second variable gives, for i>0,

```text
Ext_A^i(T,Z_j) ≅ Ext_A^(i+j)(T,A)=0,
Ext_A^i(Z_j,Z_j) ≅ Ext_A^(i+j)(Z_j,A)=0.
```

The other positive cross-Ext groups vanish because T is injective.
Thus U is self-orthogonal. The canonical exact sequence

```text
0→A→I⁰→I¹→⋯→I^(j−1)→Z_j→0
```

is a finite coresolution of A by objects of add(U). Hence U is a
classical tilting module, not merely a full-rank partial tilting
module.

For clarity, the summand-count argument uses this actual coresolution.
Self-orthogonality identifies the bounded homotopy category of add(U)
fully faithfully with its image in the derived category: for stalks,
Hom vanishes in every nonzero degree, and the assertion extends to
bounded complexes by truncation. The displayed coresolution puts A
in this image up to its thick closure; since U has finite projective
dimension, its thick closure is exactly perf(A). Equivalently the
classical tilting equivalence identifies perf(End_A U) with perf(A).
Their Grothendieck-group ranks are the respective numbers of
indecomposable projectives, so a basic form of U has exactly |A|
indecomposable types. The module T already contains all |A| distinct
indecomposable injectives. Therefore every summand of Z_j belongs
to add(T), and Z_j is injective. The injective coresolution of A
terminates, giving finite right self-injective dimension. The standard
equality of the two finite self-injective dimensions gives its value n.
QED.

The same proof applies without minimality to a finite canonical
injective coresolution prefix. Minimality is used only for the
usual identification of its vanishing tail and the later kernel.

## 2. Sharpened cosyzygy bounds in a hypothetical counterexample

The general upper bound is

```text
pd Z_j≤j+n−1                        (j≥1).
```

Indeed pd Z₁≤n follows from 0→A→I⁰→Z₁→0, and successive steps
increase the bound by at most one. The theorem therefore gives,
in any hypothetical GSC counterexample,

```text
j+1≤pd Z_j≤j+n−1                   (j≥n).                (1)
```

In fact the offset is constant: there is c∈{1,…,n−1} with

```text
pd Z_j=j+c                          (j≥n).
```

To see this, put d=pd Z_j. The strict lower bound gives d>n.
Since pd I^j≤n, the long exact sequence gives
Ext_A^(d+1)(Z_(j+1),A)≅Ext_A^d(Z_j,A)≠0. The upper bound from
the short exact sequence is d+1, so pd Z_(j+1)=d+1.
Induction starts at Z_n and gives c=pd Z_n−n.

For n=1 the interval is empty, recovering symmetry in this case.
For n=2 the dimensions are forced exactly:

```text
pd Z_j=j+1                          (j≥2).                (2)
```

Thus the whole-module pd Z₂=2 alternative cannot occur in a GSC
counterexample. A noninjective low-pd summand alongside high-pd
summands is not excluded: the single summand does not provide the
finite coresolution of A used in the theorem.

One also obtains the exact finite test

```text
id(A_A)<∞
  ⇔ pd Z_j≤j for some j≥n
  ⇔ pd Z_j≤j for every j≥n.                              (3)
```

The forward direction uses termination at n, with Z_n injective.
This strengthens the old claim-13 criterion, which used pd Z_j<j
for some j≥n and left the equality staircase available.

At n=2, pd Z₂=3 further implies pd Z₁=2 and pd I⁰=2, by the
two preceding short exact sequences and their upper bounds. This
is the nonvacuous final clause of the old claim-16 statement.

## 3. The evaluated defect at n=2

Now assume n=2. Let W be the kernel of a minimal right
add(T)-approximation f:T₀→Z₂, and set

```text
L=Q(W)=W/Tr_T(W),
R=End_A(T),
Δ=Ext_A²(T,A), considered as a right R-module from the source T.
```

Claim 91 identifies L with Δ⊗_R T and with Ext_A¹(W,W) as a
vector space, and gives pd W≤2 and Ext_A^{≥2}(W,W)=0.
The following conditions are equivalent:

```text
id(A_A)<∞;
Z₂ is injective;
pd Z₂≤2;
W=0;
W is rigid;
L=0;
Δ⊗_R T=0.                                                (4)
```

The preceding theorem proves the implication from pd Z₂≤2.
An injective Z₂ has an isomorphic minimal right add(T)-approximation,
so W=0. The equalities for Ext and L give the last three conditions.

There is also a direct completion proof from rigidity, exposing the
canonical input. Let E=I¹×_(Z₂)T₀. Since W∈T^{perp>0}, the exact
sequence 0→W→E→I¹→0 splits, while 0→Z₁→E→T₀→0 is exact.
Thus

```text
0→A→I⁰→W⊕I¹→T₀→0
```

is exact. If W is rigid, T⊕W is self-orthogonal of finite projective
dimension and this sequence is its finite tilting coresolution of A.
Summand counting forces W∈add(T). Minimality of f excludes injective
summands of W, hence W=0. This excludes a nonzero rigid whole W;
it does not exclude a rigid proper summand of W.

Condition L=0 has not been proved. Equation (4) identifies its exact
strength; it is not a resolution of GSC. The new closure is the
equality case of the canonical cosyzygy staircase.

## 4. Why the dual description supplies no reflexivity by itself

Since R is naturally isomorphic to A, the evaluated defect has

```text
DL ≅ Hom_R(Δ,DT),        DT≅R as a right R-module.
```

Thus DL is a left dual module. Every finite left dual is a second
syzygy: dualizing a right projective presentation P₁→P₀→N→0
gives 0→N*→P₀*→P₁*. Conversely, every second syzygy is obtained
this way by taking the cokernel of the dual map between projectives.
At id(_A A)=2, every left second syzygy automatically satisfies
Ext_left^{>0}(−,A)=0 by dimension shifting. Therefore the dual-module
description alone explains the torsionless semi-Gorenstein-projective
properties of DL. It does not give an extra reflexivity statement.

Duality on extension sequences makes the source-action guard even
more explicit. The right R≅A module Δ is identified with

```text
Ext_left-A²(D(A_A), _A A)
```

carrying its ordinary target-right-A action. Its first variable
D(A_A) has unknown projective dimension. By contrast the known
pd(D(_A A)_A)=2 proves that the target-left-A dual of
Ext_right-A²(D(_A A),A_A) vanishes. These are different module
structures. The finite-pd top-Ext argument cannot supply the
missing source-action vanishing.

If one could prove pd_left DL<∞, semi-Gorenstein-projectivity would
force DL projective, and L would be injective. This implication does
not yet prove L=0. If one could instead prove pd_right L<∞, that
alone would supply neither self-orthogonality nor a projective bound
small enough to apply a tilting completion. None of these missing
properties is established here.

The unrestricted assertion that dual modules are reflexive is false
even over a finite-global-dimension algebra. An independently supplied
example is A=kQ/J², where Q has arrows 1→2→3→5 and 4→3. Its global
dimension is three, as the simple resolutions show. In right modules,
S₃=Ω²S₁ is a dual module. Write L_i for left simples. The two socle
paths ending at vertex 3 give

```text
S₃*=L₂⊕L₄,      L₂*=S₃,      L₄*=P₄,
S₃**=S₃⊕P₄.
```

The evaluation of S₃ has a nonzero isomorphism component to the
first S₃, and maps to the socle of P₄ in the other component. It
is injective and split, but not surjective. This tests the generic
duality inference on an actual finite GSC algebra over every field.
Its self-injective dimension is three, and S₃ is not semi-Gorenstein-
projective; it is not a counterexample under the canonical n=2
hypotheses. Under those hypotheses plus GSC, every left dual is
already Gorenstein-projective, so no finite GSC example could refute
reflexivity with all the canonical hypotheses retained.

## 5. The trace-kernel boundary

For completeness, the independent audit of the previous stratum
provides a useful guard. Let K=Tr_T(W), and suppose the high branch
occurs, so L≠0. Then K definitely lies outside T^{perp>0}:

```text
Hom_A(T,L) ≅ Ext_A¹(T,K)≠0,
Ext_A²(T,K)=0.                                            (5)
```

Indeed every map T→W has image in K, so the induced map into L is
zero. The long exact sequence of 0→K→W→L→0, together with W∈B,
gives the isomorphism. It is nonzero because L≠0 is a quotient of
an injective. Claim 91 gives Ext_A^{>0}(W,L)=0, so the same sequence
also yields a surjection

```text
Ext_A¹(W,K) → Ext_A¹(W,W)≠0
```

and Ext_A^i(W,K)=0 for i≥2. Although Q(K)=0, the canonical formula
Ext¹(W,Y)=Q(Y) cannot be reapplied to K: its required B-membership
fails by (5). This rules out a further trace-kernel shortcut.

## 6. Comparison with present canonical state

The evidence for old claim 12, Corollary P2 of the July 24 staircase
note, only proves that the equality case makes its sub-target (A)
hold. Theorem P there, used by old claim 13, proves the strict
threshold and explicitly retains the equality staircase. The
finite tilting coresolution above supplies the missing equality case.
The n=2 equality-case hypotheses of old claim 16 are consequently
impossible; its separate final observation pd Z₁=pd I⁰=2 survives
as the consequence stated after (3).

This does not remove the individual-summand construction of claim 86,
nor the general torsionless/reflexive obstructions for other modules.
The unresolved canonical high branch remains pd Z₂=3, W≠0, L≠0.
No argument here forces L to vanish, proves it reflexive after duality,
or extracts a rigid noninjective summand. Further work would need
information beyond the dual/second-syzygy form or trace-kernel sequence;
those general properties have now been accounted for explicitly.

## Canonical implications

The canonical staircase criterion is sharpened in claim 13. Its equality
alternative is impossible, so the former claim 16 is removed and later
catalog coordinates are renumbered. The old claim-18 conditional equality
case is removed as well; its unconditional splitting assertion remains.
Claim numbers in the historical comparison above refer to the preceding
catalog, while the current trace-quotient result is claim 91.

The canonical W criterion records equivalent strength at n=2. A rigid
proper summand may still provide the conditional Boundedness and ARC
witness already recorded in claim 86. The general conjecture remains
open, and this checkpoint adds no classical resolution.

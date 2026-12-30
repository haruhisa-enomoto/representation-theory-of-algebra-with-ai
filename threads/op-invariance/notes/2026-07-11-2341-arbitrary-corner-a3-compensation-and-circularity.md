Date: 2026-07-11 23:41 JST
Agent: codex
Type: proof

# An arbitrary defective corner can have a six-object envelope, and local compensation is target-strength

## Outcome

The arbitrary-corner loophole behaves differently from the fixed
Morita--Tachikawa corner studied in
`2026-07-11-2324-fixed-base-auslander-completion-compensation.md`.

Let

```text
Delta=k(0 -a-> 1 -b-> 2, 1 -c-> 3)/(ab,ac).
```

There is a representation-finite hereditary algebra `H` with six
indecomposables and four modules `M` such that

```text
End_H(M) isomorphic to Delta.                            (0.1)
```

The smallest Serre subcategory containing those four modules is all of
`mod H`, and it adds only **two** indecomposables.  Thus an arbitrary
coordinate corner isomorphic to `Delta` does **not** force the eight-object
`mod Delta` completion.

The defect nevertheless survives on the four old coordinates.  With
`E=End_H(G_H)` and the no-opposite convention, the right/left-projective
coordinate profiles restricted to those four coordinates are

```text
R_right^old(E;q)=(1+q)^3,
R_left^old(E;q) =(1+q)((1+q)^2+q^3),                   (0.2)
```

so

```text
R_right^old-R_left^old=-q^3-q^4.                       (0.3)
```

The two new envelope objects compensate exactly:

```text
R_right^new-R_left^new=q^3+q^4,                        (0.4)
```

and the full profile is

```text
R_right(E;q)=R_left(E;q)
 =[2]_q[3]_q[4]_q
 =1+3q+5q^2+6q^3+5q^4+3q^5+q^6.                      (0.5)
```

This six-object compensation is exactly the `P4/R5` Boolean-factor migration
from `2026-07-11-1535-chiral-mesh-refutation-wave.md`, not a second unrelated
coincidence.

There is also a sharp global obstruction.  For every representation-finite
algebra `C`, the product `C times H` contains the same corner, with the same
two cokernels and the same six-object Serre envelope, but

```text
R_Q(C times H)-R_S(C times H)
 =[2]_q[3]_q[4]_q (R_Q(C)-R_S(C)).                     (0.6)
```

The construction can be made connected by a semisimple-injective `A3` star
bridge, while preserving the corner and its Serre envelope; the right side of
(0.6) merely acquires the common nonzero factor
`[3]_q(1+q^2)`.  Hence even after requiring a connected ambient algebra and an
exact hereditary six-object envelope, a theorem saying that the local corner
forces global OP or weak OP would imply OP or weak OP for every split base
with the required simple injective, including the full acyclic scope.

The correct conclusion is therefore twofold.

1. Eight-object completion is false even in the smallest hereditary control.
2. The local kernel/cokernel envelope can compensate its **own** defect, but
   controlling arbitrary attachment to it is target-strength.  A successful
   arbitrary-corner route needs a genuinely global gluing invariant, not only
   the abelian envelope of the four selected objects.

No OP or weak-OP counterexample is claimed.

## 1. What an abstract `Delta` corner actually forces

Let `A` be representation-finite, let `G` be its additive generator, and put
`E=End_A(G)`.  Suppose four selected indecomposables

```text
X_0, X_1, X_2, X_3
```

give `eEe isomorphic to Delta`.  With paths multiplied left-to-right in
`Delta`, the corresponding interobject maps run in the opposite direction:

```text
                 i_2
            X_2 -----> X_1
                         |
                 i_3     | p
            X_3 -----> X_1 -----> X_0,                (1.1)

p i_2=0=p i_3.
```

After choosing bases, these are the only nonzero Hom spaces between distinct
selected objects, and each selected endomorphism ring is `k`.

The ambient abelian category always supplies

```text
ker p,  im p,  ker i_r,  im i_r,  coker i_r,  coker p. (1.2)
```

Moreover

```text
im i_2 + im i_3 subset ker p,                          (1.3)
```

and `p` factors through `coker(i_2,i_3)`.  Nothing in the corner algebra says
that the inclusions in (1.3) are equalities, that the maps in (1.1) are monic
or epic, or that any object in (1.2) is indecomposable.  These data live
outside `eEe`.

The fixed-base realization and the hereditary realization below already show
that the missing data are not determined by the corner.  In the fixed-base
case the abelian completion has eight indecomposables.  In the exact
hereditary realization, `(i_2,i_3)` is the kernel of `p`, `p` is its cokernel,
and only the two individual cokernels `coker i_2,coker i_3` are missing.  Its
completion has six indecomposables.

## 2. The exact hereditary `A3` corner

Let `H=kQ` for the outward `A3` quiver

```text
2 <- 0 -> 3                                             (2.1)
```

over an arbitrary field.  Work with right modules, represented along the
displayed arrows.  Write

```text
S_0,S_2,S_3                         for the simples,
M_2=(k at 0 and 2, arrow identity),
M_3=(k at 0 and 3, arrow identity),
T  =(k at all three vertices, both arrows identity).  (2.2)
```

These are all six indecomposables.  Put

```text
M=S_0 direct-sum T direct-sum S_2 direct-sum S_3.      (2.3)
```

There are canonical maps

```text
p:T -> S_0,             i_2:S_2 -> T,
                         i_3:S_3 -> T,                 (2.4)
```

where `p` is the top quotient and the `i_r` are the two socle inclusions.
They satisfy

```text
0 -> S_2 direct-sum S_3 --(i_2,i_3)-> T --p-> S_0 -> 0. (2.5)
```

A direct arrow-equation check gives

```text
End(S_r)=k,  End(T)=k,
Hom(T,S_0)=kp,
Hom(S_2,T)=ki_2,
Hom(S_3,T)=ki_3,                                      (2.6)
```

and every other Hom between two distinct summands of (2.3) is zero.  Since
`p i_2=p i_3=0`, equations (2.6) identify `End_H(M)` with `Delta`, proving
(0.1) with the requested, non-opposite corner convention.

The individual cokernels are

```text
coker i_2 isomorphic to M_3,
coker i_3 isomorphic to M_2.                           (2.7)
```

The four selected modules already contain all three simple `H`-modules, so
their Serre closure is all of `mod H`.  Equations (2.2) and (2.7) show that
exactly two indecomposables are added.  In particular, no eight-object
`mod Delta` subcategory is forced.

### Intrinsic exact-fork form

The same conclusion holds in any split length category for which three
simple objects `S_0,S_2,S_3` satisfy

```text
dim Ext^1(S_0,S_2)=dim Ext^1(S_0,S_3)=1,
all other Ext^1 between them vanish,
Ext^2 between them vanishes.                           (2.8)
```

The Serre category they generate is hereditary with ordinary quiver (2.1),
hence is equivalent to `mod H`.  The two nonsplit one-arm extensions are
`M_2,M_3`, and the extension of `S_0` by `S_2+S_3` with both components
nonzero is `T`.  Thus (2.3)--(2.7) and all profile statements below are
intrinsic to this exact-fork configuration.  This is the natural
six-object exact/extension-closed corner-compensation theorem.

## 3. Restricted defect and its two-object compensation

Let `G_H` be the sum of the six modules in (2.2), and put
`E=End_H(G_H)`.  For `E` rather than `E^op`, right-projective coordinate
ideals correspond to quotient-closed subcategories of `mod H`, and
left-projective ideals correspond to submodule-closed subcategories.

Restrict first to subsets of the four modules (2.3).

- On the quotient side, selecting `T` forces its quotients `M_2,M_3`, which
  lie outside the selected four.  Hence `T` cannot occur, while the three
  simples are free.  This gives `(1+q)^3`.
- On the submodule side, selecting `T` forces `S_2,S_3`, and that condition is
  sufficient; `S_0` is free.  This gives
  `(1+q)((1+q)^2+q^3)`.

This proves (0.2)--(0.3), including closure under arbitrary direct sums.  On
the quotient side a sum of selected simples is semisimple and cannot generate
`M_2,M_3`.  On the submodule side, include also any selected copies of `S_0`.
A submodule of a sum of copies of `T,S_0,S_2,S_3` is obtained by choosing a
subspace at vertex 0 and subspaces at vertices 2 and 3 containing its two
arrow images.  The kernel of the common arrow projection gives copies of
`S_0`; a complement maps isomorphically to its common image and gives copies
of `T`; independent leaf complements give copies of `S_2,S_3`.  Thus it
decomposes into selected indecomposables and no mixed direct-sum forcing was
omitted.

For the full six-object system, the complete nontrivial quotient rules are

```text
T -> M_2,M_3,S_0,
M_2 -> S_0,
M_3 -> S_0,                                           (3.1)
```

while `S_2,S_3` are free.  The four-variable component has polynomial

```text
P_4(q)=1+q+2q^2+q^3+q^4.                              (3.2)
```

The complete nontrivial submodule rules are

```text
M_2 -> S_2,            T -> S_2,
M_3 -> S_3,            T -> S_3,
{M_2,M_3} -> T.                                      (3.3)
```

The last rule is the direct-sum embedding

```text
T -> M_2 direct-sum M_3
```

which is diagonal at vertex 0.  The five-variable component has polynomial

```text
R_5(q)=1+2q+3q^2+3q^3+2q^4+q^5.                      (3.4)
```

Direct enumeration by the membership pattern of `M_2,M_3,T`, or simple
multiplication, gives

```text
R_5(q)=(1+q)P_4(q)=[3]_q[4]_q.                       (3.5)
```

Consequently

```text
R_right(E;q)=(1+q)^2P_4(q)
             =(1+q)R_5(q)
             =R_left(E;q),                            (3.6)
```

which is (0.5).  Subtracting the restricted profiles from (3.6) yields
(0.4).  At `q=1`, the old-coordinate counts are `8/10`, while the counts of
states using at least one of `M_2,M_3` are `16/14`; both totals are `24`.

The abstract corner's own right/left ideal profiles remain `12/10`.  Thus
three different data must not be conflated:

```text
coordinate ideals in Delta itself:                  12/10,
completed E ideals supported on the four vertices:   8/10,
all completed E coordinate ideals:                  24/24.       (3.7)
```

## 4. Exact comparison with the chiral-mesh migration

The four-variable rules (3.1) are exactly the `P4` rules in
`2026-07-11-1535-chiral-mesh-refutation-wave.md`, under

```text
a=T,  c=M_2,  d=M_3,  b=S_0.
```

The five-variable rules (3.3) are exactly its `R5` rules, under

```text
x=M_2,  y=M_3,  z=T,  u=S_2,  v=S_3.
```

Hence the chiral-mesh identity `B P4=R5` is literally (3.5).  In the present
six-object category there is one further free Boolean coordinate on each
side, giving

```text
Q: B^2 P4,                 S: B R5.                   (4.1)
```

The arbitrary defective corner is what remains when the two bridge modules
`M_2,M_3` are omitted.  Restoring their two individual cokernels creates the
multi-source rule in (3.3) and completes the Boolean migration.  This is the
minimal hereditary model of the compensation observed inside the larger
chiral meshes.

## 5. Disconnected amplification: local data cannot control the ambient defect

Let `C` be any representation-finite algebra over the same field and put

```text
A=C times H.                                           (5.1)
```

The four `H`-modules (2.3), inflated to `A`, retain exactly the Hom spaces,
kernels, cokernels, and Serre envelope described above.  Thus `End_A(M)` is
still `Delta`, and the local exact-fork compensation is unchanged.

Closure systems of a product are Cartesian products, graded by total size.
Using (0.5),

```text
R_Q(A;q)=R_Q(C;q)[2]_q[3]_q[4]_q,
R_S(A;q)=R_S(C;q)[2]_q[3]_q[4]_q.                     (5.2)
```

Their difference is (0.6).  Since `Z[q]` is an integral domain and the
hereditary factor is nonzero, OP for `A` is equivalent to OP for `C`.  At
`q=1` the positive factor is `24`, so weak OP for `A` is equivalent to weak
OP for `C`.

Therefore no theorem using only the isomorphism type of the corner and its
six-object abelian envelope can force global equality: those data are fixed
in (5.1), while the arbitrary unknown factor is carried untouched by `C`.
Such a theorem would simply be OP or weak OP in amplified form.

## 6. Connected amplification

Disconnectedness is not the essential issue.  Assume now that `C` is split
basic, connected, representation-finite, and has a split simple injective
`U`.  The outward `A3` algebra `H` has the split simple injective `S_0`.
Starting from `B=C times H`, form the source extension

```text
                         [ k   U direct-sum S_0 ]
T=B[U direct-sum S_0] =  [ 0          B          ].   (6.1)
```

The new source has a nonzero arm into each old component, so `T` is connected.
The old module category embeds as the Serre subcategory of modules with zero
new-vertex space.  Hence the four-object `Delta` corner, exact sequence (2.5),
two cokernels (2.7), and six-object Serre envelope all remain unchanged.

For completeness, the semisimple-injective star calculation can be rederived
directly.  A right `T`-module is a triple

```text
(V,X,phi:V tensor (U+S_0) -> X).
```

The trace of the two simple injectives splits from `X`; the new part is the
hereditary outward `A3` star on the new vertex and the two marked simples.
Full trace and joint-kernel closure therefore separate from the old category.
The common multiplier is

```text
L_2(q)=[3]_q(1+q^2).                                  (6.2)
```

This is the `r=2` case of the independently checked semisimple-injective star
theorem in `2026-07-11-2310-semisimple-star-bridge-and-legal-circularity.md`.
Consequently

```text
R_Q(T;q)-R_S(T;q)
 =L_2(q)[2]_q[3]_q[4]_q (R_Q(C;q)-R_S(C;q)).          (6.3)
```

At `q=1` the multiplier outside the unknown difference is `6*24=144`.
Thus a global compensation theorem for connected algebras containing this
exact corner would imply OP or weak OP for every such `C`.  In particular it
already contains the full split acyclic representation-finite scope, since
an acyclic connected quiver has a split simple injective (and dually a simple
projective).

## 7. Route verdict

The arbitrary-corner attack reaches a precise boundary.

1. The corner forces only the elementary subquotients (1.2)--(1.3); it does
   not determine their indecomposable types or the size of the abelian
   envelope.
2. The proposed eight-object necessity is refuted by the exact hereditary
   `A3` corner, whose envelope has six objects.
3. In that natural exact-fork class, the two missing cokernels do compensate
   the restricted defect, by the proved local identity `B P4=R5`.
4. This local theorem does not propagate through arbitrary attachment.  The
   product and connected-star amplifiers preserve all local data while
   carrying an arbitrary OP/weak-OP difference as a nonzero common factor.

Thus ``classify the abelian envelope of a defective corner and show that its
internal defect cancels'' is real local mathematics but cannot finish the
campaign.  A continuation needs an independent global attachment theorem;
by (5.2) and (6.3), an unrestricted version of that attachment theorem is
equivalent-strength to the target.

## Adversarial audit

1. **Handedness:** `E=End(G)` is used throughout.  An algebra arrow in `eEe`
   corresponds to a module map in the reverse direction, which is why (1.1)
   realizes `Delta` rather than `Delta^op`.  Passing to the repository's usual
   `End(G)^op` swaps right/left labels only.
2. **Direct sums:** the load-bearing rule `{M_2,M_3}->T` is retained.  It is
   the diagonal embedding into a direct sum and is exactly the `R5` rule.
3. **No eight-object inference:** the Serre closure is explicitly all of the
   six-object hereditary category; the two added objects are the cokernels in
   (2.7).
4. **No generic census:** every Hom space, exact sequence, closure rule, and
   polynomial is derived from the six displayed modules.
5. **Circularity:** equations (5.2) and (6.3) display the arbitrary unknown
   factor rather than canceling it.  The local theorem is not promoted to a
   global OP statement.
6. **Scope:** the exact-fork theorem is over arbitrary fields in the split
   `A3` situation.  The connected star amplification is stated for split
   basic algebras with a split simple injective.

## Proposed ledger changes

- Record as `proved/agent` that a `Delta` coordinate corner need not have an
  eight-object abelian completion: the hereditary outward-`A3` realization
  has a six-object Serre envelope obtained by adjoining exactly two
  cokernels.
- Record the exact restricted/full compensation:
  old-coordinate profiles `8/10`, new-coordinate profiles `16/14`, full
  profile `[2]_q[3]_q[4]_q` with `24/24`, and polynomial compensation
  `-(q^3+q^4)+(q^3+q^4)=0`.
- Identify this compensation with the existing `P4/R5` Boolean migration.
- Record the product and connected-star circularity formulas (5.2), (6.3) as
  a blocked universal arbitrary-corner route.  Keep genuinely nonlocal,
  independently controlled attachment mechanisms open; do not change OP or
  weak OP status.

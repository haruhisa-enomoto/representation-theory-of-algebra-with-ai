Date: 2026-07-11 15:33 JST
Agent: codex
Type: proof

# Grade-defect wave: the Ext2 closure test, its signed expansion, and the A2 coordinate obstruction

## Scope and sources

This is the second FAITHFUL-DUALITY wave of the approved OP campaign.  The
conventions are those of the OP ledger: right modules and
`Gamma = End_A(G)^op`.  I independently prove the closure--Ext equivalence
and the `A2` obstruction below.

The grade-duality input was checked against O. Iyama, *Symmetry and duality
on n-Gorenstein rings*, Journal of Algebra 269 (2003), 528--535, locally
extracted as
`references/derived/text/iyama-symmetry-duality-n-gorenstein.txt`:

- grade categories and the `E^l=Ext^l(-,Lambda)` duality: lines 33--63;
- Auslander algebras have global dimension at most two, and `Ext^2` gives
  the simple duality expressing AR translation: lines 64--86;
- the `(l,n)` strong-grade condition: lines 265--301;
- the double-Ext duality on `C_n`, including the Auslander-regular
  specialization: lines 322--363;
- simple grade duality by `soc Ext^n`: lines 368--384.

The standard factor-closed/right-rejective and
submodule-closed/left-rejective equivalence is in O. Iyama,
*Rejective subcategories of artin algebras and orders*,
`references/items/papers/iyama-rejective-subcategories/source/CHAIN.tex`,
lines 519--538.  I also cross-checked the outcome against the independent
coordinate--Serre calculation
`threads/op-invariance/notes/2026-07-11-1515-coordinate-serre-obstruction.md`.

## 1. Closure is exactly Ext2-vanishing

Let `C subset ind A`, put `e=e_C`, and regard

```text
I_C = Gamma e Gamma,              B_C = Gamma/I_C
```

as right `Gamma`-modules.  Under `add G = proj Gamma`, the trace of
`add C` in the projective generator is `I_C`.  The trace inclusion is a
monic right approximation precisely when `I_C` is projective as a right
module.  Combining this observation with the rejective criterion gives

```text
C quotient-closed  <=>  (I_C)_Gamma is projective.    (1)
```

Since `Gamma` is an Auslander algebra, `gl.dim Gamma <= 2`.  The coordinate
sequence

```text
0 -> I_C -> Gamma -> B_C -> 0
```

first shows

```text
(I_C)_Gamma projective  <=>  pd_Gamma B_C <= 1.       (2)
```

It remains to justify that a single Ext group detects this projective
dimension; no grade theorem is needed for this step.

**Lemma.**  If `R` is an artin algebra of global dimension at most two and
`X` is a finitely generated right `R`-module, then

```text
pd_R X <= 1  <=>  Ext^2_R(X,R)=0.                    (3)
```

**Proof.**  Only the reverse implication needs proof.  Take a minimal
projective resolution

```text
0 -> P_2 --d_2--> P_1 -> P_0 -> X -> 0.
```

Vanishing of `Ext^2_R(X,R)` says that
`d_2^vee: Hom_R(P_1,R) -> Hom_R(P_2,R)` is onto.  Its target is projective
as a left module, so this epimorphism splits.  Dualizing the splitting and
using projective biduality makes `d_2` a split monomorphism.  Minimality puts
its image in `rad P_1`; a nonzero split projective summand cannot lie in the
radical (compose a retraction with the inclusion and apply Nakayama).
Therefore `P_2=0`.  ∎

From (1)--(3) we obtain the promised exact test

```text
C quotient-closed  <=>  Ext^2_Gamma(B_C,Gamma)=0.     (Q2)
```

Applying the same proof to `Gamma^op` gives

```text
C submodule-closed <=>(I_C is left-projective)
                     <=> Ext^2_(Gamma^op)(B_C,Gamma)=0.  (S2)
```

Thus the OP conjecture is equality, by coordinate size, of the zero loci of
the two grade-two defect functors.  This is an exact reformulation, but by
itself is equivalent-strength and is not campaign progress.

## 2. The finite signed expansion supplied by grade duality

There is one canonical signed expansion beyond the bare vanishing statement.
For each coordinate `C`, put

```text
D_C = Ext^2_Gamma(B_C,Gamma),
```

a left module.  The `2`-Gorenstein condition gives `sgr D_C >= 2`; hence
`D_C` lies in Iyama's abelian category of grade-two left `Gamma`-modules
`C_2(Gamma)`.  Let
`S_2^L` be the finite set of grade-two simple left `Gamma`-modules.  Since a
nonzero finite-length module has a simple submodule, (Q2) gives

```text
1_(C quotient-closed)
 = sum_(T subset S_2^L) (-1)^|T|
     1_( direct-sum(T) embeds in D_C ).               (4)
```

Indeed, the right side is `(1-1)^s`, where `s` is the number of distinct
simple isomorphism types occurring in `soc D_C`; it is one exactly when
`D_C=0`.  Consequently

```text
R_Q(A;q)
 = sum_(C subset ind A) q^|C|
     sum_(T subset S_2^L) (-1)^|T|
       1_(direct-sum(T) embeds in D_C).               (5)
```

Iyama's exact contravariant `Ext^2` duality turns an embedding
`direct-sum(T) -> D_C` into an epimorphism

```text
Ext^2_(Gamma^op)(D_C,Gamma)
  -> direct-sum_(L in T) Ext^2_(Gamma^op)(L,Gamma).    (6)
```

Thus (5) is the strongest automatic signed cancellation furnished by grade
duality: its marked witnesses are simple quotients of the double-Ext
grade-two layer.  What it does *not* supply is a coordinate subset on the
other side, or the weight `q^|C|`.  The following smallest example shows that
these omissions are essential.

## 3. Hereditary A2: double Ext collapses q-distinct coordinates

Use the right-module/opposite-convention mirror of the coordinator's `A2`
calculation.  The Auslander algebra is

```text
R = k(1 -> 3 -> 2)/(the length-two path),
```

where vertices `1,2,3` correspond respectively to the indecomposables
`M_1=S_1`, `M_2=S_2`, `M_3=E`; the module `E` has quotient `S_1` and
submodule `S_2`.  Write `P_j=e_jR`, `T_j=top P_j`, and `L_j` for the left
simple at vertex `j`.  The right projectives give

```text
P_2 = T_2,
0 -> P_2 -> P_3 -> P_1 -> T_1 -> 0,
Ext^2_R(T_1,R) = L_2,
Ext^0_R(T_1,R)=Ext^1_R(T_1,R)=0.                      (7)
```

The last statements follow immediately by dualizing the displayed minimal
resolution: the final cokernel is the top `L_2` of `Re_2`.

Consider the two coordinate subsets

```text
C  = {M_3},             C' = {M_2,M_3}.
```

Both are non-quotient-closed, since they contain `E` but omit its quotient
`M_1`.  Their coordinate quotients are

```text
B_C  = R/Re_3R       = T_1 direct-sum T_2,
B_C' = R/R(e_2+e_3)R = T_1.                           (8)
```

Equations (7)--(8) give

```text
Ext^2_R(B_C,R) = L_2 = Ext^2_R(B_C',R),
Ext^2_(R^op)(L_2,R) = T_1.                            (9)
```

Hence grade duality and double grade duality identify these two distinct
coordinate states, although their contributions have weights `q` and `q^2`.
The double-Ext layer recovers `T_1` and simply forgets the grade-zero
projective summand `T_2`.  In particular, neither the defect object, its
submodule lattice, nor the signed witnesses (4) can define a
weight-preserving state transform.

## 4. Restoring the lower grade makes the output non-coordinate

One might try to repair (9) by retaining every grade piece, equivalently the
full derived dual.  The same `A2` state kills this repair exactly.  From (7)
and projectivity of `T_2=P_2`,

```text
RHom_R(B_C,R) = Re_2 direct-sum L_2[-2]
```

in the derived category.  Therefore its Grothendieck class is

```text
[RHom_R(B_C,R)] = [Re_2]+[L_2] = [L_3]+2[L_2].        (10)
```

But the left regular module `_R R` contains `L_2` with multiplicity exactly
one: `Re_2` has factors `L_2,L_3`, while `Re_1` and `Re_3` contain no `L_2`.
Every coordinate quotient `R/Re_D R`, being a quotient of `_R R`, therefore
has `L_2`-multiplicity at most one.  The class (10), and also its negative
after an odd shift, cannot be the class of any coordinate quotient.

This is the grade-filtration version of the independent Serre obstruction in
`2026-07-11-1515-coordinate-serre-obstruction.md`: on perfect complexes,
`D RHom_R(-,R)` is the Serre/Nakayama functor.  That note shows directly that
neither uniform Serre direction preserves coordinate subcategories; (10)
shows that even the smallest mixed-grade coordinate state already has a
non-coordinate total grade-dual output.

## 5. Route verdict and remaining gap

The grade route yields two real structural facts: the exact closure test
(Q2)/(S2), and the signed defect-support expansion (5).  It does not yield an
OP comparison.

There is a forced dichotomy:

1. using only `Ext^2` stays inside Iyama's grade-two duality, but collapses
   coordinate states carrying different `q`-weights already for hereditary
   `A2`;
2. restoring the discarded grade-zero/one information gives the full derived
   dual, whose class is non-coordinate already in the same `A2` example.

A possible fiber sum

```text
sum_(C : Ext^2(B_C,Gamma)=D) q^|C|
```

would require a new theorem comparing coordinate fibers on the two sides.
Iyama's duality contains no coordinate data from which to prove it; asserting
the needed equality of the alternating totals in (5) merely restates OP.
Thus GRADE-DEFECT is blocked as a direct proof mechanism.  A genuinely new
non-coordinate cancellation could reopen it, but neither grade duality nor
the double-Ext filtration supplies one.  No claim of FL1 or OP is made.

## Proposed ledger changes

- Add a `proved/agent` lemma: for every coordinate quotient of an Auslander
  algebra, quotient closure is equivalent to
  `Ext^2_Gamma(B_C,Gamma)=0`, with the left/submodule analogue over
  `Gamma^op`; include the minimal-resolution proof of the converse.
- Record the finite signed socle-support expansion (4)--(5) as a derived
  identity, explicitly not as a proof of OP.
- Add the exact `A2` obstruction to the grade route: `C={M_3}` and
  `C'={M_2,M_3}` have the same grade-two defect `L_2` but weights `q,q^2`,
  while the total derived-dual class of `B_C` is `[L_3]+2[L_2]` and hence is
  not coordinate.
- Mark direct Ext2/double-Ext state transforms as blocked.  Any future use
  must supply an independent coordinate-fiber cancellation; that missing
  statement is target-strength absent a new mechanism.

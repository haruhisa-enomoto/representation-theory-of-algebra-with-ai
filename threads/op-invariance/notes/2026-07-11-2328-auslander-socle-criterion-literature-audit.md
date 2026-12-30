Date: 2026-07-11 23:28 JST
Agent: codex
Type: proof

# Auslander-algebra literature audit: an all-coordinate socle criterion, but no left--right counting theorem

## Outcome

I found no published theorem, and no published counterexample, that settles weak
OP for all representation-finite algebras.  The closest results split into four
families:

1. Iyama--Tsukamoto characterize one-sided rejective subcategories by
   one-sided projectivity of idempotent ideals and construct **some** complete
   right and left rejective chains when the global dimension is at most two.
2. Li--Zhang characterize all modules of projective dimension at most one over
   an Auslander algebra by their socles.
3. The characteristic tilting--cotilting module packages the two homological
   halves as `Cogen(T)` and `Gen(T)`, but does not give an internal equivalence
   between them or preserve coordinate quotients.
4. Homological `k`-idempotency of an ideal in a dualizing variety is genuinely
   left--right symmetric, but one-sided **projectivity** of that ideal has an
   additional one-sided condition.

Combining (1) and (2) gives a useful exact reformulation for **every coordinate
subset**, not just for a chosen chain.  It does not prove OP: the remaining
equality is precisely a count of right-socle-safe versus left-socle-safe
coordinate quotients.

All modules in the displayed criterion below are right modules unless a left
subscript is written.  The field is algebraically closed, because that is the
scope explicitly assumed by Li--Zhang.

## 1. The all-coordinate socle criterion

Let `R` be a basic representation-finite finite-dimensional algebra over an
algebraically closed field `k`.  Choose representatives `M_i` of the
indecomposable right `R`-modules, put

```text
M = direct sum_i M_i,       Lambda = End_R(M),
```

and let `e_i` be the corresponding primitive idempotents of `Lambda`.  For a
coordinate subset `C`, write

```text
e_C = sum_(i in C) e_i,
J_C = Lambda e_C Lambda,
B_C = Lambda/J_C.
```

Let `P_r` be the set of simple right `Lambda`-modules attached to projective
indecomposable `R`-modules, and let `P_l` be the set of simple left
`Lambda`-modules attached to injective indecomposable `R`-modules.

> **Proposition (coordinate-socle criterion).**  For every coordinate subset
> `C`,
>
> ```text
> (J_C)_Lambda is projective
>   <=> soc((B_C)_Lambda) belongs to add(P_r),             (1.1)
>
> (_Lambda J_C) is projective
>   <=> soc(_Lambda B_C) belongs to add(P_l).              (1.2)
> ```

### Proof

From the canonical exact sequence

```text
0 -> J_C -> Lambda -> B_C -> 0
```

and the projectivity of the regular module,

```text
(J_C)_Lambda projective <=> pd_Lambda (B_C)_Lambda <= 1.  (1.3)
```

The reverse implication in (1.3) is valid for this particular, not necessarily
minimal, projective presentation: if `pd B_C <= 1`, then
`Ext^1(J_C,-) = Ext^2(B_C,-) = 0`, so `J_C` is projective.

Li--Zhang prove for every right module `X` over a finite-dimensional Auslander
algebra that

```text
pd_Lambda X <= 1 <=> pd_Lambda soc X <= 1.               (1.4)
```

They also recall that the simple at `i` has projective dimension at most one
exactly when `M_i` is projective over `R`.  Applying (1.4) to `X=B_C` proves
(1.1).

Apply the same argument to `Lambda^op`.  This is the Auslander algebra

```text
Lambda^op = End_(R^op)(D M),
```

up to the harmless canonical identification of endomorphism rings.  The left
simple at `i` has projective dimension at most one over `Lambda^op` exactly when
`D M_i` is projective over `R^op`, equivalently when `M_i` is injective over
`R`.  This proves (1.2).  QED.

### Exact source check

Shen Li and Shunhua Zhang, *A new characterization of Auslander algebras*,
J. Algebra Appl. **16** (2017), no. 11, 1750219,
doi:10.1142/S021949881750219X:

- algebraically closed/right-module conventions:
  `references/items/arxiv/1608.01239v1/source/main.tex`, lines 106--110;
- simple `Lambda`-modules have `pd <= 1` exactly at the projective `R`-vertices:
  the same file, lines 112--118;
- the socle criterion (1.4), including its proof:
  the same file, lines 202--221.

Thus (1.1)--(1.2) are a short derived corollary of a checked published theorem,
not an extrapolation from a computation.

## 2. Exact OP/WOP reformulation

Iyama's rejective correspondence, in the projective category, identifies a
right (respectively left) rejective coordinate subcategory with a coordinate
ideal projective on the right (respectively left).  A modern exact statement is
Mayu Tsukamoto, *Strongly quasi-hereditary algebras and rejective
subcategories*, Nagoya Math. J. **237** (2020), 10--38,
doi:10.1017/nmj.2018.9:

- `add(e Lambda)` is right/left rejective iff `Lambda e Lambda` is
  right/left projective:
  `references/items/papers/tsukamoto-strongly-qh-algebras-and-rejective-subcategories/source/main.tex`,
  lines 750--780.

Consequently, in the `Lambda=End_R(M)` convention, weak OP is exactly

```text
#{C : soc((B_C)_Lambda) is supported on projective R-vertices}
 =
#{C : soc(_Lambda B_C) is supported on injective R-vertices}.          (2.1)
```

The graded OP assertion is the equality obtained from (2.1) after weighting
each coordinate set by `q^|C|`.  In the repository convention
`Gamma=End_R(M)^op`, the names of the left and right ideal sides are reversed,
as recorded in `2026-07-11-2247-auslander-handedness-and-gc-cone-obstruction.md`;
the equality (2.1) itself is unchanged.

This formulation tests all coordinate subsets.  It may be viewed inside the
Auslander--Reiten category as a boundary condition: after killing all morphisms
factoring through `add C`, the surviving right socle may have terminal simples
only at projective objects, while the left socle may have initial simples only
at injective objects.  What is missing is a theorem equinumerating those two
families of coordinate quotients.

## 3. Why the nearby published dualities do not supply (2.1)

### 3.1 Rejective-chain existence is not an all-subcategory count

Tsukamoto proves that every artin algebra of global dimension at most two has a
complete total right rejective chain and, separately, a complete total left
rejective chain:

- right-chain theorem and separate left-chain statement:
  `references/items/papers/tsukamoto-strongly-qh-algebras-and-rejective-subcategories/source/main.tex`,
  lines 1134--1158.

This proves existence of selected maximal chains.  It neither pairs all
right-projective coordinate ideals with all left-projective ones nor compares
their numbers.  The distinction is load-bearing: the Auslander algebra of the
zigzag `A_3` algebra has global dimension two but no chain which is strongly
heredity on both sides (same source, lines 1241--1256), and in general an
Auslander algebra has such a two-sided rejective chain exactly when the original
representation-finite algebra is Nakayama (lines 1298--1316).  This is an
obstruction to a chain-by-chain proof, not a counterexample to OP.

### 3.2 Characteristic tilting/cotilting separates the two halves

For an Auslander algebra `Lambda`, let `T_C` be the special
tilting--cotilting module generated and cogenerated by the
projective-injectives.  Stephen Zito, *Three results concerning Auslander
algebras*, Comm. Algebra **49** (2021), 5129--5136,
doi:10.1080/00927872.2021.1937640, proves

```text
P^1(Lambda) = Cogen(T_C),       I^1(Lambda) = Gen(T_C),                (3.1)
```

where `P^1` consists of modules of projective dimension at most one and
`I^1` of modules of injective dimension at most one.  Exact local extraction:
`references/derived/text/zito-three-results-auslander.txt`, lines 178--209,
especially 192--209.  The algebraically closed/right-module convention is at
lines 15--26.

For coordinate quotients, (3.1) says that right-projective coordinate ideals
are detected by `B_C in Cogen(T_C)`, while left-projective coordinate ideals are
detected, after ordinary vector-space duality, by `D B_C in Gen(T_C)`.  Tilting
theory does not give an equivalence

```text
Cogen(T_C) <-> Gen(T_C)
```

inside `mod Lambda`; its standard equivalences pass to the endomorphism algebra
of `T_C`.  More importantly, none of the cited results says that a tilting
equivalence sends cyclic coordinate quotients `Lambda/Lambda e_C Lambda` to
coordinate quotients of the same algebra.  Thus (3.1) repackages the two tests
but does not count them.

Ringel duality has the same scope issue.  It sends a chosen left-strongly
quasi-hereditary structure to a right-strongly quasi-hereditary structure over
the Ringel-dual algebra, not over the original algebra in general.  Exact source:
C. M. Ringel, *Iyama's finiteness theorem via strongly quasi-hereditary
algebras*, lines 671--684 of
`references/items/papers/ringel-iyama-finiteness-via-strongly-qh-algebras/source/main.tex`.
Ringel self-duality is an additional hypothesis, not a property of arbitrary
Auslander algebras; Tsukamoto's exact discussion is at lines 1258--1296 of the
source cited above.

### 3.3 Stable and Gorenstein dualities match labels, not coordinate quotients

Iyama proves that for an Auslander algebra `Lambda`, `Ext^2(-,Lambda)` gives a
duality between the simple right and left modules of projective dimension two;
under Auslander correspondence this is the AR bijection from nonprojectives to
noninjectives.  The complementary low-projective-dimension simples are paired by
the Nakayama construction.  Exact source: Osamu Iyama, *Symmetry and duality on
n-Gorenstein rings*, J. Algebra **269** (2003), 528--535,
`references/derived/text/iyama-symmetry-duality-n-gorenstein.txt`, lines 64--86.

This perfectly matches the two sets of **forbidden simple labels** in (1.1) and
(1.2), but it does not send the socle of a coordinate quotient `B_C` to the
socle of another coordinate quotient.  It therefore gives no map on the set of
coordinate subsets.

Ringel's torsionless duality has the analogous boundary.  It is a duality only
after factoring out projectives, with a separate `Hom(-,Lambda)` bijection on
projectives; Ringel explicitly warns that the two do not combine into a
well-behaved categorical bijection.  Exact local source:
`references/items/papers/ringel-torsionless-modules/source/torsionless.txt`,
lines 8--35 and 203--258.  This explains the known equality of the minimal
faithful degrees, but not (2.1).

### 3.4 The dualizing-variety symmetry concerns a different property

Luis G. Rodriguez-Valdes, Martha L. S. Sandoval-Miranda and Valente
Santiago-Vargas, *Homological theory of k-idempotent ideals in dualizing
varieties*, Comm. Algebra **50** (2022), 1961--1993,
doi:10.1080/00927872.2021.1995740, prove that `k`-idempotency of an ideal is
left--right symmetric in a dualizing variety:

```text
I is k-idempotent in C <=> I^op is k-idempotent in C^op.                (3.2)
```

The definition and theorem are at
`references/derived/text/rodriguez-valdes-k-idempotent-dualizing.txt`,
lines 833--860 and 981--1005.

However, their own projectivity criterion shows why (3.2) is insufficient.
For a trace ideal, projectivity of the functors `I(C',-)` is equivalent to

```text
I is 2-idempotent  AND  I_1 = I_infinity,                              (3.3)
```

not merely to 2-idempotency.  Exact source: the same extraction, lines
2263--2277.  The first conjunct in (3.3) is symmetric by (3.2); the second is
the extra handed condition.  No theorem in that paper equates the number of
trace ideals satisfying the right residual condition with those satisfying the
left residual condition.

## 4. Counterexample search and route verdict

I searched the primary literature under the exact terms

```text
right/left rejective subcategory,
projective idempotent ideal + Auslander algebra,
dominant dimension + idempotent ideal,
Ringel dual + Auslander algebra,
characteristic tilting/cotilting + rejective chain,
k-idempotent ideal + dualizing variety.
```

The sources above and their cited neighboring theorems contain examples showing
that:

- right and left strongly quasi-hereditary structures need not use the same
  order or the same chain;
- Ringel self-duality is special;
- one-sided projectivity is stronger than the symmetric homological
  idempotency condition.

I found no published example in which the numbers of right- and left-projective
coordinate ideals of an Auslander algebra differ.  In particular, Tsukamoto's
zigzag `A_3` example refutes a common-chain strengthening only; it is not an OP
counterexample.

The strongest useful output of this audit is therefore the exact
coordinate-socle normal form (1.1)--(2.1).  It is genuinely all-subset and may
be a good combinatorial interface with the AR mesh.  But the remaining equality
would imply weak OP for the full target class, so it must be treated as a
target-strength gap rather than as a solved reduction.

## Proposed ledger changes

- Add a literature-derived `proved/agent` structural reformulation in the
  algebraically closed scope: a coordinate ideal in an Auslander algebra is
  right-projective iff the right socle of its coordinate quotient is supported
  on the projective vertices of the original representation-finite algebra;
  dually, left-projective iff the left socle is supported on the injective
  vertices.  Hence OP/WOP is exactly the graded/ungraded equality of the two
  socle-safe coordinate-subset families.
- Add under route obstructions: published rejective-chain, Ringel-duality,
  tilting--cotilting, Gorenstein-simple-duality, and dualizing-variety
  `k`-idempotency theorems do not compare all one-sided projective coordinate
  ideals.  In the dualizing-variety criterion, symmetric 2-idempotency leaves
  the one-sided residual condition `I_1=I_infinity`.
- Do not mark OP or weak OP proved/refuted, and do not record a literature
  counterexample: none was located in the checked Auslander-algebra sources.

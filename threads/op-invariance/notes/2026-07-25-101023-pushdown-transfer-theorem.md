Date: 2026-07-25 10:10:23 JST
Agent: claude
Type: theorem + computational control
Strand: covering
Stratum: S1 (transfer)

# Push-down transfer of quotient- and submodule-closed subcategories

Closes stratum S1 of the covering campaign
(`2026-07-25-092438-covering-campaign-mandate.md`).  The result reduces graded
OP for a representation-finite algebra `A` to a `G`-equivariant, orbit-graded
statement about a Galois cover `R` of `A`.  When `R` is the universal cover this
moves the whole problem into the **representation-directed** setting, where
claim 124 already gives the full answer in the non-equivariant case.

## Setting

`k` a field.  `R` a locally bounded `k`-category: `Hom` spaces finite
dimensional, every `R(x,x)` local, and for each object `x` only finitely many
`y` with `R(x,y) != 0` or `R(y,x) != 0`.  `mod R` = finite-dimensional right
`R`-modules (`k`-linear functors `R^op -> mod k` of finite total dimension);
every such module has finite support.

`G` a group of `k`-linear automorphisms of `R` acting freely on objects, with
the action admissible in the sense of Gabriel, so the orbit category
`A = R/G` is again locally bounded and the projection `F: R -> A` is a Galois
covering with group `G`.  When `A` has finitely many objects it is the basic
finite-dimensional algebra we care about.

`F_lambda: mod R -> mod A` is the push-down,

```text
(F_lambda M)(a) = direct sum over x in F^{-1}(a) of M(x).
```

Write `{}^g M` for the twist of `M` by `g in G`.

The properties used are exactly the standard ones.

- **(P1)** `F_lambda` is `k`-linear and exact, and preserves finite dimension.
  Both hold because `F_lambda` is computed pointwise on the fibres.
- **(P2)** `F_lambda M = 0` implies `M = 0`.  Again pointwise.
- **(P3)** (covering-functor property) For `M, N in mod R`,

  ```text
  Hom_A(F_lambda M, F_lambda N)  ~=  direct sum over g in G of Hom_R({}^g M, N)
                                 ~=  direct sum over g in G of Hom_R(M, {}^g N),
  ```

  naturally, all sums finite.  The identification `F_lambda({}^g M) = F_lambda M`
  is canonical, and under it every `phi in Hom_A(F_lambda M, F_lambda N)` is
  uniquely `phi = sum_{g in S} F_lambda(phi_g)` with `S` finite and
  `phi_g in Hom_R({}^g M, N)`; dually with `phi_g in Hom_R(M, {}^g N)`.
- **(P4)** If `R` is locally representation-finite and `G` acts freely on
  `ind R`, then `F_lambda` preserves indecomposability, `F_lambda X ~= F_lambda Y`
  iff `Y ~= {}^g X` for some `g`, and every indecomposable `A`-module is
  `F_lambda X` for some `X in ind R`.  Hence `F_lambda` induces a bijection
  `ind R / G  ~=  ind A`.

(P1)--(P3) hold for any Galois covering with `G` acting freely on objects;
(P4) is the locally-representation-finite theorem.  In the universal-cover
application `G = pi_1(Gamma_A)` is a **free** group, hence torsion-free, which
is what makes the freeness hypothesis in (P4) available.  Exact locators for all
four, and for the freeness chain, are pinned in
`2026-07-25-101450-covering-literature-pin.md` (Gabriel 3.2, 3.5, 3.6 and its
proof of c); Bongartz--Gabriel 3.2 and 4.2).  The transfer argument below uses
them as stated and nothing else.

Conventions for closure are the thread conventions.  For `C` a set of
indecomposables, `add C` is the additive closure, `Fac(add C)` the quotients of
**finite direct sums** of members of `C`, `Sub(add C)` the dual.  `C` is
quotient-closed if `ind Fac(add C) = C`, submodule-closed if
`ind Sub(add C) = C`.  `L_Q`, `L_S` denote these families.  Collective
generation is essential and is what the argument below respects: the surjection
is allowed to come from a direct sum, not from a single module.

`G` acts on `ind R` by twisting, hence on `L_Q(R)` and `L_S(R)`, because each
`{}^g(-)` is an auto-equivalence of `mod R`.  Write `L_Q(R)^G`, `L_S(R)^G` for
the fixed subposets, i.e. the `G`-stable closed families.  For `G`-stable
`C~` subset of `ind R` put

```text
Phi(C~) = { F_lambda X  :  X in C~ }  subset of  ind A.
```

## Lemma 1 (add-reflection)

Let `C~` be a `G`-stable subset of `ind R` and `Z in mod R`.  Then

```text
F_lambda Z in add Phi(C~)   <=>   Z in add C~.
```

*Proof.*  `(<=)` is additivity of `F_lambda`.  `(=>)`: write
`Z = direct sum of Z_i` with `Z_i` indecomposable.  By (P4) each `F_lambda Z_i`
is indecomposable, and `F_lambda Z = direct sum of F_lambda Z_i`.  By
Krull--Schmidt in `mod A`, each `F_lambda Z_i` is a summand of an object of
`add Phi(C~)`, so `F_lambda Z_i ~= F_lambda X` for some `X in C~`.  By (P4)
again `Z_i ~= {}^g X` for some `g`, and `C~` is `G`-stable, so `Z_i in C~`.  ∎

## Lemma 2 (Phi is a graded bijection of subsets)

`Phi` is an inclusion-preserving bijection

```text
{ G-stable subsets of ind R }  -->  { subsets of ind A },
```

with inverse `D |-> { X in ind R : F_lambda X in D }`, and
`|Phi(C~)| = |C~ / G|`.

*Proof.*  Immediate from the bijection `ind R / G ~= ind A` of (P4): `G`-stable
subsets of `ind R` are exactly the preimages of subsets of `ind R / G`.  Both
directions preserve inclusion.  ∎

## Theorem (push-down transfer)

Let `C~` be a `G`-stable subset of `ind R`.  Then

1. `C~` is quotient-closed in `mod R`  **iff**  `Phi(C~)` is quotient-closed in
   `mod A`;
2. `C~` is submodule-closed in `mod R`  **iff**  `Phi(C~)` is submodule-closed
   in `mod A`.

*Proof of 1, direction `<=`.*  Assume `Phi(C~)` quotient-closed.  Let
`N~ in ind R` and `pi~ : M~ ->> N~` with `M~ in add C~`.  Apply `F_lambda`:
by (P1) it is exact, so `F_lambda pi~` is surjective; `F_lambda M~ in add Phi(C~)`
by Lemma 1, and `F_lambda N~ in ind A` by (P4).  Hence
`F_lambda N~ in ind Fac(add Phi(C~)) = Phi(C~)`, so `N~ in C~` by Lemma 1.

*Proof of 1, direction `=>`.*  Assume `C~` quotient-closed.  Let `N in ind A`
with a surjection `pi : M ->> N`, `M in add Phi(C~)`.  By Lemma 1 and (P4)
choose `M~ in add C~` and `N~ in ind R` with `F_lambda M~ = M`,
`F_lambda N~ = N`.  By (P3) write

```text
pi = sum_{g in S} F_lambda(pi_g),      S finite,  pi_g : {}^g M~ -> N~,
```

using `F_lambda({}^g M~) = F_lambda M~ = M`.  Put

```text
M~' = direct sum over g in S of {}^g M~,        pi' = (pi_g)_{g in S} : M~' -> N~.
```

Because `C~` is `G`-stable and `M~ in add C~`, every `{}^g M~` lies in `add C~`,
so `M~' in add C~`.  **This is the only place `G`-stability is used, and it is
what lets a single map downstairs be answered by a direct sum upstairs.**

`pi'` is surjective.  Indeed `F_lambda M~' = M^{|S|}` and
`F_lambda(pi') = (F_lambda pi_g)_g`, whose image is
`sum_g im(F_lambda pi_g)`, which contains `im(sum_g F_lambda pi_g) = im pi = N`.
By exactness `F_lambda(im pi') = im(F_lambda pi') = N = F_lambda N~`, so
`F_lambda(N~ / im pi') = 0`, so `N~ / im pi' = 0` by (P2).

Thus `N~ in Fac(add C~)` and `N~` is indecomposable, so `N~ in C~` by
hypothesis, and `N = F_lambda N~ in Phi(C~)`.

*Proof of 2.*  Dual.  `(<=)` is exactness plus Lemma 1 as before.  `(=>)`: given
`iota : N >-> M` with `M in add Phi(C~)` and `N in ind A`, lift to
`M~ in add C~`, `N~ in ind R`, and by the second form of (P3) write
`iota = sum_{g in S} F_lambda(iota_g)` with `iota_g : N~ -> {}^g M~`.  Put
`M~' = direct sum over g in S of {}^g M~ in add C~` and
`iota' = (iota_g)_{g in S} : N~ -> M~'`.  By exactness,

```text
F_lambda(ker iota') = ker(F_lambda iota') = intersection_g ker(F_lambda iota_g)
                      subset of  ker(sum_g F_lambda iota_g) = ker iota = 0,
```

so `ker iota' = 0` by (P2).  Hence `N~ in Sub(add C~)`, so `N~ in C~`, so
`N in Phi(C~)`.  ∎

## Corollary (reduction of graded OP)

Under the hypotheses above, `Phi` restricts to isomorphisms of posets

```text
L_Q(R)^G  ~=  L_Q(A),          L_S(R)^G  ~=  L_S(A),
```

with `|Phi(C~)| = |C~ / G|`.  Therefore, with the orbit grading,

```text
R_Q(A;q) = sum over C~ in L_Q(R)^G of q^{|C~ / G|},
R_S(A;q) = sum over C~ in L_S(R)^G of q^{|C~ / G|},
```

and graded OP for `A` is **equivalent** to the equivariant orbit-graded
identity for `R`:

```text
sum_{C~ in L_Q(R)^G} q^{|C~/G|}  =  sum_{C~ in L_S(R)^G} q^{|C~/G|}.       (EQ)
```

`R^op` is locally bounded with the same `G`-action, `A^op = R^op / G`, and
`L_S(R) ~= L_Q(R^op)` `G`-equivariantly, so the thread's opposition convention
`R_S(A;q) = R_Q(A^op;q)` transfers verbatim: (EQ) is exactly equivariant OP
upstairs.

## What this buys, and what it does not

**Bypasses Gate A.**  No closure criterion for the cyclic (non-directed) algebra
`A` is needed anywhere.  Claims 111--113, 117--118 tried to extend the
Hom-order/mesh criterion past representation-directedness and stalled at a
residue that is genuinely non-directed.  The transfer theorem does not touch
that residue: it moves the question upstairs *before* any criterion is applied.

**Puts the problem in the directed world.**  For `A` standard
representation-finite, the universal Galois cover `R` is locally bounded,
locally representation-finite, simply connected, hence locally
representation-directed.  That is the scope of claim 124.

**It is a reduction, not a proof.**  Two things remain.

- The finite Bruhat packaging of claim 124 does not survive verbatim: when `G`
  is infinite `ind R` is infinite, so `w_R` has infinite length and the
  kept-size grading `q^{|C|}` is replaced by the orbit grading `q^{|C~/G|}`,
  which stays finite (bounded by `|ind A|`).  A `G`-periodic, orbit-graded form
  of the sorted-support description is needed.  This is stratum **S3**, the crux.
- The `G`-equivariant refinement.  Claim 124 gives a size-preserving bijection
  `L_Q -> L_S` for finite directed algebras.  (EQ) needs a bijection that is
  `G`-equivariant and orbit-count preserving.  The claim-124 bijection is
  built from left-sorted versus colexicographically right-sorted supports of a
  reduced word; whether that construction commutes with the `G`-action is not
  known and is the first thing S3 must settle.

**Hypothesis inventory.**  The theorem itself needs only (P1)--(P4).  It does
not need `R` directed, does not need `A` representation-finite beyond what (P4)
requires, and does not need `k` algebraically closed.  Algebraic closedness and
standardness enter only when one wants the universal cover to exist with the
stated properties (S0).

## Computational control

`experiments/op-invariance/covering_transfer_control.py`, output
`data/op-invariance/covering_transfer_control.json`.  Engine: the Rust QPA port
through `import qpa`.  Field `GF(3)`.

The script builds finite Galois coverings `R = kQ/rad^l -> A = k(Q/G)/rad^l`
from a free action of a cyclic `G` on a quiver `Q`, and checks **every clause**
of Lemma 2 and the theorem:

- `G` acts freely on `ind R` (verified, not assumed);
- `F_lambda` preserves indecomposability, is constant on `G`-orbits, and induces
  a bijection `ind R / G -> ind A`;
- `L_Q(R)^G` maps onto `L_Q(A)` **as a set of subsets**, exactly, and likewise
  for `L_S`;
- the orbit-graded enumerators upstairs equal the kept-size enumerators
  downstairs.

Module theory is QPA's own: `AllIndecModulesOfLengthAtMost` for `ind`,
`TraceOfModule` (`right_fac_approximation`) for `t_Y(X)`, `RejectOfModule`
(`reject_of`) for `r_Y(X)`, `IsomorphicModules` for identification, and the
checked constructor `module_from_integer_matrices` for the twist and the
push-down.  Closure uses collective generation as it must:
`t_C(X) = sum_{Y in C} t_Y(X)` and `r_C(X) = intersect_{Y in C} r_Y(X)`.

**Engine self-test.**  Peak `A_3` (`1 -> 2 <- 3`) returns `|L_Q| = 24`, and the
deliberately wrong single-module criterion returns 26 — reproducing the recorded
regression fixture, so the closure engine on the QPA port is calibrated against
the known failure mode before it is trusted.

**Scope: all 14 coverings below, complete, no sampling.**  All pass.

Cyclic Nakayama `Lambda(m*n,l) -> Lambda(n,l)` (bases self-injective, hence
**not** representation-directed — exactly the open class):

| covering | `G` | `ind R` | `ind A` | `R_Q(A) = R_S(A)` |
| --- | --- | --- | --- | --- |
| `Lambda(4,2) -> Lambda(2,2)` | `Z/2` | 8 | 4 | `1,2,3,2,1` |
| `Lambda(4,3) -> Lambda(2,3)` | `Z/2` | 12 | 6 | `1,2,3,4,3,2,1` |
| `Lambda(6,2) -> Lambda(3,2)` | `Z/2` | 12 | 6 | `1,3,6,7,6,3,1` |
| `Lambda(6,3) -> Lambda(3,3)` | `Z/2` | 18 | 9 | `1,3,6,10,12,12,10,6,3,1` |
| `Lambda(6,3) -> Lambda(2,3)` | `Z/3` | 18 | 6 | `1,2,3,4,3,2,1` |
| `Lambda(6,4) -> Lambda(2,4)` | `Z/3` | 24 | 8 | `1,2,3,4,5,4,3,2,1` |
| `Lambda(6,4) -> Lambda(3,4)` | `Z/2` | 24 | 12 | `1,3,6,10,15,18,19,18,15,10,6,3,1` |
| `Lambda(9,3) -> Lambda(3,3)` | `Z/3` | 27 | 9 | `1,3,6,10,12,12,10,6,3,1` |
| `Lambda(8,3) -> Lambda(2,3)` | `Z/4` | 24 | 6 | `1,2,3,4,3,2,1` |

Radical-square-zero cycles with `G`-equivariant pendant vertices.  Here `Q` is
the `mn`-cycle with a pendant vertex at every `n`-th vertex and `rad^2 = 0`; the
bases are neither Nakayama nor self-injective, so the closure lattices are not
of the special Nakayama shape:

| covering | `G` | `ind R` | `ind A` | `R_Q(A) = R_S(A)` |
| --- | --- | --- | --- | --- |
| 4-cycle + pendants in `-> 2`-cycle + pendant | `Z/2` | 14 | 7 | `1,3,6,8,8,6,3,1` |
| 4-cycle + pendants out `-> 2`-cycle + pendant | `Z/2` | 14 | 7 | `1,3,6,8,8,6,3,1` |
| 6-cycle + pendants in `-> 3`-cycle + pendant | `Z/2` | 18 | 9 | `1,4,10,17,22,22,17,10,4,1` |
| 6-cycle + pendants in `-> 2`-cycle + pendant | `Z/3` | 21 | 7 | `1,3,6,8,8,6,3,1` |
| 6-cycle + pendants out `-> 2`-cycle + pendant | `Z/3` | 21 | 7 | `1,3,6,8,8,6,3,1` |

In every case `L_Q(R)^G` and `L_Q(A)` agree as sets of subsets under `Phi`
(not merely in cardinality), and the same for `L_S`, and the orbit grading
matches the kept-size grading.  Indecomposable enumeration is certified by
re-running one length above the bound and checking the count is unchanged.

This is a control, not evidence for the theorem: the theorem is proved above.
Its purpose is to catch a convention error in the push-down, the twist, the
orbit grading, or the closure engine before S2/S3 are built on top.

## Next

- **S0**: done for everything claim 131 uses; see
  `2026-07-25-101450-covering-literature-pin.md`.  Two items remain unpinned
  there and are flagged as such: a line-level locator for "`ind R~` is directed"
  and for simple connectedness of `R~` in the general form.
- **S2**: lift the Hom-order / mesh-matrix / per-position criteria (claims 92,
  93, 126, 128) to locally bounded locally representation-directed categories.
- **S3**: the `G`-equivariant orbit-count-preserving bijection, i.e. (EQ).

Date: 2026-07-12 21:57 JST
Agent: codex
Type: handoff

# Iyama's rejective-subcategory paper gives the exact OP dictionary, cancellation recursion, and Auslander-ideal formulation—but no left/right enumerative symmetry

## 1. Source and verdict

I checked the TeX source of Osamu Iyama,
*Rejective subcategories of artin algebras and orders*, arXiv:math/0311281v1
(17 November 2003), downloaded as

```text
references/items/arxiv/math-0311281v1/source/CHAIN.tex.
```

The paper is directly relevant and should be part of the OP proof language.
Its Proposition 1.5.2 identifies quotient-closed additive subcategories with
right rejective subcategories **using the full trace from all maps**, so it
respects the campaign's quotients-of-direct-sums convention exactly.  Its
Section 2 gives the correct one-object cancellation recursion, and its
Theorem 3.2 translates the problem to projectivity of coordinate idempotent
ideals in the Auslander algebra.

The paper does **not** state or prove that right and left rejective
subcategories are equinumerous, rank by rank or even in total.  It therefore
does not settle OP.  Its two-sided rejective theorem recovers the already-used
bi-closed/factor-algebra stratum, while its one-sided results give a sharper
normal form for the live problem.

## 2. Exact quotient/submodule dictionary

Iyama defines right rejective by the existence of a monic right approximation,
and left rejective dually by an epic left approximation; see `CHAIN.tex`,
lines 519--525.  Proposition 1.5.2 then says

```text
right rejective  <=>  closed under factor modules,
left rejective   <=>  closed under submodules,
```

at lines 534--538.

The proof is load-bearing for OP.  For a subcategory `C` and a module `X`,
Iyama takes

```text
X^- = sum_{Y in C, f:Y->X} f(Y).
```

This is the trace of the entire additive subcategory, not a test involving
one source at a time.  Since the sum is finite in the representation-finite
setting, `X^-` is a factor of a finite direct sum of objects of `C`.  Thus the
right adjoint is precisely the trace-submodule construction used in the OP
closure oracle.

After translating Iyama's left-module convention to the repository's right
modules, one obtains the exact polynomial restatement

```text
R_Q(A;q) = sum_{C right rejective in mod-A} q^{|ind C|},
R_S(A;q) = sum_{C left  rejective in mod-A} q^{|ind C|}.       (2.1)
```

Thus OP is the rank-by-rank equality of right and left rejective
subcategories of the finite module category.

## 3. Two-sided rejective is the annihilator/factor-algebra stratum

Iyama reserves “rejective” without a side for simultaneously right and left
rejective.  Theorem 1.6.1(1), `CHAIN.tex` lines 587--615, proves

```text
C rejective
<=> C is closed under factors and submodules
<=> C = mod(A/I) inside mod A for a factor algebra A/I.       (3.1)
```

This is exactly the bi-closed/annihilator theorem already used in the OP
localization reduction.  It is a useful primary citation for that dictionary,
but it compares neither one-sided fiber above `mod(A/I)`.

## 4. Direct-sum-safe cancellation recursion

For an additive subcategory `C`, Iyama defines

```text
F_C(X) = sum_{Y in C, f in rad(Y,X)} f(Y),
G_C(X) = D F_{DC}(DX),                                      (4.1)
```

at `CHAIN.tex` lines 771--776.  Deleting an indecomposable `X` with
`F_C(X) != X` is a right cancellation; the dual condition gives a left
cancellation.  Lines 778--797 prove the one-step rejective criterion.

For a factor-closed `C`, `F_C` stays inside `C`, and every right cancellation
remains factor-closed; dually for submodule closure (`CHAIN.tex`, lines
799--809).  Theorem 2.3.3 then proves that every successive cancellation
gives a complete right/left rejective chain and, conversely, every saturated
complete one-sided rejective chain arises in this way (`CHAIN.tex`, lines
811--821).

Consequently every `Q`-closed set can be built by successive deletions of a
current splitting-projective coordinate, and every `S`-closed set by the
dual splitting-injective recursion.  This is a canonical recursion engine,
but not a proof of (2.1): the paper gives no pairing of the two cancellation
trees.  Moreover, the OP ledger's hereditary `D4` control already shows that
the full right/left flag enumerators can differ, so equality cannot be
deduced merely by counting complete cancellation chains.

## 5. Auslander-algebra coordinate ideals

Let `G` be an additive generator of `mod-A`, and set

```text
Gamma = End_A(G)^op
```

so `Hom_A(G,-)` identifies `mod-A` with the category of finitely generated
projective **left** `Gamma`-modules.  A subset `C of ind A` corresponds to
the sum `e_C` of its primitive idempotents and the coordinate ideal

```text
I_C = Gamma e_C Gamma.
```

Iyama's general category/idempotent correspondence is at `CHAIN.tex`, lines
881--884.  Theorem 3.2(2), lines 886--895, then gives in this convention

```text
C is Q-closed/right rejective  <=> I_C is projective as a left Gamma-module,
C is S-closed/left rejective   <=> I_C is projective as a right Gamma-module.
                                                                  (5.1)
```

The proof at lines 913--920 also strengthens “projective” to

```text
I_C in add_Gamma(Gamma e_C)
```

on the Q side, and gives the dual statement on the S side.  Hence OP is
equivalent to the coordinate-ideal enumerator identity

```text
sum_{e: Gamma e Gamma left-projective}  q^{#primitive summands of e}
=
sum_{e: Gamma e Gamma right-projective} q^{#primitive summands of e}       (5.2)
```

for every Auslander algebra `Gamma` (global dimension at most two and
dominant dimension at least two).

The dominant-dimension hypothesis is essential: the existing
non-Auslander global-dimension-two witness in the OP ledger has unequal
left/right coordinate-ideal polynomials.  Iyama proves broad existence of
complete right and left rejective chains, but no identity like (5.2).

## 6. Best use in the campaign

The paper supplies three rigorous interfaces:

1. use `F_C/G_C` for a direct-sum-safe deletion--contraction recursion;
2. use `(5.2)` for any derived/Morita--Tachikawa or coordinate-mutation
   mechanism, with dominant dimension two explicitly retained;
3. localize over the simultaneous rejective subcategories `mod(A/I)` from
   (3.1), then compare only the faithful one-sided fibers.

The missing theorem is still a genuine one: dominant dimension at least two
must force equality of the **numbers** of left- and right-projective
coordinate ideals at every support size, without forcing the refuted
pointwise or flag-level correspondences.

## Proposed ledger changes

None without owner instruction.  If this audit is recorded, add Iyama
Proposition 1.5.2 and Theorem 3.2 as exact literature dictionaries for the
right/left rejective and coordinate-ideal formulations.  Do not mark OP, the
faithful identity, or any left/right counting statement `proved/literature`:
the paper contains no such enumerative symmetry.

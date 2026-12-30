# Beligiannis Lemma 6.19(3) implies the Nakayama conjecture

Date: 2026-08-06T21:03:20+09:00
Agent: codex
Thread: beligiannis-nakayama-audit
Status: proved/literature; direct proof reconstructed and side-audited

## Statement under audit

Let `A` be an Artin algebra and let `mod-A` denote the category of finitely
generated right `A`-modules. For `d >= 1`, let `Omega^d(mod-A)` be the full
subcategory of modules occurring as `d`-th syzygies. Define `B19_3(A)` to be
the conditional assertion printed as Beligiannis Lemma 6.19(3):

```text
If Omega^d(mod-A) is closed under extensions for every d >= 1,
then A is right Co-Gorenstein.
```

Let `NC(A)` be the fixed-algebra Nakayama assertion

```text
domdim(A) = infinity  =>  A is self-injective,
```

where dominant dimension is computed from the minimal injective resolution of
the right regular module `A_A`.

The claim proved here is the fixed-algebra implication

```text
B19_3(A) => NC(A).
```

Consequently, universal validity of Beligiannis Lemma 6.19(3) implies the
Nakayama conjecture for all Artin algebras. This pass does not assess whether
the proof printed for Lemma 6.19(3) is valid.

## Proof

Assume `B19_3(A)` and suppose `domdim(A) = infinity`. Write the minimal
injective resolution of the right regular module and a minimal projective
resolution of `D(A)` in right-module conventions as

```text
0 -> A -> I_0 -> I_1 -> I_2 -> ...,
... -> P_1(D(A)) -> P_0(D(A)) -> D(A) -> 0.
```

### 1. Infinite dominant dimension supplies the hypothesis of Lemma 6.19(3)

Fix `n >= 1`. Infinite dominant dimension says that every `I_k` is projective,
so

```text
pd(I_k) = 0 <= k                 for 0 <= k < n.
```

Kvamme--Marczinzik Theorem 17 gives

```text
id(P_k(D(A))) <= k               for 0 <= k < n.
```

Their Theorem 16 says that
`Omega^j(mod-A)` is extension closed for `1 <= j <= n` exactly when
`id(P_k(D(A))) <= k+1` for `0 <= k < n`. The stronger bounds above therefore
give extension closure through level `n`. Since `n` was arbitrary,

```text
Omega^d(mod-A) is extension closed for every d >= 1.
```

Apply `B19_3(A)`. This is the only use of the disputed Beligiannis lemma, and
it yields that `A` is right Co-Gorenstein.

### 2. Right Co-Gorenstein plus infinite dominant dimension forces splitting

Let `i: A -> I_0` be the injective envelope in the resolution above and put
`C = coker(i)`. Since all the later `I_j` are projective, the exact tail

```text
0 -> C -> I_1 -> I_2 -> ...
```

shows that `C` is an infinite right syzygy: `C in Omega^infinity(mod-A)`.

Beligiannis Proposition 6.17(2) states that right Co-Gorensteinness gives

```text
Omega^infinity(mod-A) subseteq {}^perp P_A,
```

where `P_A` is the category of finitely generated projective right modules.
Only its degree-one consequence is needed. Since `A_A` is projective,

```text
Ext_A^1(C,A) = 0.
```

Therefore the defining exact sequence

```text
0 -> A -> I_0 -> C -> 0
```

splits. Thus `A_A` is a direct summand of the injective module `I_0`, so `A_A`
is injective. Hence the Artin algebra `A` is self-injective. This proves
`NC(A)`.

## Definition and side audit

Every module in the proof is a right `A`-module, exactly as in Beligiannis's
section 6 and Kvamme--Marczinzik. No passage to `A^op` occurs. The
opposite-algebra switch in the repository's handout notation
`KMC_L(A)=CoGC_R(A^op)` concerns translation to a left injective-resolution
formulation; it is not part of the direct implication proved here.

Kvamme--Marczinzik add an extension-closure condition to their modern
definition of Co-Gorensteinness. This does not create a gap in the final
splitting step: Beligiannis Proposition 6.17(2) explicitly gives the required
containment for his original right Co-Gorenstein condition, and the
Kvamme--Marczinzik proof of the degree-one containment uses only full
faithfulness of the costabilization functor, which is already present in the
original condition.

## Sources and locators

1. Apostolos Beligiannis, *The Homological Theory of Contravariantly Finite
   Subcategories: Auslander--Buchweitz Contexts, Gorenstein Categories and
   (Co-)Stabilization*, Communications in Algebra 28 (2000), 4547--4596,
   DOI 10.1080/00927870008827105. Published page 4591 contains Proposition
   6.17(2) and Lemma 6.19(3); the load-bearing formulas were visually checked
   against
   `references/derived/pages/beligiannis-homological-theory-2000/paper_p45.png`.
2. Sondre Kvamme and René Marczinzik, *Co-Gorenstein algebras*,
   arXiv:1805.00274v2. The right-module conventions and conjecture are at TeX
   lines 233--269; Theorems 16--17 are at lines 603--639; Proposition 18 and
   its splitting proof are at lines 642--663; and the needed infinite-syzygy
   orthogonality is at lines 542--553.

The second source states the exact conclusion as Proposition 18(iii). The proof
above expands its two compressed steps and makes the fixed-algebra and module
side explicit.

## Canonical implications

- Mark the implication from Beligiannis Lemma 6.19(3) to `NC` as
  `proved/literature` in the focused thread.
- Keep Lemma 6.19(3) itself `unverified`; this conditional implication does not
  prove the antecedent.
- Do not add a duplicate claim: the graph edge is already owned by
  `homological-implications:9`.

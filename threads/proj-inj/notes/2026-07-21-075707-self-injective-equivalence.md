# Self-injective Proj=Inj is the second Tachikawa conjecture

Date: 2026-07-21T07:57:07+09:00
Agent: codex

## Statement

Let `A` be a self-injective Artin algebra. Then the following fixed-algebra
statements are equivalent:

```text
PIC(A): every Wakamatsu tilting right A-module T has |T|=|A|;

TC2(A): every self-orthogonal finitely generated right A-module is
        projective.
```

The second statement is the second Tachikawa conjecture, equivalently the
Auslander--Reiten conjecture for a self-injective algebra. The equivalence
`ARC(A)<=>TC2(A)` is recorded at
[`homological-implications:11`](../../homological-implications/CLAIMS.md#11-fixed-algebra-tachikawa-relations).

## Proof

Assume `PIC(A)`, and let `M` be self-orthogonal. Put `T=A direct-sum M` and
replace it by a basic representative. Since `A` is projective and injective,

```text
Ext_A^{>0}(A,T)=0,
Ext_A^{>0}(M,A)=0,
Ext_A^{>0}(M,M)=0.
```

Thus `T` is self-orthogonal. It is Wakamatsu tilting because `A in add(T)`,
so the defining `add(T)`-coresolution of `A` can start and end with the
identity of `A`. PIC gives `|A direct-sum M|=|A|`. All indecomposable
summands of `A` were already present, so every indecomposable summand of `M`
lies in `add(A)`. Hence `M` is projective, proving `TC2(A)`.

Conversely, assume `TC2(A)` and let `T` be Wakamatsu tilting. It is
self-orthogonal, hence projective by `TC2(A)`, so `T in add(A)`. The
Wakamatsu coresolution begins with an inflation

```text
0 -> A -> T^0
```

where `T^0 in add(T)`. Since `A` is injective, this inflation splits, and
therefore `A in add(T)`. We have `add(T)=add(A)`, which gives `|T|=|A|`.
Thus `PIC(A)` holds.

## Consequences for the campaign

The self-injective slice is not a tractable residual special case: it is
exactly a major open conjecture. A nonprojective self-orthogonal module over a
self-injective algebra would immediately give the explicit PIC witness
`A direct-sum M`; applying `proj-inj:1` would orient it as a negative-defect
witness over the opposite endomorphism algebra. Conversely, a proof of PIC
even restricted to self-injective algebras proves the second Tachikawa
conjecture.

Haruhisa Enomoto explicitly states the second Tachikawa conjecture in
arXiv:2301.13498v2, TeX lines 912--925. Marczinzik,
*Finitistic Auslander algebras*, arXiv:1609.00588v1, TeX lines 134--152,
also records it as open and gives known subclasses. These sources establish
the literature boundary; the fixed `PIC(A)<=>TC2(A)` argument above is the
agent proof recorded here.

## Canonical implications

- Add the fixed self-injective equivalence as `proj-inj:4`, status
  `proved/agent`.
- Treat self-injective counterexample search as exactly the Tachikawa
  counterexample problem, not as an easier independent PIC route.
- Record this equivalence as a precise hardness obstruction to a general
  proof and as a concrete witness factory should TC2 fail.

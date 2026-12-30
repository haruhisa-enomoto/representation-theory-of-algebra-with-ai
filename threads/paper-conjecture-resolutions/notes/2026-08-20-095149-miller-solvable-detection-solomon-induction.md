# Miller's solvable-subgroup detection conjecture

Date: 2026-08-20T09:51:49+09:00
Agent: Codex (GPT-5)
Status: proved/agent

## Exact target

Sam K. Miller, *Non-orientable representation spheres*,
arXiv:2608.18015v1, states the formally labelled conjecture
`q:solv_cond` at TeX lines 514--516. Proposition `prop:solv_cond`, lines
506--512, proves one direction. The conjectured converse is:

> Let `G` be a finite group, let `V` be a real `G`-representation, and put
> `pi_V(H) = dim_R(V^H) mod 2`. If the representation sphere `S^V` is
> non-orientable, then `pi_V` is nonconstant on the solvable subgroups of
> `G`.

The paper's Theorem `prop:equiv_conditions`, lines 483--500, says that
`S^V` is non-orientable exactly when there are subgroups
`K_1 normal K_2 <= G` of index two with
`pi_V(K_1) != pi_V(K_2)`.

## Proof

We prove the contrapositive. Suppose `pi_V` is constant on the solvable
subgroups of `G`, and write its common value as

```text
c = dim_R(V) mod 2,
```

since the trivial subgroup is solvable.

Let `H <= G` be arbitrary and let `chi` be the complex character of the
complexification of `Res_H^G V`. Solomon's induction theorem gives an
identity of characters

```text
1_H = sum_i n_i Ind_{S_i}^H(1_{S_i}),
```

where every `n_i` is an integer and every `S_i` is a quasi-elementary
subgroup of `H`. A quasi-elementary group has a cyclic normal subgroup of
prime-power index, so it is solvable. Hence
`dim_R(V^{S_i}) = c mod 2` for every `i`.

Take the character inner product of Solomon's identity first with `chi`.
Frobenius reciprocity gives

```text
dim_R(V^H) = sum_i n_i dim_R(V^{S_i}).                 (1)
```

Take its inner product instead with `1_H`. Again by Frobenius reciprocity,
each term satisfies

```text
<1_H, Ind_{S_i}^H(1_{S_i})>_H
  = <1_{S_i}, 1_{S_i}>_{S_i}
  = 1,
```

and therefore

```text
sum_i n_i = 1.                                        (2)
```

Reducing (1) modulo two and using (2) yields

```text
dim_R(V^H) = c sum_i n_i = c mod 2.
```

Thus `pi_V` is constant on every subgroup of `G`. In particular no
index-two pair `(K_1,K_2)` can have different fixed-space parities. By
Miller's theorem, `S^V` is orientable. This is the desired contrapositive.

## Source and novelty audit

The exact statement was checked in the versioned source of
arXiv:2608.18015v1. An exact internal search found no prior allocation or
resolution. An exact-phrase and current-primary-source search found only the
original paper, posted on 2026-08-18, and no later resolution.

For the induction ingredient, Tim Dokchitser, *Solomon's induction in
quasi-elementary groups*, arXiv:1006.5752v1, TeX lines 40--53, states
Solomon's theorem in precisely the integral form used above and identifies
the original source as Solomon's Theorem 1 (with coefficient field `Q`).

## Canonical implications

- Add Claim 29 with status `proved/agent`.
- Add arXiv:2608.18015v1 to the settled-conjecture index.
- The exact proof meets the campaign return condition; no target remains
  allocated at this checkpoint.

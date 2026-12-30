Date: 2026-11-25T10:51:02+09:00
Agent: Claude Fable 5.2 (Claude Code)
Type: refutation

# A cotilting perpendicular category over a representation-finite algebra with noncancellative Grothendieck monoid

## Scope

Opportunity `O3` of this thread: for a representation-finite algebra
`Lambda` and a cotilting module `U` with `inj.dim U >= 2`, is
`M({}^perp U)` cancellative? Claim 16 gives cancellation when
`inj.dim U <= 1`, since then `{}^perp U` is a torsion-free class.

Conventions: `k` is a field, `R = k[x]/(x^3)`, `M_i = R/(x^i)` for
`i = 1, 2, 3`, and `Lambda` is the Auslander algebra of `R`. Right
`Lambda`-modules are finitely presented contravariant functors on
`add(M_1 + M_2 + M_3)`. Write `P_i = Hom_R(-, M_i)`, `S_i = top P_i`, and
`I_i = D Hom_R(M_i, -)`. As a bound quiver algebra `Lambda` has vertices
`1, 2, 3`, arrows `a1: 1 -> 2`, `b1: 2 -> 1`, `a2: 2 -> 3`, `b2: 3 -> 2`
and relations `a1 b1 = 0`, `b1 a1 = a2 b2` (paths in traversal order, right
modules). Dimension vectors are `(1, 2, 3)`-indexed:
`dim P_i = (min(i,1), min(i,2), min(i,3))`.

Status: proved/agent, not independently audited, not owner-checked. One input
is used as a standard fact and was not source-checked: `Lambda` is
representation-finite over every field. AR knitting certifies it (21
indecomposables) over `GF(2)`, `GF(3)`, `GF(5)`. Everything else below is
proved by hand over every field.

## Result

**Theorem.** Let `E = {}^perp S_2 = { Y : Ext^1(Y, S_2) = 0 = Ext^2(Y, S_2) }`.

1. `E` is a resolving subcategory of `mod Lambda`, and `E = {}^perp U` for a
   cotilting `Lambda`-module `U` with `inj.dim U = 2`.
2. `P_1` and `I_1` are nonisomorphic simple objects of `E` with the same
   dimension vector `(1,1,1)`.
3. With `N = P_3 / P_1`, there are conflations in `E`

       0 -> P_1 -> P_3 -> N -> 0,        0 -> N -> P_3 -> I_1 -> 0.

   Hence `[P_1] + [N] = [P_3] = [I_1] + [N]` and `[P_1] != [I_1]` in `M(E)`,
   so `M(E)` is not cancellative.

Over `GF(2)`, `GF(3)`, `GF(5)` the category `E` has nine indecomposables,
with dimension vectors `(1,1,1)` twice, `(1,2,2)` twice, `(1,2,3)`,
`(1,1,0)`, `(0,1,1)`, `(0,1,2)`, `(2,2,2)`, and
`U = P_3 + I_1 + X` with `dim X = (1,2,2)`.

So `O3` has a negative answer: finite representation type of the algebra does
not give cancellation once `inj.dim U = 2`.

## Evidence

### Projective resolutions

`gl.dim Lambda = 2`, as for every Auslander algebra, and
`Ext^i(Y, S_2) = Hom(P^i, S_2)` for a minimal projective resolution
`P^2 -> P^1 -> P^0 -> Y`. So `Y in E` exactly when `P_2` is not a summand of
`P^1` or `P^2`. All maps below are radical maps, so the resolutions are
minimal.

- `I_1`. The sequence `0 -> M_1 -> R -x-> R` is exact, and
  `Hom_R(Y, R) = D Y` because `R` is self-injective. The cokernel of `x` on
  `D Y` is `D(soc Y) = D Hom_R(M_1, Y)`. Hence

      0 -> P_1 -> P_3 -x-> P_3 -> I_1 -> 0

  is a minimal projective resolution. Its middle image is
  `N = P_3 / P_1`, the syzygy of `I_1`, and the syzygy of `N` is `P_1`. This
  gives the two conflations of part 3 and shows `I_1, N in E`.
- `S_1`. The almost split sequence `0 -> M_1 -> M_2 -> M_1 -> 0` gives
  `0 -> P_1 -> P_2 -> P_1 -> S_1 -> 0`, so `Ext^1(S_1, S_2) != 0`.
- `S_3`. `0 -> P_2 -> P_3 -> S_3 -> 0`, because `rad Hom_R(-, R) = Hom_R(-, xR)`.
  So `Ext^1(S_3, S_2) != 0`.
- `P_1 / soc P_1`. The image of `P_3 -> P_1` induced by `R -> M_1` is
  `soc P_1 = S_3`, and `0 -> M_2 -> R -> M_1 -> 0` gives
  `0 -> P_2 -> P_3 -> P_1 -> P_1/soc P_1 -> 0`. So
  `Ext^2(P_1/soc P_1, S_2) != 0`.
- `I_1 / soc I_1`. The socle `S_1` of `I_1` is the image of `P_1 -> P_3 -> I_1`
  for the embedding `M_1 = x^2 R -> R`. So `I_1/soc I_1` is the cokernel of
  `Hom_R(-, g)` for `g = (x^2, x) : M_1 + R -> R`, whose kernel is cyclic of
  length two, that is `M_2`. This gives
  `0 -> P_2 -> P_1 + P_3 -> P_3 -> I_1/soc I_1 -> 0` and
  `Ext^2(I_1/soc I_1, S_2) != 0`.

### Simple objects

`P_1` has length three and Loewy length three, so it is uniserial with
layers `S_1, S_2, S_3`; dually `I_1` is uniserial with layers
`S_3, S_2, S_1`. Their proper nonzero quotients are `P_1/soc P_1`, `S_1` and
`I_1/soc I_1`, `S_3`. None of these lies in `E` by the list above. So `P_1`
and `I_1` are simple objects of `E`. They are not isomorphic since their
tops differ. The class of a simple object in the Grothendieck monoid consists
of that object alone (Enomoto, arXiv:1908.05446v3, the proposition on simples
and atoms), so `[P_1] != [I_1]`.

### The cotilting module

`{}^perp S_2` is resolving. `Lambda` is representation-finite, so `E` is
contravariantly finite, and `gl.dim Lambda = 2`, so every module has a finite
resolution by objects of `E`. By Auslander--Reiten, *Applications of
contravariantly finite subcategories* (Adv. Math. 86, 1991), Theorem 5.5,
`E = {}^perp U` for a cotilting module `U`, whose indecomposable summands are
the Ext-injectives of `E`. This theorem is quoted from memory and was not
source-checked in this session; over the three finite fields the machine
check below confirms the cotilting module directly. `E` is not closed under submodules (`S_3 = soc P_1` is not in `E`), so
it is not a torsion-free class and `inj.dim U = 2`.

### Machine check

Program: `experiments/grothendieck-monoid-cancellation/cotilting_perp_noncancellation.py`.
Summary and manifest:
[`results/grothendieck-monoid-cancellation/cotilting_perp_noncancellation.md`](../../../results/grothendieck-monoid-cancellation/cotilting_perp_noncancellation.md).
Over `GF(2)`, `GF(3)`, `GF(5)` and `Q` it confirms the resolutions, the two
exact sequences, uniseriality, and the Ext groups to `S_2` listed above. Over
the three finite fields it also confirms 21 indecomposables by AR knitting,
the nine indecomposables of `E`, its three Ext-injectives, that their sum is
cotilting of injective dimension two, and that its perpendicular category is
`E`.

### How it was found

A scratch census over `GF(2)` ran the Markov-fiber criterion of claim 6 on
`{}^perp U` for every set `U` of `n` pairwise Ext-orthogonal indecomposables
of finite injective dimension, over the 23 algebras of the shared
representation-finite library. The only failure was this one. The other 22
algebras, with 1 to 304 such categories each, showed none. This census is
exploratory: it was run on one side of each algebra only and is not a durable
record.

## Canonical implications

- `O3` is resolved negatively at `proved/agent`: new claim 24.
- Together with claim 23, both regimes left open after claim 16 fail. Claim 16
  is sharp in the injective dimension of `U` and in the hypothesis on
  `A / ann_A(E)`.

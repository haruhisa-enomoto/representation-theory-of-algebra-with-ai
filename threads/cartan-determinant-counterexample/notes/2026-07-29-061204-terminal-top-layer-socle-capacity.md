# Terminal top layers are absorbed by the preceding projective socle

Date: 2026-07-29T06:12:04+09:00

Agent: codex

Status: proved/agent; finite `D29/G6` impact verified computationally

## Statement

Work on one fixed module side over a split basic finite-dimensional algebra
with two vertices and a loopless quiver. Let `J` be the radical, let
`P_0,P_1` be the indecomposable projectives, and suppose their Loewy lengths
are distinct. Write `P_l` for the shorter projective, `P_t` for the longer
one, and `L=LL(P_t)`.

Consider a terminal part of a minimal projective resolution in degree
`n>=2`:

```text
0 -> P_l^m -> P_l^a + P_t^x -> Q_(n-2) -> ...
```

Assume, as in Claim 43's terminal rank-two situation, that the terminal
projective contains only `P_l`. If the deepest layer of `P_t` is supported
at `S_j`, put

```text
v_j=[J^(L-1)P_t:S_j],
sigma_j=[soc(P_l):S_j].
```

Then

```text
x v_j <= m sigma_j.                                      (1)
```

This terminal inequality has a profile-only upper bound. Let

```text
q_j=#(arrows j->1-j),
H_r(k,l)=[J^r P_l/J^(r+1)P_l:S_k].
```

When `q_j>0`,

```text
sigma_j
 <= dim(P_l e_j)
    - sum_(r>=1) ceil(H_r(1-j,l)/q_j)
 =: sigma_hat_j.                                         (2)
```

Consequently every such terminal Betti pair satisfies

```text
v_j beta_(n-1,t) <= sigma_hat_j beta_(n,l).              (3)
```

The statements hold on the opposite module side after replacing the algebra
by its opposite. They are characteristic-free.

## Absorption of the deepest layer

Let

```text
d_n:P_l^m -> P_l^a + P_t^x,
d_(n-1):P_l^a + P_t^x -> Q_(n-2)
```

be the two displayed differentials. Minimality and `n>=2` give

```text
im d_(n-1) <= Q_(n-2)J.
```

Therefore

```text
d_(n-1)(P_t^x J^(L-1)) <= Q_(n-2)J^L=0.
```

Exactness places `P_t^x J^(L-1)` inside `im d_n`. Since `d_n` is injective,
its inverse image is a semisimple submodule of `P_l^m`, hence lies in
`soc(P_l^m)`. Comparing the multiplicity of `S_j` proves (1).

For terminal degree one the same argument is valid for a simple resolution,
but not for an arbitrary module without an additional hypothesis on the
projective cover. The maintained screen therefore uses the uniform safe scope
`n>=2`; its actual terminal degrees are at least four.

## Filtered projective-socle capacity

Choose arrows `alpha_1,...,alpha_(q_j)` from `j` to `1-j`. Right
multiplication gives the combined map

```text
Phi_j:P_l e_j -> (P_l e_(1-j))^(q_j).
```

Because the quiver is loopless with two vertices and the arrows generate the
radical,

```text
ker Phi_j=soc(P_l)e_j.
```

In radical degree `r-1`, the coordinate images of `Phi_j` span the entire
degree-`r` layer at vertex `1-j`: every positive-length path ending there
factors through its final arrow. Hence at least one coordinate has rank at
least

```text
ceil(H_r(1-j,l)/q_j),
```

so the rank of the combined graded map has at least that value. Ranks from
distinct radical degrees add. Thus

```text
rank Phi_j >= sum_(r>=1) ceil(H_r(1-j,l)/q_j).
```

Rank-nullity and the description of the kernel prove (2). Combining (1) and
(2) proves (3).

If the computed `sigma_hat_j` is negative, the radical-layer profile itself
is impossible; this is an immediate closure rather than an exceptional
software condition. If `q_j=0`, the maintained certificate records the block
as inapplicable and does not divide by zero.

## Exact finite impact

The theorem was first tested on the 119 profiles in the exact current
`D29/G6`, `min(arrow_counts)<=2` Route-1 residual. It closes exactly nine and
leaves 110. All 54 infeasible individual degree systems within those nine
closures were checked by Z3 5.0.0 QF_LIA. The maintained
`cartan-campaign-route1-v10` implementation independently reproduced the same
nine profile IDs and validated every resulting closure artifact.

Full scope, commands, versions, and local machine-readable artifacts are in
[`rank-two-terminal-socle-d29-g6.md`](../../../results/cartan-determinant-counterexample/rank-two-terminal-socle-d29-g6.md).

The theorem does not close the current dimension-32 profile
`D32-S026-(3,3)-P2605`, nor any of the 41 dimension-32 profiles already sent
through the presentation pipeline. It therefore did not justify interrupting
the autonomous hunt.

## Canonical implications

- Add (1)--(3) to Claim 43's terminal package.
- Use (3) in every Route-1 individual finite-projective-dimension system.
- The exact current `D29/G6` residual is 110, not 119.
- Keep the autonomous dimension-32 hunt running; the screen has no observed
  leverage on its current presentation workload.

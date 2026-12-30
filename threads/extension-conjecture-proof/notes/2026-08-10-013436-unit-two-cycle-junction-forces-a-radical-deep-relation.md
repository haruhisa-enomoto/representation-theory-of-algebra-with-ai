# A unit two-cycle junction forces a radical-deep loop relation

Date: 2026-08-10T01:34:36+09:00
Agent: codex
Type: proof and multi-projective derivative obstruction

## Statement

Let `k` be a field, `d>=2`, and `B=k[t]/(t^d)`. Let `Lambda` be the
radical-square-zero oriented two-cycle

```text
1 --alpha--> 2 --beta--> 1,
alpha beta=beta alpha=0,
```

and put `Gamma=B tensor_k Lambda`. Use the bridge modules

```text
M=B tensor S_1^r,
P=(B tensor e_2 Lambda)^c,          c>=1,
U=M direct-sum P,
V=B tensor S_2^l.                                     (1)
```

Suppose that these occur in a finite-dimensional Morita context

```text
A_0=[ R  U ; V  Gamma ]
```

with forward and reverse pairings `phi` and `psi`. Assume:

- `R` is local, `a in rad(R)`, and `a` induces multiplication by `t` on
  the regular `B`-bimodule `Tor_1^Gamma(U,V)~=B` from both sides;
- forward multiplication is injective, with image `I subset R`;
- for some `q in P`, the first pure loop relation factors as

  ```text
  phi(q,v)=a^d.                                         (2)
  ```

Write

```text
psi(v,m)=g(t) beta.                                     (3)
```

Then, if `g(t)` is a unit of `B`,

```text
a^d in rad(R) I + I rad(R).                             (4)
```

The coefficient `g(t)` is exactly the scalar of the negative-cohomology
product

```text
H^(-2) tensor_B H^(-2) -> H^(-4).                       (5)
```

Consequently every realization of the Pagoda multiplication by this
alternating two-cycle packet forces (4). If the class of `a^d` is nonzero
in the bimodule top

```text
I/(rad(R)I+I rad(R)),                                   (6)
```

such a realization is impossible.

There is also a size consequence. Reduce the `a`-action on `P` modulo
`t`. If the vector `q` in (2) is not in `Pt`, then unit `g(t)` forces that
nilpotent matrix to have a Jordan chain of length at least `d`; in
particular

```text
c>=d.                                                    (7)
```

Thus the only escapes are already radical-deep relation data or a
projective correction whose multiplicity grows at least with the local
nilpotence index.

## The block matrix of the loop action

Choose a generator `m` of `M` and write elements of `P` as columns. As in
claim 44,

```text
Hom_Gamma(P,M)=0,
End_Gamma(M)=B,
Hom_Gamma(M,P)=B^c beta,
End_Gamma(P)=Mat_c(B).                                  (8)
```

Let `L` be left multiplication by `a` on `U`. The first equality in (8)
makes `P` invariant. The prescribed regular action on bridge Tor fixes the
`M`-diagonal entry of `L` to be `t`. Hence there are

```text
W in Mat_c(B),          s in B^c
```

such that

```text
L|_P=W,
L(m)=mt+s beta.                                          (9)
```

The external parameter `t` is central in `Gamma`, so it commutes with `W`
and the correction. Expanding the `d`-th power of the block triangular
matrix (9) gives

```text
L^d(m)=sum_(i=0)^(d-1) W^i s t^(d-1-i) beta.             (10)
```

Morita associativity applied to (2) and `m` gives a second expression:

```text
L^d(m)=a^d m=phi(q,v)m=q psi(v,m)=q g(t) beta.            (11)
```

Comparing (10)--(11) in the projective module yields

```text
q g(t)=sum_(i=0)^(d-1) W^i s t^(d-1-i).                 (12)
```

This is the multi-projective form of claim 44's derivative identity.

## Passing the identity through the forward pairing

For `x in P`, put

```text
rho(x)=phi(x,v) in I.
```

Left `R`-linearity, `Gamma`-balancing, and the regular right action on `V`
give

```text
rho(W^i x)=a^i rho(x),
rho(x t^j)=rho(x)a^j.                                   (13)
```

Apply `rho` to (12). If `g(t)` is represented by the polynomial
`g_tilde(a)` of degree less than `d`, equations (2) and (13) give

```text
a^d g_tilde(a)
 =sum_(i=0)^(d-1) a^i rho(s) a^(d-1-i).                 (14)
```

Every summand on the right belongs to
`rad(R)I+I rad(R)`, because `d-1>=1`. If `g(t)` is a unit, write
`g_tilde(a)=lambda+a h(a)` with `lambda in k^times`. The second term in

```text
a^d g_tilde(a)=lambda a^d+a^d a h(a)
```

belongs to `I rad(R)`. Equation (14) therefore forces (4).

For `c=1` and `R=k[a]/(a^(2d))`, the ideal `I=(a^d)` has nonzero bimodule
top. Thus (4) is impossible, recovering the nonunit conclusion of claim 44
without computing its exact coefficient.

## Projective-multiplicity pressure

Because `a` is nilpotent in the finite-dimensional local algebra `R`, its
action `W` on `P` is nilpotent. Reduce (12) modulo `t`. If `g(t)` is a
unit, its constant term `g_0` is nonzero, and

```text
q_bar g_0=W_bar^(d-1) s_bar.                             (15)
```

If `q notin Pt`, the left side of (15) is nonzero. Hence
`W_bar^(d-1)!=0`. A nilpotent `c by c` matrix with a nonzero
`(d-1)`-st power has `c>=d`, proving (7). If `q in Pt`, balancing in (2)
already puts `a^d` in `I rad(R)`, the radical-deep alternative.

## The Pagoda interpretation

The generator

```text
h=[m tensor alpha tensor v]
```

spans `H^(-2)~=Tor_1^Gamma(M,V)~=B`. Relative-bar multiplication gives

```text
h^2=g(t)
  [m tensor alpha tensor beta tensor alpha tensor v],    (16)
```

and the final word spans `H^(-4)~=Tor_3^Gamma(M,V)~=B`.
Thus (5) is an isomorphism exactly when `g(t)` is a unit. Claim 40's
Pagoda algebra `B[eta]` has this unit multiplication. Equations (4) and
(7) are therefore necessary conditions on every alternating-two-cycle
attempt to realize the minimal vector.

## Boundary exposed

Claim 44 closed the one-projective regular-ideal model. The present result
shows precisely how adding projective corrections can evade that proof:
unit reverse multiplication pushes the loop-power factorization out of the
bimodule top of the forward ideal, and a non-`t`-divisible factorization
requires a nilpotent projective chain of length at least `d`.

Condition (4) is not yet a contradiction to the Extension hypotheses. A
minimal quiver relation may have excursion part deep in the forward ideal;
minimality in the defining relation ideal is not the same as minimality as
an `R`-bimodule generator of `pAfAp`. Therefore the next proof would have
to connect claim 39's unique marked relation to the forward-ideal top, or
show that iterating the radical-deep factorization creates a marked return.
Merely increasing the projective multiplicity does not bypass this exact
obligation.

## Canonical implications

- Unit Pagoda multiplication over the alternating two-cycle forces the
  loop-power factorization into the radical bimodule layer of the forward
  ideal.
- A top-level loop-power factorization rules out every number of projective
  corrections in this periodic corner.
- A non-radical factorization needs at least `d` interacting projective
  corrections.

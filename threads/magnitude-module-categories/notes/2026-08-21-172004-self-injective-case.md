# The self-injective case from Riedtmann configurations

Date: 2026-08-21T17:20:04+09:00
Agent: Codex (GPT-5)

## Statement

Let `A` be a basic representation-finite self-injective bound path algebra
over an algebraically closed field.  Then

```text
chi(A-mod) >= rank(A),
```

and equality holds if and only if `A` is special biserial.

More precisely, suppose first that `A` is connected and nonsemisimple.  Write
its stable Auslander--Reiten quiver in Riedtmann form

```text
ZQ / <zeta tau^(-r)>,
```

where `Q` is a Dynkin tree with `d` vertices, `h_Q` is its Coxeter number,
and `zeta` is a diagram automorphism.  If `n=rank(A)`, then

```text
n = d r/(h_Q-1),
chi(A-mod)-n = 2(r-n)
              = 2r(h_Q-1-d)/(h_Q-1).                 (1)
```

## Counting the full Auslander--Reiten quiver

Riedtmann's description gives the stable Auslander--Reiten quiver as the
displayed quotient.  A fundamental domain has `r` translation layers.  Each
layer has `d` vertices and, since `Q` is a tree, `2(d-1)` stable arrows.
Consequently the stable quotient has

```text
E = rd                  nonprojective vertices,
A_st = 2r(d-1)          stable arrows.                (2)
```

The full Auslander--Reiten quiver is obtained from a stable configuration by
adding one projective vertex `c*` for each configuration orbit and the two
arrows

```text
c -> c* -> tau^(-1)c.
```

There are `n` projective vertices, so the full arrow count is

```text
A_AR = 2r(d-1)+2n.                                    (3)
```

The general magnitude identity `chi(A-mod)-n=2E-A_AR`, together with
(2)--(3), gives the first equality in (1).  Riedtmann's frequency formula is

```text
f_A=r/(h_Q-1),             n=d f_A,
```

which gives the second equality in (1).

For `Q=A_d`, one has `h_Q-1=d`, so the surplus is zero.  For the remaining
Dynkin trees it is positive:

```text
Q=D_d:  h_Q-1-d=d-3>0,
Q=E_6:  h_Q-1-d=5,
Q=E_7:  h_Q-1-d=10,
Q=E_8:  h_Q-1-d=21.
```

This proves the inequality and characterizes numerical equality by tree
class `A`.

## Equality and special biseriality

Deleting the projective vertices from an almost-split mesh leaves its
nonprojective middle summands in the stable translation quiver.  Thus
`beta(A)`, the maximum number of nonprojective middle summands, is the maximum
valency of the Dynkin tree `Q`.

For `Q=A_d` this maximum is at most two, so the representation-finite
criterion `beta(A)<=2` makes `A` special biserial.  Every tree of type `D` or
`E` has a trivalent vertex, producing a stable mesh with three nonprojective
middle summands.  Hence `beta(A)=3` and `A` is not special biserial.  This
matches the equality cases of (1).

For a disconnected self-injective algebra, apply the argument to each
nonsemisimple block.  Semisimple blocks have zero surplus, and magnitude,
rank, and the special-biserial condition are componentwise.  The statement
therefore holds without connectedness or nonsemisimplicity assumptions.

## Computational sanity check

The existing source-faithful QPA fixtures were run with

```text
uv run python .research-scratch/magnitude-module-categories/rfs-deletion-profiles.py
```

The standard `D4` fixture has `(N,rank,S)=(24,4,2)`, hence `E=20=4*5`
and (1) gives `S=2(5-4)=2`.  The nonstandard `D6` fixture has
`(N,rank,S)=(20,2,2)`, hence `E=18=6*3` and (1) gives
`S=2(3-2)=2`.  Two type-`A` Möbius fixtures have surplus zero.  These are
targeted diagnostics; the proof above is the Riedtmann-configuration count.

## Source locators

- Chan, *Mutations for representation-finite self-injective algebras*,
  `references/items/arxiv/1305.2576v1/source/arxiv-source.tex`, lines 763--799:
  Riedtmann form of the stable AR quiver and reconstruction of the full AR
  quiver from a configuration.
- The same source, lines 970--978: `Pi=<zeta tau^(-r)>`, the frequency
  `r/(h_Q-1)`, and the formula `rank(A)=d f_A`.
- Børve--Horiatakis--Kalck,
  `references/items/arxiv/2607.07555v1/source/magnitude.tex`, lines 201--213
  and 493--522: the AR Euler-characteristic and surplus formulas.
- The special-biserial criterion is Proposition `lem:WW` in the same source,
  lines 767--777.

## Canonical implications

- Conjecture A is proved for all representation-finite self-injective bound
  path algebras over an algebraically closed field.
- In this class, the surplus depends only on the Riedtmann tree class and
  translation exponent, through formula (1).

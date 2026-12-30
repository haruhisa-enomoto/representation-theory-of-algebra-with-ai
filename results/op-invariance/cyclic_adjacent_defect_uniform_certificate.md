# Uniform signed exterior reversal for adjacent two-edge defects

Date: 2026-07-29T18:32:49+09:00
Agent: Codex
Status: verified-computationally for the exact certificates; used inside a
`proved/agent` uniform proof

## Scope

Let

```text
G_n = K_n - {{0,1},{0,2}},    s=n-3.
```

The certificates support the uniform theorem

```text
tr B_w^(k) = tr B_(w^rev)^(k)
```

for every `n>=4`, every word `w`, and every positive exterior degree
`k`, where

```text
B_i^(k) = Lambda^k E_i + q Lambda^k U_i.
```

The rank-four case is paw and was already certified.  Ranks five through
seven are checked directly over `Q(q)`.  The stable proof starts at `s=5`
and uses finite equality-pattern classifications, exact radical templates,
and exact polynomial Young-quotient determinants.

## Recurrent exterior classification

For `s>=2`, the recurrent degree-one block has dimension

```text
A=(s^3+15s^2+78s+12)/2.
```

Put

```text
C=s^3+15s^2+62s+7,
D=2(s^2+6s+1),
c=s(s^2+6s-1)/3.
```

The nontrivial diagonal SCCs are exactly

```text
degree 1: one A block,
degree 2: c three-blocks, two D blocks, one C block,
degree 3: c three-blocks, two D blocks, one 2D block,
degree 4: one D block,
degree >=5: none.
```

Rank seven realizes every transition orbit: the 879 recurrent pairs have
85 templates using at most three ordinary labels.  Their clique graph has
47 triple templates, 10 four-set templates, and no five-clique.  In each
of degrees three and four, one compatible template is nonrecurrent; every
advance from it is unreadable, colliding, or contains a nonrecurrent pair.

The three-state blocks pair in degrees two and three by the circulant
Laurent transports

```text
[  1   q  q^2 ]             [   1  q^-1 q^-2 ]
[ q^2  1   q  ]     and     [ q^-2  1   q^-1 ],
[  q  q^2  1  ]             [ q^-1 q^-2  1   ]
```

with determinants `(q-1)^2(q^2+q+1)^2` and its `q^-6` multiple.

## Large blocks

The canonical top forms have radical and quotient dimensions

```text
K_A=(s^3+12s^2+9s-10)/2,     rank(A/K_A)=(3s^2+69s+22)/2,
K_C=(s+1)(s^2+12s-6),        rank(C/K_C)=2s^2+56s+13,
K_D=2(s^2+s-1),              rank(D/K_D)=10s+4.
```

At rank seven, respectively 19, 19, and 3 sparse symmetry-orbit seeds
generate these radicals.  Their ordinary supports are at most four, three,
and two labels.  Exact lifting to rank nine gives the full radical
dimensions `346`, `714`, and `82`.

On the radicals, the commutator ideal has dimensions `s`, `2s`, and zero.
Its nonzero image is a sum of the one-dimensional character on which
generator `0` acts by zero and every other generator acts by one.
The commutator ideal kills that image.  Hence every radical has a
two-step filtration with one-dimensional factors, and its trace is
reversal-invariant.  The degree-three doubled `D` block has exactly twice
the `D` profile.

At `q=1`, the quotient forms decompose under `S_s x S_2`.  The nonzero
Young tails are `()`, `(1)`, `(2)`, and `(1,1)`.  Their weighted ranks
exhaust the full quotient ranks above.  Exact interpolation gives
determinants nonzero for every integer `s>=5`; the complete list is in the
JSON certificate.

The load-bearing `A` support bound is six labels.  An earlier scratch
calculation incorrectly used five: at `s=11`, one even-trivial diagonal
entry differs from its degree-five fit by `-360`.  Seven exact samples
repair the interpolation and give the corrected determinant

```text
2^76 3^9 (s-2)^2 (s-1)^16 s^32.
```

Thus the correction does not weaken the theorem, but the old degree-five
fit must not be used.

## Reproduction

The pure-Python recurrence and clique certificate is:

```text
uv run python \
  experiments/op-invariance/cyclic_adjacent_defect_uniform_recurrence.py 7
```

Replay the small exact profiles and the stable rank-nine radical
certificates with SageMath:

```text
for n in 5 6 7; do
  for block in A C D; do
    sage -python \
      experiments/op-invariance/cyclic_adjacent_defect_radical_certificate.sage.py \
      profile "$n" "$block"
  done
  sage -python \
    experiments/op-invariance/cyclic_adjacent_defect_radical_certificate.sage.py \
    higher-blocks "$n"
  sage -python \
    experiments/op-invariance/cyclic_adjacent_defect_radical_certificate.sage.py \
    three-blocks "$n"
done

for block in A C D; do
  sage -python \
    experiments/op-invariance/cyclic_adjacent_defect_radical_certificate.sage.py \
    lift 9 "$block" --exact --commutator
done
```

Interpolate the stable Young quotients:

```text
for block in A C D; do
  sage -python \
    experiments/op-invariance/cyclic_adjacent_defect_young_quotients.sage.py \
    "$block"
done
```

The clean-cache `A` run constructs seven exact blocks and is the expensive
step.  Cache files are disposable scratch artifacts and are not part of the
certificate.

## Result

These exact calculations close every finite equality-pattern, radical,
and determinant obligation in the uniform proof.  The result settles the
adjacent two-missing-edge cyclic Coxeter stratum.  It is not a proof of
universal OP; the first unresolved two-edge complement consists of two
disjoint missing edges.

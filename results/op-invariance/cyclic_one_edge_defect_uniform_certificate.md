# Uniform signed exterior reversal for `K_n-e`

Date: 2026-07-29T14:44:05+09:00
Agent: Codex
Status: verified-computationally for the finite certificates; used inside a
`proved/agent` uniform proof

## Question and scope

Let `G_n=K_n-e`, with missing edge `{0,1}`, and put `r=n-2`.  The
certificates support the uniform proof that on the canonical reduced-word
automaton

```text
tr B_w^(k) = tr B_(w^rev)^(k)
```

for every `n>=4`, every word `w`, and every positive exterior degree `k`.
Here

```text
B_s^(k) = Lambda^k E_s + q Lambda^k U_s.
```

The finite calculations are exact.  Uniformity comes from the separate
support bounds and representation-theoretic interpolation argument in the
proof note; it is not inferred merely from bounded ranks.

## Conventions and encoding

Vertices are `0,...,n-1`; `0` and `1` are the unique nonadjacent pair.
Ordinary labels are `2,...,n-1`.  Automaton states are sets of small roots.
Exterior basis vectors are sorted subsets of automaton states, with the
usual permutation sign.  All module and determinant calculations use
`Q(q)`.

The recurrent component has 19 `S_r x S_2` state families.  The degree-two
bulk has 22 pair families.  The large diagonal blocks are denoted `A`, `C`,
and `D`; the remaining blocks are the two other `D`-shaped variants and two
families of paired three-cycles.

## Exact certificates

The recurrent-pair certificate enumerates all pair states at rank nine.
A pair uses at most six ordinary labels, and one additional fresh label
realizes every transition orbit, so this is the stable orbit graph.  It
finds exactly 1,456 recurrent pairs in 157 cyclic SCCs.

The pair-clique certificate uses rank seventeen, where fifteen ordinary
labels realize every support of five automaton states.  It finds no
five-clique, hence no nontrivial recurrent SCC above degree four.  The only
clique candidates not belonging to the recurrent
degree-three/four lists are

```text
T_(a,b) = {F5_(a,b), F18_(0,a,b), F18_(1,a,b)},
E_(a,b) = T_(a,b) union {F17_(a,b)}.
```

Only endpoint letters advance either set injectively, and the image contains
the nonrecurrent pair `{F8_(p,a,b),F11_(p,b)}`.  Thus neither exceptional
family is recurrent.

For `A` and `C`, the canonical Laurent transport form is computed exactly,
the explicit character radical is checked, and the quotient is decomposed
under `S_r x S_2`.  Every quotient Gram entry is a polynomial in `r` of
degree at most four: each test vector is parametrized by at most two ordinary
labels.  Therefore the exact values at `r=4,5,6,7,8` determine every entry.

The decisive nonzero coefficients/determinants are recorded in
`data/op-invariance/cyclic_one_edge_defect_uniform_certificate.json`.
In particular, after clearing the Laurent monomial, the lowest `q`
coefficients of the six `A` determinants are

```text
2^20 (r-1)^6 r^19,
2^39 r(r-2)^2,
2^14 (r-1)^2 r^9,
2^21,
-2^7,
-12.
```

The six `C` determinants factor completely and are nonzero for `r>=4`.
The residual block verifier checks the explicit forms and radicals.  Their
standard/trivial quotient determinants are

```text
D:          1,                         -(r-1),
D2_right:  -q^10,                      (r-1)q^10,
D3_middle:  2^10 3^5 q^20,             2^10 3^5 q^20 (r-1)^2.
```

Every special or ordinary three-cycle block is paired with its opposite by

```text
[ q    1   q^2 ]
[ q^2  q    1  ]
[ 1   q^2  q   ],
```

whose determinant is `(q-1)^2(q^2+q+1)^2`.

## Reproduction

Backend: SageMath 9.5 over exact `Q(q)` and Python 3.12.11 for the pure
finite automata.  There is no randomness.

Run the stable recurrence and clique certificates:

```text
uv run python experiments/op-invariance/cyclic_one_edge_defect_uniform_recurrence.py 9
uv run python experiments/op-invariance/cyclic_one_edge_defect_uniform_recurrence.py 17 --formula-only
```

The small finite ranks can be checked separately:

```text
for n in 4 5 6 7 8; do
  uv run python experiments/op-invariance/cyclic_one_edge_defect_uniform_recurrence.py "$n" --finite
done
```

Generate the five exact `A` and `C` Gram samples and interpolate them:

```text
kne_tmp=$(mktemp -d)
for r in 4 5 6 7 8; do
  n=$((r+2))
  sage -python experiments/op-invariance/cyclic_one_edge_defect_a_module.py \
    "$n" --quotient-blocks --no-actions --dump-blocks \
    > "$kne_tmp/ablocks_r${r}.txt"
  sage -python experiments/op-invariance/cyclic_one_edge_defect_c_module.py \
    "$n" --quotient-blocks --no-actions --dump-blocks \
    > "$kne_tmp/qblocks_r${r}.txt"
done
sage -python experiments/op-invariance/cyclic_one_edge_defect_interpolate_a.py \
  --input-dir "$kne_tmp"
sage -python experiments/op-invariance/cyclic_one_edge_defect_interpolate_c.py \
  --input-dir "$kne_tmp"
```

Check the residual forms and triangle transports:

```text
sage -python experiments/op-invariance/cyclic_one_edge_defect_residual_blocks.py
```

## Result

The certificates close every finite table and determinant obligation in the
uniform proof.  The theorem is not a proof of universal OP: it settles the
one-missing-edge cyclic Coxeter stratum and supplies a concrete candidate
step for an induction on missing edges.

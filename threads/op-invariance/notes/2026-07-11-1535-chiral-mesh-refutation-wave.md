Date: 2026-07-11 15:35 JST
Agent: codex
Type: proof

# Chiral mesh refutation wave: Boolean-factor migration

## Scope and conventions

This was the first independent REFUTE wave of the approved full OP campaign.  It
was a targeted construction test, not a census.  The candidates were chosen to
combine all three features most likely to defeat the existing class theorems:

1. a bound quiver not absorbed by a visible opposite symmetry;
2. a binomial mesh, hence a non-string module category; and
3. genuine generation by direct sums, detected by minimal Fac premises of
   cardinality two.

All computations are over `GF(2)` with right modules.  Quotient closure means
`ind Fac(add C)`: the Hom images from every selected indecomposable are summed,
so this is the direct-sum criterion, not the single-module quotient poset.  The
S-side is independently computed by joint kernels, and each row compares
`R_Q(A)`, `R_S(A)`, `R_Q(A^op)`, and `R_S(A^op)`.

The re-verification script, exact JSON certificate, and readable output are:

- `experiments/op-invariance/chiral_mesh_refutation_probe.py`;
- `data/op-invariance/chiral_mesh_refutation_probe.json`;
- `results/op-invariance/chiral_mesh_refutation_probe.md`.

Run from the repository root:

```text
bash tools/uv-run python experiments/op-invariance/chiral_mesh_refutation_probe.py --out-json data/op-invariance/chiral_mesh_refutation_probe.json --out-md results/op-invariance/chiral_mesh_refutation_probe.md
```

## Exact negative search

The four selected candidates all satisfy OP exactly:

| candidate | indecs | closed sets | Fac multi-source rules | max premise | outcome |
|---|---:|---:|---:|---:|---|
| Auslander algebra of `k(1 -> 2 <- 3)` | 18 | 3,528 | 4 | 2 | exact four-way match |
| Auslander algebra of linear `A4/(ab)` with the left length-two path killed | 23 | 40,320 | 3 | 2 | exact four-way match |
| one-sided extra-cut quotient of the first Auslander mesh | 17 | 2,688 | 2 | 2 | exact four-way match |
| unequally flagged commutative diamond | 36 | 195,840 | 44 | 2 | exact four-way match |

Every displayed profile is non-palindromic.  Thus none of these matches is a
consequence of palindromicity.  In the first three cases the minimal-generator
Fac and Sub Horn hypergraphs are not isomorphic, so the equality is not coming
from a permutation carrying this canonical implication presentation from one
side to the other.

The first candidate is the QPA endomorphism presentation of the additive
generator of `mod k(1 -> 2 <- 3)`.  Its arrows are

```text
a2: 2 -> 1,  a3: 2 -> 3,  a1: 1 -> 5,
a4: 3 -> 5,  a5: 5 -> 4,  a6: 5 -> 6,
```

and the relations are

```text
a1 a6 = 0,   a4 a5 = 0,   a2 a1 = a3 a4.
```

The certificate retains QPA's redundant consequence `a2 a1 a5=0`.  This
quiver has one source and two sinks, whereas its opposite has two sources and
one sink, so it is not opposite-isomorphic.  Its common profile is

```text
[1,6,21,55,115,202,305,402,469,487,452,375,277,181,103,50,20,6,1].
```

There is genuine direct-sum generation.  In the zero-based deterministic oracle
ordering, target `16` has the four minimal Fac premises

```text
{0,2}, {0,15}, {2,17}, {15,17}.
```

For example, the images from `M_0` and `M_2` jointly span `M_16`, while neither
proper subpremise does.  This is precisely the direct-sum phenomenon excluded
by a single-indecomposable quotient test.

## Exact dependency decomposition for the fork Auslander mesh

Delete the tautological implications `i -> i`.  Join two module indices when
they occur in one nontrivial minimal Horn implication, ignoring direction.
No implication crosses a connected component, so the closed-set system is the
Cartesian product of the component systems and its rank enumerator is the
product of their rank enumerators.

On the Q side the components and their polynomials are

```text
{3}:                         B   = 1+q
{5}:                         B   = 1+q
{4,11,12,13}:                P4  = 1+q+2q^2+q^3+q^4
{1,6,7,8,14}:                P5  = 1+q+2q^2+q^3+q^4+q^5
{0,2,9,10,15,16,17}:         P7  = 1+2q+3q^2+5q^3+4q^4+3q^5+2q^6+q^7.
```

On the S side they are

```text
{7}:                         B
{1,11,15,16,17}:             P5
{6,8,9,10,14}:               R5  = 1+2q+3q^2+3q^3+2q^4+q^5
{0,2,3,4,5,12,13}:           P7.
```

Direct inspection of the certified rules gives Horn-component isomorphisms on
the common factors.  The `P5` isomorphism is

```text
1 -> 1, 6 -> 15, 7 -> 11, 8 -> 17, 14 -> 16,
```

and the `P7` isomorphism is

```text
0 -> 0, 2 -> 2, 9 -> 3, 10 -> 5, 15 -> 12, 16 -> 4, 17 -> 13.
```

One Q-side Boolean singleton matches the S-side singleton.  The entire OP
identity is therefore reduced, for this algebra, to the remaining local
identity

```text
B(q) P4(q) = R5(q).
```

This is a proper local calculation, not an equivalent-strength reduction of
OP: it concerns five explicitly certified Horn variables in one fixed algebra.

## Lemma: the local identity directly from the Horn rules

**Lemma (proved/agent).**  Let `P4` be the closed-set enumerator of the Horn
system on `{a,b,c,d}` with nontrivial implications

```text
a -> b,  a -> c,  a -> d,  c -> b,  d -> b.
```

Let `R5` be the closed-set enumerator of the Horn system on
`{x,y,u,v,z}` with nontrivial implications

```text
x -> u,  z -> u,  y -> v,  z -> v,  {x,y} -> z.
```

Then

```text
R5(q) = (1+q) P4(q).
```

**Proof.**  The closed subsets of the first system are exactly

```text
empty, {b}, {b,c}, {b,d}, {b,c,d}, {a,b,c,d}.
```

Hence

```text
P4(q)=1+q+2q^2+q^3+q^4.
```

For the second system, first fix the driver pattern
`X=C intersect {x,y,z}`.  The rule `{x,y}->z` forbids the pattern `{x,y}`
without `z`.  The four unary rules then say exactly which of `u,v` are forced;
an unforced output is independently optional.  The complete conditional table
is

| driver pattern `X` | forced outputs | contribution |
|---|---|---:|
| empty | none | `(1+q)^2` |
| `{x}` | `u` | `q^2(1+q)` |
| `{y}` | `v` | `q^2(1+q)` |
| `{z}` | `u,v` | `q^3` |
| `{x,z}` | `u,v` | `q^4` |
| `{y,z}` | `u,v` | `q^4` |
| `{x,y,z}` | `u,v` | `q^5` |

Summing the seven rows gives

```text
R5(q)
 = (1+q)^2 + 2q^2(1+q) + q^3 + 2q^4 + q^5
 = 1+2q+3q^2+3q^3+2q^4+q^5
 = (1+q)(1+q+2q^2+q^3+q^4).
```

This is `(1+q)P4(q)`, as required.  QED.

Consequently

```text
R_Q = B^2 P4 P5 P7 = B R5 P5 P7 = R_S.
```

The proof uses the implications themselves; the final polynomial
multiplication is only the last simplification.

## Stability under the rest of the mesh, and the required interface

For the actual 18-object algebra, the migration is stable under attaching the
rest of the module category for the strongest possible elementary reason: the
Horn dependency graph has no rule crossing from the local block to `P5` or
`P7`.  Thus the interface with the rest is empty, and both sides are multiplied
by the identical factor `P5 P7` (and by the matched Boolean singleton).

The one-sided extra-cut quotient is a second exact check of the same mechanism.
Its decompositions are

```text
Q: B^2 P4 P5 H6,
S: B R5 P5 H6,
```

with the same `P4`, `R5`, and `P5` blocks and

```text
H6=1+2q+3q^2+4q^3+3q^4+2q^5+q^6.
```

So the proved Boolean migration survives that particular one-sided mesh cut.
This does **not** prove stability under arbitrary mesh attachment.

If a future attachment introduces cross-implications, the scalar identity
`B P4=R5` cannot be substituted blindly.  On the `R5` side, the conditional
table shows the necessary natural boundary state: the three-bit membership
mask

```text
(1_{x in C}, 1_{y in C}, 1_{z in C}).
```

Those bits determine which outputs are forced and which are optional.  Any
attachment whose cross-rules meet only these driver vertices must retain this
three-bit transfer state until contraction.  If cross-rules can also mention
`u` or `v`, the full five-bit boundary mask is required.  No state-refined
Q-to-S migration identity has been proved here; only the empty-interface cases
above are established.  This is the precise guardrail against promoting the
local calculation into an unwritten general mesh theorem.

## The second Auslander specimen

The chiral one-sided Nakayama base gives a different, independently exact
factor migration.  Write `[m]=1+q+...+q^(m-1)` and retain the same `P5` as
above.  Its Q-side dependency factors multiply as

```text
[2] [3]^2 [4]^2 P5 ( [4][5] ),
```

while its S-side factors multiply as

```text
[2] [3]^2 [4] [5] P5 ( [4]^2 ).
```

Both are `[2][3]^2[4]^3[5]P5`.  The exact common profile is recorded in the
JSON certificate.  This is useful evidence that one-sided Loewy truncation does
not destroy factor migration, but no family theorem is claimed.

## Adversarial audit and status

- Direct sums: handled by exact Hom-image spans; explicit arity-two minimal
  premises occur in every candidate.
- Sides: `Q(A)`, independent `S(A)`, `Q(A^op)`, and `S(A^op)` all agree.
- Refinement: no universal pointwise bijection is proposed; in fact the first
  three minimal Horn hypergraphs are non-isomorphic.
- Scope: exactly four algebras over `GF(2)`; this is not promoted to arbitrary
  fields or an Auslander/mesh class theorem.
- Circularity: the proved lemma is a five-variable Horn identity, not a
  restatement of OP.
- Correctness: the module-category identifications and profiles are
  `verified-computationally`; the finite Horn lemma above is `proved/agent`
  once the certified implications are taken as input.

No OP counterexample was found.  The substantive obstruction to the proposed
failure mechanism is that chirality and direct-sum mesh generation can change
the connected Horn decomposition while preserving the aggregate profile by a
local Boolean-factor migration.

## Proposed ledger changes

- Add a `verified-computationally` targeted-refutation entry for the four exact
  chiral mesh candidates in `data/op-invariance/chiral_mesh_refutation_probe.json`,
  explicitly noting that all profiles are non-palindromic and all Fac systems
  contain minimal arity-two premises.
- Add the five-variable Boolean-migration lemma as `proved/agent`, with scope
  restricted to the certified fork-Auslander Horn blocks; record that it is
  stable under the actual disconnected remainder and the certified one-sided
  extra cut, but not under arbitrary cross-rule attachment.
- Record the three-bit driver mask `(x,y,z)` as the necessary transfer state for
  any attempted extension whose new rules meet the local drivers.

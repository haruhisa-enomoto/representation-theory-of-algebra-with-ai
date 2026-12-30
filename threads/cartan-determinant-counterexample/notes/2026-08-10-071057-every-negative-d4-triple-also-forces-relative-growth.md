# Every negative D4 triple also forces relative growth

Date: 2026-08-10T07:10:57+09:00

Agent: codex

## Status

Verified-computationally over `GF(3)` for every negative selected triple in
Asashiba's standard RFS algebra of type `(D4,1,1)`.  The symmetry reduction
and inference from each direct-summand recurrence are proved/agent.  This is
an obstruction result, not a Cartan counterexample.

## Exact finite closure

Use mesh coordinates `4p+i`, with centre `i=1`, leaves `i=0,2,3`, and `p`
modulo five.  Among all `C(20,3)=1140` selected triples, exactly 170 have a
negative complementary mesh minor:

```text
determinant -3:  15,
determinant -1: 155.
```

Under translation `C5` and arm permutation `S3`, these form exactly eight
orbits.  The maintained verifier identifies the abstract mesh coordinates
with the QPA stable-module catalog by computing the Auslander--Reiten
translation, then recomputes each endomorphism Cartan determinant directly
as a Hom determinant.

| Mesh representative | Determinant | Orbit size | Simple | Recurrence |
|---|---:|---:|---:|---|
| `[0,1,14]` | `-1` | 30 | 1 | `K_0` divides `K_2` |
| `[0,2,3]` | `-1` | 5 | 1 | `K_0` divides `K_2` |
| `[0,2,8]` | `-1` | 30 | 7 | `K_0` divides `K_2` |
| `[0,2,9]` | `-3` | 15 | 4 | `K_0` divides `K_4` |
| `[0,2,11]` | `-1` | 15 | 5 | `K_1` divides `K_3` |
| `[0,2,12]` | `-1` | 30 | 1 | `K_0` divides `K_2` |
| `[0,2,15]` | `-1` | 15 | 1 | `K_0` divides `K_2` |
| `[0,9,14]` | `-1` | 30 | 4 | `K_0` divides `K_4` |

Here `K_i divides K_j` means that QPA certified `K_i` as a direct summand of
`K_j` in the same minimal right-relative kernel sequence.  Additivity of
minimal relative syzygy reproduces a nonzero summand indefinitely.  Hence
each displayed simple has infinite projective dimension over
`End_A(A direct_sum T)^op`.  Translation and arm symmetry transport the
certificate throughout its orbit.

Claims 77 and 79 therefore close all 170 negative triples.  Together with
the five negative singletons and 65 negative pairs, every one of the 240
negative selected sets of cardinality at most three in this host has
infinite relative resolution dimension.

The exact computation and verifier are in
[`rfs-d4-s1-relative-minor-screen-gf3.md`](../../../results/cartan-determinant-counterexample/rfs-d4-s1-relative-minor-screen-gf3.md).

## Theoretical consequence

The triple closure falsifies the simplest escape from the pair obstruction:
the failure is not confined to a missing symmetric arm.  Negative minors
survive many asymmetric enlargements, but every such enlargement still
contains a recurrent approximation-cone direction.

This does not prove the general implication

```text
negative complementary mesh minor
    => infinite relative resolution dimension.
```

It makes that implication the correct theorem to attack in standard finite
triangulated categories.  A counterexample to the implication in another
`D/E` type would be an immediate high-value construction target.  A proof
would close the entire standard-RFS partial-generator compiler and force the
pathology-first program toward a nonstandard triangulated realization.

## Canonical implications

- The actual `(D4,1,1)` host has eight negative triple orbits, containing all
  170 negative selected triples.
- Every orbit has an exact direct-summand relative-syzygy recurrence and
  therefore infinite global dimension.
- All 240 negative selected subsets of cardinality at most three in the host
  are now closed.

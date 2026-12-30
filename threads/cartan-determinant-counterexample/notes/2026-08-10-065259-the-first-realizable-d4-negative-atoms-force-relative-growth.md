# The first realizable D4 negative atoms force relative growth

Date: 2026-08-10T06:52:59+09:00

Agent: codex

## Status

The standard RFS presentation is proved/literature.  The stable AR layout,
complete negative singleton/pair orbit screen, and displayed relative
recurrences are verified-computationally over `GF(3)`.  The inference from a
direct-summand recurrence to infinite relative projective dimension is
proved/agent.  No counterexample is obtained.

## 1. Realizability correction

The earlier `Z D4/<tau^4>` calculation remains a valid finite mesh-category
screen, but it is not the stable AR quiver of the standard torsion-one RFS
algebra of type `D4`.  In the standard classification, type `(D_n,s,1)` has
translation period

```text
s(2n-3).
```

Thus the first standard torsion-one `D4` host has period five and type
`(D4,1,1)`.  Asashiba gives the standard representatives of type
`(D_n,s,1)` by explicit quivers and relations in Appendix 2, source text
lines 261--401 of
`references/derived/text/asashiba-lift-rfs.txt`.  Riedtmann's configuration
analysis supplies the underlying `2n-3` translation period.

This corrects only the realization step proposed in the note for Claim 77.
The complementary-minor identity itself and every exact assertion about the
abstract `D4/<tau^4>` mesh category remain unchanged.

## 2. The actual first host

Specializing Asashiba's presentation to `n=4,s=1` gives the four-vertex
selfinjective algebra with centre `c`, leaves `a,b,g`, and arrows in both
directions along each arm.  The three length-two centre cycles are equal,
paths from one leaf through the centre to a different leaf vanish, and the
same-arm length-three paths vanish.

Over `GF(3)`, exact QPA computation gives

```text
dim A = 14,
C(A) = [[2,1,1,1],
        [1,2,0,0],
        [1,0,2,0],
        [1,0,0,2]],
det C(A)=4.
```

All four projectives are injective.  There are exactly 24 indecomposable
modules, of which 20 are nonprojective, and their irreducible-morphism graph
is `Z D4/<tau^5>`.

## 3. Negative atoms are abundant and completely classifiable

Let `T` be a selected sum of stable indecomposables and put

```text
Gamma_T = End_A(A direct_sum T)^op.
```

Claim 77 identifies `det C(Gamma_T)` with the complementary principal minor
of the stable mesh matrix.  Under translation `C5` and permutation of the
three arms `S3`, all negative selected sets of size at most two have the
following orbit representatives:

| Selected object(s) | Determinant | Orbit size |
|---|---:|---:|
| one centre | `-4` | 5 |
| two distinct leaves in one slice | `-1` | 15 |
| leaf and centre two steps apart | `-4` | 15 |
| distinct leaves two steps apart | `-1` | 30 |
| two centres two steps apart | `-4` | 5 |

There are no other negative singleton or pair orbits.  In total this is five
negative singletons and 65 negative pairs.

## 4. Every low-cardinality negative atom forces recurrence

QPA directly recomputed each representative's endomorphism Hom matrix and
its determinant, then formed minimal right-`add(A direct_sum T)` kernels.
One simple in each case has the exact recurrence shown below.

| Selected object(s) | Simple | Recurrence |
|---|---:|---|
| centre | 1 | `K_0` is a direct summand of `K_2` |
| two same-slice leaves | 1 | `K_0` is a direct summand of `K_2` |
| leaf and centre two steps apart | 3 | `K_0` is a direct summand of `K_4` |
| two centres two steps apart | 6 | `K_0` is a direct summand of `K_2` |
| distinct leaves two steps apart | 6 | `K_0` is a direct summand of `K_2` |

Minimal relative syzygy is additive.  If a nonterminated kernel `K_i` is a
direct summand of its later iterate `K_j`, then iteration reproduces a
nonzero copy of `K_i` indefinitely.  The corresponding simple has infinite
projective dimension over `Gamma_T`.  Translation and arm symmetry transport
the recurrence across every member of the orbit.  Hence every negative
singleton and every negative pair in this actual RFS host gives infinite,
not finite, global dimension.

The most natural completion also fails.  Select all three incoming leaves in
one slice.  The endomorphism Cartan determinant is still `-1`, but the first
simple has relative-kernel dimension vectors

```text
(2,1,1,1), (2,1,1,1), (4,2,2,2), (4,2,2,2),
(8,4,4,4), (8,4,4,4), (16,8,8,8),
```

and `K_0` is a direct summand of `K_2`.  Adding the symmetric third arm does
not repair the finite-global-dimension gate.

Full matrices, conventions, and the maintained verifier are recorded in
[`rfs-d4-s1-relative-minor-screen-gf3.md`](../../../results/cartan-determinant-counterexample/rfs-d4-s1-relative-minor-screen-gf3.md).

## 5. Construction-theoretic meaning

This is stronger evidence than a failed quiver candidate.  The determinant
defect and the homological failure arise from the same triangulated
approximation dynamics: in the first realizable `D4` category, every minimal
negative atom lies on an expanding relative-syzygy orbit.  A symmetric
completion preserves the negative sign but also preserves the expansion.

The right next question is therefore not to run the rank-two hunter or this
finite script indefinitely.  There are two theory-first successors:

1. prove, or falsify in another `D/E` RFS type, a sign-growth principle saying
   that a negative complementary mesh minor forces nontermination of relative
   approximation cones in standard finite triangulated categories;
2. if that principle is standard-model rigidity, change the categorical
   input: retain a negative translation-quiver minor but use a nonstandard
   algebraic triangulated realization whose cone/approximation structure
   breaks the expanding recurrence.

The first successor can close an entire compiler rather than one candidate;
the second is the closest analogue of the pathology-realization-folding
architecture used against Han's conjecture.  Neither is rank-restricted.

## Canonical implications

- `D4/<tau^4>` is an abstract mesh screen, not the first standard
  torsion-one RFS realization; the actual first host is `(D4,1,1)` with
  stable quiver `Z D4/<tau^5>`.
- In that actual host, all five negative selected singletons and all 65
  negative selected pairs produce endomorphism algebras of infinite global
  dimension.
- The symmetric three-arm determinant-`-1` completion also has infinite
  global dimension by an exact direct-summand recurrence.
- The foreground RFS task is a general sign-versus-growth theorem or a
  nonstandard triangulated realization, not unbounded repetition of the
  rank-two presentation search.

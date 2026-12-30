Date: 2026-07-13 12:45 JST
Agent: codex
Type: computation

# The first A5/HS three-branch motif is the hereditary A4 braid

## 0. Outcome

I searched finite acyclic exact multiplicity-free marked translation quivers
with exactly three branching meshes, using the existing equality-orbit,
ladder-profile, A5, H-simple, Brenner-hammock, sigma-orbit, and QPA engines.
The paired artifacts are

```text
experiments/op-invariance/three_branch_tq_frontier.py
data/op-invariance/three_branch_tq_frontier.json
results/op-invariance/three_branch_tq_frontier.md.         (0.1)
```

Run at repository root with

```bash
bash tools/uv-run python \
  experiments/op-invariance/three_branch_tq_frontier.py
```

No A5/H-simple asymmetric profile was found.  More sharply, every A5 and
H-simple survivor produced by the 180,000-attempt abstract hunt is TQ-
isomorphic to a hereditary `A_4` AR quiver.  The typed arrow/translation
isomorphism audit is stored in the JSON.

The resulting first theoretical target is quite rigid.  In all eight
orientations of hereditary `A_4`, the three branch meshes have size two and
the same unoriented sigma motif:

```text
one sigma rail visits all three branches consecutively;
one bypass sigma rail joins the two outer branches.       (0.2)
```

I will call `(0.2)` the **three-branch braid packet**.  It is the unique
A5/HS motif surviving the random and exact `A_4` scopes.  The commutative-
square algebra supplies the next actual motif: two parallel rails each visit
all three branches, of sizes `(2,2,3)`.  Its profile is nonpalindromic, so
its OP equality is not explained by rank reciprocity.

This is a structural frontier computation, not a classification of all
A5/HS three-branch TQs.  In particular, vertices seven through nine were not
exhausted.

## 1. Engines and conventions

A branch is a nonprojective vertex whose mesh has at least two distinct
predecessors.  All profiles use kept-size grading.  The driver imports rather
than copies the campaign engines:

```text
genuine_tq_orbit_class_hunt.py:
  exact translation-incidence enumeration, A0--A5, Brenner H1/H2,
  full ladder profiles;

ladder_profile_translation_quivers.py:
  H-simple+dual, random knitting, QPA AR extraction;

subcat.op_packet:
  finite sigma-arrow occurrence words.                    (1.1)
```

The motif signature records

```text
branch mesh sizes,
translation relations among branch endpoints,
branch-visit sequences and gaps on every common sigma word, (1.2)
```

then quotients by relabeling the three branch endpoints and by reversing
each finite sigma word.  It is a reduced interaction signature, not a full
TQ isomorphism invariant.  Full isomorphism comparisons use a directed
multigraph with separate arrow and translation edge types.

## 2. Exact enumeration through six vertices

For each `n<=6`, the equality-orbit engine exhausts every connected acyclic
binary translation-incidence presentation with nonempty nonprojective
meshes.  Every injective partial translation and every zero/one equality-
orbit assignment is inspected.  Counts retain topological-label
duplication.

The exact-three-branch counts are

| `n` | exactly three branches | A0--A4 | A5 | H-simple+dual | asymmetric |
|---:|---:|---:|---:|---:|---:|
| 2--5 | 0 | 0 | 0 | 0 | 0 |
| 6 | 1 | 0 | 0 | 0 | 0 |

Thus there is no A0--A4, and hence no A5/HS, three-branch example through
six vertices.  The unique labeled six-vertex presentation is symmetric but
already fails the elementary realizability filters.

This is an exact lower bound only through six vertices; it does not prove
that ten vertices is globally minimal.

## 3. Exact monomial A4 quotient scope

The QPA subrun covers

```text
all 8 orientations of the A4 path,
all admissible monomial ideals.                            (3.1)
```

For an oriented `A_4`, every minimal zero path has length two or three, so
the enumerated twenty orientation/ideal cases are the complete monomial-
quotient scope.  Their branch counts are

```text
0 branches: 2 cases,
1 branch:   8 cases,
2 branches: 2 cases,
3 branches: 8 cases.                                     (3.2)
```

The eight exact-three cases are precisely the zero ideals, one for each
hereditary orientation.  Hence:

> **Exact A4 observation.**  Among all monomial quotients of all oriented
> `A_4` path algebras, the AR quiver has exactly three branching meshes if
> and only if the algebra is hereditary.

Every one of these eight cases is A5, H-simple+dual, Brenner H1/H2, and
profile-symmetric.  They all have the common profile

```text
[1,4,9,15,20,22,20,15,9,4,1].                           (3.3)
```

They also have the same canonical motif

```text
mesh sizes:            (2,2,2),
branch tau relations:  one adjacent pair,
sigma branch words:    three visits with gaps (1,1),
                       two outer visits with gap (2).     (3.4)
```

This is the braid packet `(0.2)`.  The result is consistent with, but more
structurally specific than, the previously proved OP theorem for every
Dynkin quotient: here all proper monomial quotients leave the three-branch
frontier entirely.

## 4. Actual non-Dynkin control

The fixed sixteen-algebra QPA AR corpus has three acyclic exact-three-branch
cases:

```text
A4_line,       n=10, motif (3.4), profile (3.3);
A4_mixed,      n=10, motif (3.4), profile (3.3);
comm_square,   n=11, two-parallel-rail motif.             (4.1)
```

For the commutative square the two common sigma words each visit all three
branches with gaps `(2,2)`.  The branch sizes are `(2,2,3)`, and two branch
endpoint translation relations form a chain.  Its common Q/reverse profile
is

```text
[1,4,10,18,25,29,28,23,16,9,4,1].                       (4.2)
```

This is not palindromic (`10 != 9` at opposite ranks).  Thus `(4.2)` is a
useful genuine three-branch OP control: a future proof must compare the two
ladder profiles, not merely show that either individual profile is
reciprocal.

All three actual controls pass A5, H-simple+dual, and Brenner H1/H2.

## 5. Adversarial random hunt

The deterministic knitting run used six parameter grids, 30,000 attempts
per grid, and at most ten vertices.  After exact validation it produced

```text
2,754 connected acyclic exact multiplicity-free nonempty-mesh TQs,
  179 exactly-three-branch presentations,
  178 unique labeled exactly-three-branch TQs,
   79 passing A0--A4,
    1 passing A5,
    1 passing H-simple+dual and Brenner H1/H2,
    0 profile asymmetries among all 178.                  (5.1)
```

The sole A5/HS survivor has ten vertices, profile `(3.3)`, and motif `(3.4)`.
An exact typed-edge isomorphism test identifies it with hereditary `A_4` AR
quivers (two orientation labels occur because of path reflection).  Thus the
random hunt did not create a second A5/HS topology.

The zero-asymmetry statement in `(5.1)` is diagnostic.  The generator is not
uniform, and a negative LP result is not used as a symbolic non-A5
certificate.  Positive A5 witnesses are rationalized and checked exactly;
the survivor has projective defect vector `(1,1,1,1)` and positive additive
vector

```text
(1,1,2,4,3,1,3,2,2,1).                                  (5.2)
```

## 6. Theoretical handoff

The adjacent two-branch theorem cannot simply be applied twice to `(3.4)`:
one sigma rail passes through all three nonlinear meshes, while the bypass
rail couples the two outer meshes.  Pairwise normalization would forget
which outer state belongs to the same bypass orbit.

The next finite packet theorem should therefore target the braid packet
directly.  A minimal transfer state can be organized by

```text
the occupancy/flux on the three-visit rail,
the occupancy/flux on the bypass rail,
the central branch endpoint bits,
the two outer distinguished retests.                     (6.1)
```

The two-parallel-rail commutative-square motif should be the adversarial
control for that theorem, because it is A5/HS and already nonpalindromic.
If a proposed braid identity merely proves self-reciprocity, `(4.2)` kills
it immediately.

No A5/HS asymmetric counterexample is found or claimed.  General
three-branch OP, general two-branch OP outside the completed adjacent gate,
and general OP remain open.

## Proposed ledger changes

None without owner instruction.  Treat the exact scopes in Sections 2--3 as
verified computationally, and the braid/two-parallel-rail conclusions as a
campaign handoff for the next packet theorem.

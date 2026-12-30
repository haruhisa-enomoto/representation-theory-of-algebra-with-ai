# An expanded bound-quiver presentation of the rational ARC algebra

Date: 2026-10-10T21:56:37+09:00
Agent: OpenAI coding agent
Status: verified-computationally over Q for the finite presentation certificate; the identification argument below is proved/agent, not independently audited or owner-checked

## Result

The [complete expanded presentation](arc-expanded-bound-quiver.md) has

- **8 vertices**;
- **43 arrows**, each with its source and target listed;
- **106 defining relations**, all expanded with integer coefficients;
- quotient dimension **7708 over Q**.

The list consists of 26 diagonal arrows and 17 connecting arrows, with
62 diagonal relations and 44 connecting relations. It contains 957
monomial terms; the longest displayed path has length ten and the largest
absolute coefficient is 25920. The original verification did not assert
irredundancy. The subsequent [minimality check](arc-relation-minimality.md)
certifies that all 106 relations are indispensable and form a minimal
system of uniform relations for this quiver.

This is an actual finite list, not an algorithm or an indexed instruction
to extract missing relations. The readable list is tracked in Git. The
corresponding structured certificate is local under `data/`, with its
regeneration and verification commands below.
The [interactive viewer](arc-counterexample-viewer.html) displays this quiver
alongside the explicit witness matrices and all relations; see the
[viewer instructions](arc-counterexample-viewer.md).

The presentation identifies the homogeneous normalized instance of the
[recorded compatible-quotient construction](../../threads/auslander-reiten-counterexample/notes/2026-10-09-222659-arc-7708-compatible-quotients.md).
It does not replace that construction by a dimension-matched example.
The pre-existing all-degree ARC theorem and the indecomposable
110-dimensional witness retain their proved/agent status. This task
materializes the algebra; it does not independently audit the all-degree
argument or expand the witness's action matrices. The subsequent
[witness materialization](arc-explicit-witness.md) now supplies those matrices
and their finite cone-identification certificate as a separate bounded task.

The explanation assumes familiarity with finite-dimensional bound-quiver
algebras, bimodules, projective covers and Nakayama's lemma.

## 1. Conventions and the map to the recorded algebra

Paths multiply in traversal order: `a*b` means first a, then b. Every
expression in the displayed relation list is set equal to zero. The
coefficient field is Q.

Let R be the recorded 190-dimensional four-vertex core. Its vertices
0,1,2,3 mean ee+,ee-,m,ff+, respectively. The final vertices are

```text
L0,L1,L2,L3, U0,U1,U2,U3.
```

The L vertices are the lower diagonal copy of R, and the U vertices are
the upper diagonal copy. The arrows `l0,...,l12` and `u0,...,u12` are
the two copies of the core arrows. All connecting arrows go from an L
vertex to a U vertex. This orientation is consistent with traversal
multiplication and the matrix algebra

```text
Lambda = [[R,0],[M,R]],
```

where M is the materialized 7328-dimensional connecting bimodule.

The [connecting-module certificate](arc-equivariant-materialization.md)
constructs M through the actual relative cosyzygies, two normalized branch
extensions, factor interchange, basic corner and compatible quotient.
Its source algebra and module choices are fixed by rational coordinates.
In particular it records the native inclusion of the 1980-dimensional
subbimodule into the 9308-dimensional retained connecting module, and the
cokernel action matrices. The present program uses those matrices, not just
the previously predicted dimension.

Each connecting arrow b_j maps to the specified homogeneous generator of
M saved in `connecting_generators` in the structured presentation. The
primitive idempotents and the l/u arrows map to the corresponding lower
and upper diagonal elements. These assignments define the comparison map
to the displayed triangular algebra.

The earlier records allowed finite choices of branch representatives.
This materialization fixes invariant homogeneous normalized representatives
in degree (5,5,1). That branch component is one-dimensional and evaluates
nontrivially at the distinguished simple. Taking this homogeneous component
of the original transported lifts is permitted because the comparison and
evaluation respect the grading. The preceding certificate explains this
identification and the normalization factors 1/2 and 1/4. It also records
that the full ungraded branch Ext1 space has dimension nine: we do **not**
claim that arbitrary other normalized ungraded branches are all isomorphic.
The compatible vectors lie in two one-dimensional homogeneous corner
spaces, and are fixed up to a common scalar, which does not change their
image subbimodule.

## 2. Exact certificate that the displayed relations generate the kernel

The 31-relation presentation of R was already checked in both ideal
containment directions against its original presentation. Thus imposing
its two copies gives exactly the two diagonal algebras R. Their dimensions
are checked again by native QPA in this computation.

Every path involving a connecting arrow contains exactly one such arrow:
there are no arrows back from the U layer to the L layer. Consequently,
after imposing only the diagonal relations, the off-diagonal space is the
free R-bimodule

```text
P = direct-sum over b_j:L_s->U_t of (R e_s tensor_Q e_t R).
```

The program forms these external projectives from native left and right
R-projectives and their path bases. They give a genuine projective
bimodule, not a projective module for the auxiliary support quiver.
The dimensions of the four core projectives are (54,50,64,22).
The computed bimodule top of M has dimension 17. Its selected lifts give
the native projective presentation

```text
0 -> K -> P --pi-> M -> 0,
dim P = 38832,
dim K = 31504,
dim M = 7328.
```

QPA checks pi as a module morphism and checks its surjectivity. Its native
kernel gives K, with its induced action matrices. Forgetting the finite
grading support is exact, so this is the same kernel as an R-bimodule.

For both M and K, the homogeneous components of the radical quotient are
computed by native QPA cokernels of the incoming-arrow maps. The assembled
maps to the semisimple quotients are then checked as module morphisms.
Here the enveloping-algebra radical is generated by the left and right
core arrows. These computations therefore give the actual bimodule tops.
No host-language row reduction or module-category engine is substituted.

The second top has dimension

```text
dim(K / rad(R^op tensor R) K) = 44.
```

The 44 lifted basis vectors are translated into the displayed mixed path
relations using the native factor-projective path bases. Their rational
coefficients are cleared to primitive integer coefficient lists. This
rescaling does not change the generated ideal over Q.

The verifier parses the **saved expanded paths**, evaluates their left
and right words in the native R-projectives, and reconstructs their
vectors in P. It checks:

1. every path is composable with the stated endpoints;
2. every displayed connecting relation has zero image under pi;
3. its vector lies in the native kernel K; and
4. the resulting classes span every component of K/rad(R^op tensor R)K.

Let K_0 be the subbimodule generated by these relation vectors. The last
check says K=K_0+rad(R^op tensor R)K. Since R^op tensor R is finite-dimensional,
Nakayama's lemma applied to K/K_0 gives K_0=K. Thus the displayed relations
generate the **entire** off-diagonal kernel, not merely a subspace of it.

It follows that the comparison map is an isomorphism

```text
rational path algebra / (the 106 displayed relations)
    isomorphic to [[R,0],[P/K,R]]
    isomorphic to [[R,0],[M,R]] = Lambda.
```

In particular its dimension is exactly

```text
190 + (38832-31504) + 190 = 7708.
```

The relations have no linear terms. The diagonal radical is nilpotent and
there is at most one connecting arrow in a path, so the resulting ideal
is admissible. This establishes a bound-quiver presentation without needing
a Groebner computation for the entire eight-vertex algebra. The proof is a
finite module-presentation certificate, not a finite Ext-window argument.

## 3. Reproduction and saved-artifact verification

Program:
[`present_arc_bound_quiver.py`](../../experiments/auslander-reiten-counterexample/present_arc_bound_quiver.py).
Backend: Python QPA, `qpa-rust` 0.2.0, Python 3.12.11. The routine preflight
passed. All definitive arithmetic here is rational. No rational coefficient
was inferred by modular reconstruction, and no finite-field ARC assertion
is made.

Regenerate the input connecting quotient using
[its complete manifest](arc-equivariant-materialization.md), then run from
the repository root:

```bash
uv run python experiments/auslander-reiten-counterexample/present_arc_bound_quiver.py --output data/auslander-reiten-counterexample/arc-explicit-presentation.json --markdown results/auslander-reiten-counterexample/arc-expanded-bound-quiver.md
uv run python experiments/auslander-reiten-counterexample/present_arc_bound_quiver.py --verify data/auslander-reiten-counterexample/arc-explicit-presentation.json --markdown results/auslander-reiten-counterexample/arc-expanded-bound-quiver.md --verification-output data/auslander-reiten-counterexample/arc-explicit-presentation-verification.json
```

The verifier checks the input hashes, uses the saved connecting-generator
images and saved path relations, and performs the kernel-generation checks
above. It also parses the readable Markdown arrow table and all relation
expressions and compares them exactly with the structured certificate.
It does not merely compare a freshly generated text file with itself.
This is same-engine computational verification, not an independent audit
of the inherited ARC proof.

The complete generation took about **192 seconds**. A fresh saved-artifact
verification passed in about **157 seconds**, including the Markdown
comparison. Peak resident memory was about **10.1 GiB**. The computation
uses 610 support vertices; the largest projective homogeneous component
has dimension 404. These are implementation sizes, not additional vertices
of the final eight-vertex quiver.

## 4. Output manifest

Only the readable list and this record are tracked; `data/` remains local
and ignored. Metadata dates and resource measurements can change on a
fresh generation.

| File | Bytes | SHA-256 |
|---|---:|---|
| `results/auslander-reiten-counterexample/arc-expanded-bound-quiver.md` | 21173 | `78a50028b95bd11ec02f226fef7560b7b03c0ac3e10b8d03e4a73c1b6776a69d` |
| `data/auslander-reiten-counterexample/arc-explicit-presentation.json` | 139402 | `e71ae5226be420df18d779bf6169b3cdde3a98975ed92e9934aeaa5c781f4b93` |
| `data/auslander-reiten-counterexample/arc-explicit-presentation-verification.json` | 733 | `c7b09ac9d6474f13ffae660c4db5c90d79a03354f481c16c9e82064b65b89552` |

The structured presentation contains every vertex, arrow and coefficient,
the connecting-arrow images in M, the relation endpoints and homogeneous
degrees, the dimension checks and the input hashes. The verification record
identifies both the structured certificate and the exact readable list
that passed.

The requested expanded rational presentation is complete. This is neither
a new dimension record nor a minimum assertion, and it does not resume the
stopped minimization campaign or materialize the Tachikawa transfers.

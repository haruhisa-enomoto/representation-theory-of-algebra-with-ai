# A faithful canonical boundary sum with a larger double centralizer

Date: 2026-11-11T05:31:05+09:00
Agent: OpenAI Codex
Status: verified-computationally over GF(5); all-field proof in the linked note

The exact fixed input is the path algebra of
0 <- 1 -> 2 <- 3 -> 4, with four thin edge modules D0,D1,D2,D3
in left-to-right order and the thin full-support module U. Every nonzero
arrow map in these modules is the identity. Modules are right modules;
the QPA matrices act on rows and path multiplication follows traversal.
There are no relations and no random inputs. No search is rerun.

Backend: qpa-rust 0.2.1, Python 3.12.11, exact GF(5).
Program: [verify_boundary_double_centralizer.py](../../experiments/brick-semibrick-bicompact/verify_boundary_double_centralizer.py).
Local output: `data/brick-semibrick-bicompact/boundary-double-centralizer.json`.

Generate the certificate from the repository root:

```bash
uv run python experiments/brick-semibrick-bicompact/verify_boundary_double_centralizer.py --write
```

Check an existing certificate by omitting `--write`. The verifier recomputes
the module invariants with QPA and compares the complete witness payload.
Backend version metadata is recorded, not used as a compatibility gate.

Expected invariants are dim A=9, dim End_A(G)=7 and double-centralizer
dimension 21, for G=D0+D1+D2+D3+U. In the label order above the Hom matrix is

```text
1 0 0 0 0
0 1 0 0 0
0 0 1 0 0
0 0 0 1 0
1 0 0 1 1.
```

Every label has zero self-Ext^1, and Ext^1(D_i,U)=0 for all four edges.
Both U and G have zero annihilator. Hom(D_i,P)=0 for every edge and
indecomposable projective P, while Hom(I,U)=0 for every indecomposable
injective I. The two nonidentity endomorphism arrows are U -> D0 and
U -> D3, acting by coordinate projections; their natural representation
has dimension vector (2,2,2,2,5). QPA computes its endomorphism dimension 21.
All checks passed on the recorded run.

Extended on 2026-11-11T06:27:43+09:00 by OpenAI Codex to check two
restriction obstructions, still on this fixed input over GF(5). The basic
double centralizer is L -> C <- R with isolated E,F; its simple restrictions
are D0,S2,D3,D1,D2 in that order. QPA verifies Hom(S_C,S_E)=0 before
restriction and Hom(S2,D1)=1 afterwards. It also verifies that X=[0,3]
has lower-label Hom dimensions (0,0,1,0), that the nonzero D2 -> X is
monic with cokernel isomorphic to D0, that End(X) has dimension one,
and that Ext^1(D0,D2) has dimension one. Thus the trace of the lower
labels is D2 and its cokernel is D0. The explicit restriction formula
and all-field argument are in the
[transfer note](../../threads/brick-semibrick-bicompact/notes/2026-11-11-062743-tilted-boundary-transfer-and-the-cokernel-obstruction.md#5-two-failures-of-ordinary-restriction-in-type-a5).
This certifies the failure of fullness and of extension closure of Fac_A(D)
in this example; it is not a search over other algebras or torsion pairs.

The [proof note](../../threads/brick-semibrick-bicompact/notes/2026-11-11-053105-faithful-boundary-sums-need-not-be-balanced.md)
proves that these are the canonical labels of a functorially finite
torsion pair and establishes the same obstruction over every field.
This certificate alone has only the stated GF(5) scope. The example
refutes the proposed balance shortcut, not Asai's conjecture.

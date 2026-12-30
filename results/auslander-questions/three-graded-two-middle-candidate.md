# Checks for the three-graded two-middle candidate

Date: 2026-09-10T01:47:21+09:00
Agent: /root

Status: verified-computationally over F₅. This is not a global AR census
or a certified counterexample to AUS-047.

The [construction and proof](../../threads/auslander-questions/notes/2026-09-10-014446-three-graded-brick-attachment-and-controlled-framings.md)
define A=B[N] of dimension 28. The new projective has indecomposable
radical N and simple quotient with α=2. The unresolved premise is α(A)≤2.

The program is
[`verify_three_graded_two_middle_candidate.py`](../../experiments/auslander-questions/verify_three_graded_two_middle_candidate.py).
The machine-readable certificate is
`data/auslander-questions/three-graded-two-middle-candidate/certificate.json`.

Commands, run from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-questions/verify_three_graded_two_middle_candidate.py
uv run python experiments/auslander-questions/verify_three_graded_two_middle_candidate.py --verify
```

The engine is the Python binding of qpa-rust 0.1.0, over F₅. Modules are
right modules, vertices are ordered (o,a,b,c), matrices act on row
vectors, and path products are in traversal order. The program records
the installed engine version at runtime. The qpa preflight passed in
this session. Generation and the final isomorphism replay both passed.

The fifteen sequences have the following middle counts:

| Seed | Direction | Middle count |
|---|---|---:|
| I_o=S_o | ending | 2 |
| I_a | ending | 2 |
| I_b | ending | 2 |
| I_c | ending | 1 |
| P_o,P_a,P_b,P_c | starting, each | 1 |
| rad P_o,rad P_a,rad P_b,rad P_c | starting, each | 2 |
| K_a,K_b,K_c from the injective socle quotients | ending, each | 2 |

The program verifies that all four projective radicals are indecomposable
and checks the complete decompositions of I/soc I. These identify every
sequence with a projective or injective middle occurrence; the additional
starting-projective and ending-injective seeds anchor the boundary
translation argument. The proof of completeness is in the linked note.

The certificate contains the seed, endpoints and each middle summand as
exact arrow matrices. The verifier reconstructs the algebra, reconstructs
the complete seed list, recomputes each almost split sequence through QPA,
checks its exactness, and compares modules up to isomorphism. It also
recomputes each recorded endomorphism-algebra and radical dimension.
All recorded indecomposables have endomorphism residue field F₅.

The linked note proves why these absolute-indecomposability checks transport
the fifteen sequences and their completeness to any extension of F₅.
Its separate cyclic-cover and coinduction arguments cover further infinite
classes over algebraically closed characteristic five. Those extensions
are mathematical arguments; the numerical run itself is the stated
finite F₅ computation. Proper nonzero framings outside the controlled
classes remain unresolved.

## The parameterized syzygy, September 10 at 02:14

The [generated-part and thin-framing proof](../../threads/auslander-questions/notes/2026-09-10-021414-generated-parts-and-the-exceptional-thin-framing.md)
defines the modules M_λ with u=w=x_(0,2)=1 and x_(2,2)=λ.
The same verifier has a separate mode for their first syzygies:

```bash
uv run python experiments/auslander-questions/verify_three_graded_two_middle_candidate.py --syzygy-family
uv run python experiments/auslander-questions/verify_three_graded_two_middle_candidate.py --syzygy-family --verify
```

Output: `data/auslander-questions/three-graded-two-middle-candidate/syzygy-family.json`.
The engine, field and module conventions are unchanged. Generation and
replay passed. This finite test covers exactly λ=1,2,3,4 in F₅.

For λ=1,2,3, the computed syzygy is isomorphic to the proof's explicit
eight-dimensional arrow model. Its endomorphism algebra has dimension
three and radical dimension two. For λ=4=−1, the syzygy is isomorphic
to rad P_c⊕S_c; its endomorphism algebra has dimension four and radical
dimension two. Both summands, and all generic syzygies, are nonprojective.
The certificate stores the seed, syzygy summands, proof-model summands
and endomorphism dimensions. Replay reconstructs and compares them up
to isomorphism, recomputing the syzygy through QPA.

The note proves the formulas over every field. This finite test does not
establish a global almost split bound for the parameter family or for A.

## Matrix framings and simple syzygy summands

The [matrix-framing proof](../../threads/auslander-questions/notes/2026-09-10-024810-proper-framings-with-unbounded-simple-syzygy-summands.md)
extends the exceptional thin module to an infinite family M_m. Its general
formula gives the S_c direct-summand multiplicity in a first syzygy as
dim W/(W(1+X)+WXY), with row operators in that order.

```bash
uv run python experiments/auslander-questions/verify_three_graded_two_middle_candidate.py --exceptional-tops
uv run python experiments/auslander-questions/verify_three_graded_two_middle_candidate.py --exceptional-tops --verify
```

Output: `data/auslander-questions/three-graded-two-middle-candidate/exceptional-tops.json`.
Generation and isomorphism replay passed over F₅ with qpa-rust 0.1.0.
The earlier four-parameter syzygy replay also passed after this extension.

The five cases are M_1, M_2, M_3, and the two operator pairs

    X=diag(−1,0), Y=[[0,0],[1,0]],
    X=diag(−1,0), Y=diag(1,0).

Their S_c multiplicities are respectively 1,2,3,1,0. The first singular-X
case has XY=0 while WY is nonzero; replacing WXY by WY would incorrectly
predict zero. Every computed syzygy is compared with the proof's complete
arrow model. The top, exact simple-summand multiplicity, seed endomorphism
dimensions, and saved indecomposable decomposition are also checked.
For M_m, m=1,2,3, the seed endomorphism residue is F₅, as required by the
analytic indecomposability argument.

This finite verification does not count almost split middle summands.
The all-field and unbounded conclusions come from the separate proof.

## The complete constant thin list

The [thin-endpoint proof](../../threads/auslander-questions/notes/2026-09-10-155617-thin-endpoints-and-attachment-top-obstructions.md)
uses the 27 constant forms in the earlier thin-module classification.

```bash
uv run python experiments/auslander-questions/verify_three_graded_two_middle_candidate.py --thin-forms
uv run python experiments/auslander-questions/verify_three_graded_two_middle_candidate.py --thin-forms --verify
```

Output: `data/auslander-questions/three-graded-two-middle-candidate/thin-forms.json`.
Both commands completed. The engine was qpa-rust 0.1.0 through its Python
binding, over F₅, with the right-module and path conventions above.
The qpa preflight passed. Forms 1 and 27 are S_o and P_o respectively;
S_o has two middle summands, P_o is projective, and forms 2–26 each
have one middle summand. Every recorded indecomposable has endomorphism
residue field F₅. Generation checks exactness; replay recomputes each
sequence, compares its endpoints and complete middle decomposition up
to isomorphism, and rechecks the endomorphism dimensions.

The command checkpoints every finished form and reuses those records
when an interrupted generation command is repeated. `--verify` checks
the complete 27-form record. No global middle-count bound is imposed
by this mode. The separate proof supplies the parameter-family, scalar-
extension, and τ-orbit conclusions. The unrestricted α(A)≤2 assertion
remains open.

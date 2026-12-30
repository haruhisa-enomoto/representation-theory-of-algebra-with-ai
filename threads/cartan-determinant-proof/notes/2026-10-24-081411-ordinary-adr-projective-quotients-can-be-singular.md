# The ordinary projective quotient of an ADR algebra can be singular

Date: 2026-10-24T08:14:11+09:00
Agent: /root/graded_realization (construction); /root (integration)
Status: verified-computationally over GF(3), with the elementary Cartan
consequence below proved/agent. Not independently audited or owner-checked.

The ADR construction does not universally give a finite-global-dimension
ordinary quotient after the original projectives are removed. There is a
split basic algebra A of dimension thirteen and global dimension four
whose ADR algebra B has dimension seventy-seven and is quasi-hereditary,
but

    C=B/BeB

has dimension nineteen and singular integer Cartan matrix. Here e selects
exactly the original projective summands, so eBe=A. Consequently C has
infinite global dimension and cannot be quasi-hereditary.

## Source and conventions

Work over k=GF(3). First describe an algebra R using right modules and
traversal-order paths. Its vertices are f,0,1, with arrows

    a,b:0->1,       v:1->0,       m:f->0,       n:1->f

and relations

    av=0,       vb=0,       mb=ma,       bn=2an,       nm=0.

This is the [thirteen-dimensional prescribed-corner example](2026-10-24-075058-prescribed-corner-filtrations-fail-to-lift-across-derived-cuts.md) at
lambda=1, mu=2. Its simple right-module projective dimensions are

    (pd S_f, pd S_0, pd S_1)=(2,4,3).

The new verifier reconstructs the source and checks these finite
resolutions, including every nonzero kernel short exact sequence and
the terminal isomorphisms. Thus the GF(3) source scope is certified
directly; it is not inferred by reducing an unchecked rational output.

Let G be the basic sum of all radical quotients of indecomposable right
R-projectives, including the projectives themselves. The engine's ADR
algebra uses first-map-then-second composition, so in ordinary function
composition notation it is

    B=End_R(G)^op.

For the repository's left-module formulation take A=R^op. Then G is the
usual sum of radical quotients of left A-projectives, and eBe=A. Opposite
algebras have the same global dimension. This fixes the possible opposite
convention explicitly rather than inferring it from a determinant, which
would not detect transposition.

The original projectives occur first in the supported ADR construction.
The verifier independently reconstructs the same ordered list using only
the supported radical inclusions and cokernels, then checks all pairwise
Hom dimensions against the ADR Cartan matrix. The ten objects, in order,
are

    P_f, P_0, P_1,
    P_0/rad^3 P_0,
    P_1/rad^2 P_1,
    P_0/rad^2 P_0,
    P_f/rad^2 P_f,
    S_1, S_0, S_f.

Thus e is the sum of the first three ADR vertices, not a vertex subset
selected merely because its Cartan block happens to have the right size.

The quasi-heredity and finite global dimension of B are the standard ADR
input already used by this campaign. A local source locator is Tsukamoto,
arXiv:1805.08085v2, `source/arxiv-source.tex`, lines 365--394 and 509--522.
The construction here does not independently audit that theorem.

## The exact singular quotient

Delete the first three ADR vertices with QPA's supported
`quiver_algebra_of_a_mod_aea([1,2,3])` operation. In the order of the seven
remaining modules displayed above, its source-row Cartan matrix is

    C(C) = [1 0 1 0 0 1 0]
           [1 1 1 0 1 0 0]
           [0 0 1 0 0 1 0]
           [0 0 0 1 0 0 1]
           [0 0 2 0 1 0 0]
           [1 1 0 1 0 1 0]
           [0 0 0 0 0 0 1].

The sum of all entries is nineteen. The following is an exact integer
kernel vector, not a vector in characteristic three:

    C(C) [0,-1,-1,0,2,1,0]^T = 0.

It is nonzero, so det C(C)=0 over Z. For a finite-dimensional algebra of
finite global dimension, finite simple projective resolutions give an
integer inverse to its Cartan matrix. Therefore this C has infinite global
dimension. This conclusion uses only the nonsingularity implication, not
the Cartan determinant conjecture or a bounded failed resolution search.

For reference the engine presentation has vertices v4,...,v10 and arrows

    a5:v4->v6,    a7:v5->v4,    a8:v5->v8,
    a11:v6->v9,   a12:v7->v10,
    a13,a14:v8->v6,            a15:v9->v5,    a16:v9->v7.

Its recorded relations over GF(3) are

    a8 a13=0,
    2a7 a5+a8 a14=0,
    a11 a15=a11 a16=a13 a11=a14 a11=0,
    a15 a8=a16 a12=0,
    a7 a5 a11=a15 a7 a5=0.

Some displayed relations are redundant Gröbner consequences. The
verifier reconstructs the actual quotient and its projectives; it does
not replace the supported ADR-to-quotient calculation by this presentation.

## Consequence for the proposed reduction

The original corner A has finite global dimension, so Claim 101 implies
that the derived quotient B/^L BeB has bounded total homology. Nevertheless
its degree-zero homology is the singular algebra C above. Thus boundedness
of the derived quotient and the ADR Loewy construction do not justify
replacing it by an ordinary quasi-hereditary or finite-global-dimension
quotient. The higher homology is essential even for this small source.

This does not prove or disprove derived tensor nilpotence of the retained
higher homology. Nor does it exclude a different sign-preserving
replacement with the same ordinary Cartan matrix. It refutes precisely
the proposed universal finite-global-dimension/QH property of the ordinary
ADR quotient, which would have supplied one input to that route.

## Reproduction and record scope

The [verification manifest](../../../results/cartan-determinant-proof/adr-projective-quotient-GF3.md)
records the exact GF(3) scope, source conventions, engine version, successful
run and certificate identity. The [self-contained verifier](../../../experiments/cartan-determinant-proof/verify_adr_projective_quotient.py)
regenerates the fixed witness without searching quotient resolutions:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/cartan-determinant-proof/verify_adr_projective_quotient.py --certificate data/cartan-determinant-proof/adr-projective-quotient-GF3.json
```

The local certificate is `data/cartan-determinant-proof/adr-projective-quotient-GF3.json`.
It is deliberately untracked. No claim is made beyond the stated finite
field without a separate proof.

## Canonical implications

Claim 105 refutes the proposed universal finite-global-dimension property
of the ordinary ADR quotient. The bounded derived quotient must retain
its higher homology; its degree-zero algebra cannot replace it in a
universal sign reduction. Other Cartan-preserving replacements remain
available as research targets.

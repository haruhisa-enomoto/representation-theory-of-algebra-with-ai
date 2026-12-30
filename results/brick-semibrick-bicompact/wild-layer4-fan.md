# Wild layer-tree framing: closed rational finite fan

Date: 2026-10-17T13:04:55+09:00
Agent: OpenAI coding assistant
Status: verified-computationally for the exact rational checks below;
mathematical interpretation proved/agent, not independently audited.

## Question and scope

Does the first wild layer tree in the cyclic commutative-corner reduction
force brick-infinitude? No: this fifteen-dimensional algebra has a closed
finite cover by two-term silting cones in characteristic zero, despite an
indefinite corner multiplicity form. This is an auxiliary-method boundary,
not a counterexample to an authorized named conjecture.

## Reproduce

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/verify_wild_layer4_fan.py
```

Local output: `data/brick-semibrick-bicompact/wild-layer4-fan.json`.
The verifier does not depend on scratch or existing data. It creates one
fixed differential per nonstalk vector, using seed 20261017 and coefficients
in {0,...,100}; no retries or search. It uses QPA's generic module-Hom basis
for Hom(Q,P), records that basis as exact vertex matrices, and records every
coefficient matrix. A path-tip projective-map constructor failed in the
exploratory run; the generic checked Hom API is the successful workaround.

Backend: qpa-rust 0.2.1; Python 3.12.11; coefficient field Q. Preflight passed.
The installed release is recorded at runtime rather than inferred from the
release named in the computation document. QPA performs algebra/module
operations and the maintained `lib/two_term_complexes_qpa.py` performs the
shifted-Hom tests through QPA.

Recorded output SHA-256:
`e6ec1b048eeffbbc511dab10963a10117265a2b2ef576ce66d76075a2bdbcc47`.
The output includes a timestamp; regeneration need not match this hash.

## Encoding and checks

QPA uses right modules over the opposite of the paper-left algebra, row
actions, traversal-order paths, and complexes in degrees -1,0. The quiver
has a source loop y, an arrow a:s->r, and an old loop t. Relations:

    y^4, t^4, y a t - a t^3 - y^3 a.

The algebra dimension is 15. Projectives P,Q have dimensions (4,7),(0,4).
The cyclically ordered vectors are

    (1,0),(0,1),(-1,0),(0,-1),
    (1,-3),(1,-2),(3,-5),(2,-3),(3,-4),(1,-1),
    (4,-3),(3,-2),(5,-3),(2,-1),(3,-1).

The verifier checks their g-vectors, angular order, all adjacent determinants
(equal to one), all 15 self shifted-Hom vanishings, and all 30 directed
adjacent shifted-Hom vanishings. Each adjacent pair is presilting with two
independent g-vectors, so its basic support is silting. These finitely many
cones cover the plane. No unverified indecomposability assumption on an
individual displayed differential is needed.

The cover implies brick-finiteness over algebraically closed fields of
characteristic zero. It is not a positive-characteristic certificate or an
exact brick census. The symbolic note separately proves the form and the
absence of bricks in one negative stratum in every characteristic.

## Mathematical record

[Wild layer tree, negative multiplicity stratum, and finite cover](../../threads/brick-semibrick-bicompact/notes/2026-10-17-130455-wild-layer-tree-with-a-finite-brick-cover.md).

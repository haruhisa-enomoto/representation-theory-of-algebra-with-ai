# Fixed finite-type tests for brick cut-and-deform descent

Date: 2026-10-18T08:42:02+09:00
Agent: OpenAI coding assistant
Status: verified-computationally over F5; the stated consequence over its algebraic closure uses the separate split-census transport argument.

## Question and scope

Does every nonsimple brick in these explicit finite-type examples have a
simple cut which is a degeneration of a brick of the same dimension vector?
These are tests of the general no-gap route, not a proof for arbitrary
representation-finite algebras. The companion
[mathematical note](../../threads/brick-conjectures/notes/2026-10-18-084202-brick-finite-special-biserial-accessibility-and-general-descent.md)
also proves a separate, noncomputational extension to brick-finite
special-biserial algebras.

Eleven fixed presentations have complete censuses. Counts are module
isomorphism classes, not distinct dimension vectors, and are not deduplicated
between presentations.

| Presentation | Algebra dimension | Indecomposables | Bricks | Brick dimensions |
|---|---:|---:|---:|---|
| R6 | 14 | 114 | 21 | 1–7 |
| R24 | 14 | 117 | 23 | 1–7 |
| ext-4 | 12 | 59 | 19 | 1–7 |
| ext-7 | 13 | 60 | 20 | 1–7 |
| ext-15 | 13 | 113 | 20 | 1–7 |
| co-2 | 12 | 59 | 19 | 1–7 |
| co-30 | 13 | 63 | 20 | 1–7 |
| co-39 | 15 | 108 | 25 | 1–7 |
| square-out | 14 | 53 | 38 | 1–9 |
| square-in-b | 15 | 53 | 38 | 1–9 |
| square-in-e | 15 | 38 | 32 | 1–7 |

Totals: **837 indecomposable entries, including 275 brick entries**.
The three square examples have respectively 35,35,29 distinct brick vectors;
these must not be substituted for their brick isomorphism-class counts.

## Exact presentations

All names below are replay labels, not new mathematical terminology. Work
with right modules and traversal-order multiplication.

The base algebra has vertices (c,0,e,b), arrows
`u:c→0`, `x:0→0`, `v:0→e`, `w:c→b`, and relations `x²=xv=0`.
For each extension add a vertex `new` and one arrow `t:new→c`:

| Label | Additional zero relations |
|---|---|
| R6 | tw, tux |
| R24 | tw, tuv |
| ext-4 | tu, tw |
| ext-7 | tu |
| ext-15 | tw, tux, tuv |

The script calls the new arrow t0 in the last three rows. R6 and R24 are
the previously unfinished candidates from the October 4 pause handoff.

For the coextension labels, take the opposite base algebra, suffixing vertex
and arrow names by `_op`, and add `t0:new→e_op`. The base relations are
`x_op²=0` and `v_op x_op=0`. Add:

- co-2: `t0 v_op=0`;
- co-30: `t0 v_op u_op=0`, `t0 v_op x_op=0`;
- co-39: an additional arrow `t1:new→b_op`, with relations
  `t1 w_op + t0 v_op u_op=0`, `t0 v_op x_op=0`.

For the square cases use vertices (1,2,3,4,5,6), arrows
`a:1→2`, `b:2→4`, `c:1→3`, `d:3→4`, `e:2→5`, and relation `ab=0`.

- square-out adds `f:2→6` and `af=0`;
- square-in-b adds `f:6→2` and `fb=0`;
- square-in-e adds `f:6→2` and `fe=0`.

In particular square-out is not biserial: three arrows leave vertex 2.
The finite-type consequence below therefore includes a genuinely nonbiserial
example. The last case is a gentle control, not a new nonbiserial class.

## Certificate and verifier

- Program: [`experiments/brick-conjectures/verify_no_gap_continuation.py`](../../experiments/brick-conjectures/verify_no_gap_continuation.py).
- Local certificate: `data/brick-conjectures/no-gap-continuation.certificate.json`.
- Certificate SHA-256: `4205c91bcbd1885225029ab67aeefbbdc955b764158df17e630e99fdbecf46ae`.
- Local replay report: `data/brick-conjectures/no-gap-continuation.replay.json`.
- Engine: qpa-rust **0.2.1**, read from package metadata at replay time.
- Exact coefficient field: F5. Vertex and arrow orders are fixed by
  `presentation()` in the verifier. Matrices act on row vectors.
- No random choices enter the fixed inputs. Any backend basis choices are
  immaterial to the isomorphism and closure assertions.

Replay from the repository root:

```bash
uv run python experiments/brick-conjectures/verify_no_gap_continuation.py \
  --verify data/brick-conjectures/no-gap-continuation.certificate.json \
  --report data/brick-conjectures/no-gap-continuation.replay.json
```

If the ignored data is unavailable, regenerate just these fixed cases:

```bash
uv run python experiments/brick-conjectures/verify_no_gap_continuation.py \
  --generate data/brick-conjectures/no-gap-continuation.certificate.json \
  --report data/brick-conjectures/no-gap-continuation.replay.json
```

Generation uses uncapped AR knitting with the independently retained counts
as an extra check; replay does not repeat the candidate search. A regenerated
certificate may use different module bases or ordering, so its byte hash need
not match the archived one. Replay compares mathematical invariants, not a
package revision allowlist or fixed matrix normal form.

The certificate stores every indecomposable's dimension vector and arrow
matrices. The verifier reconstructs the fixed algebra and checks:

1. all module relations, pairwise nonisomorphism, and split local
   endomorphism residues;
2. inclusion of all simple, projective and injective seeds;
3. closure under every irreducible predecessor and successor;
4. the brick counts and dimension spectra;
5. a brick vector d−e_i for every nonsimple brick vector d;
6. all local simple Hom/Ext margins; every brick with no positive margin
   is isomorphic to the inherited inaccessible seven-dimensional brick or
   its dual. There is exactly one in each of the first eight cases and none
   in the three square cases.

The first replay caught an expected-count transcription error: the exploratory
square summaries printed numbers of distinct brick vectors under the label
“bricks”. The tracked expected isomorphism-class counts above are corrected;
the complete replay, not those diagnostic labels, is the evidence.

## Mathematical consequences and limits

AR-neighbour closure, together with the finite-component theorem, proves the
complete F5 census. All endomorphism residues are F5, so the established
[split-census transport](../../threads/brick-conjectures/notes/2026-10-04-163515-field-transport-and-finite-field-brick-cuts.md)
gives representation-finiteness and the complete brick list over the algebraic
closure of F5. Hom and Ext dimensions commute with that scalar extension.

Over that algebraic closure, a strictly positive local margin gives an actual
brick simple cut by Claim 45. Each exceptional seven-dimensional brick is
inflated from the old algebra, or its opposite, with zero space at the new
vertex. The existing [polynomial six-dimensional brick replacement](../../threads/brick-conjectures/notes/2026-10-04-183811-faithful-finite-type-brick-without-simple-cuts.md#the-nonbrick-quotient-is-a-degeneration-of-dimension-six-bricks)
therefore inflates too. In the opposite case take its dual. This proves
cut-and-deform descent for all eleven presentations in this characteristic.
The three square cases even have actual brick simple cuts for every
nonsimple brick. No all-characteristic assertion is extracted from this
computation.

Five other attachment diagnostics stopped at 180 seconds: ext-9, co-2-7,
co-2-24, co-7 and co-24, indexed by the old 57-module certificate. They are
not in this certified package and remain undecided. In particular the eleven
completed examples are not an exhaustive classification of attachments or
of possible counterexamples.

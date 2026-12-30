# Hochschild characteristic maps for the four-vertex sl2 seed

Date: 2026-10-11T16:51:13+09:00
Agent: OpenAI coding agent
Status: verified-computationally, in the exact finite scope below

## Question and scope

For the fixed 56-dimensional four-vertex algebra B over Q, compute HH^a(B,B)
for 0<=a<=3 and determine whether HH^3(B,B)->Ext_B^3(M_n,M_n) is nonzero
for n=0,1,2. This is a diagnostic for the nonsplit cancellation construction.
It is not an all-n verification and does not materialize the new
3249-dimensional algebra C or compute Ext over C.

## Conventions and engine

- Exact field: Q.
- Engine: Python `qpa`, qpa-rust 0.2.0; runtime version included in the JSON.
- QPA preflight: `uv run python tools/research_preflight.py --profile qpa`
  passed in this session.
- Right modules, row matrices, traversal-order path products. The encoded
  algebra is opposite to the paper-left algebra in the mathematical note.
- The enveloping algebra is QPA's B^op tensor B. Its diagonal module is
  constructed from QPA's multiplication and canonical coordinates.
- The coefficient bimodule End_k(M_n) has matrix-unit actions R_a T and T R_b.
  QPA checks its relations and the action homomorphism B->End_k(M_n).

QPA computes the syzygies, Hom/Ext spaces, compositions and quotient
coordinates. Python only supplies the presentations and structured inputs.

## Regeneration command

From the repository root:

```bash
uv run python experiments/enomoto-questions/eno004_hochschild_characteristic.py \
  --output data/enomoto-questions/eno004-hochschild-characteristic.json
```

There are no random inputs. The output is local and Git-ignored. The
experiment contains the full algebra/module definitions and asserts the
following invariants, so it can be checked without the original JSON.

## Result

- dim B = 56.
- Dimensions of the diagonal bimodule and its first three syzygies:
  56, 164, 56, 4; the last is projective.
- Hochschild dimensions in degrees 0,1,2,3: **1,3,15,17**.
- For each n=0,1,2, Ext^3_{B^e}(B,End_k(M_n)) has dimension one.
- The characteristic map has **rank one for each of these three n**.

The map is computed by composing all 17 Hochschild representatives with
the checked bimodule action map and taking their Ext quotient coordinates.
It is not inferred from nonzero dimensions alone. The JSON preserves those
ordered image coordinates in QPA's chosen bases.

One successful complete durable run passed. This is one-engine evidence;
no independent implementation or independent mathematical audit is claimed.
The all-n nonvanishing and the ordinary nonsplit construction are separate
constructing-agent arguments in
[the proof note](../../threads/enomoto-questions/notes/2026-10-11-164622-eno004-nonsplit-third-ext-cancellation.md).

## Local output

`data/enomoto-questions/eno004-hochschild-characteristic.json`

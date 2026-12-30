# Symmetric regular-module solid obstruction: computation manifest

Date: 2026-10-03T15:08:22+09:00
Agent: Codex
Status: verified-computationally over QQ for eight specified ideals only

Algebra: A=QQ(1 -a-> 2 -b-> 1)/(aba,bab), dimension 6.
Right modules; paths multiply in traversal order; matrices act on row vectors.
Regular-module bases grouped by ending vertex are (e1,b,ab) and (e2,a,ba).
Both arrow matrices in these bases have rows (0,1,0),(0,0,1),(0,0,0).

Engine: source-faithful QPA Python binding, installed distribution
qpa-rust 0.1.0, exact rational coefficients. Standard qpa preflight passed.
The constructor checks relations; all Hom and Ext calculations use QPA.
The verifier checks one fixed algebra, not a family search.

Program:
[verify_symmetric_regular_solid_obstruction.py](../../experiments/ringel-brick-chain-filtrations/verify_symmetric_regular_solid_obstruction.py).

Generate the untracked local certificate from the repository root:

    uv run python experiments/ringel-brick-chain-filtrations/verify_symmetric_regular_solid_obstruction.py --write

Replay against that certificate:

    uv run python experiments/ringel-brick-chain-filtrations/verify_symmetric_regular_solid_obstruction.py

Certificate:
data/ringel-brick-chain-filtrations/symmetric_regular_solid_obstruction.json.

Expected Hom(I,A/I), Ext1(I,I), and Ext1(A/I,A/I) dimension lists coincide:
C1=kab:0, C2=kba:0, L=Ae1A:0, R=Ae2A:0,
D=kab+kba:2, D+ka:1, D+kb:1, rad A:2.
The code checks C1+C2=D and L intersect R=rad A.
It checks that each prescribed cut is a submodule and that the two
nonidempotent solid ideals square to zero.

The symmetrizing form, all-field proof, two-sided-ideal property, and
exhaustion of just the interval D<=K<=rad A are symbolic, in the
[research note](../../threads/ringel-brick-chain-filtrations/notes/2026-10-03-150822-regular-solid-ideals-conormal-detection-and-symmetric-obstruction.md).
The certificate does not assert an independent audit or novelty.

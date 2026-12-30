# Two generator obstructions for AUS-014

Date: 2026-09-12T20:04:55+09:00
Agent: /root

Status: verified-computationally over F₂ at n=4; the linked proof transports
the obstruction to its algebraic closure. This does not refute AUS-014.

Run from the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-questions/auslander_triangular_transfer.py --out data/auslander-questions/aus014-transfer/generator-obstructions.json
```

Engine: QPA Rust port through its Python bindings, package qpa-rust 0.1.0.
Right modules use row matrices and traversal-order path multiplication.
All module operations, indecomposability tests and resolutions use QPA.
The script constructs the two precise generators in the
[proof note](../../threads/auslander-questions/notes/2026-09-12-200350-an-exactness-obstruction-in-the-auslander-triangular-comparison.md).

The triangular algebra has vertices s,t, loops u,v, arrow a:s→t,
and relations u⁴=v⁴=0, ua=av. Its dimension is 12. The Auslander algebra
has vertices 1,…,4 and arrows u_i:i→i+1, d_i:i+1→i, with
u₁d₁=0 and u_i d_i=d_(i−1) u_(i−1) for i=2,3. Its dimension is 30.
The script gives the matrices for every summand; the output lists them
by the triples defined in the note.

| Generator | Summands | Tested simple | Three remaining relative kernels | Conclusion |
|---|---:|---|---|---|
| G⁺₄ over T₂(R₄) | 23 | [0,3,0] | (4,3), (3,4), (4,2) | pd>4 |
| K₄ over Γ₄ | 15 | P₃ | (1,2,3,2), (1,2,2,3), (1,2,2,1) | pd>4 |

Both sums are basic generator-cogenerators; QPA checks all summands
indecomposable with residue endomorphism field F₂ and checks inclusion
of all indecomposable projectives and injectives.
The result uses the nonzero relative kernels at resolution length parameter
5, not the numeral in QPA's legacy `projdim > 3` string. That numeral is
the summand index. The source audit and interpretation are in the note.
The vectors alone are summaries; the QPA calculation supplies the
non-additivity tests, rather than inferring them from dimension vectors.

The deterministic two-case run completed successfully. No full global
dimension or infinite projective dimension is claimed. A scratch attempt
to construct the entire endomorphism presentation was interrupted and
contributes no evidence.

Retained outputs:

- `data/auslander-questions/aus014-transfer/generator-obstructions.json`
- `data/auslander-questions/aus014-transfer/source-citations.json`

The second file is an incomplete literature lookup: Semantic Scholar was
rate-limited, and OpenAlex's title/author match had an uncertified edition date.

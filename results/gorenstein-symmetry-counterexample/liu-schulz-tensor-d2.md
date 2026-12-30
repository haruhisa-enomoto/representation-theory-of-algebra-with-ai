# A rational two-syzygy pair beyond the Cartan obstruction

Date: 2026-10-09T22:27:04+09:00
Agent: /root/regular_ext_construction; /root (durable record)
Status: verified-computationally for the finite checks below

Over Q with Liu–Schulz parameter q=2, the program explicitly presents
S=A tensor Q[t]/(t²) of dimension16 and the4-dimensional module
U=(A/(x+y)A) tensor Q. QPA computes minimal syzygy dimensions
4,12,20,28,36 through degree4, End dimension3, self-Ext dimensions4,4
in degrees1,2, and the complete Hom matrix
`[[16,4,20],[4,3,7],[20,7,27]]` for S,U,Omega²U, rows targets.
The associated End algebra has dimension108 and symmetric singular
Cartan matrix. No full End multiplication was constructed.

The conclusion that both regular dimensions are infinite uses the
separate restriction proof and literature input in
[the note](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-09-222704-tensor-pair-passes-cartan-but-fails-restriction.md).
The finite calculation does not certify an infinite resolution.

All algebra/module operations use QPA-rust0.1.0 with exact rational
coefficients, right row actions and paths in traversal order. The input
relations and matrices are embedded in the standalone program. The
constructing agent completed the finite run; the durable script embeds
the same build function and changes only the output destination.

Regenerate from the repository root:

```text
uv run python experiments/gorenstein-symmetry-counterexample/check_liu_schulz_tensor_d2.py
```

Output: `data/gorenstein-symmetry-counterexample/liu_schulz_tensor_d2.json`.
SHA-256: `97c3eb6a7f36df59a766e8c8d25138c5f8cba11d99f07ed8563a433da5947d8b`.
The JSON includes elapsed time, so the recorded hash is transfer integrity,
not a promised byte-for-byte regeneration hash.

# Dense extension over the symmetric16-dimensional algebra

Date: 2026-10-09T22:16:10+09:00
Agent: /root/cotilting_construction; /root (durable module run)
Status: verified-computationally for construction and presentation only

Over F_5, take the exact sum of all38 ordered QPA basis elements in
Ext¹(U,V), with U,V the two9-dimensional modules in the
[corner input](symmetric-corner16-F5.md). Its middle term E is indecomposable
of dimension18. For G=S direct_sum U direct_sum E the actual Hom matrix is
`[[16,9,18],[9,19,21],[18,21,36]]`, symmetric with determinant1620.
QPA produced a complete presentation of its167-dimensional endomorphism
algebra: three vertices,32 arrows,831 relations. Its completeness flag
was false for `relations_may_be_incomplete`, and its dimension was checked.
Neither regular injective dimension is established by this computation.
The later [bounded prefix calculation](corner16-dense-prefix.md) is complete
and inconclusive: both regular dimensions are at least3, with infinity
allowed, and each next nonprojective-injective syzygy exceeds the size cap.

All module and algebra operations use QPA-rust0.1.0; scalar matrix
calculations use SymPy1.14.0. Modules have right row action and paths
multiply in traversal order. The QPA End multiplication is opposite to
ordinary composition. Both algebra orientations remain candidates to test.
A12GiB address-space guard was used. Construction is deterministic relative
to the stored matrices and ordered QPA Ext basis; the output stores the
source algebra, resulting matrices, field, coefficients, and engine version.

From the repository root, regenerate modules alone with:

```text
uv run python experiments/gorenstein-symmetry-counterexample/check_corner16_dense_extension.py --output-dir data/gorenstein-symmetry-counterexample
```

Append `--build-end` to regenerate the complete endomorphism presentation.
This presentation conversion completed in the constructing agent's original
run. The durable module generator was also run successfully, and the new
module matrices matched the original input to that conversion exactly.

To run bounded regular-resolution prefixes using that saved presentation:

```text
uv run python experiments/gorenstein-symmetry-counterexample/check_corner16_dense_extension.py --output-dir data/gorenstein-symmetry-counterexample --load-end data/gorenstein-symmetry-counterexample/corner16_F5_dense_extension_end.json --resolution-bound 10 --dimension-cap 1000
```

This last command is a continuation command, not a claim of a completed
prefix at this checkpoint. `--side R` or `--side Rop` restricts its side.
Each completed degree is saved. Before constructing the next kernel, the
resolver uses QPA's top and indecomposable-projective dimension vectors
to compute its exact dimension vector and stop if it would exceed the cap.
This arithmetic was checked against an actual minimal syzygy over dual
numbers; it supplies a size, not a constructed next module. A bound or cap without termination is
inconclusive. A resource failure supplies no homological lower bound.

Local outputs and SHA-256:

- `data/gorenstein-symmetry-counterexample/corner16_F5_dense_extension.json`: `d33b9d02bbc46197dbf9237496417f59a3b816ccf0432f4311db431de393da32`.
- `data/gorenstein-symmetry-counterexample/corner16_F5_dense_extension_end.json`: `aba323515882d3c40ce822e5b546d09bd7bd37c5152601d1f7102532c50733bc`.

[Extension-family rank bounds and construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-09-221610-dense-extension-over-the-symmetric-corner.md).

# Exact dimensions and Euler return of the 65-word mirror

Date: 2026-10-10T05:11:46+09:00
Agent: /root
Status: verified-computationally for the exact matrices below.

The [constructing proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-051146-ordinary-kernel-replacement-and-cubic-nilpotence.md)
supplies ordinary selforthogonality and finite global dimension. This record
computes dimensions and the induced K0 map over Q. It does not establish
categorical vanishing: the proof gives Q²≠0 and Q³=0, while this calculation
gives Q_*²=0.

Let C be the243×243 dimension Cartan matrix of A25⊗kA3^⊗4, with the
auxiliary grid first and the A25 vertex last. Let G be the243×198 matrix
of the retained staircase's three summands followed by the65 first-P words,
each with its three A25-projective coefficients. The program explicitly
generates these theoretically supplied dimension vectors. Selforthogonality
identifies E=GᵗC^(-t)G with the ordinary Hom matrix. Its four block sums are

    [[9752, 2292], [12406, 16500]].

Thus dim H=39301, dim End(H)=40950, and the ordinary mirror has
dimension184352 and441 simples. The exact integer matrix

    Q_*=CᵗC⁻¹−G E⁻¹GᵗC⁻¹

has rank45 and square zero. No field reduction or floating-point arithmetic
is used. All198 ordinary summand columns are retained in G.

Generate and check the record from the repository root:

```text
uv run python experiments/gorenstein-symmetry-counterexample/kernel65_mirror_euler.py --output data/gorenstein-symmetry-counterexample/kernel65-mirror-euler.json
uv run python experiments/gorenstein-symmetry-counterexample/kernel65_mirror_euler.py --verify data/gorenstein-symmetry-counterexample/kernel65-mirror-euler.json
```

The deterministic mathematical inputs are the Cartan matrices, five
staircase multiplicity matrices, and65 words in the program. The output
contains C,G,E,E⁻¹,Q_* and dimensions; generation checks all the displayed
identities. Verification reconstructs C,G,E and checks the supplied inverse
and return. This is a certificate check using the same matrix backend, not
an independent mathematical audit or an independent software implementation.

Backend: Python3.12.11, SymPy1.14.0; exact integers and rationals. No algebra
or module operation is performed. Run date:2026-10-10T05:10:22+09:00.
Local data: `data/gorenstein-symmetry-counterexample/kernel65-mirror-euler.json`.
SHA-256: `8eb16785b60ea73143254a267f0e16700cf18640a37cf21fcd8ec482950f1a3d`.
The timestamp in the output is run metadata and changes on regeneration.

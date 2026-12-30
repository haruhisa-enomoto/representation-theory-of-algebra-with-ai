# Symmetric corner of dimension16 over F_5

Date: 2026-10-09T21:56:31+09:00
Agent: /root/cotilting_construction; /root (durable run)
Status: verified-computationally at the finite scope below

The explicit16-dimensional symmetric quantum complete intersection and
its five actual modules of dimensions16,15,1,9,9 are constructed with
qpa-rust0.1.0. The19-dimensional input decomposes as1+9+9. Exact Hom
dimensions give the5-by-5 matrix in the evidence note. For all31 nonempty
subsets,22 fail both integer-lattice conditions. The remaining9 satisfy
Gorenstein symmetry by the separately stated one-complement/locality
arguments, which retain proved/agent status. No End multiplication or
regular resolution is computed. No other module or field is covered.

The field is F_5. Modules use right row-vector action; paths multiply
in traversal order. All algebra and module operations use QPA; SymPy1.14.0
performs exact rational integer-lattice calculations. A16GB address-space
guard is active and was not hit.

Regenerate from the repository root:

```text
uv run python experiments/gorenstein-symmetry-counterexample/verify_socle_free_rational_bridge.py --generate data/gorenstein-symmetry-counterexample/socle-free-rational-bridge.json
uv run python experiments/gorenstein-symmetry-counterexample/check_symmetric_corner16_F5.py
```

The first command supplies the previously recorded rational module. Its
denominators are invertible modulo five. The second command verifies the
reduced relations and transports the specified paths; it does not assume
that rational self-Ext assertions survive reduction.

Local, untracked outputs and SHA-256 hashes:

- `data/gorenstein-symmetry-counterexample/corner16_F5_modules.json`: `7ae0caa04bf98533ce70b532b9dd1000ea5a6e574f77a1dddc850d9fa0d73ada`.
- `data/gorenstein-symmetry-counterexample/corner16_F5_subset_lattice.json`: `ce39b615901b083389068f06ac878f80a62b516a9e0fd7637ce363d08a449090`.

[Construction and deductions](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-09-215631-symmetric-corner16-f5-subsets.md).

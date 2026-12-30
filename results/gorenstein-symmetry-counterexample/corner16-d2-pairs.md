# Three nonselforthogonal two-syzygy pairs over F_5

Date: 2026-10-09T22:16:10+09:00
Agent: /root/regular_ext_construction; /root (durable record)
Status: verified-computationally for the stated finite module calculations

For each of U, V and E18 over the symmetric16-dimensional algebra S, QPA
computed the first two minimal syzygies, self-Ext dimensions in degrees1
and2, and all three Hom spaces involving Omega²U needed for the Cartan
matrix of End(S direct_sum U direct_sum Omega²U). The dimensions of these
three endomorphism algebras are678,1718,697. Their determinants are
-4906,-4906,-2268, and both integer-lattice conditions fail in every case.
The consequent two-sided infinitude uses the proved/agent argument in
[the note](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-09-221610-nonselforthogonal-two-syzygy-pairs.md).
No full End algebra or regular resolution was constructed in these checks.

The coefficient field is F_5; modules use right row actions and paths
multiply in traversal order. QPA-rust0.1.0 performs all module operations;
SymPy1.14.0 performs only exact integer and rational matrix calculations.
The constructing agent ran all three cases successfully. The durable
program changes only the input/output paths of that completed calculation.

Inputs are the module matrices from the
[corner manifest](symmetric-corner16-F5.md) and
[dense-extension manifest](corner16-dense-extension.md). From the repository root:

```text
uv run python experiments/gorenstein-symmetry-counterexample/check_corner16_d2_pairs.py U
uv run python experiments/gorenstein-symmetry-counterexample/check_corner16_d2_pairs.py V
uv run python experiments/gorenstein-symmetry-counterexample/check_corner16_d2_pairs.py E18
```

Exact outputs under `data/gorenstein-symmetry-counterexample/` and SHA-256:

- `corner16_d2_discriminator_U_F5.json`: `6b972aa4b93631d260ae4fe69744d4759d53dc97cd4515d98b29c75689e22513`.
- `corner16_d2_discriminator_V_F5.json`: `997b8500d3ec198c55bbb90fe96ab2424d08c7464b0dbb621b665f9de11e5240`.
- `corner16_d2_discriminator_E18_F5.json`: `dfee24aba4136410de613669d00e513f071dae42c28ea0a53b7195b498560538`.

The JSON includes elapsed time, so regeneration need not reproduce its
byte hash. All mathematical entries are deterministic for these inputs.
No assertion about any other module or field follows from this calculation.

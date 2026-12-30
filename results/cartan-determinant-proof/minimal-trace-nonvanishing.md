# A minimal module with nonvanishing trace tensor

Date: 2026-09-16T22:54:20+09:00
Agent: /root
Status: verified-computationally over QQ; field-independent proof in the note

The fixed two-vertex algebra with arrows a,b:0->1 and c,d:1->0
and relations ac=ad=bc=ca+db=0 has dimension 13, global dimension
four, and Cartan matrix [[2,3],[3,5]]. Paths are traversed from left
to right, and modules are right modules.

For H with dimension vector (1,1) and a acting as 1, all other
arrows acting as zero, pd H=2 and End(H)=QQ. H embeds in both
indecomposable projectives, once in each Hom-space basis. The
dual Hom(H,A), realized as a right module over the opposite algebra,
has c_op acting as 1, all other arrows zero, and pd2. Their tensor
product has dimension one. The trace quotient adds the relation
bd=0; it has dimension nine and Cartan matrix [[1,2],[2,4]].

Expected simple-resolution projective multiplicities, in degree order:

```text
T_0: (1,0), (0,2), (3,0), (0,1), (1,0), (0,0)
T_1: (0,1), (2,0), (0,1), (1,0), (0,0), (0,0)
H:   (1,0), (0,1), (1,0), (0,0)
```

The proof of minimality, explicit identification of the dual and trace,
and field-independent exact resolutions are in the
[mathematical note](../../threads/cartan-determinant-proof/notes/2026-09-16-225420-minimal-trace-nonvanishing-and-ext-one-obstruction.md).
This refutes a general tensor-vanishing shortcut. The algebra has
Cartan determinant +1 and is not a counterexample to the conjecture.

Backend: qpa-rust 0.1.0 Python binding, exact rational arithmetic.
Scope: this one deterministic presentation and the specified modules;
no parameter search and no assertion of independence between QPA interfaces.

Local certificate, intentionally untracked:
`data/cartan-determinant-proof/minimal-trace-nonvanishing.json`.

Regenerate from the repository root:

```bash
uv run python experiments/cartan-determinant-proof/verify-minimal-trace-nonvanishing.py --write
```

Verify the certificate with a fresh computation of its fixed witness:

```bash
uv run python experiments/cartan-determinant-proof/verify-minimal-trace-nonvanishing.py
```

Both commands completed successfully. The independent mathematical check
uses path bases and the explicit exact sequences in the note; it is not
a second software implementation.

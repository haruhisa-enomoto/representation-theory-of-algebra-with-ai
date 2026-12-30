# Ext-index field extension: computation and source manifest

Date: 2026-09-27T17:14:36+09:00
Agent: /root/homological_candidates (computation); /root (integration)
Status: author-run fixed certificate passed; no independent audit or owner check.

The [constructing proof](../../threads/homological-implications/notes/2026-09-27-171436-ext-index-field-extension-counterexample.md)
refutes Nasseh–Yoshino Conjecture (E) with a one-dimensional commutative
noetherian local Q-algebra. The finite computation covers the twelve-dimensional
Jørgensen–Şega input algebra A at α=2 and one bounded Ext calculation.
The all-degree input theorem and the noetherian field-extension argument
are symbolic, not inferred from this finite check.

The engine is source-faithful Python QPA (`import qpa`), qpa-rust 0.1.0,
using exact rational coefficients. The program encodes A by a one-vertex
five-loop quiver, the ten quadratic relations displayed in the proof,
and all pairwise commutators. Modules are right modules, compatible with
the commutative source algebra. The checked invariants are dimension 12,
radical layers (1,5,5,1), socle dimension 1, and

    dim Ext_A^i(M,T_4) = 0,0,1,1,0,0  for i=1,...,6,

where M is the image of the source's d_0 and
T_4=A/(u1−u2,u1−16u3,u1−u4,u5). The program specifies their matrices.

The author ran the QPA preflight successfully and generated and checked
the fixed certificate using the scratch copy of the program now preserved
verbatim as
[`verify_ext_index_field_extension.py`](../../experiments/homological-implications/verify_ext_index_field_extension.py).
The integrating lead did not repeat the computation or proof.

Reproduce from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/homological-implications/verify_ext_index_field_extension.py data/homological-implications/ext-index-field-extension/certificate.json
```

Regenerate the certificate if it is unavailable:

```bash
uv run python experiments/homological-implications/verify_ext_index_field_extension.py --write data/homological-implications/ext-index-field-extension/certificate.json
```

Author-reported output:

```json
{"status":"PASS","field":"Q","dimension":12,"Ext_dimensions":[0,0,1,1,0,0],"engine":{"name":"qpa-rust","version":"0.1.0"}}
```

Program SHA256: `9c03cdf7d75022d0124c0d4e053876939932e4de65ad6b2d02b6a24be9edca23`.
Certificate SHA256: `e9e0d3e6d511f8b197aae3c75fb682fde20a04a46e008a3b645ff4fecbede933`.

Local data files produced during integration:

- `data/homological-implications/ext-index-field-extension/certificate.json`
- `data/homological-implications/ext-index-field-extension/forward-citations.json`
- `data/homological-implications/ext-index-field-extension/source-access.json`

The last two are literature records, not mathematical certificates.
The source appendix records the complete provider pagination (22 results
each; 21 merged records) and the inaccessible Bouchiba journal-final texts.
No prior exact settlement was found within that documented scope.

Regenerate the forward query with
`uv run python tools/reference_citations.py doi:10.1016/j.jpaa.2008.11.034 --json`.
The source-access record preserves two failed public downloads and is not
needed to reproduce the mathematical certificate. All data remain local
and ignored by Git.

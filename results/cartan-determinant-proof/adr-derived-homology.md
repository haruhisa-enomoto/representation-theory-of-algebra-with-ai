# Complete ADR-derived homology at two finite sources

Date: 2026-10-24T08:34:42+09:00
Agent: /root/graded_realization (construction and computation); /root (integration)
Status: verified-computationally at the specified GF(2) and GF(3) inputs;
general interpretation and Loewy K0 obstruction proved/agent.
No independent audit or owner check.

The [mathematical note](../../threads/cartan-determinant-proof/notes/2026-10-24-083442-finite-adr-derived-homology-and-the-loewy-cone-obstruction.md)
proves the source homology formula and states the interpretation. The
[fixed-input verifier](../../experiments/cartan-determinant-proof/verify_adr_derived_homology.py)
reconstructs both examples. The complete machine-readable certificate is
local and untracked at `data/cartan-determinant-proof/adr-derived-homology.json`.

## Exact scope and inputs

Both sources use right modules and path products in traversal order.

- Over GF(2), take arrows a,b:0->1 and v:1->0, with relations av=vb=0.
  This source has dimension 8, simple projective dimensions (3,2), ADR
  dimension 51 and ordinary projective-quotient dimension 14. Its derived
  quotient has nonzero homology in degrees 0,1,2 and signed homological
  determinant 1. The canonical cone of P0/rad^2 P0 -> S0 has Euler
  self-pairing -1.
- Over GF(3), add a vertex f and arrows m:f->0, n:1->f to the preceding
  quiver, with relations av=vb=0, mb=ma, bn=2an and nm=0. In the vertex
  order (f,0,1), this source has dimension 13 and simple projective
  dimensions (2,4,3). Its ADR algebra has dimension 77 and its ordinary
  projective quotient has dimension 19 and singular Cartan matrix.
  The derived quotient has nonzero homology in degrees 0,1,2,3 and
  signed homological determinant t.

Here the signed matrix is E_Q(t)=sum_r(-t)^r dim_Peirce H_r(Q);
t tracks homological degree. Higher homology vanishes by the checked
source global-dimension bounds and the finite source formula. The
verifier also computes the remaining zero groups through those bounds.
The certificate includes every homology dimension matrix. No dg products
or derived tensor powers were calculated, and no universal positivity
or monomiality conclusion is inferred.

## Regeneration

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/cartan-determinant-proof/verify_adr_derived_homology.py --certificate data/cartan-determinant-proof/adr-derived-homology.json
```

The certificate destination is also the CLI default. The verifier imports
no other experiment or scratch helper and reads no prior certificate.
The completed constructing-agent run used the same program from scratch;
promotion changed only its default output path and documentation. The
certificate was copied without modification and its hash checked.

## Backend and conventions

The completed run used qpa-rust 0.2.1, Python 3.12.11 and SymPy 1.14.0.
QPA performs all algebra and module operations: quotient and ADR
construction, radical inclusions, cokernels, projective covers, kernels,
exactness, Hom, Nakayama and Ext. SymPy computes exact integer and
polynomial matrix operations, including the finite Euler/Schur identity
and the determinant over Z[t].

B=End_R(G)^op uses first-map-then-second multiplication. Its original
projective corner is R^op, so take A=R^op for the left-module formulation.
Matrices use source-row Peirce dimensions; homology uses nonnegative
homological degree.

The supported Nakayama routine returns D Hom_R(X,R), not a derived
Serre functor. Its source definition is QPA `lib/functors.gi`, lines
579--593, and the port's
`crates/qpa-gbnp/src/module/stable_and_functors.rs:1161`.
ADR ordering and construction are source-confirmed in
`crates/qpa-gbnp/src/algebra_conversion.rs:470--550`.
Higher Ext uses dimension shifting through `nth_syzygy` and
`ext1_dimension`. No custom algebra or module engine was introduced.

## Completed checks

The two cases check 19 source projective covers, 14 nonzero-kernel short
exact sequences and 5 terminal isomorphisms with exact two-term homology.
These certify source global dimensions 3 and 4. Terminal checks use the
documented workaround for the zero-kernel short-exact constructor;
nonzero-kernel checks are retained.

The verifier reconstructs 7 and 10 ADR summands and checks their full
49- and 100-entry Hom tables against the ADR Cartan matrices. It checks
the original projective corner transpose and every quotient projective
dimension vector.

For complete derived homology it constructs 5 and 7 source Nakayama
modules, computes 25 and 49 tensor-degree-zero dimensions by dual Hom,
and computes 75 and 196 higher Ext dimensions. Both finite alternating
homology matrices agree with the separately requested Cartan Schur
matrices. This is consistency evidence within the same backend, not an
independent mathematical audit.

The Happel cone check includes the actual source quotient map, its
semisimple kernel of dimension vector (0,2), its nonzero stable Hom entry,
and Euler self-pairing -1. The hypothetical semisimple-layer identification
would instead give 4.

## Run metrics and certificate identity

The successful full run completed in 1.139736142999027 seconds with peak
RSS 234780 KiB. It enforced 180 seconds wall time and 1610612736 bytes
(1.5 GiB) address-space limit.

The certificate has 55295 bytes and SHA-256

```text
3e361b1d6c9fcc0c7fc90e70c8107e6c9e76dd1add21488a3bb532992e67af62
```

Its schema is `adr-derived-homology-v1`. Top-level fields are `schema`,
`date_utc`, `backend`, `conventions`, `formula`, `source_locators`, `cases`,
`scope`, and `metrics`. Each case contains the full source input and finite
resolution maps, ADR manifest, Cartan matrices, Nakayama/syzygy dimensions,
complete homology matrices, polynomial determinant, checks and metrics.
The Happel case also contains the Loewy-cone witness. Timestamp and timing
values change on regeneration; the hash identifies the completed output.

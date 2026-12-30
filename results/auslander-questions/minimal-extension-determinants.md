# Exact checks of the minimal-extension criterion

Date: 2026-09-12T19:00:24+09:00
Agent: /root

Status: verified-computationally for the twelve cases below.
The [separate proof](../../threads/auslander-questions/notes/2026-09-12-185521-a-determinantal-criterion-for-minimal-extension-classes.md)
establishes the general criterion over every algebraically closed field.

The computation constructs modules, translates and Hom spaces using
QPA's Python binding, package qpa-rust 0.1.0. Singular 4.2.1 (4212)
computes maximal minors, ideal radicals with primdec.lib, and reduced
homogeneous Gröbner bases. The number of their degree-one members
is the criterion's answer. The QPA preflight passed before use.

The coefficient fields are Q and F₂. The rank loci are taken over
their algebraic closures. Since these base fields are perfect,
radicals and their degree-one dimensions commute with algebraic
closure. This computation does not enumerate finite-field points.
QPA uses right modules with row action and traversal-order products;
the displayed arrow diagrams correspond to the note's left modules
under composition-order multiplication. The generic matrix in the
program is the transpose of the column-action matrix in the theorem,
so the minors have size equal to the endpoint dimension.

Exact commands from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-questions/minimal_extension_determinants.py
```

The single complete run passed all twelve assertions. The fixtures
are six pairs, each constructed over both Q and F₂. Their presentations
and module matrices are in the program; the output preserves translate
dimensions, Hom dimensions, the generic matrices, Singular inputs,
maximal minors, radical bases, linear bases and software versions.

| Pair | dim Ext¹(V,A) | dim MinExt(V,A) over each algebraic closure |
|---|---:|---:|
| k[t]/(t³), A=V=k[t]/(t²) | 1 | 1 |
| k[t]/(t³), A=k and V=k[t]/(t²) | 1 | 0 |
| k[t]/(t³), A=Λ and V=k | 0 | 0 |
| Kronecker B=(2,1), A=τB and V=S₁ | 2 | 2 |
| Same Kronecker B,A, with V=S₂ | 0 | 0 |
| D₄ pair from AUS-071 | 2 | 0 |

The local length-two case has minor ideal (x₂²), radical (x₂),
and a nonzero linear part although the original ideal has none.
The D₄ case has radical (x₁x₂), with no linear part. These check
both the necessity of radicalization and the difference between
nonzero Ext and existence of a minimal extension. The injective
and zero-Hom fixtures check the two early exits.

Output produced by this session:

- `data/auslander-questions/minimal-extension-determinants.json`.

The original source's citation output
`data/auslander-questions/minimal-extension-counterexample-citations.json`
was reused, not produced again. It is discovery evidence, not a
computational certificate.

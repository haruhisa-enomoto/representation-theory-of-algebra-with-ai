# Verification of the minimal-extension counterexample

Date: 2026-09-12T10:40:36+09:00
Agent: /root

Status: verified-computationally over Q and F₂. The
[separate proof](../../threads/auslander-questions/notes/2026-09-12-104036-a-dynkin-counterexample-to-the-minimal-extension-question.md)
establishes the counterexample over every field.

The nine-dimensional algebra is the path algebra of 1→3←2, 3→4.
There are no relations. The QPA constructor truncates at path length
three, which is vacuous for this acyclic quiver. All module and map
matrices are preserved in the certificate and in the program.

The engine is the Python binding of the source-faithful QPA Rust port,
package `qpa-rust` version 0.1.0. Its preflight smoke check passed.
QPA uses right modules, row vectors and traversal-order products;
these represent the same arrow diagrams as the proof's left modules
with composition-order products. Zero vertex spaces in explicit
homomorphisms use QPA's zero placeholder matrices.

Exact commands from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-questions/verify_minimal_extension_counterexample.py
uv run python experiments/auslander-questions/verify_minimal_extension_counterexample.py --verify data/auslander-questions/minimal-extension-counterexample.json
```

Both generation and verification passed. The deterministic checks use
no random sampling and no representation census.

| Quantity | Q | F₂ |
|---|---:|---:|
| dim End(C), dim End(V) | 1, 1 | 1, 1 |
| C projective | no | no |
| τC | P₃ | P₃ |
| ker(C→V) | S₃⊕S₄ | S₃⊕S₄ |
| ker(U₁⊕U₂→V) | S₃ | S₃ |
| dim Hom(S₃,τC) | 0 | 0 |
| dim Ext¹(V,τC) | 2 | 2 |
| dim Ext¹(U₁,τC), dim Ext¹(U₂,τC) | 1, 1 | 1, 1 |

The program also verifies that C→V is a proper epimorphism, the U_i→V
are proper monomorphisms, and the components of the cover U₁⊕U₂→V
are those inclusions. The long exact Ext sequence then makes the
restriction map injective. This last deduction is the mathematical
argument in the note, rather than a computed enumeration of extension
classes.

Local outputs:

- `data/auslander-questions/minimal-extension-counterexample.json`:
  presentation, matrices, finite checks and engine provenance;
- `data/auslander-questions/minimal-extension-counterexample-citations.json`:
  separate forward-citation discovery output, not computational evidence.

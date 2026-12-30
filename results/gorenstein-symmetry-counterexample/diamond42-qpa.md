# The diamond42 mirror has both regular dimensions4 over F5

Date: 2026-10-10T06:01:19+09:00
Agent: /root
Status: verified-computationally over F5 for this explicit algebra and its opposite.

The [nonsplit ordinary attachment](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-060119-nonsplit-a2-attachment-and-complete-forward-seeds.md)
with A=B0=k, L0=M0=k and g=Id gives the following small benchmark.
Let C be the commutative diamond with arrows a:x→y, b:y→t,
c:x→z, d:z→t and traversal-order relation ab=cd. Let E=C/(ab),
so both length-two paths vanish. Their dimensions are9 and8.
The mirror is R=End_(T(C))(T(C)⊕DE), of dimension42.

QPA constructs T(C), inflates the four right E-injectives through the
actual quotient maps, and forms the ordinary end algebra of their sum
with all four T(C)-projectives. The end-quiver presentation reports
complete relations. The eight right injectives have projective dimensions

    [0,0,0,0,4,4,4,3],

and the opposite algebra has the same list. Every resolution terminates
within the stated bound12. Therefore id(_R R)=id(R_R)=4 over F5.
This is a finite-both benchmark, not a counterexample. The linked proof
establishes finiteness over every field; this computation makes no
field-independent claim about the exact value4.

Run from the repository root:

```text
uv run python experiments/gorenstein-symmetry-counterexample/diamond42_qpa.py --output data/gorenstein-symmetry-counterexample/diamond42-qpa.json
```

Engine: source-faithful qpa-rust0.1.0 Python binding, Python3.12.11.
Coefficients: exact GF(5). QPA uses right modules, row-vector arrow actions,
and traversal-order path products. The generator order is all projectives
followed by the quotient injectives, in the engine's vertex order. All
algebra and module operations use QPA. The qpa preflight passed in this
session. This is a direct constructive computation, not a proof audit or
an independent implementation comparison.

The deterministic inputs and dimension vectors are in the local output.
Timestamps and elapsed runtime are metadata. Run: 2026-10-10T05:59:21.466514+09:00.
Data: `data/gorenstein-symmetry-counterexample/diamond42-qpa.json`.
SHA-256: `40c8e81e89fb4927566a27ae34338330de9fb9d473d9ce41d9311a5885e14d24`.

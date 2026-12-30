# Ten-dimensional self-orthogonal simple: exact verification

Date: 2026-09-08T20:41:23+09:00
Agent: /root; QPA construction by /root/gsc_n2
Status: verified-computationally over GF(2) and Q
Run date: 2026-09-08T20:34:09+09:00
Engine: QPA Rust port through Python bindings, qpa-rust 0.1.0

The algebra, periodic resolutions and all-field proof are in the
[mathematical note](../../threads/boundedness-counterexample/notes/2026-09-08-204123-ten-dimensional-maximal-self-orthogonal-simple.md).
Products are in traversal order. Modules are right modules; the left-module
check uses right modules over the opposite presentation, reversing both
arrows and relation words. The coefficient fields are exactly GF(2) and Q.
This is an explicit example verification, with no search or coverage cap.

The quiver has a:0->1, c:1->0, x,y:1->1 and relations
ax=x²=yx=y²=yc=ca=0. For the simple S at vertex zero, both sides give:

- Algebra dimension 10.
- Nonzero first syzygy of dimension vector (1,2), isomorphic to its own
  first syzygy and to the explicit matrix model in the verifier.
- Projective resolution terms of dimensions (2,2), then (2,4) in each
  degree one through six.
- Zero self-Ext in degrees one through six.

For the note's module N(B) with B=(1), dimension vector (2,2), both
Ext(S,N) and Ext(N,S) vanish in degrees one through four, and
Ext¹(N,N) has dimension one. The periodicity certificate and hand proof
supply the all-degree conclusions; no inference from a finite vanishing
window alone is used. Maximality over all fields uses the note's normal-form
and commutator argument, rather than an enumeration.

The [verifier](../../experiments/boundedness-counterexample/verify_ten_dimensional_simple.py)
and machine-readable certificate
were run successfully from the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/boundedness-counterexample/verify_ten_dimensional_simple.py --output data/boundedness-counterexample/ten-dimensional-simple.json
uv run python experiments/boundedness-counterexample/verify_ten_dimensional_simple.py --verify data/boundedness-counterexample/ten-dimensional-simple.json
```

Verification recomputes the mathematical records and checks equality with
the certificate. It records the runtime engine version without requiring a
particular Git revision. This example refutes an extension of the pd/id
dichotomy; it does not refute Boundedness.

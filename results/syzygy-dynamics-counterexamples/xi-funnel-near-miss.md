# Xi-funnel near-miss verification

Date: 2026-09-01T14:59:27+09:00
Agent: codex

## Scope

The computation checks two explicit finite-dimensional two-vertex algebras.
Products are in traversal order and modules are right modules.  The quiver has

```text
a:1->1,       b:1->2,       c:2->1,
x0,x1,x2:2->2.
```

At vertex 2 impose the opposite of the Xi--Zhang `F(T)=T^2` corner:

```text
x1*x0, x1*x1, x1*x2, x2*x2, x0*x0,
x0*x1+x2*x0, x0*x2+x2*x1.
```

For an element `w` and its Frobenius successor `w_next`, add

```text
a*a+b*c,       a*b+b*w,       c*b+w*w,       b*w_next,
```

and every path of length five.  Over `Q`, use

```text
w      = x0+2*x1+4*x2,
w_next = x0+4*x1+16*x2.
```

Over `GF(2)`, use `w=w_next=x0+x1+x2`; this is the derivative-zero
specialization of `F(T)=T^2`.

The program constructs the quotient through QPA, computes the first four
syzygies of the vertex-one simple, and asserts the exact algebra dimensions,
projective-cover multiplicities, syzygy dimension vectors, and marked minimal
generators of `Omega^4` inside the degree-three cover.

## Result

The checked profiles are:

| Field | Algebra dimension | marked self-Ext dimensions in degrees 0--4 |
|---|---:|---|
| `Q` | 26 | `1,1,1,1,4` |
| `GF(2)` | 28 | `1,1,1,1,2` |

Thus the construction reproduces the four-cell Pagoda prefix but is not an
Extension-Conjecture counterexample.  The derivative-zero specialization
reduces the first correction multiplicity from four to two; it does not make
the marked projective disappear.

In `GF(2)`, ordering the degree-three cover as
`P_1 direct-sum P_2^3`, the two marked minimal generators of `Omega^4` are

```text
(a,0,0,0),       (0,c*a,0,0).
```

The machine output also records the four normalized rational generators.

## Reproduction

Run from the repository root:

```text
uv run python \
  experiments/syzygy-dynamics-counterexamples/verify_xi_funnel_near_miss.py
```

The program uses the `qpa` Python binding backed by `qpa-rust` version 0.1.0.
The machine-readable output is local at
`data/syzygy-dynamics-counterexamples/xi-funnel-near-miss.json`.  Expected
projective multiplicities and syzygy vectors are embedded as assertions in
the verifier, so the tracked record remains useful without that ignored data
file.

Program:
[`verify_xi_funnel_near_miss.py`](../../experiments/syzygy-dynamics-counterexamples/verify_xi_funnel_near_miss.py)

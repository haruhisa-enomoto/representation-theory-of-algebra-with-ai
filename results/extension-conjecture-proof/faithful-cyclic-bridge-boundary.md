# A nonfaithful cyclic bridge and its periodic Tor certificate

Date: 2026-09-05T12:11:03+09:00
Agent: codex
Status: verified-computationally in the field scope below

The fixed algebra

```text
x:p->p, a:p->q, b:q->p;       x^2-ab=0, b x^2 a=0
```

has a cyclic bridge which is neither projective nor able to detect every
infinite projective resolution by higher Tor. This tests the faithfulness
hypothesis in the [uniform infinite-return proof](../../threads/extension-conjecture-proof/notes/2026-09-05-121103-faithful-cyclic-bridge-forces-infinite-returns.md).
Its marked simple is three-periodic, so the algebra satisfies the
Extension Conjecture.

## Reproduction and scope

Run from the repository root:

```bash
uv run python experiments/extension-conjecture-proof/verify_faithful_cyclic_bridge_boundary.py --output data/extension-conjecture-proof/faithful-cyclic-bridge-boundary.json
```

Engine: QPA Rust port through its Python bindings, distribution
`qpa-rust` version `0.1.0`. Coefficients: `Q`, `GF(2)`, and `GF(5)`.
The verifier uses right modules and traversal-order path products;
commutativity identifies the two module sides for the complementary
corner. Inputs are deterministic. The session's QPA preflight passed.

The output is local and ignored by Git:
`data/extension-conjecture-proof/faithful-cyclic-bridge-boundary.json`.
The tracked verifier and this manifest reproduce it without that file.

## Checked invariants

In all three fields:

- `dim A=18`; projective dimension vectors at `p,q` are `(6,4)` and
  `(4,4)`, respectively.
- The marked corner is `R_6`; both bridges have cyclic `R_6`-length four.
- In the complementary corner, `s=ba`, `t=bxa` satisfy
  `s^2=t^2=0`, `st=ts!=0`, and `st` acts as zero on `V=bR_4`.
- The marked projective top vectors in degrees zero through three are
  `(1,0),(1,1),(1,0),(1,0)`. The kernel of the degree-two differential
  has dimension vector `(1,0)`, certifying `Omega^3(S_p)~=S_p`.
- The abstract corner `Gamma=k[s,t]/(s^2,t^2)` has dimension four.
  Multiplication by `s` on its regular module squares to zero and has
  kernel and image of dimension two. Its cokernel is `Gamma/(s)`.
- On `V=R_4`, the matrices for `s,t` are multiplication by `x^2,x^3`.
  Multiplication by `s` again squares to zero and has kernel and image
  of dimension two.

The regular module is recognized by its dimension four and
one-dimensional top over the four-dimensional local corner. Since
successive maps are the same map and square to zero, equality of kernel
and image dimensions certifies exactness of the whole periodic complex.
Thus the recorded matrices certify an infinite minimal resolution of
`Gamma/(s)` which remains exact after tensoring with `V`. The assertion
of vanishing in every positive Tor degree comes from this periodic
certificate, not from checking a bounded collection of Tor groups.

The linked proof proves field independence and verifies the Morita
presentation directly. The computation alone has the three stated
coefficient fields as its scope; it does not test the universal theorem
over arbitrary algebras.

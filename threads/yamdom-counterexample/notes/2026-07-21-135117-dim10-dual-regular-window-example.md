Date: 2026-07-21T13:51:17+09:00
Agent: claude
Type: computation

# A second local algebra type with `Ext^1(D(A),A) = 0`: dimension 10, wild resolution

## Result

Let `K` be `Q`, `GF(13)`, or `GF(101)`, and let

```text
A = K<a,b> / (a^2,  ab + ba + b^2 + b^2a + bab - ab^2)
```

(one vertex, two loops; the second relator has quadratic part
`ab + ba + b^2`).  Then, verified computationally through the Rust QPA
port in each of the three coefficient fields:

```text
dim_K A = 10,        A local, connected, NOT self-injective,
Ext^1_A(D(A), A) = 0,        dim_K Ext^2_A(D(A), A) = 8,
End_A(A + D(A)):  2 simple modules, dim 38, domdim = 3 (certified
                  directly by minimal injective resolution in the port).
```

By Mueller's theorem this realizes the known record value `domdim 3` for
connected non-self-injective algebras with two simple modules — the value
discovered by Geuenich--Marczinzik on their 6-dimensional algebra
`K<a,b>/(a^2, ab + b^2 + b^2a)` (Marczinzik--Owens arXiv:2505.12915v1).
The dimension-10 algebra is a structurally different realization:

- the 6-dimensional algebra has `D(A)`-resolution with constant Betti
  numbers `2` and all syzygies 6-dimensional, with Ext-profile
  `Ext^i(D(A),A) = [0, 4, 4, 4, ...]` (i = 1..8);
- the 10-dimensional algebra has growing Betti numbers
  `[2, 2, 3, 6, 8, 12, 24, 32, 48]`, syzygy dimensions
  `[10, 10, 10, 20, 40, 40, 80, 160, 160]`, and Ext-profile
  `[0, 8, 14, 20, 36, 56, 80, 144]` (char 0, depth 8).

So `Ext^1(D(A),A) = 0` does not force the periodic-type resolution of the
known 6-dimensional basin.  Within the two swept perturbation families the
dim-10 shape recurs (56 presentations with the same invariants
`(dim, Ext-profile prefix) = (10, [0,8])`), and no presentation in any
family swept so far reaches `Ext^1 = Ext^2 = 0`.

## Scope and verification

Exact scope: the displayed presentation over the three stated coefficient
fields, Ext window depth 6 (profile depth 8 in char 0), End-algebra search
bound and domdim bound 14.  Reproduce from
`experiments/yamdom-counterexample/dual-regular-window-rust-qpa/`:

```bash
cargo run --release -- probe 'char=0; loops=2; depth=6; certify=14; \
rel=1*aa; rel=1*ab + 1*ba + 1*bb + 1*bba + 1*bab + -1*abb'
cargo run --release -- detail 'char=0; loops=2; depth=8; \
rel=1*aa; rel=1*ab + 1*ba + 1*bb + 1*bba + 1*bab + -1*abb'
```

(`char=13`, `char=101` for the prime fields.)  All algebra and module
computations (quotient algebra, selfinjectivity, indecomposable
projectives/injectives, syzygies, `ExtOverAlgebra`,
`EndOfBasicModuleAsQuiverAlgebra`, `DominantDimensionOfAlgebra`) run in
the source-faithful Rust QPA port (`qpa-core`/`qpa-gbnp`), sibling
checkout `QPA_rust_python`, Rust toolchain 1.89.0.  The `domdim = 3`
value is computed on the End algebra itself, independently of Mueller's
theorem; the two agree.

A machine-readable certificate is in
`data/yamdom-counterexample/dim10-dual-regular-window.json`.

## Canonical implications

- The thread's record inventory: `d_K(2) >= 3` is witnessed by two
  distinct local-base types (dim 6 periodic, dim 10 wild); the campaign
  record target is now `W(A) >= 3`, i.e. `domdim >= 4` at two simples.
- Whether the dim-10 type is in the literature is being checked; if not,
  it is a small publishable observation attached to Marczinzik--Owens
  Question 2.3.

# ARC materialization building blocks

Date: 2026-10-10
Agent: /root
Status: verified-computationally for the explicitly listed finite scope

The [attempt record](../../threads/auslander-reiten-counterexample/notes/2026-10-10-092534-arc-materialization-dense-storage-obstruction.md)
explains the construction, storage calculation, and unfinished final pair.

Program: [materialize_arc_building_blocks.py](../../experiments/auslander-reiten-counterexample/materialize_arc_building_blocks.py).
Backend: Python QPA, qpa-rust 0.1.0; field Q; right modules over enveloping
algebras C^op tensor C and E^op tensor E; traversal-order path products.
No GAP was used. The scripts impose a 12-GiB address-space guard for these
finite probes; this is a local resource guard, not a mathematical bound.

## Generation and verification

Input: `data/auslander-reiten-counterexample/tensor-first-core.json`, whose
regeneration command is in [the existing periodic-complex manifest](periodic-quotient-arc.md).
Each output embeds that input for standalone verification.

```text
uv run python experiments/auslander-reiten-counterexample/materialize_arc_building_blocks.py --stage relative --output data/auslander-reiten-counterexample/materialization-relative-complex.json
uv run python experiments/auslander-reiten-counterexample/materialize_arc_building_blocks.py --verify data/auslander-reiten-counterexample/materialization-relative-complex.json
uv run python experiments/auslander-reiten-counterexample/materialize_arc_building_blocks.py --stage tensor --output data/auslander-reiten-counterexample/materialization-tensor-projective.json
uv run python experiments/auslander-reiten-counterexample/materialize_arc_building_blocks.py --verify data/auslander-reiten-counterexample/materialization-tensor-projective.json
```

The relative verifier reconstructs the small native complex and compares its
maps, homology, and finite projective prefix with the saved certificate.
The tensor verifier loads the saved sparse arrow actions and passes them to
QPA's relation-checking module constructor. Both use the same engine as the
generator; they are not independent mathematical audits.

## Finite scope

- Q_x has dimension 18 and vector (8,4,4,2).
- Multiplication Q_x->C has kernel and image dimension 9, and cokernel 1.
- The projective complex has dimensions 16,48,48,48,48,48,48,48,48 in
  degrees 0..8, with homology dimensions 1,9,0,0,0,0,0,0,0.
- Positive differentials in that finite prefix compose to zero and have
  zero top. Projective actions and path-matrix differentials are saved.
- The induced degree-eight term's dimension 70656 and its 2502287360
  dense arrow entries are arithmetic deductions from the projective types,
  the recorded E Cartan matrix, and the enveloping quiver. The term is not
  allocated or claimed to have been constructed.
- Native QPA constructs E^op tensor E of dimension 40000 and validates the
  saved 1024-dimensional external tensor projective, of vector (64,...,64).
- Neither output contains the final 7708-dimensional ARC algebra or its
  110-dimensional witness. No finite Ext window is used to assert ARC.

The rational-size measurement used `std::mem::size_of` on the installed
Numerica 2.1.0 types with Rust 1.89.0: Integer=32 and Rational=64 bytes.
The source calculation is simply:

```rust
fn main() {
    println!("{} {}",
        std::mem::size_of::<numerica::domains::integer::Integer>(),
        std::mem::size_of::<numerica::domains::rational::Rational>());
}
```

The native dense arrow storage estimate is 160146391040 bytes (149.15 GiB),
excluding all other terms and work arrays. This is a route-specific storage
estimate, not an observed out-of-memory error. The data files are local and
ignored by Git.

## Output manifests

| Output under `data/auslander-reiten-counterexample/` | Bytes | Generation seconds |
|---|---:|---:|
| `materialization-relative-complex.json` | 128961 | 2.54 |
| `materialization-tensor-projective.json` | 301938 | 15.10 |

SHA-256:

- Relative complex: `e25ab9060315a3feb3f8e9fb6ec67e8a2f67d583e66831122edd81609e80d3c1`.
- Tensor projective: `388424e0a0840e1993059ba7bbdacc4001371b003a7232e0256b07f2ef84a090`.

The tensor-projective run's observed peak resident set was 5071132 KiB,
including core and enveloping-algebra construction. Its final module is much
smaller than the proposed degree-eight term.

Both saved-certificate verification commands passed. The tensor replay also
compares its saved matrices with the external-product matrices reconstructed
from the native factor projectives before validating the enveloping relations.

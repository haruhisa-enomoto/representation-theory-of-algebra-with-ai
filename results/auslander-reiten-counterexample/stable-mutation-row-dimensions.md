# Computation: exact rows for fourteen core mutations

Date: 2026-10-10T01:18:52+09:00
Agent: /root
Status: verified-computationally over Q for the finite scope below

The [proof note](../../threads/auslander-reiten-counterexample/notes/2026-10-10-010849-exact-stable-mutation-row-dimensions.md)
proves that the constructed representatives of projective-free modules are
projective-free. The computation supplies the rational modules, Hom
dimensions, and integer bounds used there. It does not construct a new ARC
pair or exclude later corners or quotients.

## Reproduction and inputs

From the repository root run

```bash
uv run python experiments/auslander-reiten-counterexample/check_stable_mutation_row_dimensions.py
```

Backend: Python QPA (`qpa-rust` 0.1.0), Python 3.12.11. The field is Q.
Modules are right modules, and paths multiply in traversal order. All
module calculations use QPA; the Cartan changes and dimension bounds use
integer arithmetic. There are no random choices or GAP calls.

The local inputs and their reproduction records are:

- `data/auslander-reiten-counterexample/stable-transport-bounds.json`,
  [manifest](stable-transport-bounds.md), SHA-256
  `7e9e5de23f57de5054b426601d73b941e7cb927915dc84c32dc2081917088a8c`;
- `data/auslander-reiten-counterexample/tensor-first-core.json`,
  [manifest](tensor-first-core.md), SHA-256
  `2929e40f2f5deb468eadec1f1dea1f8ae60ea5e044359cd789046c3eb7bbcfc0`;
- `data/auslander-reiten-counterexample/tachikawa-bimodule-minimality.json`,
  [manifest](tachikawa-bimodule-minimality.md), SHA-256
  `9690b5be412951361ec02770affae3e6621a1b30b15e57f806077192f9fefc67`.

## Scope and checks

For every proper nonempty subset of the four core vertices, the program
constructs the minimal left projective approximations and the complementary
quotients Q_j. It checks the approximation kernel supports and the Hom
isomorphisms identifying the inverse images of the new simples. It then
computes the changed Cartan matrix and the exact stable images of all four
old coefficient rows.

Three additional rows sharpen the simultaneous-transport bounds. Two use
existing certified modules and one uses a new projective comparison cone
over the 100-dimensional seed. Its degree-seven induced cokernel and three
minimal cosyzygies have dimension vectors

    (128,70,88,48), (104,58,72,40),
    (80,46,56,32), (56,34,40,24).

The final module is explicitly stored. Before Hom calculations its matrices
are rebuilt over the QPA algebra handle used by the mutation modules.

The resulting simultaneous bounds, in subset order
0; 1; 2; 3; 01; 02; 03; 12; 13; 23; 012; 013; 023; 123, are

    7712, 10400, 10400, 13040, 9312, 9312, 64928,
    18672, 8272, 8272, 9760, 24384, 24384, 30736.

Each exceeds 7708. The smallest exact dimension among the fourteen
transports of the target core alone is 18080. Neither assertion is a bound
for arbitrary pairs of different mutations or for subsequent quotients.

## Local output

Output: `data/auslander-reiten-counterexample/stable-mutation-row-dimensions.json`.
The successful run took 425.34 seconds. The output has 49,593 bytes and
SHA-256 `71ed41f38058e54f3e04867951ae53477d1372a242068893bd18c0b09f609bf3`.
It contains the auxiliary module, cosyzygy vectors, fourteen Cartan matrices,
Hom multiplicities, row dimensions, bounds, input hashes, and versions.
Timestamp and elapsed-time fields change on regeneration. A complete run
passed the expected vectors and all fourteen strict inequalities.

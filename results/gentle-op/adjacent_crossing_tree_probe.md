# Adjacent-crossing gentle-tree probe

Date: 2026-07-12 08:38 JST

## Scope and conventions

The fixed experiment checks the first gentle tree with two adjacent genuine
crossings and the asymmetric specimen obtained by extending one outgoing leaf.
The field is `GF(2)` and modules are right modules.  Quotient closure is
`ind Fac(add C)=C`, using all Hom images and hence quotients of direct sums;
submodule closure is computed independently by joint kernels.

Both presentations are quadratic monomial gentle algebras.  The exact string
automaton finds no band and respectively `27` and `34` strings modulo inversion,
so both are representation-finite.

## Reproduction

Script:

`experiments/gentle-op/adjacent_crossing_tree_probe.py`

Exact command from the repository root:

```text
bash tools/uv-run python experiments/gentle-op/adjacent_crossing_tree_probe.py
```

Machine-readable output:

`data/gentle-op/adjacent_crossing_tree_probe.json`

The backend is the trusted QPA Hom-image/joint-kernel oracle in
`subcat.nonsb_op_test`, followed by the exact Rust Horn-profile enumerator.
The script also dumps the generated Horn systems to a temporary directory,
decomposes their dependency hypergraphs, enumerates each component
independently, and checks that the component products reconstruct the full
profiles.

## Results

For the `27`-indecomposable adjacent-crossing tree, Q and S have the identical
profile

```text
[1,8,35,113,298,671,1325,2336,3723,5412,7224,8900,10159,10773,
 10632,9774,8369,6667,4930,3371,2119,1214,626,285,111,35,8,1].
```

There are `99,120` closed sets on each side.  The Horn-component sizes are

```text
Q: 1,1,1,4,20
S: 1,1,1,4,20.
```

For the asymmetric one-leaf extension, Q and S have the identical profile

```text
[1,9,44,157,456,1135,2493,4925,8869,14704,22613,32448,43645,
 55231,65944,74451,79613,80726,77670,70925,61453,50484,39269,
 28864,19991,12995,7886,4435,2288,1067,440,155,44,9,1].
```

There are `865,440` closed sets on each side.  The component sizes migrate:

```text
Q: 1,1,1,2,4,25
S: 1,1,1,4,27.
```

The common four-element component has profile `[1,1,2,1,1]`.  The Q
two-element component has profile `[3]_q=[1,1,1]`.  If `P_25^Q` and
`P_27^S` are the large-component profiles, exact coefficient comparison gives

```text
P_27^S(q) = [3]_q P_25^Q(q).
```

This is not a literal product decomposition.  The script enumerates all
`18,030` closed sets of the S component and tests every ordered pair among its
`27` ground elements.  No pair has, over every projected core state, exactly
the three fibers `empty`, `{x}`, `{x,y}`.  Thus no two literal variables split
off as a three-chain; the `[3]_q` identity is an aggregate migration.

## Interpretation

Neither specimen is an OP counterexample.  The asymmetric extension is the
important regression test: its equality is not explained by self-opposite
symmetry, and its large Horn components compensate by a non-product
`[3]_q` migration.  This computation does not prove an adjacent-crossing class
theorem.

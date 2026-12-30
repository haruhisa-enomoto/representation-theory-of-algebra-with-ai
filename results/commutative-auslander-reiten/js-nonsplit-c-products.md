# Yoneda products over the nonsplit JS A-direction ring

Date: 2026-10-27
Agent: /root/canonical_engineering; promoted and replayed by /root.
Status: verified-computationally, at the exact finite scope below.

Over Q, take the 24-dimensional commutative ring R_A and its
24-dimensional module U=coker D(1), at alpha=2, defined in
[the mathematical note](../../threads/commutative-auslander-reiten/notes/2026-10-27-152939-nonsplit-products-and-the-nonflat-coefficient-complex.md).
The native calculation constructs all nine corrected internal-degree-zero
first-extension classes, their first comparison maps, and all 81
ordered products. It also computes the epsilon action in degree one
and its explicit torsion boundary. No larger mixed module is tested.

The products use column presentation matrices, implemented by relation
images in native right modules over the commutative algebra. C_i*C_j
means the cochain L0_i*L1_j. The target basis consists of epsilon times
eight specified fiber cochains; its matrices and the basis change from
the native quotient are recorded, so the table is not tied to an
undocumented homology basis.

The exact output is:

- First Ext has internal-degree-zero dimension nine and
  internal-degree-one dimension eight.
- Multiplication by epsilon between these spaces has rank eight,
  with kernel exactly Q*C6.
- The saved h_0=[[w,-t],[0,0]] satisfies d(h_0)=epsilon*C6
  in the positive-precomposition Hom convention.
- The internal-degree-zero second Ext space has dimension eight.
  Exactly 35 of the 81 ordered products are nonzero; they span
  the whole eight-dimensional target.

The standalone program is
[js_nonsplit_c_products.py](../../experiments/commutative-auslander-reiten/js_nonsplit_c_products.py).
It uses qpa-rust 0.2.1 over Q for the algebra, module, comparison-map
and Hom-space quotient computations. It imports no other experiment
and reads no source paper or cached native object. The runtime engine
version is provenance, not a compatibility gate. The routine QPA
preflight passed in this session.

Generate from the repository root:

```bash
uv run python experiments/commutative-auslander-reiten/js_nonsplit_c_products.py --generate data/commutative-auslander-reiten/js-nonsplit-c-products.json
```

Replay the complete small certificate:

```bash
uv run python experiments/commutative-auslander-reiten/js_nonsplit_c_products.py --verify data/commutative-auslander-reiten/js-nonsplit-c-products.json
```

The local data file has 11164 bytes and SHA256
`fa1ca5de4605d0ac71d93b20ecd8ba9980efff8368d8d5697b9c0265deeaba21`.
It includes corrected cochains, comparison matrices, target matrices,
the full product table, native cycle and quotient data, the epsilon
action and torsion witness. Data stays ignored by Git; the commands
above regenerate it. Root's replay exited zero and reported
`stage: verified` in 0.044 seconds. The constructing agent's negative
control changed the E1 coefficient of C1*C2 from -2 to -1; verification
then exited one with `certificate mismatch: products`.

The infinite-resolution comparison formulas and the minimal complex
over dual numbers have separate constructing proofs in the note,
using the previously recorded all-degree rank certificate. They are
not extrapolations from these 81 products. The weighted-quadratic
transport and nonflat tensor-complex argument also retain their
separate proved/agent provenance. None of these results is an ARC
counterexample, and no independent mathematical audit or owner
check is claimed.

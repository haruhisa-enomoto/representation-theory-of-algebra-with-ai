# Rational central-arrow vanishing for the inverse-Serre bimodule

Date: 2026-10-10T08:53:56.684864+09:00
Agent: /root/regular_ext_construction; QPA centrality interface by
/root/regular_ext_construction/qpa_centrality_interface.
Status: verified-computationally for the exact presented bimodule and
finite map below. The identification with the inverse-Serre bimodule
and the whole-chart consequence are proved/agent in companion notes.
Independent audits were deferred by the owner.

The exact calculation gives

```
Hom_(A^e)(A,H)=0,
H=Ext²_A(DA,A),
```

for the rational Liu–Shen algebra A of dimension25.

## Input and conventions

The standalone replay program is [inverse_serre_presented_centrality.py](../../experiments/gorenstein-symmetry-counterexample/inverse_serre_presented_centrality.py).
It embeds the seven rational relations from Liu–Shen arXiv2609.27191v1,
`draft5.tex` lines167–298, also used by the canonical program
`experiments/gorenstein-symmetry-counterexample/a25_injective_projective.py`.
There are four arrows a_i:1→2 and five arrows b_j:2→3. Products are in
QPA traversal order. The engine is qpa-rust0.1.0 and the field is Q.

The companion proof identifies H with the bimodule having seven reverse
generators z_h:3→1 and the nine derivative relations of the seven
original relations r_h=Σ c_(h,j,i) a_i b_j:

```
Σ_(h,j)c_(h,j,i)b_jz_h=0  for i=1,…,4,
Σ_(h,i)c_(h,j,i)z_ha_i=0  for j=1,…,5.
```

The computation uses right modules over A^op⊗A with
h·(x^op⊗y)=xhy. QPA constructs the directed625-dimensional enveloping
algebra and the actual projective presentation d:P1→P0, where
(dimP1,dimP0)=(930,2394). Each of the nine presentation maps is built
by QPA's `hom_from_projective()` from the corresponding derivative
vector, followed by the actual direct-sum projections and map addition.

The source inverse-Serre vanishing certificate is
`data/gorenstein-symmetry-counterexample/a25-injective-projective.json`,
SHA256 `aee0bfe04faa679b54f9fa4566214362d6a5d3f24d2236ff3ac692af50018b19`.
It gives the nine Hom/Ext¹ vanishings used in the separate theoretical
identification RHom_A(DA,A)=H[−2]. The centrality program does not import
that experiment or recompute those18 vanishings.

## Presented-map calculation

For each relevant corner, the program takes the vector-space cokernel
of d_(i,j), using QPA modules over the one-vertex no-arrow algebra Q.
It then forms

```
δ: ⊕_i e_iP0e_i → ⊕_(a:i→j) coker(d_(i,j)),
δ((x_i))_a=class(x_i a−a x_j).
```

The action values come from QPA module actions; every cokernel, kernel,
image and preimage is also a QPA operation. Host Python only assembles
coordinates of these specified finite maps. It implements no module
closure, quotient-action transport or nullspace routine.

The computed invariants are:

| Quantity | Exact value |
|---|---:|
| Quotient corners(1,1),(2,2),(3,3) |76,100,67|
| Quotient corners(1,2),(2,3) |243,288|
| Diagonal relation domain |82|
| Diagonal cover |322|
| Diagonal relation image |79|
| Diagonal quotient |243|
| Centrality target |4·243+5·288=2412|
| Kernel of δ |79|
| Centrality kernel modulo diagonal relations |0|

The program explicitly checks `diag_map.compose(delta).is_zero`.
It computes the image of ker(δ) in the diagonal quotient by QPA, and
finds dimension0. The two recorded central-basis lists are empty.
Commuting with the vertices forces an element to be diagonal, and
commuting with the nine arrows is precisely δ=0. These facts identify
the computed quotient with Hom_(A^e)(A,H).

The run completed with exit0 after158.59144784789532 seconds. Its guards
were240 CPU seconds and2GiB address space, with core dumps disabled.
This is the successful cornerwise route; separate earlier bounded
attempts at constructing the entire H module were incomplete and are
not used as evidence for the centrality result.

## Exact artifacts and replay

Frozen output: `data/gorenstein-symmetry-counterexample/inverse_serre_presented_centrality.json`.
SHA256: `be98a046d97b4c27ee9323bb1b12d1b99ae3ab77a9dfe9380af9c29d8edd4882`.

Standalone program SHA256:
`3cff5d49f371b9068da76822169521b68c5755f802f63fb6de1a1d27a9162113`.

Embedded relation-table SHA256:
`ba84cfc44647b016cd1302c5c9a42cf3cf04c9d48637ab37a3d2cb1873a2050f`.

The separate `data/gorenstein-symmetry-counterexample/inverse_serre_presented_centrality_manifest.json` records
these hashes, the original source-certificate hash, field, version,
conventions, successful invariants and resource guard. The output is
unmodified from the successful run. The program was not rerun during
packaging.

Replay from the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/gorenstein-symmetry-counterexample/inverse_serre_presented_centrality.py --output data/gorenstein-symmetry-counterexample/inverse_serre_presented_centrality-replay.json --cpu-seconds 240
```

The original preflight passed. The successful run does not allocate the
full H module, an expanded phantom endomorphism algebra, or a proposed
ordinary GSC algebra. Its computed scope is this central-map space over
Q. The construction proof separately gives dimH=1531; that total is not
claimed as the output of a completed full-module allocation. No regular
injective dimension is computed.

## Mathematical consequences

The companion [ordinary regular inverse serre arrow chart exclusion](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-085356-ordinary-regular-inverse-serre-arrow-chart-exclusion.md)
uses the independently justified ordinary reverse vanishing
Hom_A(H,A)=Hom_A(A,DA[−2])=0. Thus every ordinary encoder diagram whose
vertex bimodules are sums of A and H is actually a direct sum of the two
coefficient types. For the fixed C44 section return, its correction
fails the intrinsic eventual-counit test in every multiplicity case.
This consequence depends on the stated construction and counit proofs,
not merely on a zero in the output table.

The enhanced duality in
[inverse serre arrows after phantom projection](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-085356-inverse-serre-arrows-after-phantom-projection.md) retains an ambient U2
term. The computation does not prove that whole enhanced map complex
vanishes; it closes only the ordinary A→H source arrows needed here.

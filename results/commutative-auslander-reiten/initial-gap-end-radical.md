# Rational positive-gap End: radical filtration and commutative quotient

Date: 2026-10-28T05:57:24+09:00
Agent: /root
Status: verified-computationally over Q at a=1/6859 only

The [research note](../../threads/commutative-auslander-reiten/notes/2026-10-28-055724-coefficient-cotangents-and-end-abelianization.md)
states the presentation of B,N and the separate first-order descent
argument. The calculation uses qpa-rust 0.2.1, with exact rational
coefficients and right row-vector modules. It imports no experiment
as a library. All algebra, module, span, radical, kernel and Hom
operations use native QPA.

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/commutative-auslander-reiten/initial_gap_end_radical.py --generate data/commutative-auslander-reiten/initial-gap-end-radical.json
```

The deterministic program checks:

| Quantity | Exact result |
|---|---|
| dim B, dim N, dim E | 8, 20, 60 |
| dim Z(E) | 8, hence Z(E)=B |
| dim J^i, i=0,…,5 | 60,59,37,21,3,0 |
| B∩J^i, i=0,…,5 | B,m,m²,m²,m²,0 |
| Commutator span and generated ideal K | Both dimension 33 |
| B∩K | m² |
| Radical layers of C=E/K | 1,22,4 |
| dim V=N/KN | 4 |
| Image algebra acting on V | Dimension 4, radical square zero |
| dim ker(C→V) | 23 |
| dim Ext_C¹(V,V) | 57 |

The regular E-module and its evaluation module are encoded over a
free path algebra with sixty loops, one for each native End basis
element. Their actions factor through E. The commutator ideal is
computed by native right-module closure; the right ideal generated
by all commutators is two-sided. Quotienting these two representations
gives the regular C-module and V. The final Ext calculation uses
Ext_C¹(C/L,C/L)=Hom_C(L,C/L); it does not compute Ext over the free
path algebra or assume its regular module is projective there.

The local, ignored certificate is
`data/commutative-auslander-reiten/initial-gap-end-radical.json`:
49,438 bytes, SHA256
`ebc08c070a0ce95329d7ad30bd1f13a9bf753d8bb149e4b2f1578ec0f3d79975`.
It contains the sparse End basis, radical bases, coefficient
coordinates, commutator ideal basis, quotient action matrices and
reported invariants. The complete generation run passed all assertions.
There is no random seed or sampling.

Reconstruction is available with:

```bash
uv run python experiments/commutative-auslander-reiten/initial_gap_end_radical.py --verify data/commutative-auslander-reiten/initial-gap-end-radical.json
```

This compares every mathematical field while retaining the recorded
engine version as provenance, not as a compatibility gate. A separate
replay was not needed for this deterministic calculation; no independent
implementation or independent mathematical audit is claimed. These
results do not establish vanishing in infinitely many degrees and
do not resolve ARC.

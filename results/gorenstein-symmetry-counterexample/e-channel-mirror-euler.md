# Four complete E-channel mirror certificates

Date: 2026-10-10T05:56:48+09:00
Agent: /root
Status: verified-computationally for four exact rational matrix inputs.

The [ordinary constructions](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-055648-ordinary-e-channel-repair-and-complete-seed-survivors.md)
provide all modules, actual extension maps, higher-Ext corrections, and
finite-global-dimension end algebras. Every mirror has two infinite regular
injective dimensions over Q. No GSC counterexample is obtained.

The common ambient algebra has dimension32400 and243 simples. Its Cartan
matrix is the fourfold H tensor factor followed by A25. The full generator
order is E3,F4,G4,195 first-P words,45 universal extensions YE_W. Dropping
F4 and/or G4 deletes exactly its class column and ordinary Hom row/column.
All241,242,242,243 remaining ordinary seed columns are retained.

| Boundary | Module | End | Mirror | Simples | det N | trace N | `(Q²W₀)[120]` | `(Qr²Z₀)[0]` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| none | 141200 | 259091 | 606291 | 484 | 100 | 52 | -292302 | 4360644 |
| F4 | 141248 | 259530 | 606826 | 485 | 115 | 51 | -263667 | 7757748 |
| G4 | 141312 | 259750 | 607174 | 485 | 124 | 51 | -195536 | 7781056 |
| F4,G4 | 141360 | 260189 | 607709 | 486 | 140 | 50 | -171380 | 11298680 |

Let D=GᵗC^(-t)G and E be the ordinary source-row Hom matrix. It differs
from D only in the entries specified in the construction proof. With
T=CᵗC⁻¹, the complete regular seed formulas are

    Q=T−G E⁻¹GᵗC⁻¹,
    W=QG+G E⁻¹Eᵗ,
    Z=−T⁻¹G E^(-t)E−G E^(-t)(E−D)E^(-t)E,
    Qr=CᵗQᵗC^(-t).

The integer factors Q=UV, N=VU have rank2. In table order,

    N0=[[72,-35],[44,-20]],
    NF=[[40,13],[25,11]],
    NG=[[868,260],[-2728,-817]],
    NFG=[[2100,1337],[-3220,-2050]].

Their determinants are nonzero. The displayed second-power coordinates
therefore prove permanent survival, not just a finite resolution prefix.
The categorical conclusion uses claim20 and the ordinary eligibility proof.

Generate and verify from the repository root:

```text
uv run python experiments/gorenstein-symmetry-counterexample/e_channel_mirror_euler.py --output data/gorenstein-symmetry-counterexample/e-channel-mirror-euler.json
uv run python experiments/gorenstein-symmetry-counterexample/e_channel_mirror_euler.py --verify data/gorenstein-symmetry-counterexample/e-channel-mirror-euler.json
```

The verifier reconstructs the exact class and Hom matrices, checks the
supplied inverses and integer factors, and recomputes the complete seed
columns. It does not rerun a search and is not an independent proof audit.
These are integer/rational matrix operations, not algebra/module operations.
The inputs are deterministic; timestamps are metadata. Data remain local.

Backend: Python3.12.11, SymPy1.14.0. Run: 2026-10-10T05:54:38.939709+09:00.
Data: `data/gorenstein-symmetry-counterexample/e-channel-mirror-euler.json`.
SHA-256: `13899306ef72a62381b43e7e196da4c6ab627a193e9ad375d3fc34b9c17ea2e8`.

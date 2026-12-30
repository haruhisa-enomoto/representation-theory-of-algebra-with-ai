# Native pure-cone module specializations

Date: 2026-10-27
Agent: /root/canonical_engineering; promoted by /root.
Status: verified-computationally, at the finite rational scope below.

Over Q, with both JS parameters equal to two, construct
R=R_A⊗_D B₂ of dimension 96. The three polynomial differentials
of the cone family are specified in
[the mathematical note](../../threads/commutative-auslander-reiten/notes/2026-10-27-155837-pure-cone-specializations-and-first-ext.md).
Both programs check every coefficient of d₁d₂ and d₂d₃ through
parameter degree four. The all-degree exactness and regular-target
Ext vanishing come from the separate constructing proof, not these
finite products.

The native engine is qpa-rust 0.2.1 over Q. Matrices use column
presentations, translated to relation images in native right modules
over the commutative algebra. Programs are standalone and import no
other experiment or paper source. Engine versions are provenance,
not a compatibility gate.

The full specialization at s=1 gives:

| Module | Dimension | Radical layers |
|---|---:|---|
| Unchanged summand | 96 | 2, 16, 40, 32, 6 |
| Changed summand | 96 | 4, 28, 52, 12 |
| Their direct sum | 192 | 6, 44, 92, 44, 6 |

The unchanged summand's Hom terms have dimension 192, with
successive ranks 60 and 64, so its first self-Ext dimension is 68.
The changed summand's Hom dimensions are 384, 768 and 1152,
with ranks 166 and 335, giving first self-Ext dimension 267.
The three coefficient-socle actions v_Bx_B, v_By_B and v_Bz_B
all have rank zero on the changed summand.

Generate the full specialization:

```bash
uv run python experiments/commutative-auslander-reiten/js_pure_cone_family.py --generate data/commutative-auslander-reiten/js-pure-cone-family.json
```

Generate the changed-summand Ext certificate:

```bash
uv run python experiments/commutative-auslander-reiten/js_pure_cone_changed.py --generate data/commutative-auslander-reiten/js-pure-cone-changed.json
```

Replacing `--generate` with `--verify` in either command performs a
complete standalone reconstruction and comparison. The programs are
[js_pure_cone_family.py](../../experiments/commutative-auslander-reiten/js_pure_cone_family.py)
and [js_pure_cone_changed.py](../../experiments/commutative-auslander-reiten/js_pure_cone_changed.py).

| Local data file | Bytes | SHA256 |
|---|---:|---|
| data/commutative-auslander-reiten/js-pure-cone-family.json | 6412 | 27138b31a62fbb66f396cff6be463085b6f78550477bb2f4f29f43c80def63b2 |
| data/commutative-auslander-reiten/js-pure-cone-changed.json | 6358 | d63e67a13cb61806ba9c76fef1020feb22b39b44580a6fc5edbd72ed1977cad5 |

The full checked generation exited zero in 47.342 seconds; its
47-second reconstruction was not duplicated after success. The
changed-summand generation exited zero in 9.012 seconds and its
targeted replay exited zero in 9.103 seconds. All successful runs
had empty stderr. For each program, a corrupted saved differential
coefficient was rejected with exit one before the cokernel was
rebuilt. The routine QPA preflight also passed. No generic full
192-dimensional Ext calculation was needed.

The certificates save polynomial differential matrices and their
native finite invariants; they remain local and ignored by Git.
The commands regenerate them without access to scratch files.

The first self-Ext dimension 267 for every nonzero scalar follows
from the note's grading-automorphism argument and faithful field
base change. The value 269 at zero has a separate exact tensor-complex
derivation. These extensions of the finite result are proved/agent,
not extra sampled values. All specializations of this pure-cone family
are excluded as ARC witnesses; no general commutative-ring conclusion or independent
mathematical audit is claimed.

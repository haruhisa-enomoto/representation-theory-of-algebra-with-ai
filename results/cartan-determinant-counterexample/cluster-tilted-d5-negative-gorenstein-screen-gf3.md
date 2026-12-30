# Cluster-tilted D5 negative Gorenstein screen over GF(3)

## Result

For the cluster-tilted type-`D5` algebra

```text
A=kQ/(bf,fa,ef,fd,ab+de),
Q=(a:c->x, b:x->z, d:c->y, e:y->z, f:z->c, g:z->t),
```

the earlier complete partial-generator census found exactly 34 basic
generators `N` for which

```text
det C(End_A(N)^op)=-1.
```

The present verifier constructs all 34 endomorphism algebras and proves that
none is Iwanaga--Gorenstein.  In QPA's endomorphism-presentation orientation,
it finds an indecomposable injective right module `I` and an exact nonzero
recurrence

```text
Omega^(r+4)(I) isomorphic_to Omega^r(I)^2
```

with `r=2`, `3`, or `4`.  Additivity of minimal syzygy therefore gives
nonzero syzygies of exponentially growing multiplicity in every fourth
degree, so `pdim(I)=infinity`.

The recurrence distribution is

```text
r=2:  2 algebras
r=3: 16 algebras
r=4: 16 algebras.
```

The 34 endomorphism algebras have 8--12 simple modules and dimensions 29--61.
Their rank distribution is

```text
rank 8:   1
rank 9:   3
rank 10: 10
rank 11: 14
rank 12:  6.
```

Thus none of the negative D5 near-misses can be used directly as the
higher-Gorenstein input to the CM-Auslander counterexample compiler.

## Reproduction

Engine: Python `qpa` binding to the source-faithful Rust QPA port, commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`; coefficient field `GF(3)`;
right modules; path multiplication in traversal order.

Depending on the Cartan convention, QPA's presentation is `End_A(N)` rather
than `End_A(N)^op`.  Cartan determinant and Iwanaga--Gorensteinness are
unchanged on passing to the opposite, so this does not affect the conclusion.

```text
uv run python tools/research_preflight.py --profile qpa
uv run python \
  experiments/cartan-determinant-counterexample/cluster-tilted-d5-negative-gorenstein-screen/verify.py \
  --output data/cartan-determinant-counterexample/cluster-tilted-d5-negative-gorenstein-screen-gf3.json
```

The ignored JSON output stores the endomorphism Cartan matrix, omitted
catalog indices, endomorphism dimension, injective index, and both syzygy
dimension vectors for every recurrence.  The verifier reconstructs the
complete 20-module host catalog and all 34 negative principal AR-relation
sets rather than relying on the earlier ignored output.

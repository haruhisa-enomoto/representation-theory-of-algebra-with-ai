# The first P9666 homogeneous orbit is recurrence-closed

Date: 2026-07-30T01:18:46+09:00

Agent: codex

Status: verified-computationally

## Exact scope and outcome

Work over `GF(2)`, use left-to-right path multiplication, and use right
modules. Consider

```text
D36-S042-(2,4)-P9666
Cartan ((8,9),(9,10))
arrows (2,4)
layers ((2,4),(3,4),(3,2),(2,2),(2,2),(2,2),(2,1),(0,1)).
```

For the homogeneous arrow-change orbit whose exact signature is
`P9666_FIRST_HOMOGENEOUS_SIGNATURE` in
`lib/cartan_campaign/known.py`, there are 52 filtered-tail coordinates.
Exactly `2^24` of the `2^52` raw assignments preserve the prescribed
dimension-36 radical profile. For every such flat completion `A`, the right
module

```text
dim M=(1,1),  x0=0, x1=1,  y0=y1=y2=y3=0
```

is a direct summand of `Omega_A^2(M)`. Claim 44 therefore gives
`pd_A(M)=infinity`, so every raw assignment is either outside the profile or
has infinite global dimension.

This closes this one homogeneous orbit only. It does not close the other
P9666 orbits, the complete dimension-36 box, or any field other than
`GF(2)`.

## Exact flat locus

After the linear flatness conditions through degree six, the degree-seven
residual has 16 active and 14 kernel parameters. Exhausting the active
space gives residual-rank distribution

```text
rank 10:    256
rank 11:  2,304
rank 12: 16,128
rank 13: 46,848.
```

The 256 flat active states are the graph on eight free bits
`u0,...,u7`

```text
z10 = u1*u4 + u3*u6,
z13 = u0*u5 + u2*u7,
```

with the other six dependent active coordinates zero. Thus there are
`256*2^14=2^22` flat prefixes through degree seven. Degree eight forces
inactive coordinates 1 and 9 to zero, leaves the other 12 inactive
coordinates and all four new top coordinates free, and degree nine adds no
condition. The full flat locus consequently has

```text
8 active inputs + 12 lower inputs + 4 top inputs = 24 inputs,
```

so it contains exactly `2^24` tails.

The two degree-eight equations are essential. Physical tail bit 30 is
degree-seven-flat but lowers the quotient dimension to 35 and destroys the
recurrence pairing; degree-eight flatness excludes it. Hence flatness only
through degree seven would not prove the result.

## Exact gauge cover

Degree-five filtered arrow lifts act uniformly on the allowed
12-dimensional lower fiber by a rank-eight translation space, with reduced
basis

```text
8196, 2176, 1024, 256, 64, 32, 16, 1.
```

A four-dimensional complement is `4,8,128,4096`. After this lower
normalization, any change induced in the four top coordinates is retained.
Degree-seven lifts then act uniformly on that top space with rank-two
translation basis `1,8`, and a two-dimensional complement is `2,4`.
For the latter action, replacing an arrow by a degree-seven path raises
degree by six: through degree eight only the fixed quadratic leading
relations contribute, while cubic terms land in degree nine and existing
tails in degree at least ten. The degree-nine flatness calculation verifies
the required zero terminal layer.

Therefore every flat tail reaches the explicitly tested set of

```text
2^8 active states * 2^4 lower classes * 2^2 top classes = 16,384
```

representatives. This is a sequential transversal argument: it uses neither
freeness nor a no-holonomy assumption, and redundant representatives would
not affect coverage.

Every path of length at least two acts as zero on `M`, since it contains a
`y` arrow. In particular, every degree-five or degree-seven correction fixes
the displayed arrow matrices of `M`. Transport through the corresponding
algebra isomorphisms therefore preserves the recurrence condition.

## QPA recurrence certificate

The identity map on `x1` forces the two vertex scalars of every endomorphism
of `M` to agree, so `End_A(M)=GF(2)`. Hence `M` is a direct summand of
`Omega_A^2(M)` exactly when the composition pairing

```text
Hom_A(M,Omega_A^2(M)) x Hom_A(Omega_A^2(M),M) -> End_A(M)
```

is nonzero. The source-faithful Rust QPA port, through its Python binding,
computed this pairing on all 16,384 representatives:

```text
8,192 representatives: Hom dimensions (3,3), pairing rank 2;
8,192 representatives: Hom dimensions (3,2), pairing rank 1;
    0 representatives: pairing rank 0.
```

Every quotient had dimension 36. A nonzero composite is the identity of
`M`, so it supplies a splitting and proves `M | Omega_A^2(M)`. The
maintained verifier derives the literal minimal relations and all 52 tail
slots anew from the named homogeneous signature before accepting the
certificate. Its exact command, software version, outputs, and audit boundary
are recorded in
[`p9666-first-orbit-syzygy-recurrence.md`](../../../results/cartan-determinant-counterexample/p9666-first-orbit-syzygy-recurrence.md).

## Correction boundary

This closure is independent of the withdrawn P9666 relation-socle
certificate. The earlier claim that two displayed relations stayed minimal
on the full flat family remains false. The recurrence computation supplies
a different obstruction.

## Canonical implications

- Add the exact one-orbit recurrence closure as Claim 56.
- Admit this closure before tail enumeration in presentation schema v18.
- Keep the rest of P9666 and the dimension-36 frontier open.

# Filtered minimality correction

Date: 2026-07-29T17:29:59+09:00

Agent: codex

Status: proved/agent (corrected criteria); verified-computationally (`GF(2)`
P9666 and P17835 certificates, production-impact audit)

## Correction

Terminal flatness of a filtered presentation does not imply that lifts of all
minimal relations of its associated graded ideal remain independent in

```text
I/(RI+IR).
```

Consequently, the former production use of higher-degree homogeneous minimal
relation counts, and the former defining-section shortcut that omitted the
`RI+IR` quotient, were not valid without a separate minimality certificate.
This corrects the relevant parts of Claims 41 and 42 and invalidates the old
binary bound-five frontier above algebra dimension 30.

The issue is the potentially strict inclusion

```text
R gr(I)+gr(I)R  subseteq  gr(RI+IR).
```

Cancellation among positive multiples of inhomogeneous lower relations can
create a new initial form in `gr(RI+IR)`. A homogeneous relation that is
minimal modulo the left side can therefore become decomposable modulo the
right side even when `gr(I)` itself is unchanged.

Degree two is different: admissibility gives `RI+IR subseteq R^3`, so the
quadratic relation section is automatically minimal for every filtered lift.
The maintained terminal and partial relation-capacity screens now use only
this certified degree-two prefix unless a future caller supplies an
independent higher-degree minimality certificate.

## Correct symbolic family criterion

Let the asserted Loewy length be `L`. For a Boolean filtered family `I_x`,
construct:

- the complete ideal-row family through degree `L-1`;
- the complete positive-context row family
  `D_x=RI_x+I_xR` through degree `L`; and
- constant unit-pivot charts for their homogeneous specializations.

The residual rows of the first chart cut out the exact terminal-flat locus.
It is sufficient to prove all three of the following:

1. those flatness equations force every residual row of the `D_x` chart to
   vanish, so `D_x` keeps its homogeneous rank and pivot projection;
2. a chosen tail-independent relation has a constant nonzero coordinate
   modulo that chart; and
3. the same flatness equations force all of its annihilation channels to
   vanish modulo `I_x`.

Then the chosen class is genuinely nonzero in `I_x/D_x` at every flat point,
and Claim 41 applies. Testing `D_x` only through degree `L-1` is insufficient:
degree-`L` positive multiples can decide minimality of a relation at the
cutoff.

The implementation uses exact Boolean implication. Literal equation
membership is the cheap certificate; otherwise Z3 searches for a flat
assignment on which a target residual is nonzero. A satisfiable instance,
unknown result, symbolic budget, or chart-size miss falls through to the
exact census and removes no coverage.

## Exact P9666 counter-audit

For the first homogeneous orbit of

```text
D36-S042-(2,4)-P9666,
```

the 52-bit tail

```text
422212550154257
```

is terminal-flat but makes both tail-independent relations used by the
former family closure decomposable. Exact ranks are:

```text
dim I_<=8                              12836
dim (RI+IR)_<=8                        12823
homogeneous dim (RI+IR)_<=8            12821
dim (RI+IR)_<=9                        37399
homogeneous dim (RI+IR)_<=9            37397
dim ((RI+IR) intersect kQ_9)           24576 = dim kQ_9.
```

The two former witness remainders in `I/(RI+IR)` are both zero. Thus the
old P9666 family certificate is false; this says neither that P9666 has a
finite-global-dimension realization nor that no different obstruction can
close it.

The tracked verifier contains the literal homogeneous relation and tail data:

```text
uv run python \
  experiments/cartan-determinant-counterexample/verify-p9666-filtered-minimality-correction.py \
  --output data/cartan-determinant-counterexample/p9666-flat-nonminimal-tail.json
```

The successful run used the `lib.cartan_rank_two` Python API over `GF(2)`,
left-to-right path multiplication, and took `708.170` seconds. Its local
machine-readable certificate is
`data/cartan-determinant-counterexample/p9666-flat-nonminimal-tail.json`.

## Surviving P17835 family closure

The corrected degree-`L` gate still closes the first orbit of

```text
D36-S041-(2,3)-P17835.
```

Its exact certificate has 31 tail coordinates, 13,989 ideal rows of
homogeneous rank 4,369, and 40,117 positive-context rows through degree nine
of homogeneous rank 10,841. The 28 ideal-flatness equations directly force
all 27 positive-context rank equations. A degree-six start-zero relation
retains a constant nonzero quotient coordinate, and its sole nonzero left
annihilation residual is the flatness equation `x_30`. Hence all `2^31`
raw tails are soundly closed as profile-mismatched or infinite-global-
dimension. The former `3.7`-second timing measured the incomplete gate and is
withdrawn.

## Capacity and frontier impact

Replaying the old P25 relation-capacity audit with only the automatically
minimal degree-two section gives:

```text
terminal homogeneous-orbit closures       0/1387
extendable degree-three-prefix closures    0/493.
```

The all-degree capacity theorem remains valid for an independently certified
filtration-adapted minimal section. What is withdrawn is its automatic
application to higher associated-graded relation counts in arbitrary
terminal-flat lifts. The exact generic `I/(RI+IR)` checks on 768 particular
old P25 representatives remain valid computations, but their former cheap
general justification is gone.

An audit of the stored binary bound-five outcome paths found the first
affected profile at dimension 31:

- D31/P1214 used 1,417,200 unsupported flat-minimal defining-section
  closures;
- D32/P3560 used three such closures; and
- D35/P1822 used 510 unsupported degree-four partial-capacity closures.

The D29 presentation residuals and every D30 outcome avoid the invalid
paths. Therefore the last contiguous established `GF(2)`, rank-two,
determinant-minus-one, global-dimension-at-most-five frontier is algebra
dimension 30. Individual later safe boxes do not bridge the D31 gap.

## Maintained correction

Presentation schema `v15` rejects all affected `v11`--`v14` artifacts.
Per-representative relation screening now computes the exact quotient by
`RI+IR`; terminal and partial capacity use the degree-two prefix only; and
the filtered-family screen separately proves degree-`L` positive-context
rank constancy and witness minimality. Benchmark and evidence scripts use the
same corrected boundaries.

## Canonical implications

- Replace Claim 18's binary dimension-35 frontier by dimension 30.
- Amend Claim 41's polynomial-family statement with the independent
  degree-`L` `RI+IR` minimality gate.
- Amend Claim 42 so higher relation valuations require an independently
  certified minimal section; only degree two transfers automatically.
- Withdraw the former P9666 closure and retain only the corrected P17835
  family certificate.

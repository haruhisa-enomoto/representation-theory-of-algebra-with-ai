# Rank-two dimension-24 P4/P14 binary bounded closure

Date: 2026-07-25T05:58:42+09:00
Agent: codex, with exact computation by `d24_p4_p14`
Status: proved/agent (grading, top-socle, Saorin-guard, cycle, and
sixth-syzygy implications); verified-computationally (complete filtered
covers and QPA checks)

## Result and scope

Every finite-dimensional split basic algebra over `GF(2)` with exactly two
simple modules and either Claim-140 profile

```text
D24-S04-(2,2)-P4
D24-S04-(2,2)-P14
```

has global dimension greater than five. Both profiles have repository Cartan
matrix `[[5,6],[6,7]]` and two arrows in each direction.

## Correction to the scheduling estimate

The earlier scheduling pilot reported covers of size 32 for P4 and two for
P14. Those figures count only first-jump tails from degree `d` to `d+2`.
They are not complete filtered covers for these longer Loewy profiles.

The certified computation retains every reduced correction from a minimal
homogeneous relation into every later nonzero same-parity quotient layer:

```text
profile   binary tail slots   complete raw assignments
P14                  12                        4,096
P4                   18                      262,144
```

This cover is redundant under filtered changes of arrows and relations, but
it cannot omit an algebra. Exact two-sided-ideal ranks remove non-flat
branches, and QPA checks the terminal algebra structure.

## P14

The homogeneous census has nine labeled flags, one arrow-change orbit, and
stabilizer order four. Exact ideals partition all 4,096 tails by truncated
dimension:

```text
dimension 21    3,328
dimension 22      512
dimension 24      256
```

QPA validates all 256 dimension-24 presentations as admissible, with Loewy
length nine and the target Cartan matrix. Their exclusive structural
partition is:

```text
path-length graded                 1
positive integral weight          30
Saorin guard                       2
QPA residual                     223
```

Five residuals have a direct simple-syzygy cycle and therefore infinite
projective dimension. For each of the other 218, the sixth syzygy of right
simple zero is nonprojective, with dimension vector `(137,158)`. Thus every
P14 algebra has global dimension greater than five.

## P4

The homogeneous census again has nine labeled flags, one arrow-change orbit,
and stabilizer order four. The exact triangular cover gives:

```text
target degree   input branches   survivor count
4                          128              128
6                        4,096              512
7                        1,024               96
8                        3,072            2,048
```

The terminal QPA check leaves exactly 1,024 admissible dimension-24
presentations, all with Loewy length ten and the target Cartan matrix. Their
exclusive structural partition is:

```text
quadratic top-socle               99
positive integral weight          31
Saorin guard                        4
structural residual              890
```

QPA completely reduced Gröbner signatures show that the 1,024 raw tails give
1,024 distinct ideals in the fixed arrow coordinates. The exact filtered
arrow-change action has 16 audited generators: two from the order-four
homogeneous stabilizer and 14 elementary lifts into degrees three, five, and
seven. The quotient-dual matrix `g` acts on primal arrows by
`(g^{-1})^T`; every generator was recomputed through QPA and acts as a
permutation of the canonical ideal classes.

The action has ten filtered-isomorphism orbits, four of size 64 and six of
size 128. Orbit saturation transports permanent structural obstructions to
762 of the 890 residual tails. The single remaining orbit has size 128 and
representative tail 4,136. Its right simple zero has a nonprojective sixth
syzygy with dimension vector `(27,29)`. Isomorphism invariance closes the
whole orbit, so every P4 algebra has global dimension greater than five.

## Durable computation

The homogeneous input is
`rank-two-dimension24-p4-p14-gf2-homogeneous.json`.
The P14 artifacts are:

- `census.json`
- `QPA pilot`
- `QPA audit`

The P4 artifacts are:

- `census.json`
- `minimal cache`
- `filtered orbits`
- `bounded QPA`

The drivers and cross-artifact verifier are in
[`rank-two-dimension24-p4-p14-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension24-p4-p14-gf2/).
The shared multi-jump implementation is maintained in
[`d24_multitail.py`](../../lib/cartan_rank_two/d24_multitail.py), with focused
tests in
`test_cartan_rank_two_d24_multitail.py`.

The computation uses `GF(2)`, repository left-to-right path multiplication,
the Python `qpa` binding / `qpa-rust 0.1.0`, and right modules. QPA preflight,
the complete cross-artifact verifier, the focused library tests, Ruff, and
bytecode compilation pass.

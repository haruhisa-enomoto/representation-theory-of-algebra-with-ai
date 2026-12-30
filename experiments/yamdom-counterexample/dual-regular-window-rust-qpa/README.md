# dual-regular-window-rust-qpa

Thread `yamdom-counterexample`.  Searches local bound-quiver algebras `A`
(one vertex, 2--3 loops) for large dual-regular Ext windows

```text
W(A) = inf{ i >= 1 : Ext_A^i(D(A), A) != 0 },
```

computed with right modules through the source-faithful Rust QPA port
(`qpa-core`/`qpa-gbnp`, Git tag `v0.2.0`, toolchain pinned
by `rust-toolchain.toml`).  Motivation: by Mueller's theorem,
`domdim End_A(A + D(A)) = W(A) + 1`, and for local non-selfinjective `A` the
endomorphism algebra is connected, non-selfinjective, with exactly two
simples.  The known record is `W = 2` (`domdim 3`), Marczinzik--Owens
arXiv:2505.12915; `W >= 3` would answer their Question 2.3 and set a new
record; a family with unbounded `W` at fixed loop count would refute
Yamagata's conjecture (`YamDom_K`).

Coefficients: exact rationals (`char=0`) or `GF(p)` (`char=p`).  The Ext
window is computed as `Ext^1(Omega^{i-1}(D(A)), A)` via `nth_syzygy` +
`ext_over_algebra`; dimension, selfinjectivity, indecomposable
projectives/injectives, the endomorphism algebra
(`EndOfBasicModuleAsQuiverAlgebra` with search bound), and the certified
dominant dimension (`dominant_dimension_of_algebra` with bound) all come from
the port.

Usage (from this directory):

```bash
cargo run --release -- calibrate            # reproduce Marczinzik--Owens
cargo run --release -- probe '<spec>'       # cell (b): window W(A)
cargo run --release -- detail '<spec>'      # Betti/Ext profile of D(A)
cargo run --release -- rigid '<spec>'       # cell (a): phi of M = u*A
cargo run --release -- pair '<spec>'        # phi of 2x2-matrix module
cargo run --release -- sub '<spec>'         # phi of submodule of A^k
cargo run --release -- sweep <family> [W]   # mo-cubic, deep-b, quad-class,
                                            # dimten, mass2, mass3, qci-rigid,
                                            # qci-pair, random-broad-<seed>
```

General quivers: `vertices=N; arrows=1-2,2-1,...` (letters a,b,c,... name the
arrows in order; words compose left to right, `ab` = a then b).  Modes
`rigid`/`pair`/`sub` build modules through engine element operations
(`minimal_generating_set` + `act`), never through coordinate guessing; `sub`
takes `copies=k` and `gen=<combo>|<combo>|...` rows over the generators of
`A^k`.

Spec syntax: `char=0; loops=2; depth=6; certify=12; rel=1*aa; rel=1*ab + 1*bb
+ 1*bba` (letters `a`--`d` are the loops; every candidate is checked by the
port's relation validator).  `certify=k` additionally builds
`End_A(A + D(A))` with search bound `k` and certifies its dominant dimension
with the same bound; `certify=0` skips certification during broad sweeps.

Calibration expectation (verified 2026-07-21, chars 0, 13, 101): the
Marczinzik--Owens algebra `KQ/(a^2, ab + b^2 + b^2a)` has dimension 6, is not
selfinjective, `Ext^1(D(A),A) = 0`, `dim Ext^2(D(A),A) = 4`, `W = 2`, and
`End_A(A + D(A))` has 2 vertices, dimension 22, dominant dimension exactly 3.

Sweeps run each candidate in a subprocess with a wall-clock timeout, so
non-terminating Groebner candidates cannot stall the driver; interesting
lines (window >= 2, window undecided at depth, timeouts) go to stdout.

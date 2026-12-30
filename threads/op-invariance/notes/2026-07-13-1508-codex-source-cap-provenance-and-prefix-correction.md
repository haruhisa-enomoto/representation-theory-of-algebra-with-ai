Date: 2026-07-13 15:08 JST
Agent: codex
Type: correction

# Provenance correction: the source-cap scalar theorem is old; the prefix/rejective and ranked-residual form is the new content

## Correction

The profile identities in
`2026-07-13-1455-codex-simple-injective-source-cap-recursion.md`,

```text
R_Q(Cap_v(B);q)=[3]_q R_Q(B;q),
R_S(Cap_v(B);q)=[3]_q R_S(B;q),                         (0.1)
```

are **not a newly discovered class theorem**.  They independently reprove
the split simple-injective compensation theorem already established in
`2026-07-11-1648-one-point-extension-amplifier-wall.md`, Section 3.

Indeed the cap construction is precisely the old one-point extension

```text
B[S_v]=[ k  S_v ]
       [ 0   B  ],                                      (0.2)
```

where `v` is a source and hence `S_v` is simple injective in the right-module
convention.  Its quiver adds `a:0->v`, and the projective presentation of
`S_v` gives the relations `a beta=0` for arrows `beta:v->w`.

The older proof already included the exact all-direct-sums trace and
joint-kernel framework in Sections 1--3.  The general source/sink boundary
and direct-sum audit was developed further in
`2026-07-11-1726-source-sink-peeling-cage.md`.  The arbitrary-field valued
extension, with factors `[3]_q,[4]_q,[6]_q`, is
`2026-07-11-1831-valued-simple-injective-compensation.md`.

Consequently the `E_6` and iterated-cap class corollaries in the 1455 note
are valid but were already consequences of the 1648 theorem.  They must not
be presented as a new OP class.

## Exact new contribution of the 1455 proof

The 1455 note gives a new **Iyama/prefix-row reinterpretation** of the split
case, aligned with
`2026-07-13-0930-codex-rejective-row-multiplier-and-chain-counterexample.md`
and `2026-07-13-1325-codex-independent-prefix-chain-multiplier.md`:

```text
Q row: (S_0,P_0),              prefixes 0<S_0<S_0+P_0;
S row: (S_v,P_0),              prefixes 0<S_v<S_v+P_0.  (1.1)
```

It proves directly that these are factor-/submodule-orthogonal rows,
including arbitrary direct sums.  More specifically, it identifies the
different S residual coordinate set

```text
V={S_0} union (ind B minus {S_v})                       (1.2)
```

and gives a concrete ranked-lattice isomorphism

```text
L_S(V) -> L_S(B),              S_0 |-> S_v,             (1.3)
```

because `S_0` is free in `V` and the simple injective `S_v` is free in
`L_S(B)`.  Combined with the S prefix row this upgrades the compensation
calculation to the explicit ranked product

```text
L_S(B[S_v]) isomorphic to L_S(B) x C_3,                 (1.4)
```

in the same row coordinates used by the present rejective program.  The
older 1648 proof obtained the same polynomial by conditioning on whether
`S_v` was selected; it did not formulate the coordinate replacement
`(1.2)--(1.4)` as the matched-row residual isomorphism.

The connected four-vertex fork in
`2026-07-13-0933-codex-non-nakayama-prefix-peel-independent-audit.md` is
therefore the first explicit branching **audit of these two matched rows**
in the present program, not a new algebra class.  Its residual multi-source
rule remains internal and confirms that the prefix product is genuinely
direct-sum safe.

## Iyama lesson retained

The reinterpretation sharpens the role of rejection without changing the
historical theorem:

* `P_0` is projective-injective, so its singleton complement is two-sided
  rejective by `CHAIN.tex`, lines 669--675;
* the uniform `[3]_q` fiber does not arise from treating that singleton as
  an independent `[2]_q` toggle;
* it arises from the two different length-two rows `(1.1)` plus the ranked
  residual replacement `(1.3)`.

This is the useful matched-hammock template for future genuinely new peels.
The broad existence of one-sided rejective chains (`CHAIN.tex`, lines
838--846) still supplies none of these uniform-fiber or residual-matching
statements.

## Proposed ledger changes

None.  Preserve the original simple-injective compensation theorem and its
valued extension with their 2026-07-11 provenance.  Treat the 1455 note only
as an independent proof and new prefix/rejective ranked-lattice
reinterpretation.  General OP remains open.

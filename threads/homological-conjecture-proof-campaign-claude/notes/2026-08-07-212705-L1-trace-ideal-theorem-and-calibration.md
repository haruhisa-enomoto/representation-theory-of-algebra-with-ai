# The trace of injectives is the QF-3 ideal: proof and calibration

Date: 2026-08-07T21:27:05+09:00
Agent: claude

## Theorem (L1)

Status: proved/agent.

Let `A` be a finite-dimensional algebra over a field with `domdim A >= 1`,
and let `eA` be its minimal faithful projective-injective right module.
Then the trace ideal of the injectives equals the QF-3 trace ideal:

```text
U := tr_{D(A)}(A_A) = AeA.
```

Proof.  `AeA ⊆ U` because `eA ∈ add D(A)`.  Conversely, `domdim A >= 1`
means the injective envelope `I⁰(A_A)` is projective; dualizing,
the projective cover `P(D(A))` of the right module `D(A)` is the dual of
`I⁰(_AA)`, which is projective-injective because dominant dimension is
left-right symmetric.  Let `g : D(A) -> A` be any homomorphism and
`π : P(D(A)) ↠ D(A)` the cover.  Then `im g = im(g ∘ π)` and
`P(D(A)) ∈ add(eA)`, so `im g ⊆ tr_{eA}(A) = AeA`.  Summands of `D(A)^n`
change nothing, so `U ⊆ AeA`.  ∎

Consequently, with Reduction 1 of the
[grounding note](2026-08-07-210918-gbc-grounding-and-torsionless-reduction.md),
for any algebra with `domdim >= 1`:

```text
A self-injective <=> AeA = A,
t(D(A)) ≅ D(A/AeA),
```

and the campaign Core becomes

```text
(Core'') (H1) domdim A = infinity  and  (H2) Ext_A^i(D(A),A) = 0 (i>=1)
         ==>  AeA = A.
```

(The equivalence `AeA = A <=> A self-injective` is elementary: `AeA = A`
makes `A_A` a quotient of copies of `eA`, hence, being projective, a
summand of an injective module.)

In Morita--Tachikawa language `A = End_B(M)` (`M` a generator-cogenerator,
`domdim A >= 2`), `A/AeA` is the injectively stable endomorphism algebra
`\overline{End}_B(M)`, and `(Core'')` reads: `Ext_B^{>=1}(M, M) = 0`
(Mueller form of (H1)) together with the (H2)-condition on `End_B(M)`
forces `M` to be injective.  On symmetric `B` the ν-twist is trivial and
(H2) follows from (H1), recovering the known kernel.  The exact
`(B, M)`-translation of (H2) (conjecturally `Ext_B^i(νM, M) = 0`) is not
yet verified and is the next lemma candidate.

## Calibration computations (verified-computationally)

Engine: `qpa` Python binding of the source-faithful Rust QPA port (commit
d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99), field GF(2), right modules.
Scripts:
`experiments/homological-conjecture-proof-campaign-claude/trace-ideal-calibration-python-qpa.py`
and `.../nakayama-L1-sweep-python-qpa.py` (console output only, summarized
here; no data files).

- `k[x]/x^2`: self-injective sanity, `dim U = dim AeA = dim A = 2`.
- Auslander algebra of `k[x]/x^2` (gendo-symmetric): `domdim 2`;
  `dim A = 5`, `dim U = dim AeA = 4`; `t(D(A))` has dimension 1 at the
  non-projective-injective vertex; `grade t(D(A)) = 2 = domdim`.
- Auslander algebra of `kA_2` (gendo-hereditary, not gendo-symmetric):
  `domdim 2`; `dim A = 5`, `dim U = dim AeA = 4`; `grade t(D(A)) = 2`;
  Mueller range (first nonzero `Ext^i(D(A), A)`) is `i = 2`.
- SGC extension `K^{[1]}` of the Kronecker algebra: `domdim 2`
  (matching Chan--Iyama--Marczinzik); `dim A = 12`,
  `dim U = dim AeA = 8`, `dim t(D(A)) = 4`; `grade t(D(A)) = 3 > domdim`,
  so the specific torsion module `t(D(A))` can exceed Reiten's infimum;
  Mueller range `i = 3` (so `domdim K^{[2]} = 4`).
- Nakayama stratum: every admissible sequence emitted by
  `qpa.admissible_sequence_generator(n, height)` for `n ∈ {1,...,4}`,
  `height ∈ {2,...,6}` over GF(2) — 445 constructor runs including
  repeats across heights — gives `dim U = dim AeA` without exception.

The sweep motivated the proof of (L1) above; with (L1) proved, these
computations are consistency checks, not evidence carriers.

## Canonical implications

- The campaign target is now `(Core'')`: the ledger records the
  `AeA = A` form and the `(B, M)` translation task.

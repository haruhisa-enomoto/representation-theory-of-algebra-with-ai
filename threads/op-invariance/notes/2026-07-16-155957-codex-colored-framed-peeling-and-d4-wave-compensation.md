Date: 2026-07-16T15:59:57+09:00
Agent: codex
Type: theory
Campaign: representation-directed-op-invariance
Strand: hammock-current

# Colored framed peeling and D4 characteristic-wave compensation

## 1. Exact framed recurrence

Let `K` be an invertible integral matrix and let `s` be an index whose row is
the unit row.  Write `K'` for the principal submatrix obtained by deleting
`s`.  Give every index `v` a commuting weight `w_v`, and let `Q_K` and `S_K`
denote the two principal-pivot package families from claim 93, enumerated by
the product of the weights of the selected indices.

For a selected set `E'` in the smaller frame, write `F'` for its complement,
`H_F=K_(F',F')^(-1)`, and use the boundary conditions

    C1(E') : -H_F K_(F',s) >= 0,
    C2(E') : K_(E',F') H_F K_(F',s) - K_(E',s) >= 0.

Let `S'_C1` be the `S_(K')` packages satisfying `C1`, and let
`Q'_(C1,C2)` be the `Q_(K')` packages satisfying both conditions.  The four
block-inverse equivalences are

    Q_K, s selected   <=> Q_(K'),
    Q_K, s omitted    <=> Q'_(C1,C2),
    S_K, s selected   <=> S'_C1,
    S_K, s omitted    <=> S'_C1.

Consequently, if `D_K=F_Q(K)-F_S(K)`, and

    A_s = F(S_(K') minus S'_C1),
    B_s = F(S'_C1) - F(Q'_(C1,C2)),

then the exact colored framed peeling identity is

    D_K = w_s D_(K') + w_s A_s - B_s.                 (1)

This is a formal consequence of the four package decompositions; it uses no
OP hypothesis and remains valid when `K'` is only a framed partial mesh.
Iterating through unit rows `s_0,...,s_(n-1)` gives the exact telescope

    D_K = sum_j (product_(i<j) w_(s_i))
                 (w_(s_j) A_(s_j) - B_(s_j)).         (2)

Thus the complete Iyama characteristic has an explicit projection to the
old/hammock grade difference.  The individual summands need not be positive.

## 2. Why the one-sink induction is circular

Deleting a final sink generally destroys the translation-incidence partner of
a neighboring mesh column.  Thus `K'` is not in general the mesh matrix of a
smaller unframed translation quiver; it is the framed residual already
identified in claim 94.  One therefore cannot invoke the target reciprocity
inductively on `K'` without proving a stronger framed theorem.

Moreover, if both `D_K(q,q)=0` and `D_(K')(q,q)=0` are already assumed, then
(1) merely rewrites the remaining boundary equality as `B_s(q)=q A_s(q)`.
This “peeling lemma” is equivalent to the missing induction step rather than
an independent proof of it.  Its useful content must come from a categorical
matching or a multi-wave compensation that does not assume framed
reciprocity.

## 3. Exact D4 wave compensation

For the inward hereditary `D4` source-deletion control of claims 99--100, use
old indices `{2,3,4,6,7,9}`, hammock indices `{0,1,5,8,10,11}`, and prefer a
hammock unit row at each step.  Exact arithmetic gives the sink sequence

    1,2,3,0 | 10,11,9,8 | 5,6,7,4.

These are three complete characteristic waves.  Dividing the weighted
wave anomalies in (2) by `z-x` gives:

- Wave 1, vertices `1,2,3,0`, has exactly the negative part

      N = x^4 z^4 (x+1)(z+1).

- Wave 2, vertices `10,11,9,8`, is nonnegative and equals

      P_2 = x^3 z^3 (x+1)(z+1)(2xz+x+z+2).

  It absorbs `N` coefficientwise, since

      P_2-N = x^3 z^3 (x+1)(z+1)(xz+x+z+2) >= 0.

- Wave 3, vertices `5,6,7,4`, has zero current.

Hence the first endpoint/star wave is genuinely signed, while the next AR
wave pays its entire negative debt.  This refutes both local-current
positivity and first-wave positivity as universal proof targets.  It supports
the stronger number-free target: construct a characteristic-wave transport
whose negative part is absorbed coefficientwise by the following wave.

For comparison, the first complete wave already equals the full nonnegative
current on inward hereditary `A3`; on the existing equioriented hereditary
`A4` regression control, all four hammock vertices peel first and their wave
again equals the full nonnegative current.  These are mechanism controls, not
a census.

## 4. Reproducibility and status

The experiment recomputes the actual Hom matrix, its exact inverse mesh
matrix, all package families at every framed stage, all four decompositions,
the telescope, and the wave coefficient parts:

- script: `experiments/op-invariance/source_hammock_bigraded_current.py`
- data: `data/op-invariance/source_hammock_bigraded_current.json`
- summary: `results/op-invariance/source_hammock_bigraded_current.md`
- command: `uv run python experiments/op-invariance/source_hammock_bigraded_current.py`

The recurrence (1)--(2) is proved/agent.  The stated A3, D4, and A4 wave
identities are verified-computationally by exact rational/integer arithmetic.
Universal characteristic-wave absorption remains open.

## Proposed ledger changes

- Add the colored framed peeling identity and its iterated telescope as a
  proved/agent claim depending on claims 93--94 and 100.
- Record that local and first-wave current positivity are refuted by the D4
  control, but the next wave absorbs the exact negative part coefficientwise.
- Replace any unframed one-sink induction target by the stronger framed or
  multi-wave target; prioritize an AR-combinatorial construction of the
  next-wave absorption map.

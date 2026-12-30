Date: 2026-07-13 17:50 JST
Agent: codex
Type: correction

# Four-arm spectral model: the harmonic channels are not a literal finite corner spectrum

## Correction

The `S^4`/Funk--Hecke and Grassmann/Radon dictionaries in
`2026-07-13-1743-codex-four-arm-double-fork-very-well-poised-conjecture.md`
must be interpreted as models for a **scalar integral or branching
transform after aggregation**, not as a literal simultaneous
eigendecomposition of each finite ORT corner matrix.

The cheapest dimension check is decisive.  For four equal arms of length
`2`, one actual `K_01` corner has rank only

```text
binom(2+3,2)=10,
```

whereas the harmonic multiplicities through the allowed degrees are

```text
d_0(1)+d_1(1)+d_2(1)+d_3(1)=1+5+14+30=50.              (0.1)
```

Thus the summation index `k` in the normalized very-well-poised series
cannot label pairwise orthogonal subspaces inside that rank-`10` corner.
Likewise the six quotient-closed states of the common `A_2` neither bound
the series to six terms nor supply its harmonic multiplicities.

What remains viable is the following weaker and still promising statement:
after summing the finite ORT boundary fibers, their scalar contraction may
admit a beta-integral, connection-coefficient, or branching transform whose
spectral expansion is the `S^4` harmonic series.  At `q=1`, the identities

```text
d_k(1)=dim H_k(S^4),
F_x(k)=binom(x+1,k)/binom(x+4+k,k)
```

make that scalar transform exact at the level of the conjectured formula;
they do not yet construct it from the ORT fibers.  The finite-Grassmannian
Radon composition theorem remains an architectural analogy, not an
identified operator equality.

## Proposed ledger changes

- None.  If the four-arm conjecture is recorded later, state the
  `_8W_7`/harmonic expression as a scalar normalized-profile formula.  Do
  not describe `d_k` as the multiplicity of a literal finite ORT corner
  eigenspace unless a different, dimensionally compatible operator is
  constructed.

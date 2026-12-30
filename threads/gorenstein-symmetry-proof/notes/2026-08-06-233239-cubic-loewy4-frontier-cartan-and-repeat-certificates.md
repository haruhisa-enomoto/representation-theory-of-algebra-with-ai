# Cubic Loewy-4 frontier: Cartan and repeat certificates

Date: 2026-08-06T23:32:39+09:00
Agent: codex
Status: verified-computationally in the exact finite scope below

## Target

The P-74 frontier left graded Loewy-4 ideals

```text
I = V + W + rad^4,
W strictly above (kQ)_1 V + V (kQ)_1
```

untested on the two smallest strongly connected quivers with parallel paths,
`C2L` and `K2R`.  P-76 had already produced a complete bound-six output but
the output had not been integrated and nontermination there was not an
infinite-dimension certificate.

## Exact enumeration

Over `GF(2)`, enumerate every blockwise subspace `V` in degree two and `W` in
degree three containing the forced products.  Remove the already closed
monomial and radical-cube-zero cases and divide by graded linear changes among
parallel arrows.  This leaves 678 `C2L` and 99 `K2R` representatives, 777 in
total.  The reduction is exhaustive but need not identify every isomorphism
induced by a non-graded change of generators.

## Certificates

For each Cartan matrix `C`, claim 42 gives the necessary integer system

```text
C^T chi = C 1
```

when `id(_A A)` is finite; the mirror system is necessary for `id(A_A)` to be
finite.  The P-76 arithmetic pass certifies both dimensions infinite on 249
representatives and exactly one side infinite on 146.  The remaining 382 are
arithmetically unobstructed.  The componentwise-nonpositive Euler obstruction
adds no cases in this stratum.

The previous bound-six output proves that seven arithmetically unobstructed
representatives are Gorenstein: two with dimensions `0/0` and five with
`1/1`.

On all 146 one-sided targets, P-76 then resolves only the unobstructed dual
regular module through degree 12 (dimension cap 400).  None terminates.  P-77
rebuilds the twenty cases having repeated syzygy dimension vectors, asserts
the stored dimension and Cartan matrix, replays the walk, and applies QPA's
actual module-isomorphism test.  Eight are genuine nonzero repeats: periods
`1,1,2,2,2,2,4,4`.  Their open projective dimension is infinite, so together
with the opposite Cartan certificate both self-injective dimensions are
infinite.

P-78 and P-79 apply the C11 simple-injective and C10 radical-layer
finitistic-dimension prunes in the orientation needed to contradict the
opposite Cartan-infinite side.  Both test all remaining 138 targets at bound 6
and cap 120 and close zero cases.

## Verdict

Exactly 264 of the 777 retained representatives are now certified to satisfy
GSC: 249 both-infinite by Cartan arithmetic, seven both-finite by terminating
minimal resolutions, and eight both-infinite by Cartan plus an actual syzygy
repeat.  The other 513 remain unresolved.  No counterexample was found.

The detailed computational manifest and regeneration commands are in
[`p76-p79-cubic-degree-three-gf2.md`](../../../results/gorenstein-symmetry-proof/p76-p79-cubic-degree-three-gf2.md).

## Canonical implications

- The free degree-three `GF(2)` layer on `C2L` and `K2R` is no longer an
  unsearched frontier; it is an exact 264-decided/513-unresolved partition.
- The one-sided Cartan targets are highly resistant to the current cheap
  filters: 130 of 146 dual-regular walks grow past dimension 400, and C10/C11
  close none of the nonperiodic survivors.
- Future work should not rerun the 777 cases.  It should attack the 513
  residual cases, move to `K22` or another finite field, or supply a new
  theoretical obstruction to growing finite-field resolutions.

# Three-leak exclusion at (3,3) meshes under the local-top law

Date: 2026-09-02T10:38:33+09:00

Agent: Claude (Fable 5.1)

## Scope and status

Continues the previous note (Claim 107).  Lemmas 1--2 and Theorem 3
are `proved/agent` under their stated hypotheses; the two hypotheses
are exact laws in scope (`verified-computationally`, 481 algebras).
Residue `(A)` (three leaks at one `(3,3)` mesh) is thereby reduced to
one local inequality on the start term.  Cover-free throughout.

Notation as before: column `(a_i: A -> B_i)` with simple cokernel
`S_{x_i}`, `R_i = rad P_{x_i}`, `T_i` the set of arrow targets of
`x_i` (`|T_i| = n_i`, multiplicity free by Claim 98), `psi_i: R_i -> A`
the map describing the extension `B_i`, `V_i` the image of
`top R_i` in `top A`.  A column is *thin* when its occurrence chain is
two-middle up to `P_{x_i}` with no rung isomorphic to a simple in
`T_i`; then `top R_i -> top A` is injective (Claim 107), so
`V_i ~ T_i` and `|V_i| = n_i`.

## Lemma 1 (surjectivity of psi)

*For a thin column, `psi_i` is surjective if and only if
`|top A| = n_i`.*

Proof.  `psi_i` is surjective iff `psi_i(R_i) + rad A = A` (Nakayama)
iff `V_i = top A` iff `|top A| = |V_i| = n_i`.  QED

Consequently a thin column has one of three shapes: (0) `B_i = P_{x_i}`
(`psi_i` an isomorphism); (II) `psi_i` surjective but not injective,
`B_i = P_{x_i}/K_i` local, `A = R_i/K_i`, `|top A| = n_i`; (I) `psi_i`
not surjective, `B_i = A + w_i A` not local, `|top A| > n_i`.

## Lemma 2 (type (II) kernels are simple)

*Let a column be of type (II) with chain length one (the mesh at
`B_i` is `0 -> R_i -> A (+) P_{x_i} -> B_i -> 0`) and assume `S_{x_i}` is
not a composition factor of `R_i`.  Then `K_i = ker psi_i` is simple.*

Proof.  Let `0 != K' < K_i` be a proper submodule.  The quotient
`R_i -> R_i/K'` is not a split mono, so it factors through the left
almost split map `(psi_i, incl): R_i -> A (+) P_{x_i}`:
`quot_{K'} = g psi_i + g' incl` with `g': P_{x_i} -> R_i/K'` zero because
`e_{x_i}(R_i/K') = 0`.  Hence `quot_{K'}` factors through `quot_{K_i}`, so
`K_i` is contained in `K'`, a contradiction.  QED

## Theorem 3 (three-leak exclusion under the local-top law)

*Let a `(3,3)` mesh have three columns with simple unanchored
cokernels `S_{x_1}, S_{x_2}, S_{x_3}` (pairwise distinct), all thin, and
assume the local-top law*

```text
|top A| <= n_i + 1     for i = 1, 2, 3.                        (H-local)
```

*Then `Lambda` is representation-infinite.  Hence, for a
representation-finite algebra, a `(3,3)` mesh carries at most two
such columns.*

Proof.  Write `C = top A` as a multiset.  Each `V_i` is a
multiplicity-free sub-multiset of `C` of size `n_i >= 2` (Claim 106
Theorem 1 gives `n_i >= 2` from `alpha(S_{x_i}) >= 2`), and (H-local)
says `|C| - n_i <= 1`.

Case A: `|C| = n_i` for some `i`.  Then `C = V_i` is multiplicity
free and, for `j != i`, `V_j` is a subset of `V_i` of size at least
two.  So the distinct vertices `x_i, x_j` have arrows to two common
distinct targets `c, d`, and the separated quiver of `Lambda` contains
the four-cycle `x_i - c' - x_j - d' - x_i`.

Case B: `|C| = n_i + 1` for all `i`.  Then `n_1 = n_2 = n_3 =: n` and
`C = V_i + {q_i}` for a simple `q_i`.  For `i != j`, if `q_i = q_j` then
`V_i = V_j` and Case A's argument applies.  Otherwise the multiset
identity `V_i + {q_i} = V_j + {q_j}` forces `q_j` into `V_i` and `q_i`
into `V_j`, with `V_i - {q_j} = V_j - {q_i} = C - {q_i, q_j}` of size
`n - 1`.  If `n >= 3`, `x_i, x_j` share two targets and the four-cycle
appears.  If `n = 2`, then `C = {q_1, q_2, q_3}` and `V_i = C - {q_i}`,
so `x_1 -> q_2, q_3`, `x_2 -> q_1, q_3`, `x_3 -> q_1, q_2`, and the
separated quiver contains the hexagon
`x_1 - q_2' - x_3 - q_1' - x_2 - q_3' - x_1`.

In every case the separated quiver contains a cycle, so it is not a
disjoint union of Dynkin diagrams, `Lambda/rad^2 Lambda` is
representation-infinite, and so is `Lambda`.  QED

Remarks.  (1) Case A contains Claim 107's Theorem 5 (a radeq column
has `|C| = n_i`) and the type (II) columns of Lemma 1.  (2) The
argument never needs the middles to be nonprojective, nor
`x_j` absent from `top A`: the separated quiver keeps sources and
sinks apart.  (3) Without (H-local), three leaks would need every
column to be of type (I) with some `|top B_i| >= 3`.

## What the hypotheses look like in scope

At every `(3,3)` column with simple cokernel over the 481 audit and
seven-point algebras (`verify_three_mesh_middle_outdegree.py`,
`verify_occurrence_chain_transfer.py`):

```text
law                                                 count
|top A| <= 2                                        all (436 columns)
n_x <= 2                                            all
|top A| <= n_x + 1                                  all      (H-local)
thin chain whenever n_x >= 2                        118/118  (H-thin)
nonprojective middle => n_x = 1                     76/76    (Lemma Y')
```

(H-local) is equivalent, for a thin column, to `|top B_i| <= 2`: the
middle of a `(3,3)` mesh over a simple cokernel has at most two
tops.  Type (II) columns (`|A| = |R_i| - 1`, Lemma 2) occur nine times,
all with `n_x = 1`.

## Consequence for residue (A)

Residue `(A)` is now the conjunction of two local statements about a
single `(3,3)` column with unanchored simple cokernel: the chain is
thin, and `|top A| <= n_x + 1`.  Both are sharper and more local than
Lemma Y', and Theorem 3 turns them into the full exclusion.  The
exact laws `|top A| <= 2` and `n_x <= 2` at `(3,3)` columns suggest a
common mechanism bounding the top of `tau X` at a `(3,3)` mesh by
two, which would prove (H-local) outright.

## Canonical implications

- Record Lemmas 1--2 and Theorem 3 as Claim 108.
- Residue `(A)` = (H-thin) + (H-local) at unanchored `(3,3)` columns.

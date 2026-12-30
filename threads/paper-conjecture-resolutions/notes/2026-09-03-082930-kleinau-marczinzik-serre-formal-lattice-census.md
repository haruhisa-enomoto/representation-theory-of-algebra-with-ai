# Kleinau--Marczinzik Serre-formal conjecture: exact census through 15-element lattices

Date: 2026-09-03T08:29:30+09:00
Agent: Claude (Fable 5.1)
Thread: paper-conjecture-resolutions
Status of the target: open; verified-computationally for every lattice with at
most 15 elements (extending the source's 12-element verification)

## Target

Markus Kleinau, *Cambrian lattices are fractionally Calabi--Yau via 2-cluster
combinatorics*, arXiv:2603.23354v1, appendix by René Marczinzik, TeX lines
1710--1713:

> Let `A=kL` be the incidence algebra of a lattice `L`. Then `A` is
> combinatorially Serre formal if and only if `A` is periodic Serre formal.

Definitions used (source lines 1149--1150 and 1698--1702).  `A` has finite
global dimension.  `S` is the derived Nakayama functor on `D^b(mod A)`.

- *Periodic Serre formal*: there are `n>0` and `k` with `S^n I ~= I[k]` for
  every indecomposable injective `I`.
- Cartan matrix `omega_{i,j}=dim e_j A e_i`, Coxeter matrix
  `C=-omega^T omega^{-1}`, so `C[P_i]=-[I_i]`.  The source's Proposition
  (`Coxeterpropo`) gives `C[M]=(-1)^{d+1}[tau_d M]` for a perfect module `M`
  of projective dimension `d`, where `tau_d M = D Ext^d(M,A)`; in other words
  `C` is minus the derived Nakayama functor on `K_0`.
- *Combinatorially Serre formal*: for each indecomposable injective `I_i`
  there is a minimal `n_i>=0` with `C^{n_i}[I_i]=+-[P_{pi(i)}]` such that
  `C^k[I_i]` is weakly positive or weakly negative for `0<=k<=n_i`, and `pi`
  is a bijection.  The source writes `C^{n_i}[I_i]=[P_{pi(i)}]` without the
  sign, but that literal reading is contradicted by its own Corollary
  (periodic implies combinatorial) already for the divisor lattice `2x2`,
  whose orbit of `[I_top]` passes through `-[P_bottom]`; the signed reading is
  the one consistent with `C=-[S]`.

Periodic implies combinatorial (source Corollary after `Coxeterpropo`).  The
open content is the converse.  The source verified the conjecture for all
lattices with at most 12 elements.

## Method

1. **Enumeration.**  A lattice with `n` elements is a meet-semilattice with
   bottom on `n-1` elements plus a top.  A meet-semilattice on `m` elements is
   obtained from one on `m-1` elements by adjoining a maximal element `x`
   whose strict down-set `D` is an order ideal such that `D cap downset(y)`
   has a maximum for every `y` (so that `x wedge y` exists); equivalently `D`
   is an order ideal closed under joins of pairs that have an upper bound.
   Isomorphism classes are separated by a canonical form
   (colour refinement plus individualisation with an antichain-twin
   shortcut).  Counts agree exactly with OEIS A006966 for `n<=15`:
   1, 1, 1, 2, 5, 15, 53, 222, 1078, 5994, 37622, 262776, 2018305,
   16873364, 152233518.  The 15-element stratum was scanned without
   deduplication (491,602,503 raw children of the 16,873,364 deduplicated
   14-element parents), deduplicating only the hits.
2. **Coxeter filter.**  Exact integer iteration of `C` on `[I_i]` (rows of
   the zeta matrix) with the signed projective-hit test, orbit-cycle
   detection, and the bijection test.
3. **QPA verification of every hit.**  `experiments/.../periodic_sf.py` builds
   the incidence algebra (arrow `b -> a` for each cover `a<b`, commutativity
   relations) through the Python binding of the Rust QPA port
   (`qpa`, port commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`), right
   modules, and follows each injective `I -> tau_d I -> ...` where at every
   step it checks perfection (`Hom(M,A)=0` for `d>0` and
   `Ext^i(M,A)=Ext^1(Omega^{i-1}M,A)=0` for `0<i<d`, `Ext^d(M,A)!=0`) and
   computes `tau_d M = DTr(Omega^{d-1} M)`, until a projective is reached.
   It records the step count, the projective reached, and the total shift
   `sum d`, and finally checks that the slopes `shift/steps` agree on all
   cycles of the permutation, which is exactly the existence of one common
   pair `(n,k)`.  Step counts and permutations are compared with the
   combinatorial `n_i` and `pi`.
4. **Validation of the checker.**  On Marczinzik's 9-element example the
   checker reproduces every orbit listed in the source (including the
   non-interval module `N` with dimension vector `[0,0,0,1,1,0,1,0,0]` and
   the Serre permutation `(1 9)(5 7)`), and the Coxeter filter reproduces the
   same permutation.  Python and Rust implementations of the enumeration and
   filter produce identical hit lists through 12 elements; the Rust raw and
   deduplicated modes agree at 13 elements.

## Results

| elements | lattices | combinatorially Serre formal | periodic Serre formal (QPA) |
|---|---|---|---|
| 2 | 1 | 1 | 1 |
| 3 | 1 | 1 | 1 |
| 4 | 2 | 2 | 2 |
| 5 | 5 | 2 | 2 |
| 6 | 15 | 3 | 3 |
| 7 | 53 | 2 | 2 |
| 8 | 222 | 4 | 4 |
| 9 | 1,078 | 5 | 5 |
| 10 | 5,994 | 4 | 4 |
| 11 | 37,622 | 2 | 2 |
| 12 | 262,776 | 6 | 6 |
| 13 | 2,018,305 | 2 | 2 |
| 14 | 16,873,364 | 7 | 7 |
| 15 | 152,233,518 | 7 | 7 |

All 48 hits were verified over `GF(2)`, `GF(3)`, `GF(5)`, `GF(7)`, and
`GF(101)`, with the QPA step counts and Serre permutations equal to the
combinatorial ones in every case.  Hence the conjecture holds for every
lattice with at most 15 elements over these fields, and no counterexample
exists with at most 15 elements over them.

Structure of the hits.  Through 14 elements every hit is a product of
Cambrian lattices (chains, products of chains, the rank-two Cambrian
lattices `I_2(m)` on `m+2` elements, `I_2(m) x 2`, and the three `A_3`
Cambrian lattices on 14 elements) or Marczinzik's sporadic non-semidistributive
9-element lattice and its dual.  At 15 elements the hits are the chain,
`3x5`, `I_2(13)`, `I_2(3) x 3`, a new sporadic non-semidistributive dual pair
(10 join-irreducibles and 9 meet-irreducibles, global dimension 2), and a new
sporadic semidistributive lattice with 8 join- and 8 meet-irreducibles that
is not a product.  So sporadic combinatorially Serre-formal lattices keep
appearing and all of them are periodic Serre formal; Coxeter periodicity alone
is far weaker (for example 29 of the 1,078 lattices with 9 elements have a
Coxeter matrix of finite order, only 5 of which are combinatorially Serre
formal).

The `2x2` and `2x2x2` examples also show that the *unsigned* literal reading
of the combinatorial definition would be refuted by divisor lattices, which
are periodic Serre formal by the source's Proposition on distributive
lattices; this is why the signed reading is used.

Generalisations of the sporadic 9-element lattice (two rank-two polygons
sharing an atom with chains of lengths `a,b` above the two joins and up to
two extra atoms) are combinatorially Serre formal only for `a=b=2` without
extra atoms, i.e. only the original example.

## Code and data

- `experiments/paper-conjecture-resolutions/serre-formal-lattices/lattice_sf.py`:
  Python enumerator, canonical form, and Coxeter filter (`scan n`, `count n`).
- `experiments/paper-conjecture-resolutions/serre-formal-lattices/lattice_sf_rs/`:
  Rust port with rayon (`scan`, `scanraw`, `genlevel`, `scanfile` modes);
  `scanraw 14 15` closed the 15-element stratum in 914 s on 20 cores.
- `experiments/paper-conjecture-resolutions/serre-formal-lattices/periodic_sf.py`
  and `verify_hits.py`: QPA orbit checker and driver.
- `experiments/paper-conjecture-resolutions/serre-formal-lattices/families.py`,
  `describe.py`, `examples.py`: the structured family probe, hit descriptions,
  and the worked examples.
- `data/paper-conjecture-resolutions/serre-formal-lattice-hits-le15.txt`:
  all 48 hits with their combinatorial step counts and permutations.

## Canonical implications

- The conjecture is `verified-computationally` for all lattices with at most
  15 elements over `GF(2)`, `GF(3)`, `GF(5)`, `GF(7)`, `GF(101)`; the exact
  scope is the table above.  It remains `open` in general.
- No certified refutation and no proof; this is not a campaign return.

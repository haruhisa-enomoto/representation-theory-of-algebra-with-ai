# Linear Nakayama enumeration: recursive reduction and corrected census

Date: 2026-08-12T18:32:15+09:00
Agent: Codex (GPT-5)

## Paper question and literature status

Klász and Marczinzik ask:

> Give an explicit enumeration of Auslander regular linear Nakayama algebras
> with `n` simple modules.

The exact source is arXiv:2508.19079v1, `source/main.tex`, lines 1392--1395.
Klász--Kleinau--Marczinzik still describe the enumeration as unknown in
arXiv:2604.02146v1, `source/mainnew.tex`, lines 346--352 and 1528.  A focused
literature check through 2026-08-12 found no later solution.  In particular,
arXiv:2608.03856v1 proves the Auslander--Reiten-map characterization but does
not enumerate the algebras.

## Exact combinatorial reduction

Let `c=(c_1,...,c_n)` be a connected linear Kupisch series, set
`f(i)=i+c_i`, and let

```text
g(j)=max({0} union {i<j : f(i)<=j}).
```

The sequence `g(1),...,g(n)` is nondecreasing, with `g(1)=g(2)=0` and
`g(j)<=j-2`.  Regard it as the breadth-first parent map of a rooted ordered
tree on vertices `0,...,n`.  Put `q_i=#{j:g(j)=i}`.

The following reduction is `proved/agent`.

1. A simple `S_i`, `i<n`, has projective dimension one exactly when `q_i=0`.
2. For such a leaf `i`, write `p=g(i)`.  The `2`-Gorenstein criterion of
   Shen (arXiv:2607.17497v1, TeX lines 964--1008) becomes:

   ```text
   i is the last child of p,
   or every vertex p+1,...,i is a leaf.
   ```

   Indeed, `I(i)=[p+1,i]`, and the interval projective-dimension formula says
   `pdim I(i)<=1` exactly when either `f(p+1)=i+1` or
   `f(p+1)=f(i+1)`.  These are precisely the two displayed tree alternatives.
3. Delete every leaf of the tree and retain the induced breadth-first parent
   map.  Apart from an initial simple direct factor, this is the parent map of
   the syzygy-filtered algebra `epsilon(A)`: the base-module tops are `1` and
   the values `f(i)` for which `q_i>0`, and their projective filtration lengths
   are the queue lengths in the pruned tree.
4. Since a linear Nakayama algebra has finite global dimension, Shen's
   recursive Auslander--Gorenstein theorem (same source, TeX lines 1189--1305)
   gives the exact characterization:

   ```text
   A is Auslander regular iff the displayed leaf condition holds
   at every stage of iterated leaf pruning, component by component.
   ```

This is a structural decision procedure, but not yet a closed numerical
enumeration.

## Exact census and the false OEIS lead

The first ten totals

```text
1, 1, 2, 4, 9, 21, 50, 121, 297, 736
```

coincide with a shift of OEIS `A092423`, suggesting its `A092422` Fibonacci-
polynomial recurrence.  The larger exact census refutes that guess.  The true
rank `1,...,14` totals are

```text
1, 1, 2, 4, 9, 21, 50, 121, 297, 736, 1836, 4605, 11603, 29344.
```

At rank eleven the exact count is `1836`, not `1837`.  The proposed refinement
by global dimension already disagrees at rank seven.  The primary inverse
Auslander--Reiten test and the recursive pruning test agree on all `1033412`
connected Kupisch series through rank fourteen; the Coxeter leading-position
test independently agrees through rank eleven.  See
`results/paper-conjecture-resolutions/linear-nakayama-auslander-regular-enumeration.md`.

## Present obstruction

The open step is now precise: enumerate the recursively leaf-admissible
breadth-first trees.  The syzygy-filtered reduction is exact, but the number of
admissible leaf expansions depends on more than rank, number of components, or
global dimension of the pruned tree.  Consequently those coarse statistics do
not close a scalar recurrence.  Any next proof route needs either a richer
finite state for leaf expansion or a new bijection; the OEIS convolution must
not be reused.

## Canonical implications

- The paper question remains open in this repository and in the checked
  literature.
- The exact recursive tree characterization is the current theory boundary.
- The complete finite census is closed through rank fourteen.
- OEIS `A092422`/`A092423` is excluded as the unrestricted answer.

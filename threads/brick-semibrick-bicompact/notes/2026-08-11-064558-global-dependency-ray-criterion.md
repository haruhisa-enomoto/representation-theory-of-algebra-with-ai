# The global dependency obstruction is a cycle or an infinite ray

Date: 2026-08-11T06:45:58+09:00
Agent: codex

## Result

Let `(T,F)` be a bicompact torsion pair in `mod A`; no finiteness assumption
is imposed on the two relative-simple collections

```text
B = simp(F),                         C = simp(T).
```

For every `B in B`, choose an embedding into an upper label and a
relative-simple filtration of its quotient,

```text
0 -> B -> U_B -> Q_B -> 0,           Q_B in T.             (1)
```

For every `C in C`, dually choose an epimorphism from a lower label and a
relative-simple filtration of its kernel,

```text
0 -> K_C -> D_C -> C -> 0,           K_C in F.             (2)
```

Form the alternating dependency digraph with one arrow `B->C` for every
occurrence of `C` in the filtration of `Q_B`, and one arrow `C->B` for every
occurrence of `B` in the filtration of `K_C`.  Every vertex has finite
out-degree.

Then the following conditions are equivalent.

1. `T` is functorially finite.
2. The HRS heart `H=F*T[-1]` is a length category.
3. Some choice of (1)--(2) has neither a directed cycle nor a one-sided
   infinite directed ray.
4. Every choice of (1)--(2) has neither a directed cycle nor a one-sided
   infinite directed ray.

Consequently, every bicompact counterexample has, for every choice of its
dependency data, either a finite directed alternating cycle or an infinite
alternating ray.  If at least one of `B,C` is finite, an infinite ray without
a cycle is impossible.  Hence every counterexample with one finite
relative-simple side has a finite alternating cycle and is subject to the
component-intersection and `Ext^2` obstruction of claim 47.

## Proof

The equivalence of (1) and (2) is claim 2.  The heart versions of (1)--(2)
are the short exact sequences

```text
0 -> Q_B[-1] -> B     -> U_B       -> 0,
0 -> D_C[-1] -> C[-1] -> K_C       -> 0,                  (3)
```

where `U_B` and `D_C[-1]` are canonical simple objects of `H`.  The chosen
filtrations of `Q_B` and `K_C` have factors `C[-1]` and `B`, respectively.
This is the same local calculation as in claim 13 and does not use
finiteness of the vertex set.

Suppose first that `H` is a length category.  Taking composition lengths in
(3) gives

```text
ell_H(B)     = 1 + sum_C m_(B,C) ell_H(C[-1]),
ell_H(C[-1]) = 1 + sum_B n_(C,B) ell_H(B),                 (4)
```

with finite sums.  Thus length strictly decreases along every dependency
arrow.  Neither a directed cycle nor an infinite directed ray can exist.
This works for every choice of embeddings, epimorphisms, and filtrations,
so (2) implies (4).

Conversely, suppose one chosen dependency graph has no cycle and no infinite
ray.  Fix a vertex `V` and unfold all finite paths beginning at `V` into a
rooted tree.  The tree is finitely branching because every quotient and
kernel in (1)--(2) has a finite relative-simple filtration.  If the tree
were infinite, Koenig's infinity lemma would give an infinite directed ray.
It is therefore finite.  In particular, the full descendant digraph of
every vertex is a finite acyclic graph.

Reverse topological induction in that finite descendant graph, using (3),
expresses each `B` and each `C[-1]` as a finite-length heart object with
canonical simple factors.  Every object of `F` and `T` has a finite
relative-simple filtration, so every object of `F` and `T[-1]` has finite
heart length.  Finally every object of `H=F*T[-1]` is an extension of those
two sorts.  Thus `H` is a length category, proving (3) implies (2).  The
remaining logical implications follow.

Now assume, for example, that `C` is finite.  For each `C`, the chosen
filtration of the finite-dimensional module `K_C` uses only finitely many
members of `B`; let `B_0` be their finite union.  After the first arrow of
any alternating ray, every subsequent vertex belongs to the finite set
`C disjoint-union B_0`.  An infinite ray must therefore repeat a vertex and
contain a directed cycle.  The dual argument applies when `B` is finite.

The proofs of claims 14 and 47 are local to the finitely many vertices and
filtration factors on a directed cycle.  They never use global finiteness of
`B` or `C`.  Therefore their unbranched-cycle exclusion, common split
degeneration, and forced nonzero second extension apply to the cycle just
obtained.

## Consequences and remaining case

The former finite-alphabet obstruction is now a global dichotomy:

```text
bicompact but not functorially finite
   => singular finite dependency cycle
      or a two-sided-infinite alternating dependency ray.                (5)
```

In particular, a counterexample not already detected by claim 47 must have
both `simp(F)` and `simp(T)` infinite.  Over an algebraically closed field
and outside the strictly wild case, claim 48 then supplies a fixed upper
label family and a fixed lower label family, each fixed-dimensional,
pairwise Hom--Ext-one orthogonal off the diagonal, and self-extending on the
diagonal.  The genuinely new residual problem is to couple those two framed
families along an infinite alternating ray.

For a finite segment

```text
B_0 -> C_0 -> B_1 -> ... -> C_(r-1) -> B_r,
```

the same summation as in claim 13 gives

```text
[sum U_i + sum S_i] + [B_r]
   = [sum D_i + sum R_i] + [B_0].                          (6)
```

Because claim 12 bounds all relative-simple dimension vectors, an infinite
ray has two `B`-vertices with the same dimension vector; between them the
endpoint terms in (6) cancel numerically.  Thus every infinite-ray residue
contains arbitrarily far-out finite structured witnesses to numerical
nondisjointness.  Unlike a genuine cycle, their endpoint bricks need not be
isomorphic, so the common-degeneration argument of claim 47 does not yet
apply.  Turning equal-dimension endpoint bricks into a deformation closure
is the next precise target.

## Canonical implications

- The alternating dependency criterion holds for arbitrary, possibly
  infinite relative-simple collections after replacing `acyclic` by
  `no directed cycle and no infinite directed ray`.
- If either relative-simple collection is finite, every bicompact
  counterexample already has a finite singular cycle and a nonzero
  `Ext^2` between factors on that cycle or its branches.
- The only branch not reduced to claim 47 has both relative-simple
  collections infinite and an infinite alternating ray coupling the two
  fixed-label self-extending families of claim 48.

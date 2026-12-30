# Unbranched alternating cycles are impossible

Date: 2026-08-10T20:23:48+09:00
Agent: codex

## Result

Assume that the base field is algebraically closed.  Let `(T,F)` be a
bicompact torsion pair in `mod A` whose two relative-simple collections are
finite, and form an alternating dependency graph as in claim 13.  The graph
cannot contain a directed cycle

```text
B_1 -> C_1 -> B_2 -> C_2 -> ... -> B_r -> C_r -> B_1
```

for which the relevant substitutions are unbranched, meaning

```text
U_(B_i)/B_i is isomorphic to C_i,
ker(D_(C_i) -> C_i) is isomorphic to B_(i+1)
```

for every `i` (with cyclic indices).  Consequently, every compulsory cycle
in a bicompact counterexample must have at least one genuine extra
relative-simple factor in one of its label cokernels or kernels.

There are two immediate edge cases.  If every relative `F`-simple is already
an upper label, or every relative `T`-simple is already a lower label, the
dependency graph is acyclic and the torsion pair is functorially finite.
In particular, a counterexample requires at least two relative simples on
each side, with a strict monomorphism between two relative `F`-simples and a
strict epimorphism between two relative `T`-simples.

## Proof by an irreducible extension family

An unbranched cycle supplies short exact sequences

```text
0 -> B_i     -> U_(B_i) -> C_i -> 0,
0 -> B_(i+1) -> D_(C_i) -> C_i -> 0.        (1)
```

Put

```text
B = direct-sum_i B_i,
C = direct-sum_i C_i,
U = direct-sum_i U_(B_i),
D = direct-sum_i D_(C_i).
```

After cyclically reindexing the kernels in the second row of (1), both `U`
and `D` are middle terms of extensions of the same fixed module `C` by the
same fixed module `B`:

```text
0 -> B -> U -> C -> 0,
0 -> B -> D -> C -> 0.                       (2)
```

Fix matrices representing `B` and `C` and fixed splittings of the underlying
vector spaces in (2).  Block-upper-triangular representations with these
two diagonal blocks are parametrized by the vector space of `1`-cocycles
`Z^1_A(C,B)`: the algebra relations are linear in the off-diagonal blocks.
Thus their middle terms form an irreducible subset of the representation
variety of dimension vector `dim B + dim C`.  Every extension of `C` by `B`
has a representative in this subset, so it contains representatives
isomorphic to both `U` and `D`.  The subset, being irreducible, is contained
in one irreducible component.

But `D` belongs to `T` and `U` belongs to `F`.  Asai's component proposition
says that for a bicompact torsion pair over an algebraically closed field no
nonzero irreducible component can meet both `T` and `F`; see
`references/items/arxiv/2604.04505v1/source/bicompact_tors1_arXiv1.tex`,
lines 1093--1121.  This contradiction excludes the unbranched cycle.

For the edge cases, an upper label is a maximal relative `F`-simple, and it
may be embedded in itself with zero cokernel.  Hence if all relative
`F`-simples are upper labels, all arrows from the `F`-side disappear.  The
dependency graph is acyclic, and claim 13 gives functorial finiteness.  The
dual argument handles the `T`-side.  Since a nonempty relative-simple set of
cardinality one consists of its unique maximal member, the numerical lower
bounds follow.

## Extension-pencil interpretation

Already for a one-square cycle, (1) gives two nonisomorphic extensions of
`C` by `B`, one with middle term in `F` and one with middle term in `T`.
They cannot represent proportional nonzero extension classes: scalar changes
at the brick endpoints preserve the isomorphism class of the middle term.
Thus the forbidden square is the smallest possible extension pencil.  The
general cyclic direct sum turns an arbitrary unbranched cycle into the same
two-endpoint situation.

This explains the role of branching in the residual problem.  With unused
factors, the two sides still have the same class and a common split
degeneration, but they need not be extensions with the same two endpoints;
distinct irreducible components can meet at that degeneration.  Relations
and higher-extension obstructions can therefore survive only at a genuinely
branched cycle.

## Canonical implications

- Over an algebraically closed field, the residual alternating cycle of
  claim 13 must be branched; a cyclic chain of single-factor exchanges is
  impossible.
- A bicompact counterexample needs nontrivial relative-simple monobricks on
  both sides, not merely a single relative-simple type.
- The remaining proof target is a branching-to-family theorem: show that an
  unused factor forces either another irreducible extension family crossing
  `(T,F)` or infinitely many relative simples or canonical labels.

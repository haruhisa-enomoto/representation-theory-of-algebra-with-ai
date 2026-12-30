# Treffinger's connected bounded-length torsion-lattice conjecture is false

Date: 2026-08-20 10:11:22 JST

Agent: Codex (GPT-5)

## Source and statement

Hipolito Treffinger, *Scattering diagrams for Artin algebras*,
arXiv:2608.04233v1. The formally labelled Conjecture 3.18 states that the
Hasse quiver of `tors_l A` is connected for every Artin algebra `A` and every
`l in N`; see the versioned TeX source, lines 1142--1144.

The same source's Example 3.20, lines 1153--1181, supplies a counterexample
once its infinite power-set block is interpreted with the standard graph
notion of connectedness.

## Counterexample

Let `A=CQ`, where `Q` is the Kronecker quiver

```text
1 ==>> 2,
```

and take `l=2`. Put `X=P^1(C)`. In the notation of Example 3.20, the vertices
of `tors_2 A` are

```text
(mod A)_2,  {S_2},  {0},  and T_2^P for every P subseteq X.
```

The paper identifies the subposet on the vertices `T_2^P` with the power set
`P(X)` ordered by inclusion. Its diagram and the asserted absence of
intermediate elements show that the rest of the Hasse quiver attaches to this
power-set block only through `T_2^emptyset` at the bottom and `T_2^X` at the
top.

Choose a subset `P subset X` for which both `P` and `X\P` are infinite. For
example, in the affine chart `C subset P^1(C)`, one may take `P=Z`.

## Proof of disconnection

Two vertices in the Hasse graph of a power set are adjacent exactly when their
indexing subsets differ by one element. Consequently, the endpoints of every
finite path in that graph have finite symmetric difference.

Starting at `T_2^P`, a path that leaves the power-set block would first have
to reach one of its two attachment vertices, `T_2^emptyset` or `T_2^X`.
Neither can happen along a finite path: `P triangle emptyset=P` is infinite,
and `P triangle X=X\P` is infinite. Thus `T_2^P` has no path to `{0}`, to
`{S_2}`, or to `(mod A)_2`. The Hasse quiver of `tors_2 A` is disconnected.

This refutes Conjecture 3.18 at its stated scope. More precisely, within the
power-set block the connected component of `T_2^P` consists of the
`T_2^R` with `P triangle R` finite; an infinite coinfinite `P` lies in none of
the components attached to the two outer vertices.

The sentence at source line 1167 claiming that this example is connected
mistakes the order-theoretic fact that every subset lies between the empty and
full subsets for the graph-theoretic existence of a finite edge path.

## Literature and scope audit

The local source catalog contained no copy of arXiv:2608.04233 before the
versioned source was fetched. A targeted current search by arXiv identifier,
paper title, and the connectedness statement found the source paper but no
later exact resolution. The counterexample uses a standard
infinite-representation-type algebra over `C`, with `l=2`; it is neither
semisimple nor an empty or removable boundary case.

## Canonical implications

- Record the formal Conjecture 3.18 as refuted by an agent proof.
- Add arXiv:2608.04233v1, Conjecture 3.18, to the settled-conjecture index.
- Stop the campaign at this exact refutation; Conjecture 3.19 is not addressed.

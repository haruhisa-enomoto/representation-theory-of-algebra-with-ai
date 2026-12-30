# Global torsion JHP with finite-dimensional extension spaces

Date: 2026-10-03T13:37:20+09:00
Agent: /root
Status: unrestricted Ext-finite implication `open`; the partial results below
are `proved/agent`, not independently audited or owner-checked.

## Question and present answer

The owner asks whether adding Ext-finiteness restores brick finiteness for
an abelian length category with finitely many ordinary simple types and
global torsion Jordan–Hölder. The preceding counterexample does not answer
this strengthened question.

Here the principal convention is a skeletally small k-linear length category
C with finite-dimensional Hom spaces and Ext^1_C(X,Y) for all objects X,Y.
Only degree-one extension finiteness is meant; requiring finiteness of all
higher Ext spaces is a potentially stronger question. With finitely many
simple types, degree-one finiteness can be checked on pairs of simples:
induction on composition series and the Hom–Ext exact sequences give
finiteness for arbitrary X,Y.

**The general implication has not been proved or refuted in this investigation,
even with End(S)=k for every simple S.** In particular no affirmative answer
may be inferred just from the failure of the earlier counterexample to be
Ext-finite. “Open” here records our unresolved question, not a certified
claim about its status in the entire literature.

The precise established positive subcase is:

> Suppose End(S)=k for every ordinary simple, there are n simple types,
> every torsion class has JHP, and Ext^1(S,S)=0 for every simple S.
> Then every brick is composition-multiplicity-free and has length at most n.
> There are at most n^2 brick isomorphism classes, and finitely many torsion
> classes.

This subcase does not require a separate Ext-finiteness assumption. Its
proof also confines the unresolved split case to repeated self-extension
blocks, as explained below.

## Why the previous counterexample is excluded

In the [two-simple construction](2026-10-03-131624-global-jhp-finite-rank-brick-infinite-counterexample.md),
the source simple S has infinitely many linearly independent self-extensions.
The loop x_i can act nontrivially in a length-two self-extension while all
other loops act as zero. The resulting classes, one for every i>=2, are
linearly independent in Ext^1(S,S). Thus this example fails even the
degree-one Ext-finiteness assumption.

Finite-length injective hulls are not supplied merely by Ext-finiteness;
they cannot be inserted into the Artin proof without another argument.
The earlier claim using actual finite-length injective hulls therefore does
not settle the present extension.

## Nonloop extension directions under global JHP

Assume throughout this section that End(S)=k for each simple. By the
[categorical characterization](2026-10-03-112726-global-jhp-in-abelian-length-categories.md),
every brick is uniserial with its simple socle occurring once. Also, any two
bricks with the same socle are comparable by monomorphisms. Consequently
two such bricks of equal length are isomorphic.

Put a directed edge A -> B when A and B are distinct simple types and
Ext^1(A,B) is nonzero. We claim that every vertex has at most one outgoing
and at most one incoming edge, and each nonzero such extension space has
dimension one.

For the dimension assertion, every nonsplit extension of A by B, A!=B,
has simple socle B occurring once, hence is a brick. Two linearly
independent extension classes give nonisomorphic middle terms: any
isomorphism preserves the unique simple subobject B and induces scalar
automorphisms of B and A, so their classes must be proportional. Equal
length and equal socle prohibit two such middle terms.

For outgoing edges A -> B and A -> D with B!=D, choose nonzero classes
alpha in Ext^1(A,B), beta in Ext^1(A,D), and form their direct-sum extension

```text
0 -> B ⊕ D -> X -> A -> 0.
```

Its socle is exactly B⊕D. Indeed any simple subobject outside B⊕D would
map isomorphically to A and split the extension. Every endomorphism of X
therefore induces scalars b,d on its socle summands and a on its top.
Compatibility with the two nonzero extension classes forces b=a=d.
An endomorphism inducing zero on both ends factors through a map
A -> B⊕D, which is zero. Thus End(X)=k. This brick has nonsimple socle,
a contradiction.

For incoming edges A -> B and D -> B with A!=D, take the extension

```text
0 -> B -> Y -> A ⊕ D -> 0
```

with both components nonzero. Its socle is B: a different simple subobject
would split one of the two component extensions. The same scalar
compatibility argument, now using Hom(A⊕D,B)=0, proves End(Y)=k. Its
semisimple quotient A⊕D is not uniserial, so Y is not uniserial, again a
contradiction.

The nonloop extension graph is therefore a disjoint union of directed
paths, directed cycles, and isolated vertices.

## Composition words and the positive subcase

Let B be a brick. Its unique composition series gives a word of simple
types read from top to socle. Each adjacent pair of distinct types gives
an edge of the nonloop extension graph: the corresponding length-two
subquotient is uniserial and hence a nonsplit extension. Adjacent equal
types instead give a nonzero self-extension.

Collapse each consecutive block of equal types to one vertex. The resulting
word follows the directed graph just described. It cannot repeat a vertex.
If it did, it would complete a directed cycle. There is no exit from that
cycle, so its final vertex—the socle type—would already have occurred
earlier. This contradicts the socle-once condition.

Thus even when self-extensions are allowed, each simple type occurs in
at most one consecutive block of a brick's composition word. The final
block has length one. Possible unbounded lengths are confined to the
other blocks; the argument does not bound their lengths by the dimensions
of the self-extension spaces.

If Ext^1(S,S)=0 for every simple S, all blocks have length one. Therefore
every brick is composition-multiplicity-free and has length at most n.
There is at most one brick of each length with a fixed socle, by the
comparison property above, giving at most n^2 bricks.

For completeness, every torsion class is determined by its bricks. Any
nonzero nonbrick X in a torsion class has a nonzero noninvertible
endomorphism f. Both im(f) and coker(f) are shorter quotients in the same
torsion class, and

```text
0 -> im(f) -> X -> coker(f) -> 0
```

reduces a brick filtration to shorter lengths. Induction proves the claim.
Finitely many bricks therefore imply finitely many torsion classes.

## Canonical implications

Keep the finite-rank counterexample at its stated, non-Ext-finite scope.
Record the Ext-finite strengthening as unresolved, with the scalar-simple
no-self-extension case proved above. This partial case belongs in the
evidence note rather than a new strongest-claim catalog entry. No manuscript
edit, algebra computation, or data output was performed.

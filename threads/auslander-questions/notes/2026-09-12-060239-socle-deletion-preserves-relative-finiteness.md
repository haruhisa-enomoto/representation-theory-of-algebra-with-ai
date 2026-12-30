# Socle deletion preserves relative finiteness

Date: 2026-09-12T06:02:39+09:00
Agent: /root
Status: proved/agent

Let k be any field. All modules below are finite-dimensional right
modules. Write AUS(A) for both assertions of AUS-036 for every full
additive summand-closed extension-closed functorially finite
subcategory of mod A.

## The transfer

**Theorem.** Let A be basic and P=eA an indecomposable
projective-injective right A-module. Then I=soc P is a two-sided
ideal. Put B=A/I. If AUS(B) holds, then AUS(A) holds.

More precisely, let C satisfy the hypotheses over A, and let C'
be the additive closure of the indecomposables of C other than P.
Then C' is a functorially finite extension-closed subcategory of
mod B. Inflation identifies its objects and morphisms with those
of C having no summand isomorphic to P. Under this identification,

```text
ind P_A(C) \ {P} ⊆ ind P_B(C'),
ind I_A(C) \ {P} ⊆ ind I_B(C').
```

Here P_A and I_A mean relative projectives and injectives defined
using ambient Ext¹_A, and similarly for B. If P is absent from C,
the set differences make no change. In particular each original
relative count is at most the corresponding count over B plus one.

The theorem also applies directly to a functorially finite rigid
subcategory R: deleting P gives a functorially finite rigid
subcategory over B, and an infinite family remains infinite.

### The ideal and the module identification

An indecomposable injective over an Artin algebra has simple
essential socle. Decompose the basic regular module as a sum of
pairwise nonisomorphic indecomposable projectives, one of them P.
For any homomorphism f:P→Q to a different summand Q, f kills soc P.
Otherwise ker f misses the essential socle, so f is monic.
Injectivity of P splits this monomorphism, contradicting Q≄P.
An endomorphism of P preserves soc P. Consequently every map
P→A sends soc P into this same summand soc P of A. In particular
left multiplication by any a∈A preserves I. Thus I is two-sided.

Suppose a module X is not annihilated by I. Choose x∈X and i∈I
with xi≠0. The homomorphism

```text
eA → X,   ea ↦ xea
```

is nonzero on soc P, since ei=i. Essentiality makes it monic,
and injectivity of P makes it split. Hence P is a summand of X.
Conversely, PI contains eI=I≠0. Thus X is annihilated by I if
and only if it has no summand isomorphic to P.

It follows that inflation identifies mod B with exactly the
full subcategory of mod A obtained by deleting P. No assertion
that this subcategory is extension-closed in mod A is needed.

### Approximations

If P∈C, apply the
[finite-deletion lemma](2026-09-12-023211-exact-dimension-four-and-the-pd-two-domdim-two-reduction.md#deleting-finitely-many-indecomposables-preserves-approximations)
to C and P. If P∉C, nothing has been deleted. In either case C'
is functorially finite in mod A.

For a B-module M, a right or left C'-approximation computed in
mod A is a morphism between B-modules. Since inflation is full,
its factorization property is precisely the corresponding
approximation property over B. Thus C' is functorially finite
in mod B. This argument does not require rigidity or extension
closure for the approximation statement.

### Extensions and relative objects

Consider a short exact sequence of B-modules whose endpoints
lie in C'. As an A-sequence its middle term lies in C by
extension closure. Being annihilated by I, that middle term has
no P summand, so lies in C'. This proves extension closure over B.

For any B-modules X,Y, inflation induces an injection

```text
Ext¹_B(X,Y) → Ext¹_A(X,Y).
```

Indeed, an A-linear splitting of a B-extension is B-linear;
equivalently the same is true of all morphisms of extensions.
If X∈P_A(C) and X≄P, then X∈C' and
Ext¹_B(X,Y)=0 for every Y∈C'. Hence X∈P_B(C'). The argument
with X in the second variable gives the injective assertion.
Finally P itself, if present, belongs to both relative families
over A. This proves the theorem and both count inequalities. ∎

## Consequences for the full target

Fix the field k. If AUS-036 has a counterexample, choose one for
which the dimension of the ambient algebra is smallest. Morita
equivalence preserves the hypotheses and relative objects, so a
basic representative can be chosen without increasing dimension.
The theorem implies that this smallest basic algebra has no
indecomposable projective-injective modules: deleting the socle
of any such module produces a counterexample over a strictly
smaller algebra. One can also restrict to connected algebras,
since the assertions split across the finitely many blocks.

More generally, successive socle deletions terminate because the
algebra dimension strictly drops. At every step an infinite
relative family remains infinite. This gives a reduction to an
algebra without indecomposable projective-injectives over the
same field; it does not bound the other indecomposables.

For a basic self-injective algebra S, deleting all projective
summands from a rigid functorially finite family gives a rigid
functorially finite family over S/soc S. This can be proved at
once: every nonprojective indecomposable is killed by soc S, and
the finite-deletion and Ext¹-injection arguments apply to all
ordinary projectives together. In particular, if J(S)^4=0,
then J(S/soc S)^3=0, since J(S)^3⊆soc S.

The last conclusion does not settle the symmetric reduction of
AUS-036. The full question already reduces to radical-cube-zero
algebras by Claim 34; the quotient need not be self-injective.
Claim 27's bound for self-injective radical-cube-zero algebras
therefore cannot be applied to it without a further argument.

## Exact boundaries and checked literature

The Ext¹ injection above need not be surjective. For
A=k[t]/(t²), P=A and B=k, the unique simple S is rigid over B,
but the nonsplit A-sequence 0→S→A→S→0 gives
Ext¹_A(S,S)≠0. Thus the proof does not transport rigidity from
B to A, identify the two relative families, or prove the reverse
implication AUS(A)⇒AUS(B).

Karin Erdmann, Thorsten Holm, Osamu Iyama and Jan Schröer,
*Radical embeddings and representation dimension*,
[arXiv:math/0210362v1](https://arxiv.org/abs/math/0210362v1),
local source
`references/items/arxiv/math-0210362v1/source/arxiv-source.tex`,
lines 199–207, Proposition labelled `projinj`, proves

```text
repdim(A/soc P)≤3  ⇒  repdim A≤3.
```

Its proof, lines 650–695, explicitly uses that every
indecomposable A-module other than P is a module over the
quotient. The elementary argument above supplies that fact
under the present right-module convention and arbitrary field.
The source is evidence for the representation-dimension
statement, not a source asserting the AUS transfer.

Consequently this quotient argument combined with the
representation-dimension-three theorem does not enlarge the
class already covered by Claim 40. The useful new conclusion
is the full-target socle-deletion transfer and its restriction
on a smallest counterexample.

## Canonical implications

- Record the transfer and smallest-counterexample restriction at
  proved/agent.
- Preserve the all-field scope and the direction of the Ext¹
  injection; the converse transfer is not proved here.
- AUS-036 and the active full-resolution goal remain unresolved.

# Local brick lengths and Ext neighbourhoods

Date: 2026-09-10T14:40:03+09:00
Agent: /root
Status: proved/agent; Sentieri's general question remains unresolved

## Target and source

Under the existing free-pivot union mandate, this continuation returns to
allocation 16: Francesco Sentieri's final Question in *Wide subcategories
and brick-finiteness for length categories*, arXiv:2607.15991v1. The target
asks whether WD and WCD together imply local brick-finiteness in every
essentially small abelian length category. WD means every torsion class has
a wide generator; WCD is the torsion-free dual. Local brick-finiteness means
that only finitely many isomorphism classes of bricks contain any one fixed
simple as a composition factor. The converse is already proved in the source.
No finite-rank, field, Hom-finiteness, or enough-projectives assumption is
added to the target. This question is distinct from the four separately
allocated brick conjectures. All owner exclusions remain binding.

The exact source file is
`references/items/arxiv/2607.15991v1/source/wide_subcategories_finite_bricks.tex`.
Lines 779–797 prove the finite-rank WD/WCD theorem, lines 799–822 give the
finite-rank bounded-brick-length theorem, and lines 879–903 contain local
brick-finiteness and the question. These passages were reread. The
[earlier chain criterion](2026-09-06-200110-wide-generation-and-infinite-quivers.md)
was also reread and is used below. The source catalog was checked first;
the official arXiv record still lists v1. Both forward-citation providers
completed their matched records with zero citing items. This is limited
status evidence, not a novelty or exhaustive-openness certificate.

## An infinite Ext star forces a monobrick chain

Let S,T_1,T_2,... be pairwise nonisomorphic simple objects with
Ext^1(T_i,S) nonzero. Choose nonzero classes xi_i and an extension

    0 -> S -> E_n -> T_1 direct_sum ... direct_sum T_n -> 0

whose restrictions to the summands are xi_1,...,xi_n. Finite additivity of
Yoneda Ext supplies such an extension. Pulling the extension for n+1 back
along the first n summands identifies it with the extension for n; choose
this identification to obtain a proper monomorphism E_n->E_(n+1).
No infinite object or infinite extension is required.

The socle of E_n is precisely S. Indeed, a simple subobject other than S
would map nontrivially onto one T_i. Its image there is an automorphism,
so it would split the nonzero restriction xi_i. Thus S is the simple
essential socle. In particular Hom(T_i,E_m)=0 for every i,m: for i<=m
this follows from the nonsplit restriction, and otherwise from the
composition factors.

If a morphism E_n->E_m vanishes on S, it factors through the semisimple
quotient of E_n and is therefore zero. Every nonzero such morphism is
nonzero on S, hence injective on S. Essentiality of S then makes the
whole morphism monic. In particular every nonzero endomorphism of E_n
is invertible, since E_n has finite length. Thus the E_n form a monobrick
with a strictly increasing chain. WCD fails by Claim 9. Dually,
Ext^1(S,T_i) nonzero for infinitely many distinct T_i forces an epibrick
chain and failure of WD.

This proof uses division endomorphism rings of simples only; it requires
neither a common field nor finite-dimensional Ext groups.

## Ext graphs and bounded neighbourhoods

Let G have the simple isomorphism classes as vertices. Distinct S,T are
adjacent when either Ext^1(S,T) or Ext^1(T,S) is nonzero. Loops and arrow
multiplicities are deliberately omitted.

**Theorem 1.** If the category is WD and WCD, G is locally finite. For
any simple S and integer d, only finitely many bricks of length at most d
contain S. If infinitely many bricks contain S, their supports escape
every finite-radius ball around S, and there is an infinite simple path
S=S_0,S_1,... in G such that every finite prefix is contained in the
support of a brick containing S.

**Proof.** The Ext-star argument makes both sets of neighbours finite.
The support of any indecomposable object is connected in G. To check this
last standard point, partition a disconnected finite support into two sets.
The Ext^1 groups between objects supported on opposite sets vanish by
induction on their lengths, using the long exact Hom–Ext sequences.
Induction on a composition series then splits the object according to the
two support sets, contradicting indecomposability.

A length-at-most-d brick containing S is consequently supported inside
the radius-(d-1) ball. That ball is finite. Its Serre subcategory inherits
WD and WCD by Claim 9, so Sentieri's finite-rank theorem makes it
brick-finite. This proves the finiteness assertion. The same argument
shows that only finitely many bricks can be supported in any fixed ball,
even without a length bound.

If infinitely many bricks contain S, choose supports escaping arbitrarily
large balls. A shortest path inside each connected support starting at S
and reaching a distant vertex is simple. Form the prefix-closed tree of
all such simple paths contained in brick supports. It is finitely branching,
since G is locally finite, and has arbitrarily large depth. Koenig's lemma
gives the asserted infinite path. This is a statement about supports; it
does not assert that the bricks themselves form a monobrick or epibrick
chain. QED.

## A local first brick Brauer–Thrall theorem

**Theorem 2.** In any essentially small abelian length category, local
brick-finiteness is equivalent to the following condition:

    For every simple S there is an integer b(S) bounding the lengths
    of all bricks having S as a composition factor.

The bounds may depend on S; there is no global boundedness assertion.

**Proof.** Local brick-finiteness gives the bounds immediately. Conversely,
assume the displayed bounds. An infinite increasing monobrick or epibrick
chain contains every composition factor of its first member in all later
members, while its lengths strictly increase. The bound for any such
simple excludes the chain. Claim 9 therefore gives both WD and WCD.
Theorem 1 now says that only finitely many bricks of length at most b(S)
contain S. These are all the bricks containing S. QED.

In particular a global bound on brick lengths implies local brick-finiteness
without a finite-rank assumption. This extends the finite-rank theorem's
conclusion to the appropriate local conclusion in arbitrary rank. It does
not settle Sentieri's question: WD and WCD have not been shown to supply
the local length bounds b(S).

## Canonical implications

Claim 14 records the local length criterion and the necessary support
geometry under WD and WCD. The remaining problem is to turn the unbounded
supports through a fixed simple into one of the forbidden brick chains,
or to construct a category where this fails. An infinite Ext path alone
is insufficient, since relations may kill the corresponding interval
representations. Existing Claims 10–13 handle several such settings but
not all length categories.

The broad goal remains active. Returning to existing allocation 16 creates
no new allocation or resolution: totals remain 45 and 33. Allocation 45's
tensor question and allocation 44's component question remain unresolved.
No mathematical computation or manuscript change was made.

The literature check produced
`data/brick-conjectures/sentieri-local-finiteness/citations.json`, using
`uv run python tools/reference_citations.py 2607.15991 --json`.
Its [manifest](../../../results/brick-conjectures/sentieri-local-finiteness.md)
records the discovery scope.

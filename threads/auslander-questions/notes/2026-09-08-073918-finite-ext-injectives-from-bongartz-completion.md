# Finite Ext-injectives in a self-orthogonal perpendicular

Date: 2026-09-08T07:39:18+09:00
Agent: codex

Status: proved/literature for the answer to AUS-028, by Artin duality
from Enomoto's Bongartz-completion theorem. The explicit approximation
construction below is checked here and explains that corollary. This is
a correction of the historical-status catalog, not a new campaign resolution.

## Source and exact match

Maurice Auslander and Idun Reiten, *Applications of contravariantly finite
subcategories*, Advances in Mathematics 86 (1991), 111–152,
[DOI](https://doi.org/10.1016/0001-8708(91)90037-8), printed p. 145,
PDF p. 35, ask whether a contravariantly finite left perpendicular ^⊥T
of a self-orthogonal module T has finitely many indecomposable
Ext-injectives. They do not assume finite injective dimension of T.
The paragraph was checked against
`references/derived/pages/applications-of-contravariantly-finite-subcategories_p35.png`;
the existing text is
`references/derived/text/auslander-reiten-applications-contravariantly-finite-1991.txt`,
lines 3415–3422.

Haruhisa Enomoto, *Maximal self-orthogonal modules and a new generalization
of tilting modules*, [arXiv:2301.13498v2](https://arxiv.org/abs/2301.13498v2),
works with finite right modules over an arbitrary Artin algebra
(`references/items/arxiv/2301.13498v2/source/arxiv-source.tex`, lines
344–345). The proposition labelled `prop:cover-fact`, lines 467–474,
states that a covariantly finite extension- and summand-closed category
has a finite cover. The theorem labelled `thm:main`, lines 595–623,
says that a self-orthogonal U admits a Bongartz completion precisely
when U⊥ has a finite cover. Lines 576–580 identify the Ext-projectives
of U⊥ with the additive closure of that completion.

For left A-modules put X=^⊥T. Artin duality gives

    D(X) = (DT)⊥ ⊆ mod A

on the right-module side, since
Ext^i_{A^op}(DT,DM) ≅ Ext^i_A(M,T).
Duality takes right X-approximations to left D(X)-approximations and
Ext-injectives to Ext-projectives. Thus the cited theorem answers
AUS-028 affirmatively in its full Artin scope. No finite homological
dimension or field hypothesis is needed.

More precisely, X has a finite Ext-injective cogenerator if and only if
there is W in X such that every object of X embeds in an object of add W.
Here an Ext-injective cogenerator V means that V is Ext-injective in X
and every M in X fits into 0→M→V_M→M'→0 with V_M in add V and M' in X.
The forward implication is immediate; the reverse is the dual of the
finite-cover theorem. When it holds, the Ext-injectives are exactly add V,
V is self-orthogonal, and X=^⊥V.

## Explicit construction from one approximation

All modules in this argument are finite left A-modules. Write
I=D(A_A) for the injective cogenerator and assume only that I has a
right X-approximation. This is weaker than contravariant finiteness of X.
Choose one that is right minimal, f:E→I. Since X contains the
projectives, f is surjective. Put K=ker f.

First, K belongs to X⊥. Here is the usual Wakamatsu argument with the
minimality step explicit. Given an extension 0→K→Z→M→0 with M in X,
push it out along K→E. Its middle term P in 0→E→P→M→0 lies in X,
since X is extension-closed. The induced map P→I factors through f.
If a:P→E is such a factorization and j:E→P is the inclusion, then
faj=f. Right minimality makes aj invertible, so j splits. Therefore
the original extension class maps to zero in Ext¹(M,E). The exact
sequence obtained from Hom(M,−), together with the right approximation
property of f, makes Ext¹(M,K)→Ext¹(M,E) injective. Hence the original
extension splits. This proves Ext¹(X,K)=0. As X is resolving,
dimension shifting gives Ext^i(X,K)=0 for every i>0. The exact sequence
0→K→E→I→0 now gives Ext^i(X,E)=0 for every i>0.

In particular E is Ext-injective in X. Also T lies in X and is
Ext-injective there, by self-orthogonality and the definition of X.
Put V=E⊕T.

Let M be any object of X. Embed M into I^r. The embedding factors
through f^r:E^r→I^r, giving a monomorphism g:M→E^r. Choose a left
add T-approximation h:M→T_M; such an approximation exists because
Hom_A(M,T) is finite over the Artin base. Complete (g,h) to

    0 → M → E^r ⊕ T_M → M' → 0.

Applying Hom_A(−,T), the approximation property of h gives
Ext¹_A(M',T)=0. For i≥2, the long exact sequence and M,E,T_M in X
give Ext^i_A(M',T)=0. Hence M' belongs to X. This proves that V is
an Ext-injective cogenerator.

If M is itself Ext-injective in X, this sequence splits, so M lies
in add V. Conversely, add V consists of Ext-injectives. Therefore

    I(X) = add(E⊕T).

Krull–Schmidt gives finitely many indecomposable Ext-injectives. Since
V lies in X and Ext^{>0}(X,V)=0, it is self-orthogonal. Moreover
X=^⊥V: one inclusion follows from the displayed Ext vanishing, and
the other follows because T is a summand of V.

## Why approximation of the injective cogenerator suffices

For this X, the existence of a right X-approximation of I is equivalent
to the existence of W in X into whose finite sums all objects of X
embed. One implication was proved above by lifting embeddings into I^r.
For the converse, choose finitely many Artin-base generators of
Hom_A(W,I) and let f:W^s→I collect them. Any map M→I, with M in X,
extends across an embedding M→W^r because I is injective. The extended
map W^r→I factors through f, so f is a right X-approximation.

Thus the single-object hypothesis, finite cogeneration under ordinary
embeddings, and existence of a finite Ext-injective cogenerator are
equivalent. The finite-cogeneration formulation is precisely the dual
of Enomoto's cited finite-cover hypothesis. This observation is
not a claim of a new completion theorem.

The stronger contravariant-finiteness hypothesis cannot be recovered
from this conclusion. By duality, homological-implications Claim 72 gives
a self-orthogonal T with X=^⊥T admitting a finite Ext-injective
cogenerator while X is not contravariantly finite. The checked example
is T=A over the commutative six-dimensional algebra
A=k[x,y,z]/(x²,xy,y²,z²). This uses the previously recorded theorem,
not a new computation.

## Literature audit and scope

The versioned TeX and original 1991 source were already locally available.
The arXiv history confirms v2, dated 7 April 2023. A forward-citation
query of the Enomoto paper was run with

    uv run python tools/reference_citations.py arxiv:2301.13498v2 --json > data/homological-implications/direct-self-orthogonality/enomoto-citations.json

Both providers completed their matched records (seven Semantic Scholar
records and one OpenAlex record, merged to seven works). Provider
completion does not establish exhaustive coverage. The separate direct-
proof question about self-orthogonal modules over representation-finite
Iwanaga–Gorenstein algebras was excluded after locating Marczinzik,
*On self-orthogonal modules in Iwanaga–Gorenstein rings*,
[arXiv:2303.10433v1](https://arxiv.org/abs/2303.10433v1), source lines
163–185. That answer is already retained in homological Claim 23.

No numerical computation supports the present result. The rendered
1991 page is a new reusable derivative; the reference metadata catalog
was refreshed. Publication novelty is neither asserted nor required
for this correction: the affirmative answer is already a consequence
of the cited 2023 theorem.

## Canonical implications

Mark AUS-028 resolved affirmatively by literature; record the finite-
cogenerator theorem as Auslander Claim 12 and remove the question from
live candidate lists. AUS-026's rank equality, AUS-035's exhaustion
question, and AUS-036–037's general finiteness and equality questions
are not resolved by this argument. Keep the union at 34 allocations
and 27 campaign resolutions, with 14 positive and 13 negative results.

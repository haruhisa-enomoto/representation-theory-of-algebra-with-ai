# Local extension closure for representation-finite string algebras

Date: 2026-10-02T22:02:33+09:00
Agent: /root
Status: proved/agent. Not independently audited or owner-checked.

## Statement and local operations

Let k be any field and A=kQ/I a finite-dimensional representation-finite
string algebra: I is monomial, each vertex has at most two incoming and
two outgoing arrows, and each arrow has at most one nonzero continuation
and at most one nonzero predecessor. Work with finite-dimensional quiver
representations, and identify strings with their inverses. All
subcategories below are full, additive, isomorphism- and summand-closed.

For a set S of strings, put C(S)=add{M(s):s∈S}. The two local operations
are the usual arrow and overlap extensions, retaining only valid strings
for the original ideal I:

1. **Arrow extension.** Join two strings across one arrow, with the
   orientation giving an exact sequence whose endpoints are their string
   modules. Require the resulting middle string to belong to S whenever
   the two endpoint strings belong to S. Consider both orientations.
2. **Overlap extension.** Choose a common substring, including a trivial
   vertex string, that is a quotient occurrence in a string x and a
   submodule occurrence in a string y. In the standard graph-map notation
   write x=F₁mD₁ and y=F₂mD₂. Require at least one Fᵢ and at least one Dᵢ
   to have positive length. When the crossed words F₁mD₂ and F₂mD₁ are
   valid A-strings, use the canonical exact sequence

       0 → M(x) → M(F₁mD₂) ⊕ M(F₂mD₁) → M(y) → 0.

   Require both middle strings to belong to S. All occurrences and choices
   of inverses must be considered, including x=y. The quotient/submodule
   occurrence conditions mean the canonical projection to, respectively
   inclusion from, the common substring is a module map; they are the
   familiar boundary-arrow tests for graph maps. Along the common substring
   the sequence uses diagonal and difference maps, and off it the evident
   identity maps. Thus these are short exact sequences whenever the
   crossed words are valid, also for nonquadratic monomial relations.

The word order in the overlap display follows the graph-map convention;
its content is to exchange the two complementary ends at the common
substring. A trivial string denotes a simple module, not the zero module.

**Theorem.** C(S) is extension-closed if and only if S is closed under
these two local operations. Consequently, iterating the local rules
computes extension-and-summand closure, and their closed subsets classify
all extension-and-summand-closed subcategories of mod A.

This includes every representation-finite gentle algebra, with no
tree hypothesis and no restriction on the characteristic. For a general
string algebra it is essential to test the crossed words against *all*
the original relations, not just their quadratic part. The theorem does
not assert that the elementary extensions form a basis of Ext for a
general string algebra, or that every individual extension downstairs
is elementary.

Necessity follows from the displayed exact sequences. The remainder proves
sufficiency. It combines finite coverings, a local gentle quotient
construction, and the existing binary detection theorem.

## 1. Gentle forests have at most one extension parameter

Let C=kT/J be a finite-dimensional gentle algebra whose underlying
undirected multigraph is a forest. All its indecomposables are string
modules: a band would require a nontrivial reduced closed walk in T.
Every string is a simple path and its module has dimension at most one
at every vertex.

The intersection of two path supports is empty or connected. On a
nonempty intersection, a module homomorphism is a scalar at each vertex;
commutativity along its edges makes all these scalars equal. Boundary
equations may force the common scalar to vanish. Therefore

    dim_k Hom_C(X,Y) ≤ 1

for every pair of indecomposables. Applying Auslander–Reiten duality and
using that τY is indecomposable or zero gives

    dim_k Ext¹_C(Y,X) ≤ 1.                                      (1)

The gentle extension-basis theorem says that the arrow and overlap
sequences form a basis of this Ext space. It is available over an arbitrary
field in Brüstle–Douville–Mousavand–Thomas–Yıldırım; exact source locators
are below. Thus every nonsplit extension between indecomposables over C
has the middle term of one elementary arrow or overlap extension. Indeed,
all nonzero classes in a one-dimensional Ext space differ by a nonzero
scalar, and scalar pushout is an isomorphism on the submodule endpoint,
so it does not change the isomorphism class of the middle.

## 2. The same local conclusion for string algebras on forests

Let B=kT/K be a string algebra on a finite forest. At a vertex v, the
nonzero length-two paths through v form a partial matching between the
incoming and outgoing arrows. This is exactly the unique-nonzero-
continuation condition for a string algebra. Extend this matching to one
of size min(indeg(v),outdeg(v)). Declare every unmatched composable pair
to be a quadratic zero relation, and let J be the ideal generated by
these relations at all vertices.

Each declared zero pair was already zero in B, so J⊆K. Each incoming or
outgoing arrow has at most one allowed and at most one forbidden partner:
the only sizes to check are at most two by two, and the matching was
extended to maximum size. Consequently C=kT/J is gentle. It is
finite-dimensional because T is a finite forest, and there is a quotient

    C ↠ B.

Inflation is exact and fully faithful. In particular, for B-modules X,Y,

    Ext¹_B(Y,X) → Ext¹_C(Y,X)                                  (2)

is injective: an equivalence or splitting between B-extensions in mod C
is already B-linear. It is k-linear by the ordinary pullback/pushout
description of addition of extension classes.

If X,Y are string modules for B, their words are also C-strings, so they
remain indecomposable after inflation. A nonsplit B-extension therefore
maps to a nonzero class in a C-Ext space of dimension one. By Section 1,
its middle term is C-isomorphic to the middle of an elementary
C-extension. The original middle is annihilated by K/J. Hence that
elementary middle, and each of its string summands, is annihilated by
K/J too.

A C-string module is annihilated by K/J precisely when its word is a
B-string: a forbidden monomial occurring in either direction in the word
acts nontrivially, while absence of all such occurrences makes every
forbidden path act by zero. Thus all crossed or concatenated middle words
are valid B-strings. The elementary sequence itself is B-linear and exact.
We have proved:

**Forest lemma.** Every nonsplit extension between indecomposable string
modules over a string algebra on a finite forest has, up to isomorphism,
the middle term of an admissible arrow or overlap extension for that
string algebra.

The gentle algebra C is auxiliary; its added nonzero paths are not
accepted as valid middle strings unless they survive the original
relations.

## 3. A finite cover without short undirected cycles

Representation finiteness gives a bound L on the length of all A-strings.
Indeed distinct strings modulo inversion give distinct indecomposables.
There are no bands, and every indecomposable is a string module. Set
R=2L+2.

We construct a finite cover of Q whose underlying multigraph has no
nonempty reduced closed walk of length at most R. Assign an independent
free-group generator z_a to every arrow a of Q. There is a finite group G
and elements g_a∈G such that every nonempty freely reduced word of length
at most R in the z_a has nonidentity image under z_a↦g_a.

Here is an elementary construction, avoiding any assumption on k. For
one reduced word w of length m, place its successive letters along the
path of labels 0,1,...,m. For each generator, prescribe the corresponding
partial permutation along positively oriented occurrences, and the
reverse assignment along negatively oriented ones. These prescriptions
are injective and consistent: the only potential conflict at an
intermediate label would be an adjacent cancellation in w. Complete each
partial injection to a permutation of {0,...,m}. The resulting word sends
0 to m, so it is nonidentity. Do this for every reduced word of length
at most R and take the product of the resulting finite permutation
groups. The generator tuples give the required G and g_a.

The covering quiver has vertices (v,g), for v∈Q₀ and g∈G, and arrows

    (a,g): (s(a),g) → (t(a),g g_a).

Lift all monomial relations to obtain B=kQ̃/Ĩ. This is a finite-dimensional
string algebra. Nonzero paths upstairs project to nonzero paths downstairs,
so admissibility follows from that of I. Likewise any string upstairs
projects to a string downstairs: an immediate cancellation in its
projection would, by uniqueness of arrow lifts, already be a cancellation
upstairs. Thus every upstairs string has length at most L. There are no
bands upstairs, since their powers would give arbitrarily long strings.
In particular B is representation-finite.

A reduced walk in Q̃ projects to a freely reduced word in the arrow
generators. If its length is at most R, its group label changes by a
nonidentity element. It cannot close. This proves the required bound,
including exclusion of loops and parallel-edge cycles upstairs.

## 4. All indecomposable-endpoint extensions upstairs are elementary

Let X,Y be string modules over B. Their strings have length at most L
and cannot repeat a vertex. The union V of their vertex supports has
at most 2L+2 vertices. The full induced undirected multigraph on V is
a forest: any cycle in it would be a reduced closed walk of length at
most |V|≤R. This uses the full induced graph, including arrows not used
in either string.

Every middle E in an exact sequence 0→X→E→Y→0 is supported on V, since
dimension vectors add. Modules supported on V are precisely the modules
over the quotient obtained by killing the other vertex idempotents.
That quotient is a string algebra on the induced forest. No information
about such an extension is lost by viewing it there. The forest lemma
therefore applies: E is the middle of an elementary B-extension, up to
isomorphism. All relations on paths in V are the restrictions of the
original monomial relations.

## 5. Lift a closed support, then descend extension closure

Suppose S is closed under the two local operations. Let S̃ consist of
all strings upstairs whose projected words belong to S, and put
C̃=add{M(t):t∈S̃}.

Every elementary arrow or overlap extension between members of S̃
projects, occurrence by occurrence, to an elementary extension between
members of S. The middle words project to the same concatenated or
crossed words, and valid upstairs strings project to valid A-strings.
The quotient/submodule boundary conditions and the two-sidedness
condition are preserved. Hence S̃ is closed under the local operations.

Section 4 now shows that every extension with indecomposable endpoints
in C̃ has its middle in C̃. The thread's binary detection theorem
([claim 4](../CLAIMS.md#4-binary-implications-classify-extension-closed-module-supports))
implies that C̃ is extension-closed. That theorem applies to any Artin
algebra and any additive summand-closed subcategory; it does not assume
the endpoints of a general extension are indecomposable.

Let F* be pull-up of quiver representations along the cover, and Fλ
the push-down obtained by taking direct sums over each vertex fibre.
Both functors are exact. If s is a string downstairs, its coefficient
diagram is a path, so

    F*M(s) ≅ ⊕_{g∈G} M(s̃_g),     FλM(s̃_g) ≅ M(s),            (3)

where s̃_g is its unique lift starting in sheet g. This decomposition
also holds when s revisits a downstairs vertex: its coefficient
positions are distinct, and a lift is determined by the first position.

Take any exact sequence 0→U→E→V→0 in mod A with U,V∈C(S). By (3),
F*U and F*V belong to C̃. Its extension closure gives F*E∈C̃, and
Fλ sends C̃ into C(S). Moreover every indecomposable A-module is a
string, so additivity and (3) give

    FλF*E ≅ E^{⊕|G|}.

Therefore E^{⊕|G|}∈C(S), and summand closure gives E∈C(S). This
proves sufficiency and the theorem.

There is no division by |G| in this argument. The splitting is supplied
by string decompositions, not by averaging a covering-group action.
Thus the proof works in positive characteristic, including when the
characteristic divides the covering degree.

## 6. Consequences and scope

The finite list of strings and their local concatenations and overlaps
gives a finite implication system directly. Starting with any support,
repeatedly add the one arrow middle or both overlap middles until no
rule changes the set. The theorem identifies the result with categorical
extension-and-summand closure. The large auxiliary cover is needed only
for the proof; an implementation need not construct it.

Arrow concatenation alone remains insufficient. For the linearly oriented
quiver 1→2→3, the set {I[1,2],I[2,3]} is closed under arrow joining, but
the overlap sequence has middle I[1,3]⊕S₂. The earlier
[note](2026-10-02-214228-string-closure-local-moves-and-two-summand-test.md)
gives the explicit maps and the distinction from the Chan–Demonet torsion
sets and the weak extension closure used in the biclosed-set literature.

This settles the local recognition question here for representation-finite
string algebras, including gentle algebras. The cover proof does not extend
as stated to non-string special biserial algebras: binomial relations need
not lift in this free-arrow cover, and the additional projective-injective
indecomposables are not covered by (3). Nor is a conclusion asserted for
representation-infinite string algebras with bands.

### A finite special biserial obstruction to testing only strings

There is an explicit representation-finite counterexample to extending the
strings-only test to all special biserial algebras. In this example write
paths in traversal order. Take arrows

    a:1→2,   b:2→1,   c:2→3,   d:3→2

and relations ab=0, dc=0, ba=cd. Write t=ba=cd. All paths of length
three vanish, as follows by substitution from these relations. The
algebra A is special biserial, with basis the three idempotents, the four
arrows, and ac, db, t. Its indecomposable projective P₂=e₂A has basis
e₂,b,c,t and representation

    (P₂)₂=k e₂ ⊕ k t,  (P₂)₁=k b,  (P₂)₃=k c,

where b and c take e₂ to the indicated leaf basis vectors, while a and d
take those leaf vectors to t. Other images are zero. The socle is the
essential simple submodule k t≅S₂. Directly dualizing the basis
e₂,a,d,t of Ae₂ shows P₂≅D(Ae₂), so P₂ is also injective.

Let B=A/(t). This is the gentle string algebra with relations
ab=ba=cd=dc=0. Its strings, modulo inversion, consist of three trivial
strings, four arrows, and the four length-two strings

    ac,  a d⁻¹,  b⁻¹c,  b⁻¹d⁻¹.

There are no longer strings: at either end vertex 1 or 3, a further step
would cancel or encounter one of the displayed zero relations. Thus B
has precisely eleven indecomposable modules and no bands.

For completeness, A is representation-finite without invoking an external
classification of this example. If an A-module M has Mt≠0, choose
m∈Me₂ with mt≠0. The map P₂→M sending e₂ to m is injective: its kernel
misses the essential socle k t. It splits since P₂ is injective. Hence
an indecomposable M with Mt≠0 is P₂. Every other indecomposable is a
B-module. Therefore A has exactly twelve indecomposables.

The string modules of this special biserial presentation are exactly
the B-string modules. A string module cannot support either side of the
binomial relation ba=cd nontrivially: in its coefficient path the two
distinct directed paths cannot have the same nonzero action on a basis
position. This also follows here from the complete indecomposable list:
P₂ is the unique extra projective-injective, and the remaining eleven
modules are precisely the displayed strings.

Now let S be the set of all eleven strings. It is automatically closed
under every admissible arrow/overlap operation with string middle terms.
But rad P₂ is the string M(a d⁻¹), and there is a nonsplit sequence

    0 → M(a d⁻¹) → P₂ → S₂ → 0.

Its endpoints belong to C(S), while P₂ does not. Thus the naive
strings-only combinatorial closure is **not** equivalent to extension
closure in a general representation-finite special biserial algebra.
An adequate local criterion for that larger class must also recognize
extensions with the additional projective-injective middles. This example
does not rule out such an augmented criterion.

## 7. Literature inputs and provenance

The covering argument, local gentle quotient argument, and their
combination above are agent deductions. No claim of novelty is made.

- Brüstle, Douville, Mousavand, Thomas, Yıldırım, *On the combinatorics of
  gentle algebras*, [arXiv:1707.07665v2](https://arxiv.org/abs/1707.07665v2).
  Checked local `source/arxiv-source.tex`: line 205 assumes an arbitrary
  field; lines 214–232 give the string and gentle definitions; lines
  316–323 state string indecomposability and the string/band dichotomy;
  lines 403–409 describe τ on string modules; lines 1915–1947 give the
  elementary sequences and the Ext-basis theorem for gentle algebras.
  These are the precise literature inputs used above. The arbitrary-field
  band parameters are not needed, since a band word already produces
  arbitrarily long strings.
- Çanakçı, Pauksztello, Schroll, *On extensions for gentle algebras*,
  [arXiv:1707.06934v3](https://arxiv.org/abs/1707.06934v3), gives the parallel
  arrow/overlap basis theorem over an algebraically closed field. The
  versioned checks and formulas are in the earlier note. Its basis
  theorem alone does not justify closure under linear combinations;
  Sections 1–5 supply the additional argument.
- The binary reduction is proved in
  [the binary-implication note, Section 3](2026-09-15-222757-binary-extension-implications-and-hom-hammocks.md#3-proof-of-binary-detection).
  Auslander–Reiten duality in Section 1 is used in its usual finite-
  dimensional algebra form, Ext¹(Y,X)≅D overline-Hom(X,τY).

A forward-citation query for arXiv:1707.06934v3 on 2 October 2026 completed
both provider paginations: Semantic Scholar returned 32 entries and
OpenAlex 16, giving 35 deduplicated records. Screening their titles and
the already checked relevant sources did not identify this exact
extension-only classification. This is a bounded literature search, not
evidence of novelty. The helper initially inherited an incorrect DOI
from the local catalog, but both resolved targets have the correct
title, authors, and DOI 10.4153/S0008414X2000005X. The proof uses the
versioned TeX sources, not that inherited DOI.

Scratch QPA probes motivated the argument but are not evidence for the
theorem and are not promoted as a certified census. No computation is
needed by the proof.

## Canonical implications

Strengthen claim 13 from gentle trees to all representation-finite string
algebras over every field, retaining its separate one-dimensional-Ext
criterion for selected string supports in arbitrary gentle algebras.
Update the ledger and thread index: local arrow/overlap sufficiency for
finite string algebras is proved/agent, while its strings-only extension
to non-string special biserial algebras is refuted by the explicit
twelve-indecomposable example. Claim 14 remains an independently
useful Hom-table recognition method with its recorded field and
complexity scope.

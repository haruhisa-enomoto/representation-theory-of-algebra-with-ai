# Projective recognition by marked matching paths

Date: 2026-10-16T09:45:50+09:00
Agent: OpenAI coding agent
Status: proved/agent; constructing-agent argument, not independently audited or owner-checked
Question: simple-projective-recognition

## Scope and the remaining objective

The owner asks for a simple recognition criterion for relative projectives
in arbitrary extension- and summand-closed subcategories of representation-
finite string algebras. Maximality was an example, not a required method.
Absence of elementary extensions ending at the candidate is not an adequate
answer to this request. The aim is structural simplification, not just
computability of the defining vanishing.

This note gives an intermediate construction: for two string modules,
Ext¹ is counted by unmarked components of an explicitly constructed disjoint
union of paths. Consequently relative projectivity can be checked by marking
these paths against the intrinsic simples. The construction uses an ordinary
projective cover and coefficient occurrences, without constructing extension
middle terms or computing matrix ranks. It is not claimed to have achieved
the desired simplicity of an intrinsic word criterion such as the arrow-cut
criterion for simples. That question remains open.

Serves: the general finite-string projective-recognition problem underlying
the numerical JHP criterion. Success of this route would produce a direct
word condition from the matching paths; failure would identify the extra
information that a short condition has to retain.

## 1. A projective cover with a linear arrangement of kernel generators

Let A=kQ/I be a finite-dimensional string algebra over any field, with I
monomial, and let W=M(w) be a string module. Representation finiteness is
not needed until Section 4. Use representations with arrows acting from
source to target. Distinguish occurrences even when their vertices agree.

A peak of w is a coefficient vertex with no incoming coefficient arrow.
The ordinary projective cover F→W has one labelled indecomposable projective
summand F_i for each peak, ordered along the coefficient path of w. Its top
generator maps to that peak. Each summand has at most two directed arms.
These are the maximal nonzero paths beginning with its outgoing arrows;
the uniqueness of continuation in a string algebra makes each arm linear.

Write K=ker(F→W). It is a direct sum of cyclic modules K_j=A g_j of the
following two kinds:

1. At each internal valley of w, the two directed paths from its neighbouring
   peaks give two basis vectors in different labelled summands of F. Their
   difference is a generator g_j. Include its nonzero descendants in K_j.
2. On an outer arm of F, a first basis vector mapping to zero in W, if one
   exists, generates a remaining tail K_j. Such an arm is either unused at
   the end peak, or continues past an end of w. There are at most two such
   outer generators in total.

Here a valley has two incoming coefficient arrows. Continuations beyond an
internal valley are already descendants of its difference generator, and
are not separate outer tails.

To check this decomposition, use the nonzero-path bases of F_i. In the
image W, the only duplications are the two preimages of each internal
valley. Every other basis vector in the kernel lies beyond a valley or
beyond an outer endpoint. An outgoing arrow at a valley cannot continue
both incoming arrows: that would violate uniqueness of a predecessor for
that outgoing arrow. Thus each descendant of a difference generator lies
on at most one of its two arms. The supports of different K_j in the
labelled path bases are disjoint. These differences and descendants,
together with the outer tails, therefore give exactly K as a direct sum.

Order the generators g_j from left to right, including the outer ones when
present. Each F_i meets at most two generators, its left and right
neighbours. Choose the sign of each internal difference to be positive
in the projective summand to its right and negative in the summand to its
left. Choose a left outer generator positive and a right outer generator
negative. Thus, when two generators meet the same F_i, their coefficients
in F_i have opposite signs. A generator has the form

    g_j = Σ_i ε_ji p_ji e_i,       ε_ji∈{1,−1},

with one or two terms; e_i is the top generator of F_i and p_ji a nonzero
directed path. Every p_ji has positive length.

The annihilator of g_j is monomial. Indeed its one or two coordinates are
distinct path-basis vectors in labelled summands, so distinct paths acting
on g_j cannot cancel. A path annihilates it precisely when it annihilates
each coordinate. In particular K_j is a cyclic quotient of the ambient
projective at the vertex of g_j by a monomial submodule.

## 2. Constructing the marked graph

Let X=M(x) be another string. Its coefficient vectors are denoted x_t.
Construct a graph G(W,X) as follows.

**Vertices.** For each generator g_j, take each occurrence x_t at the same
quiver vertex for which every path annihilating g_j also annihilates x_t.
Such a pair (j,t) is called an allowed match. This is a test with the
original monomial relations and directed paths, not a membership test in
the subcategory. Finite dimensionality makes the path test finite.

**Edges and marks.** For each peak i of W and each occurrence x_s at that
peak's quiver vertex, follow in X the one or two paths p_ji belonging to
that peak. Discard the paths whose action on x_s is zero.

- If two paths survive, join the resulting allowed matches (j,t) by an edge.
- If exactly one survives, mark its resulting vertex.
- If none survive, add nothing.

Retain multiple marks if desired; their multiplicity does not affect the
criterion. The resulting graph is a disjoint union of finite paths,
including isolated vertices. Every mark is at an endpoint of a component.

For the last assertion, a fixed path acts on the coefficient basis of a
string by a partial injection. Thus a match (j,t) can arise at most once
from each of the one or two neighbouring projective summands of g_j.
Each edge goes between consecutive kernel generators. At a vertex there
is at most one incident operation from each side, where an operation is
an edge or a mark. A cycle is impossible: a vertex of minimal generator
index on such a cycle would require two operations on its right. The same
observation puts all marks at endpoints.

## 3. The counting theorem and proof

**Theorem.** For any two finite-dimensional string modules W and X over a
string algebra over any field,

    dim_k Ext¹_A(W,X)
      = number of components of G(W,X) containing no marked vertex.   (1)

The empty graph contributes zero. In particular the formula is independent
of the characteristic for fixed bound-quiver words.

First, the allowed matches are a basis of Hom(K,X). On a cyclic summand
K_j a map is determined by the image of g_j. The annihilator is monomial,
and each path acts on X by a partial injection. Its kernel is therefore
spanned by coefficient vectors. Intersecting these coordinate kernels
shows that the possible images have exactly the allowed x_t as a basis.

Similarly Hom(F,X) has a basis indexed by peak-occurrence pairs (i,s):
send e_i to x_s and all other projective top generators to zero.
Restriction to K sends such a basis vector to zero, to a signed coordinate
vector, or to the difference of two coordinate vectors. These are exactly
the zero operations, marks and edges in Section 2. The opposite signs
were arranged in Section 1. This includes characteristic two.

The projective-cover sequence gives

    Ext¹_A(W,X) = coker(Hom(F,X) → Hom(K,X)).

Quotienting the vector space on graph vertices by its edge differences
identifies all vertices in each connected component and leaves one
coordinate per component. A mark kills that component's coordinate.
This proves (1). No assertion about an elementary-extension basis is used.

## 4. Relative projectives

Now assume A representation-finite and C full, additive, summand- and
extension-closed. Let B be its intrinsic simples, already recognized by
the allowed-arrow-cut criterion. Every object of C has a finite filtration
by B, and every indecomposable is a string.

**Corollary.** An indecomposable W∈C is projective in C if and only if,
for every S∈B, every component of G(W,S) has a mark.

Indeed projectivity implies Ext¹_A(W,S)=0. Conversely these vanishings
propagate along every B-filtration by the long exact sequence for
Ext¹_A(W,−), so Ext¹_A(W,C)=0. Apply (1). The statement does not claim
that elementary extensions with simple kernel span all other extensions.

For a quick illustration take 1→2→3 and

    C=add{I12,I23,I123,S2}.

These four strings are all intrinsic simples; this is the existing
four-simple example. For W=I12 its ambient projective cover is I123 and
K=S3, generated by the path 1→2→3. Against X=I23 there is one allowed
match at vertex 3, but no occurrence at vertex 1 can mark it. Thus I12
is not relatively projective. For W=S2 the cover is I23 and K=S3;
against either I23 or I123, the occurrence at vertex 2 marks the match
at vertex 3. Against the other two simple strings there are no matches.
Thus S2 is relatively projective. I23 and I123 are ambient projectives.
This illustrates how the test distinguishes the four strings without
searching for extension middle terms.

## 5. Literature check and limitations

The local catalog and a focused public search led to Brüstle–Douville–
Mousavand–Thomas–Yıldırım, *On the combinatorics of gentle algebras*,
[arXiv:1707.07665v2](https://arxiv.org/abs/1707.07665v2).
The local TeX at
`references/items/arxiv/1707.07665v2/source/arxiv-source.tex`, lines
1299–1320 and 1410–1493, gives a construction of Ext-projectives of
functorially finite torsion classes in the gentle setting. Quotient closure
is used explicitly in the construction's proof. It is not a solution for
the arbitrary extension-closed subcategories here. This note makes no
literature-novelty claim for formula (1) or its construction.

The remaining cost is the projective cover, its monomial kernel generators,
and allowed occurrences in each intrinsic simple. Calling the output
"every matching path reaches a mark" does not by itself make that setup
as simple as an allowed arrow cut. A genuinely short rule directly on the
selected words remains the owner's open target. No new condition on C,
such as quotient closure or gentleness, has been substituted for it.

No algebra computation, QPA run, or data output was used. The examples are
symbolic illustrations of the proof. No manuscript was edited.

## Canonical implications

Record the marked-path count and its relative-projectivity consequence as
proved/agent. Keep simple projective recognition open, with the next step
being to eliminate the projective-cover construction from the word test.

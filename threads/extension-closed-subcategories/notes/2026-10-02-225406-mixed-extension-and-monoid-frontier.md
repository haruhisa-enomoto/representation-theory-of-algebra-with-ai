# A mixed extension requiring two elementary moves

Date: 2026-10-02T22:54:06+09:00
Agent: /root

Status: proved/agent for the explicit construction. The final section is
a campaign handoff, not additional theorem evidence. No independent audit
or owner check has been performed.

## 1. The algebra and representations

Work over any field k with representations of

    0 --b--> 1 --c--> 2,
    a:0→0,   a²=0.

Paths are read in traversal order. This is a representation-finite gentle
algebra: a string can traverse the tail in each direction at most once,
and traverse the loop at most once. There are fifteen strings modulo
inversion, including the three trivial ones.

Let U have dimension vector (0,1,1), with c the identity. Let V have
dimension vector (2,1,0), with basis e₀,e₁ at vertex 0 and v at vertex 1,
and maps

    a(e₁)=e₀, a(e₀)=0, b(e₀)=v, b(e₁)=0.

Let P have dimension vector (2,1,1), with the same a and b as V and
c(v)=w at vertex 2. Let S be the simple at vertex 1.

Finally, define E of dimension vector (2,2,1) with bases e₀,e₁;
v₀,v₁; w and maps

    a(e₁)=e₀, a(e₀)=0,
    b(e₀)=v₀, b(e₁)=v₁,
    c(v₀)=w, c(v₁)=0.

Their string words, using inverse letters for reverse traversal, are

    U = c⁻¹,      V = b⁻¹a⁻¹,
    P = c⁻¹b⁻¹a⁻¹,       E = c⁻¹b⁻¹a⁻¹b.

In particular these four representations are indecomposable.

## 2. An extension with a non-elementary middle for its endpoints

Embed U into E using the line k(v₀+v₁) at vertex 1 and all of kw at
vertex 2. This is a subrepresentation isomorphic to U. In the quotient,
take t to be the image of v₀. Then b(e₀)=t and b(e₁)=−t. The new
basis e₀, e₁+e₀ at vertex 0 has a(e₁+e₀)=e₀ and b(e₁+e₀)=0.
Thus the quotient is V. This proves, in every characteristic,

    0 → U → E → V → 0.                                      (1)

Its middle cannot be an overlap middle because E is indecomposable,
whereas an elementary overlap has two nonzero middle strings. Nor can
it be an arrow middle for U,V. Comparing vertex dimension vectors leaves
only the second cut of the five-position word for E. That cut gives U and the word
a⁻¹b, equivalent under inversion to b⁻¹a. The latter is not V:
its map b annihilates the image of a, whereas the map b in V does not.
The other cuts have endpoint dimension vectors different from U,V.

Consequently (1) cannot be read as a single elementary extension of its
prescribed endpoints. This is a counterexample only to that stronger
one-move assertion, not to the campaign's monoid conjecture.

## 3. Two moves suffice

There is an elementary overlap sequence

    0 → U → P⊕S → V → 0.                                    (2)

The overlap is the trivial string at vertex 1. Explicitly, embed U at
vertex 1 as the diagonal line k(v,s) in P₁⊕S₁, and at vertex 2 as kw.
The quotient has the displayed matrices of V after choosing its vertex-1
basis. This also checks exactness directly.

There is an elementary arrow sequence

    0 → S → E → P → 0,                                      (3)

where S is the line kv₁. It is the cut at the final b of the word for E.
For every extension- and summand-closed C containing U,V, (2) puts P,S
in C and (3) puts E in C. In its elementary monoid,

    U+V = P+S = E.

Thus the additional middle from a mixed extension class contributes no
new relation in this example. A general argument producing such a
sequence of moves is the outstanding sufficient route.

## 4. Campaign frontier and discriminating evidence

The durable conclusions are in the
[Grothendieck-relations note](2026-10-02-224214-elementary-grothendieck-relations.md):
binary generation for all Artin module subcategories; the elementary
monoid presentation on forest quivers; and the integral group
presentation for all representation-finite string algebras over any
field. The full monoid presentation is not proved or refuted.

The exact remaining question is whether each actual extension between
two indecomposable strings has its relation in the elementary monoid
congruence of the smallest extension-and-summand-closed category
containing the endpoints. A forward elementary chain is sufficient, but
is a stronger claim than the monoid equality.

Three shortcuts are unavailable:

- A basis of Ext does not list every middle isomorphism class; (1)
  gives a concrete reason to handle linear combinations.
- Hom-order implications give support membership, not prescribed
  extension middles or monoid equalities.
- Coprime cover degrees prove the group result but do not permit
  cancellation or extraction of roots in the monoid.

Disposable probes are under
`.research-scratch/extension-closed-subcategories/2026-10-02-monoid/`.
They use qpa-rust 0.1.0 through `import qpa`, over F₃, with exact Ext
bases, pushouts, and Hom profiles against the complete string list.
They compare actual binary middles with reachability under elementary
relations in the minimal closed support. They are not promoted to
`verified-computationally` evidence and have no durable certificate.
Their finite scopes are recorded here only to avoid repeating exploration:

| Probe | Scope completed | Projective extension classes with Ext dimension ≥2 |
|---|---|---:|
| `directed.py` | All 48 gentle presentation orbits on two or three vertices in the maintained enumerator | 4,515 |
| `quadratic.py` | All 177 quadratic string presentation orbits on two or three vertices in that enumerator | 28,218 |
| `nonquadratic.py` | 26 single-long-path quotients of the two/three-vertex gentle presentations | 13,903 |
| `actual.py`, `rank4.jsonl` | First seven four-vertex gentle presentation orbits, indices 0–6 | 36,902 |

The first three probes test forward chains; the last permits both
directions. These scopes overlap and must not be added as a distinct-case
census. Every completed case passed. The four-vertex run was stopped
during index 7 after index 6 completed; no result is claimed for index 7
or the remaining presentations. No processes from these probes remain.
No `data/` artifacts were produced.

The largest completed algebra has 140 indecomposables. Its 33,155
projective extension classes include 2,909 distinct ordered-pair/middle
entries not themselves elementary for their prescribed endpoints. This
confirms that testing only elementary middles would miss the central
issue even in these small quivers; it does not prove an all-field theorem.

Supporting literature was checked for a ready reduction. The gentle Ext
basis papers give bases, not the needed reduction of arbitrary classes.
Suárez-Álvarez, arXiv:2105.02948v1, bounds actual binary middles by two
indecomposable summands over algebraically closed fields, but does not
supply the monoid relation. Marquardt, arXiv:2507.13945v3,
`sections/introduction.tex` and `sections/outlook.tex`, gives degeneration
moves but leaves their completeness open. Zwara's Bielefeld preprint
97-032, *Degenerations for Modules over Representation-Finite Biserial
Algebras*, distinguishes extension order from degeneration order; it
does not justify replacing actual extensions by all Hom comparisons.
The preprint is available from
<https://www.math.uni-bielefeld.de/sfb343/preprints/pr97032.ps.gz>;
local PDF and OCR derivatives are filed under the corresponding
`zwara-1997-biserial` reference names. These are scope comparisons,
not a claim that the monoid conjecture is new or known to be open in
the literature.

## Canonical implications

The campaign remains active and the full monoid assertion remains open.
The example refutes a tempting stronger one-step formulation and supplies
a model for the missing reduction. It does not change the strongest
claim catalog beyond the previously recorded group and forest results.

# AUS-036: two-layer rigidity and the approximation obstruction

Date: 2026-09-11T21:22:36+09:00
Agent: /root
Evidence: proved/agent for the theorem, example and implication below;
identified literature for the stated background. No independent agent audit,
owner verification or publication-novelty claim.

## Target and source audit

The owner selected AUS-036 for a directed attack on September 11. For an
Artin algebra A and a full, additive, summand-closed, extension-closed,
functorially finite subcategory C of finite left modules, are its sets of
indecomposable Ext-projectives and Ext-injectives finite? Relative
projectivity means Ext_A^1(P,C)=0; relative injectivity means
Ext_A^1(C,I)=0. This does not mean vanishing of all ambient higher Ext.

The exact question is Maurice Auslander and Sverre O. Smalø, *Almost split
sequences in subcategories*, Journal of Algebra 69 (1981), 426–454,
DOI 10.1016/0021-8693(81)90214-3, printed p. 435, problem (a).
The local original is
`references/items/papers/benson-auslander-smalo-almost-split-sequences-in-subcategories/original/almost-split-sequences-in-subcategories.pdf`.
PDF page 10 was rendered with `tools/render_pdf_pages.py` and visually
checked. The preceding Theorem 2.4 supplies finite ordinary covers and
cocovers; p. 435 explicitly distinguishes splitting projectives from
Ext-projectives. Thus the simple finite-cover argument is already excluded
by the original formulation.

The question is also explicitly listed under “Extension-closed
subcategories” on <https://haruhisa-enomoto.github.io/questions/>, checked
September 11. This is evidence that the question is still being posed,
not a certification of the absence of a later solution.

The exact-title forward-citation command was:

```text
uv run python tools/reference_citations.py 'Almost split sequences in subcategories' --json
```

Its output is preserved as
`data/auslander-questions/relative-projective-finiteness/auslander-smalo-citations.json`.
OpenAlex matched the correct title, authors, year and DOI and exhausted
five pages, retrieving 409 records (399 after deduplication); the target
reported 410 citations. Semantic Scholar returned HTTP 429. The combined
check therefore exited nonzero and has incomplete provider coverage.
Title screening and focused searches identified Kleiner's 1997 paper and
higher-cluster-tilting finiteness as relevant leads. No claim is made that
all 399 citing works were read or that this is an exhaustive status audit.

Two recent citation leads were also screened at abstract/introduction
level: Fazelpour–Nasr-Isfahani, *The rigidity of filtered colimits of
n-cluster tilting subcategories*, arXiv:2406.13244, describes its result
as a reformulation of Iyama's question; their *Finiteness and purity of
contravariantly finite resolving subcategories of the module categories*,
DOI 10.1016/j.bulsci.2025.103773, describes finiteness criteria involving
purity and functor categories. These are follow-up leads, not newly
verified theorems used in this proof or evidence of a universal settlement.

Mark Kleiner, *Approximations and Almost Split Sequences in Homologically
Finite Subcategories*, Journal of Algebra 198 (1997), 135–163,
DOI 10.1006/jabr.1997.7159, remains a source for a more precise
approximation criterion, rather than a checked universal settlement here.
Its existing derivative is
`references/derived/text/kleiner-approximations-almost-split-1997.txt`;
Corollaries 3.5–3.8 are the relevant follow-up locators.

## A positive theorem without functorial finiteness

**Theorem.** Let k be any field and A a finite-dimensional elementary
k-algebra, so A/J is a product of s copies of k, where J=rad A.
Every finite basic A-module M with J²M=0 and Ext_A^1(M,M)=0 has at most
2s nonisomorphic indecomposable summands.

Consequently, for any additive, summand-closed, extension-closed
subcategory C of mod A, there are at most 2s indecomposable relative
projectives annihilated by J², and at most 2s indecomposable relative
injectives annihilated by J². In particular AUS-036 is affirmative for
elementary radical-square-zero algebras, without assuming functorial
finiteness of C. The two cardinalities are bounded separately; no equality
between them is asserted.

**Proof.** Put B=A/J². Inflation gives an injection
Ext_B^1(M,M) → Ext_A^1(M,M): an extension of B-modules that splits
A-linearly also splits B-linearly. Thus M is rigid over B.

Write B=kQ/(all paths of length two). We use the convention in which
representations have maps in the direction of the arrows. Form the
separated quiver Q^sep with vertices i⁺,i⁻ for each vertex i of Q and an
arrow i⁺→j⁻ for each arrow i→j of Q. Its path algebra H is hereditary
and has 2s simple modules, including any isolated vertices.

For a B-module X, let F(X) have top(X)_i at i⁺, (rad X)_i at i⁻,
and the maps induced by the arrows. These maps are well-defined since
J²X=0. At each lower vertex their images span the entire lower space.
The operation F is an additive functor; it is not asserted to be exact
on all short exact sequences of B-modules.

Conversely, for any representation V=(V⁺,V⁻,v_a) of Q^sep, define
G(V)_i=V_i⁺⊕V_i⁻ and let an arrow a:i→j act as

```text
(u,w) ↦ (0,v_a(u)).
```

On morphisms use the block diagonal maps. This is an exact functor
G:mod H→mod B, since exactness is vertexwise. On the full subcategory
D of separated representations whose lower spaces are generated by
incoming arrows, F G is naturally the identity. Also G F(X) is
isomorphic to X, by choosing k-linear complements to rad X at each
vertex. The subcategory D is closed under direct summands and extensions:
for extensions, lift a lower vector to the quotient, express its image
using arrows, lift the upper vectors, and express the remaining vector
using the lower subobject.

These observations show that F preserves indecomposability and distinguishes
isomorphism classes of B-modules. Indeed a decomposition of F(X) lies in
D and gives a decomposition of X after applying G; conversely F is
additive and does not annihilate nonzero modules. An isomorphism of F(X)
and F(Y) gives an isomorphism of X and Y after applying G.

Take any H-extension of F(M) by F(M). Its middle term belongs to D.
Applying G gives a B-extension of M by M, up to the chosen endpoint
isomorphisms. This splits by rigidity. Applying F to its splitting gives
a splitting of the original H-extension, because F G is naturally the
identity on D. Therefore Ext_H^1(F(M),F(M))=0.

A rigid module over a hereditary Artin algebra is partial tilting; its
Bongartz completion implies that the number of nonisomorphic summands is
at most the number of simple modules. The exact all-Artin scope and this
argument are recorded in Haruhisa Enomoto, *Rigid modules and ICE-closed
subcategories in quiver representations*, arXiv:2005.05536v3,
`references/items/arxiv/2005.05536v3/source/arxiv-source.tex`,
lines 446–462. Applying that bound to F(M) gives 2s.

Finally, every finite direct sum of distinct relative projectives in C is
rigid, since all its summands are in C and Ext_A^1(P,C)=0. Applying the
bound to any finite selection annihilated by J² shows that there cannot
be more than 2s such objects. The relative injectives have the same
pairwise Ext vanishing, so the same argument applies. ∎

The proof does not transfer tau-rigidity through a stable equivalence.
Its essential step is reflection of split extensions through the explicit
separated representation construction. Thus no unproved preservation of
ambient Ext or exactness of the top/radical functor is required.

## An explicit failure of the finite-cover shortcut

Let A be the five-dimensional algebra with quiver

```text
1 → 2 → 3,
```

and its length-two path zero. Write P_i for its indecomposable projectives
and S_i for its simples. In the representation convention above,

```text
P1 = (k --1--> k --> 0),
P2 = (0 --> k --1--> k),
P3 = S3 = (0 --> 0 --> k).
```

Put T=P1⊕P2⊕P3⊕S1 and C=add T. We claim Ext_A^1(T,T)=0.
It suffices to check Ext_A^1(S1,T), since the P_i are projective.
The sequence 0→S2→P1→S1→0 gives

```text
Ext_A^1(S1,N) = coker[Hom_A(P1,N) → Hom_A(S2,N)].
```

For N=P1 the restriction map is surjective, since the identity restricts
to the inclusion of its socle S2. For N=P2,P3,S1 the target Hom space
is zero, as is seen directly from the displayed arrow maps. This proves
the claim over every field.

Hence C is extension-closed with all its exact sequences split. It is
functorially finite since it is add of a finite module. All four of its
indecomposables are both Ext-projective and Ext-injective. In particular
the ambient simple-count bound s=3 is false for these relative objects.
This does not refute finiteness or AUS-037's equality assertion.

The regular module A=P1⊕P2⊕P3 ordinarily generates every object of C.
Nevertheless, the epimorphism P1→S1 does not split. Its kernel S2 is
outside C. Thus relative projectivity cannot turn this ordinary finite
cover into an additive generator. All assertions in this example were
checked analytically; no numerical certificate or finite search is used.

## Why the general case is substantially harder

Let M be an n-cluster-tilting subcategory of mod A, n≥2, with the usual
functorial-finiteness requirement. The defining Ext orthogonality gives
Ext_A^1(M,M)=0. Therefore M is extension-closed and all its objects are
both relative projective and relative injective. A positive answer to
AUS-036 would imply that M has finitely many indecomposables, hence an
additive generator. This is a direct implication, not an equivalence.

Ramin Ebrahimi and Alireza Nasr-Isfahani, *Pure semisimple n-cluster
tilting subcategories*, arXiv:1903.11307v2, explicitly record this Iyama
question at source lines 574–581; its introduction at line 108 describes
the finiteness problem. The source was fetched with
`uv run python tools/fetch_arxiv.py 1903.11307v2 --source-only`.
The implication just proved uses only the definition, not a claim that
the question's 2020 status is a complete 2026 literature audit.

Simply dropping functorial finiteness cannot work in general. Herschend,
Iyama and Oppermann, *n-representation infinite algebras*,
arXiv:1205.1272v1, source lines 890–922, give infinite pairwise
Ext^1-orthogonal families for n>1. Their additive closures have split
exact structures and infinitely many relative projectives and injectives.
But their n-preprojective subcategory is explicitly not contravariantly
finite (source lines 1255–1273). It is therefore not a counterexample
to AUS-036. The source's Beilinson example (lines 599–625) already
provides a three-layer setting for this obstruction.

The remaining problem is to use both approximation directions to bound
relative projectives beyond the two-layer class. Ordinary generation,
pairwise first-Ext vanishing, and enough relative projectives alone do
not supply that bound. No general proof or counterexample has been found
in this attack. The radical-square-zero theorem closes a class, not the
owner's full target; no campaign resolution is counted.

## Canonical implications

- Record AUS-036 as partial: the elementary radical-square-zero case is
  proved/agent, while the general Artin case remains unresolved.
- Add the two-layer rigidity bound as a reusable claim.
- Retain AUS-036 as this directed attack's target, without changing the
  separate union session's allocation or resuming AUS-047.

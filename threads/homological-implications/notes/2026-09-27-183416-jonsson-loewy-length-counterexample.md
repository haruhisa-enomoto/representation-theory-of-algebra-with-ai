# J-equivalent symmetric algebras can have different Loewy lengths

Date: 2026-09-27T18:34:16+09:00
Agent: /root; constructing author: /root/fresh_candidates
Status: proved/agent; Jonsson Conjecture 43 refuted; not independently audited or owner-checked.

Over every algebraically closed field, connected symmetric representation-finite
algebras can be J-equivalent while their Loewy lengths differ. The smallest
pair recorded here has dimensions 10 and 12 and Loewy lengths 3 and 4.
The n-edge family has Loewy lengths 3 and n+1, giving unbounded differences
as the pair varies. This refutes the published Conjecture 43 of Jonsson.

Root supplied the initial Brauer-line/star mechanism and coordinated the
source screen. `/root/fresh_candidates` constructed the full argument and
ran the fixed F_3 certificate. `/root/paper_candidates` checked literature
identity, scope and exact dependency locators only. Root has preserved the
constructing proof below unchanged and has not independently rechecked it.

Frozen proof SHA256:
`eeb8f42651e747fffb5bfd4af91c706e7ece5bfaa66ecf1b017c026a6450e1f6`.
Frozen source-screen SHA256:
`b12f9cdb244e987279fb99cd923f40cbc90cc17e303f7383d6b8804894b6c0f8`.

## Constructing-author proof

# Loewy length is not monotone under Jonsson's J-preorder

Constructing agent: `/root/fresh_candidates`, 2026-09-27.
Evidence: complete constructing-agent refutation; not independently audited
or owner-checked. The lead supplied the initial Brauer-tree mechanism;
`/root/paper_candidates` supplied original-source locators only.

## Exact recorded target

Helena Jonsson, *J-equivalence for associative algebras*, Beiträge zur Algebra
und Geometrie 66 (2025), 539–574, DOI `10.1007/s13366-024-00757-8`,
Conjecture 43, asserts that, for finite-dimensional k-algebras A and B,

```
A >=_J B  implies  LL(A) <= LL(B).
```

The versioned preprint is arXiv:2306.07589v2, local source
`references/items/arxiv/2306.07589v2/source/arxiv-source.tex`, lines
1802–1805. The published conjecture agrees with it. The standing conventions
at lines 145–155 require associative unital finite-dimensional algebras and
finite-dimensional bimodules over a field. Definition 1, §2.3, says that
A >=_J B means that there are bimodules `_A M_B` and `_B N_A` for which

```
M tensor_B N is isomorphic to A direct-sum X
```

as A-A-bimodules. The definition is stated for connected algebras; both
algebras below are connected.

## The counterexample

Let k be an algebraically closed field; in particular, take k to be the
algebraic closure of F_3. All path products below are written in traversal
order: `ab` means first a, then b.

Define the line algebra L by the quiver

```
       a       c
   1 ----> 2 ----> 3
     <----   <----
       b       d
```

and the relations

```
ac = 0,    db = 0,    ba = cd,    aba = 0,    dcd = 0.
```

Define the star algebra S by the oriented cycle

```
1 --x--> 2 --y--> 3 --z--> 1
```

with every path of length four zero. Equivalently its relations are
`xyzx = yzxy = zxyz = 0`.

Then

```
dim_k L = 10,     LL(L) = 3,
dim_k S = 12,     LL(S) = 4,
S ~_J L.
```

Consequently S >=_J L but LL(S) > LL(L), refuting Conjecture 43.
The algebras are connected, basic, symmetric, and representation-finite.

## Proof of the algebra assertions

The following is a basis of L:

```
e_1, e_2, e_3, a, b, c, d, ab, ba=cd, dc.
```

Indeed, among length-two paths only `ab`, `ba=cd`, and `dc` survive.
Every length-three path is zero: the two endpoint backtracks are defining
relations, while `bab = cdb = 0` and `cdc = bac = 0`. The other length-three
paths contain `ac` or `db`. There is no further relation among the displayed
length-two classes, since the degree-two part of the homogeneous defining
ideal is precisely the span of `ac`, `db`, and `ba-cd`. These observations
prove both spanning and independence of the basis.

The arrow ideal J_L is the Jacobson radical: it is nilpotent and the quotient
is k^3. Its successive layer dimensions are

```
dim(L/J_L), dim(J_L/J_L^2), dim(J_L^2) = 3, 4, 3.
```

Thus J_L^2 is nonzero, J_L^3=0, and LL(L)=3.

For S, the paths of lengths zero, one, two, and three are a basis, with
exactly three paths of each length. The arrow ideal J_S is again the radical.
Thus dim(S)=12, its radical layer dimensions are `3,3,3,3`, and LL(S)=4.

For completeness, symmetry can be seen directly. Define t_L:L -> k to have
value one on each of `ab`, `ba=cd`, and `dc`, and value zero on the other
basis elements. The bilinear form `(u,v) -> t_L(uv)` is symmetric: the only
nonzero pairings of basis elements pair an idempotent with its socle cycle,
or an arrow with the reverse arrow. It is nondegenerate: in the displayed
basis each idempotent pairs with exactly its corresponding socle cycle,
and a pairs with b and c with d. Associativity follows from the definition
using multiplication. Hence L is symmetric.

Define t_S:S -> k to have value one on each length-three cycle and zero on
the other basis paths. Each path of length r has exactly one complementary
path of length 3-r yielding a cycle. Reversing the order gives another such
cycle. It follows that `(u,v) -> t_S(uv)` is symmetric and nondegenerate.
Thus S is symmetric as well. These basis and form arguments work over every
field, including F_3 and its algebraic closure.

## The bimodule tensor relation

L is the Brauer tree algebra of a path with three edges and exceptional
multiplicity one. Here the simple modules correspond to the three edges
in order. Each of the two internal tree vertices gives one pair of reverse
arrows. The two cycles based at the middle edge are identified, yielding
`ba=cd`; switching between distinct tree vertices gives the zero relations
`ac=db=0`. The endpoint cycles are annihilated on continuation, yielding
`aba=dcd=0`. This is exactly the usual Brauer-tree presentation with the
valency-one loops eliminated.

Equivalently, the indecomposable right projectives have radical layers

```
e_1 L:  S_1 / S_2 / S_1,
e_2 L:  S_2 / (S_1 direct-sum S_3) / S_2,
e_3 L:  S_3 / S_2 / S_3,
```

as prescribed by that tree. The notation lists layers from top to socle.

S is the Brauer tree algebra of a star with three edges and exceptional
multiplicity one. At its central vertex the successor arrows form the
three-cycle; each projective traverses that cycle once before its radical
becomes zero. The valency-one loops have again been eliminated. Thus it is
precisely the cyclic Nakayama algebra with three simple modules and all
indecomposable projectives of length four.

Rickard's Brauer-tree theorem says that Brauer tree algebras with the same
number of edges and the same exceptional multiplicity are derived
equivalent. It applies to L and S. The exact primary source is Jeremy
Rickard, *Derived categories and stable equivalence*, J. Pure Appl. Algebra
61 (1989), 303–317, Theorem 4.2, printed p.313. Its §4, printed p.312,
also gives the Brauer-tree algebra conventions used above.

Derived-equivalent self-injective algebras are stably equivalent of Morita
type. This implication is explicitly recalled in Jonsson's §2.4, local
TeX line 324, citing Rickard, *Derived equivalences as derived functors*,
J. London Math. Soc. (2) 43 (1991), 37–48, Corollary 5.5, printed p.48.
Rickard's *Some recent advances in modular representation theory* (1998),
§3, printed pp.166–168, explicitly gives the bimodule direct-summand
formulation and, immediately after Remark 3.3 on p.168, recalls that derived
equivalence of self-injective algebras yields stable equivalence of Morita
type. Its exclusion of simple blocks is satisfied by our connected
non-semisimple algebras. The semisimple quotients are also separable, being
k^3. Thus the standard bimodule formulation applies without a field
qualification issue.

In particular, there are finite-dimensional bimodules `_S M_L` and
`_L N_S`, projective on each side, and projective bimodules P and Q with

```
M tensor_L N is isomorphic to S direct-sum P,
N tensor_S M is isomorphic to L direct-sum Q.
```

For the first splitting, Jonsson's definition gives S >=_J L. The second
gives L >=_J S. Hence S ~_J L. Since their Loewy lengths are respectively
four and three, the claimed monotonicity fails. This proves the stated
counterexample.

## Unbounded gaps

The same argument shows that the failure has no uniform additive bound.
For each n>=3, take the multiplicity-one Brauer line L_n with n edges and
the multiplicity-one Brauer star S_n with n edges. Their derived equivalence
again gives L_n ~_J S_n. Every tree vertex of the line has valency at most
two, so the line presentation has nonzero socle paths of length two and
all paths of length three zero: LL(L_n)=3. The star presentation is the
oriented n-cycle truncated at path length n+1, so LL(S_n)=n+1. Therefore

```
LL(S_n)-LL(L_n) = n-2.
```

This is a mathematical family consequence of the proof, not an extrapolation
from the finite certificate.

## Exact finite certificate

The constructing agent ran the source-faithful QPA Rust Python binding
`qpa-rust 0.1.0`, following a successful repository `qpa` preflight. The fixed
certificate uses right modules over F_3 and the traversal-order products
specified above. It verifies both algebra dimensions, both Loewy lengths,
the full radical-layer dimension vectors of all six indecomposable
projectives, and the dimension vectors of all indecomposable injectives.

The mathematical basis argument proves the field-independent finite
invariants; the Rickard theorems prove the equivalence. The program does
not claim to compute a derived equivalence or tensor-equivalence bimodules.
The injective dimension vectors are supplementary data; equality of
projective and injective dimension vectors alone is not used to establish
self-injectivity.

Scratch program: `jonsson_loewy_certificate.py`.
Scratch certificate: `jonsson-loewy-certificate.json`.
Both are in
`.research-scratch/homological-implications/2026-09-27-seventeenth-campaign/fresh/`.
The program takes `generate PATH` or `check PATH`; it has no implicit output
path. Both modes completed with PASS. Certificate SHA256:

```
ecf506eb042db700abf40a9ca38740a70c1487769c51e5b41a3d80ec99c488fa
```

The source eligibility and citation screen is supplied separately by the
lead. No publication-priority claim is made here.


## Literature eligibility and dependency sources

# Jonsson's Loewy-length conjecture: source supplement

Prepared 2026-09-27 by `/root/paper_candidates`. This is a literature
eligibility and dependency-source check. It is not a check of the constructing
agent's example or proof. Root owns current-version and forward-citation
query metadata; the final section below records the completed query outcomes.

## Exact target and hypotheses

Helena Jonsson, *J-equivalence for associative algebras*, Beiträge zur Algebra
und Geometrie 66 (2025), 539–574, first published online 9 August 2024,
DOI `10.1007/s13366-024-00757-8`.

- Versioned preprint: `arXiv:2306.07589v2`, local source
  `references/items/arxiv/2306.07589v2/source/arxiv-source.tex`.
- Formal conjecture: final §8, TeX lines 1802–1805. For finite-dimensional
  k-algebras A and B, A >=_J B implies LL(A) <= LL(B).
- Published full HTML retains it as **Conjecture 43**, §8, browser-text
  lines 1073–1079 at
  <https://link.springer.com/article/10.1007/s13366-024-00757-8>.
- Standing scope: §2.1, finite-dimensional associative unital algebras over
  a fixed field, finite-dimensional bimodules. No characteristic or symmetry
  restriction is imposed on Conjecture 43.
- Definition 1, §2.3, is stated for connected algebras. The relation
  A >=_J B means that the regular A-bimodule occurs as a direct summand of
  M tensor_B N for finite-dimensional A-B and B-A bimodules M,N. The
  proposed author's connected examples therefore avoid any extension of
  this definition to disconnected algebras.
- The local catalog initially had DOI `10.1007/BFb0084073`, an automatically
  extracted unrelated bibliography DOI. Root corrected the item metadata
  and catalog to the publisher DOI above, with manual provenance, on this
  date. The original raw citation-query artifact is retained unchanged;
  its resolved target identities were checked separately (see below).

The target itself records the relevant passage from derived equivalence to
J-equivalence: §2.4, TeX line 324, says that derived-equivalent selfinjective
algebras are stably equivalent of Morita type and cites Rickard 1991. The
preceding bimodule definitions then directly imply J-equivalence. This is
a source dependency, not a new theorem claimed by this campaign.

## Internal and focused external screen

The settled-conjecture selection index was read before allocation. Targeted
searches across `threads/` for `2306.07589`, `s13366-024-00757`, Jonsson plus
equivalence, and Loewy plus conjecture found no matching closure or ownership
record. Root separately coordinated allocation to `/root/fresh_candidates`.

Focused public searches on 2026-09-27 included:

- `"Jonsson" "Loewy" "conjecture"`;
- `"J-equivalence" "Conjecture 43"`;
- `"J-equivalence" "counterexample"`;
- `"2306.07589" "counterexample"`;
- `"Helena Jonsson" "Loewy" refuted`;
- `"J-equivalent" "Loewy"`, including a query excluding the already-read
  Springer/arXiv/German National Library copies.

These located the original paper and its deposited copies, but no statement
identifying an existing proof or refutation of this precise conjecture.
The institutional deposit
<https://uu.diva-portal.org/smash/get/diva2%3A1800225/FULLTEXT01.pdf>
also indexes the published paper and unchanged conjecture. No new citing
research paper was found by this focused search. This is a bounded search
finding, not a publication-priority certification. Root's provider graph
queries supply the separate forward-citation check.

## Original Rickard sources

The local catalog was queried first and did not contain a matching record
for either original paper. Both were then located in the owner's external
Benson collection, without changing the originals. Repository
`tools/prepare_reference.py` generated the reusable page-delimited text and
metadata derivatives below.

### Brauer-tree derived-equivalence theorem

Jeremy Rickard, *Derived categories and stable equivalence*, Journal of Pure
and Applied Algebra 61 (1989), 303–317,
DOI `10.1016/0022-4049(89)90081-9`.

- Original:
  `[local literature archive: r/rickard/derived-categories-and-stable-equivalence.pdf]`.
- Derivative:
  `references/derived/text/rickard-1989-derived-stable.txt`, with adjacent
  `.metadata.json`.
- §4, printed p.312 (PDF page 10; derivative lines 1073–1208), states the
  definition of a Brauer tree, its symmetric algebra, and the description
  of projective radicals in terms of the incident vertices and their
  cyclic orders. It explicitly observes that multiplicity one gives the
  same contribution as an ordinary vertex. This is a precise primary
  locator for matching standard quiver presentations with Brauer trees.
- **Theorem 4.2**, printed p.313 (PDF page 11; derivative lines 1228–1229):
  Brauer-tree derived-equivalence class is determined by the number of
  edges and exceptional multiplicity. Its proof constructs the required
  tilting complex.
- Original SHA256:
  `8eb536f9be4296dac0417246b70cd20bc2bf0d491987ea5824733bed33e75151`.
- Derivative SHA256:
  `7133e3bb1311e174293666c2ef28f998b3633eaaef70c7b7d19b466ae2e35cb9`.

### Passage to bimodule-induced stable equivalence

Jeremy Rickard, *Derived equivalences as derived functors*, Journal of the
London Mathematical Society (2) 43 (1991), 37–48,
DOI `10.1112/jlms/s2-43.1.37`.

- Original:
  `[local literature archive: r/rickard/derived-equivalences-as-derived-functors.pdf]`.
- Derivative:
  `references/derived/text/rickard-1991-derived-functors.txt`, with adjacent
  `.metadata.json`.
- **Corollary 5.5**, printed p.48 (PDF page 12; derivative lines 562–598),
  constructs bimodules inducing mutually inverse stable equivalences for
  derived-equivalent selfinjective algebras. The proof uses a two-sided
  tilting complex, truncation, and bimodule syzygies; its final paragraph
  discusses the projective-injective bimodule splitting. Jonsson §2.4
  cites this result in the explicit stable-equivalence-of-Morita-type
  formulation needed for J-equivalence.
- Original SHA256:
  `4c400b434755ec09ed1229eeb2395d4f8d97699aa78186fe78d8dc0d06957068`.
- Derivative SHA256:
  `4c0d4edeace44b63863383e9f83a9062dcca34cebab0246b897170e3791c2e83`.

Both extractions used native PyMuPDF 1.28.0 through repository preparation
tools. The derivative contains some OCR-like font/text inaccuracies in
formulas from the source's existing text layer; the printed theorem and
corollary locators, together with the original PDFs, are authoritative.
No new computation or mathematical audit was performed in this source task.

### Precise Morita-type tensor-decomposition formulation

For an explicit original statement of the intervening implication, the
additional source is Jeremy Rickard, *Some recent advances in modular
representation theory*, in *Algebras and Modules I*, CMS Conference
Proceedings 23 (1998), 157–178.

- Original:
  `[local literature archive: r/rickard/some-recent-advances-in-modular-representation-theory.pdf]`.
- Derivative:
  `references/derived/text/rickard-1998-recent-advances.txt`, adjacent metadata.
- §3, printed p.166 (PDF page 10; derivative lines 491–501), explicitly
  writes the bimodule decompositions M tensor_B N = A direct_sum P and
  N tensor_A M = B direct_sum Q with P,Q projective, for algebras with
  no simple blocks.
- **Theorem 3.2**, printed pp.167–168 (PDF pages 11–12; derivative
  lines 525–605), states that an exact module functor between selfinjective
  algebras which induces a stable equivalence is isomorphic to a stable
  equivalence of Morita type. Immediately after Remark 3.3 on p.168,
  derivative lines 608–613, Rickard explicitly states that derived
  equivalence of selfinjective algebras induces stable equivalence of
  Morita type, referring to his 1989 Corollary 2.2 and 1991 Corollary 5.5.
- Thus the exact tensor-decomposition formulation does not have to be
  inferred solely from the displayed wording of 1991 Corollary 5.5.
  That corollary displays inverse stable functors; the 1998 formulation
  and Jonsson §2.4 supply the explicit Morita-type statement.
- A source spelling out the safe field scope is Dugas,
  `arXiv:1404.0060v2`, local `source/arxiv-source.tex` lines 275–280:
  the stable-Morita definition displays both decompositions, and the
  theorem attributed to Rickard 1998 assumes separable semisimple
  quotients. The source explicitly observes that split algebras or
  perfect fields meet this condition. Algebraically closed fields in
  particular satisfy it, in every characteristic.
- Original SHA256:
  `3ad4dc467c7bd68439b9a233733fc0bad4f3604bf654c06e7eea643389ce0791`.
- Derivative SHA256:
  `f5af34d96bfff798c649b03b97663a6d3e39ed1147ad56368f5438767b5da2a2`.

### Visual source verification

The original printed pages, rendered using repository
`tools/render_pdf_pages.py`, were visually read on 2026-09-27:

- Rickard 1989 printed p.313/PDF page 11, Theorem 4.2, confirms the
  edge-count and exceptional-multiplicity formulation;
- Rickard 1991 printed p.48/PDF page 12, Corollary 5.5, confirms the
  selfinjective-algebra hypothesis over a field and inverse bimodule
  tensor functors on stable categories;
- Rickard 1998 printed pp.166–168/PDF pages 10–12 confirm the explicit
  tensor decompositions, Theorem 3.2, and the derived-to-Morita-type
  statement after Remark 3.3.

The images are under `references/derived/pages/rickard-1989-derived-stable/`,
`references/derived/pages/rickard-1991-derived-functors/`, and
`references/derived/pages/rickard-1998-recent-advances/`. This resolves the
load-bearing wording despite inaccuracies in extracted formulas.

## Forward-citation graph and the sole distinct follow-up

Root ran two completed provider queries, retained verbatim at:

- `.research-scratch/homological-implications/2026-09-27-seventeenth-campaign/root/jonsson-forward-citations.json`;
- `.research-scratch/homological-implications/2026-09-27-seventeenth-campaign/root/jonsson-arxiv-forward-citations.json`.

The DOI query resolved the correct published work in Semantic Scholar,
ID `5ffab18da37df9508c1b148b33ba3c08334ec2cb`, returning zero citations.
OpenAlex resolved the correct same-work preprint, `W4380714588`, also zero;
it did not resolve a separate journal record. The supplementary arXiv
query resolved Semantic Scholar's correct preprint ID
`1e0a174e15bb2537b4089101bf7880d67bd7b4c4`, retrieving both of its two
reported records. OpenAlex again returned zero. All pagination completed.

The supplementary query's raw enrichment field contains the erroneous
bibliography DOI mentioned above. Its actual resolved Semantic Scholar
and OpenAlex title/author/arXiv identities are nevertheless the correct
Jonsson preprint, and the separate DOI query resolved the correct journal
work. The raw artifact is retained with this explanation rather than
silently rewriting its provenance.

Of the two Semantic Scholar preprint citations, one is the published
version of Jonsson's own paper. The sole distinct later work is:

Pei Luo and Zhongkui Liu, *The extension dimension of group graded rings*,
`arXiv:2511.13255`. The official current page
<https://arxiv.org/abs/2511.13255> records **v2 withdrawn on 11 June 2026**;
its comment says that fundamental errors in Theorems 3.3 and 3.12
invalidate the main results. This withdrawal is not a refutation of
Jonsson's conjecture.

The historical actual-text **v1** of 17 November 2025 was fetched by root
and screened at
`references/items/arxiv/2511.13255v1/source/extension_dimension_of_group_graded_rings.tex`:

- lines 85–95 cite Jonsson for J-equivalence and preservation of finite
  representation type/extension dimension zero;
- §2.2, lines 153–195, recalls definitions and discusses extension
  dimension under related equivalences;
- the paper's later results concern graded extension dimension, not
  Loewy length;
- a full-source search found no occurrence of Loewy length and no
  substantive conjecture statement or reference beyond unused theorem
  macros. The Jonsson bibliography entry is at lines 597–599.

Consequently v1 supplies no matching prior closure of Conjecture 43.
Archive SHA256 supplied by root:
`511512dd91e8240f9c3712b1126702ffdc1e9048ae2d1b33a73d8de0b9de6f52`.

Conclusion of this source screen: no prior exact closure was located in
the current target, the complete retrieved provider records, the sole
distinct citing paper's original text, or focused public searches.
Citation graphs and searches have coverage limits; publication priority
is not certified. This conclusion is independent of the mathematical
status of the constructing agent's proposed counterexample.


## Lead source identity and forward-citation checks

Checked 2026-09-27 by `/root`. These checks concern target eligibility and
source identity, not the constructing-agent argument.

The official arXiv history lists v2 (25 September 2023) as the current
version of 2306.07589. Its formal §8 conjecture at TeX1802–1805 matches
Conjecture 43 retained in the publisher's full HTML. The source archive
SHA256 is `ea7e360d467eeafe70b259fed44dcfa1430965f49beeb81de3025e20460da018`.
Definition 1 at TeX208–219 states the bimodule-summand condition; the
standing finite-dimensional field and bimodule conventions are at145–156.
Targeted internal searches found no previous closure or separate ownership.

Two forward-citation queries were completed, with no truncation:

| Query | Semantic Scholar | OpenAlex |
|---|---|---|
| Published DOI10.1007/s13366-024-00757-8 | Correct journal record5ffab18da37df9508c1b148b33ba3c08334ec2cb;0/0 | Correct preprint recordW4380714588;0/0 |
| arXiv2306.07589v2 | Correct preprint record1e0a174e15bb2537b4089101bf7880d67bd7b4c4;2/2 | Same correct preprint record;0/0 |

The two preprint citations are the journal version of Jonsson's own paper
and Luo–Liu's *The extension dimension of group graded rings*,
arXiv:2511.13255. The latter's current v2 is a withdrawal dated11June2026,
identifying errors in its extension-dimension assertions. The source
supplement below screens v1 for relevance to the present target.

The arXiv query inherited an incorrect bibliography DOI from automatic
local metadata extraction. Both resolved identities nevertheless match
the intended Jonsson preprint, as recorded in the raw JSON. The separate
DOI query supplies the journal-record check. The local item and catalog
were corrected to the publisher DOI with manual provenance; the raw
query output is preserved unchanged to make this distinction visible.

No exact earlier resolution was located. Complete pagination does not
mean exhaustive scholarly coverage; publication priority is not certified.


## Canonical implications

- Homological-implications Claim 205 records the unbounded-gap family at
  `proved/agent` level and the refutation of Jonsson Conjecture 43.
- The seventeenth resolution campaign is complete at constructing-agent
  evidence level. Independent audits and owner checking remain deferred.
- The implication map and settled-conjecture index point to this record.
- No manuscript was edited and no separately owned target was resumed.

The [reproduction and source manifest](../../../results/homological-implications/jonsson-loewy-length-counterexample.md)
records the fixed certificate, program, versions, exact scope, hashes and
forward-citation output. Its finite calculation concerns F_3 only; the
algebraically closed field statement and bimodule equivalence come from the
constructing proof and its identified literature inputs.

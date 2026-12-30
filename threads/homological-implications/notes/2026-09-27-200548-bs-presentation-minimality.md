# Fixed-presentation minimality does not bound the number of vertices

Date: 2026-09-27T20:05:48+09:00
Agent: /root
Constructing author: /root/fresh_candidates
Status: proved/agent; literal 2017 preprint Conjecture 2.1 refuted;
not independently audited or owner-checked.

## Outcome and exact limitation

Over every algebraically closed field, there is a connected basic
15-dimensional algebra with three simple modules whose fixed bound-quiver
presentation is minimal in the literal sense of arXiv:1709.05841v1 and whose
representation varieties are irreducible for every dimension vector.
The same algebra has a presentation which is a nonminimal gluing.

This refutes the recorded **2017 preprint formulation only**. The 2019
published paper I already strengthens minimality to a condition on every
presentation (Section2.3, p.629); paper II uses intrinsic Morita/gluing
minimality. Neither of those conjectures is refuted by this example.
This is an explicit witness to the defect in the superseded formulation,
not a resolution of the current intrinsic classification conjecture.

The complete author proof below is transferred byte-for-byte from the frozen
`fresh/proof.md`, SHA256 `848a4b91a490762daece4ebda0d9c9d1babf2d4f0bb5ec2e9cc42bad1e9df3c5`.
The author's statement that the journal text had not been checked describes
that author's construction stage; the separate published-source appendix
below supplies the completed comparison. Root performed source eligibility
and transfer/record checks, without independently rechecking the proof.
No exact prior explicit refutation was located within the recorded source
coverage; publication priority is not certified.

The [reproduction manifest](../../../results/homological-implications/bs-presentation-minimality.md)
records the author-run GF(3) certificate and its finite scope. All-field and
all-dimension conclusions come from the symbolic proof.

## Canonical implications

Claim208 records this presentation-dependent refutation. The map and settled
index must retain the preprint-only qualification, and must not mark the
published or intrinsic conjecture refuted. This completes the twentieth
campaign at its exact selected recorded scope. Other strands produced no
complete resolution and have no continuing allocation.

## Frozen constructing argument

# A presentation-dependent counterexample to the 2017 minimality conjecture

Constructing author: `/root/fresh_candidates`, 2026-09-27.
Evidence: complete agent argument, not independently audited or owner-checked.

## Exact scope

This note refutes the literal fixed-presentation formulation in Bobiński–Schröer,
*Algebras with irreducible module varieties I*, arXiv:1709.05841v1,
Conjecture 2.1 (`conj:main`, source lines 723–727), using the definition of
minimality in the same version, source lines 658–676. That definition quantifies
over all generating sets of the fixed ideal in a fixed presentation `A=kQ/I`.

It does **not** refute the intrinsic gluing conjecture formulated in the later
paper *Algebras with irreducible module varieties II: Two vertex case*,
arXiv:1801.03677v1, source lines 179–193. That later definition allows replacing
the algebra by a Morita-equivalent bound-quiver presentation. The algebra below
is intrinsically a gluing and therefore is not minimal under that later
definition. The distinction is essential, not a removable restriction on the
argument. No claim is made here about the definition in the journal version of
paper I, whose full text has not yet been compared.

The target was already recorded before this campaign in entry 144 (zero-based)
of `.research-scratch/homological-implications/2026-09-27-ninth-campaign/papers/local-formal-conjectures.json`.

## Witness

Let k be any algebraically closed field. Let Q have vertices 1, 2, 3 and arrows

```
x: 1 -> 1,   y: 2 -> 2,   c: 1 -> 2,
a: 1 -> 3,   b: 3 -> 2.
```

Paths are multiplied in traversal order: `ab` is the path from 1 to 2 through 3.
Define

```
I0 = (x², y², xc − cy),
I  = (x², y², xc − cy + xab − aby),
A0 = kQ/I0,     A = kQ/I.
```

Then A is a connected 15-dimensional geometrically irreducible algebra, I is a
nonzero admissible ideal, and the fixed presentation `A=kQ/I` is minimal in the
definition of arXiv:1709.05841v1. Its quiver has three vertices, contradicting
the conclusion of that version's formal conjecture.

## Finite dimension and admissibility

The substitution φ fixing the vertices and x,y,a,b and sending `c` to `c+ab`
is an automorphism of kQ. Its inverse sends c to `c−ab`. It satisfies
`φ(I0)=I`, so induces an isomorphism `A0 -> A` fixing the vertex idempotents.
It also preserves the arrow ideal J and every power of J.

A basis of A0 consists of the following 15 residue classes:

```
e1, e2, e3;
x, y;
c, cy;
a, xa;
b, by;
ab, xab, aby, xaby.
```

Here is a direct basis argument. Reduce paths by the rules `x² -> 0`,
`y² -> 0`, and `xc -> cy`. The latter moves the only possible x adjacent to c
across that arrow; no path contains c twice. Thus reductions terminate. The
only nontrivial overlap involving the third rule is `x²c`: reducing x² gives
zero, while reducing xc twice gives `cy²=0`. The self-overlaps of the square
rules also give zero in both ways. Thus the path reductions are confluent.
Their surviving paths are exactly those listed. This proves spanning and
linear independence over any field.

In particular, every path of length at least five vanishes, and `xaby` does
not vanish. Hence `J⁵ ⊆ I0 ⊆ J²`, and both algebras have Loewy length five.
Applying φ gives `J⁵ ⊆ I ⊆ J²`. Therefore I is admissible, the displayed Q is
the Gabriel quiver, A has three simple modules, and A is connected. Also I is
nonzero, since it contains the nonzero path x² in kQ.

## Geometric irreducibility in every dimension

Let B be the two-vertex algebra with loops x,y, arrow c, and relations
`x²=y²=0`, `xc=cy`. It is `k[t]/(t²) ⊗ k(1 -> 2)`.

Theorem 1.1 of Bobiński–Zwara, *Two vertex geometrically irreducible algebras*,
arXiv:2311.06173v2, proves that `A(n,m,1)` is geometrically irreducible for
all `n>=1`, `m>=2`. Take `n=1`, `m=2`. Their relation is
`ε0 α + α ε1=0`; replacing one of the two loops by its negative, and adjusting
the path-writing convention, gives B. In characteristic two the signs already
agree. The source explicitly assumes an algebraically closed field of arbitrary
characteristic (line 80), defines this family at lines 85–92, and states the
theorem at lines 96–110. Line 138 identifies geometric irreducibility with the
irreducibility of every dimension-vector representation variety.

For every triple `d=(d1,d2,d3)`, the arrows a and b impose no additional
relations in A0. Consequently

```
Rep(A0,d) = Rep(B,(d1,d2))
            × Hom(k^d1,k^d3) × Hom(k^d3,k^d2).
```

This is a product of an irreducible variety with affine spaces, and therefore
is irreducible. The isomorphism `A0 ≅ A` fixes the vertex idempotents and induces
isomorphisms of representation varieties for every d. Explicitly, with column
matrices `U: k^d1 -> k^d3`, `V: k^d3 -> k^d2`, the change replaces the matrix C
of c by `C+VU`, with inverse `C−VU`. Thus A is geometrically irreducible in all
dimensions. No finite-dimensional sampling is used in this step.

## Minimality for every relation-generating set of this fixed ideal

Write

```
r = xc − cy + xab − aby.
```

For a path p, let `[p]ρ` denote its coefficient in a path-algebra element ρ.
For every ρ in I we have

```
[xc]ρ = [xab]ρ = −[cy]ρ = −[aby]ρ.                 (1)
```

Indeed, expand ρ as a sum of two-sided path multiples of x², y², and r.
Every path in a multiple of x² or y² contains a squared loop, so contributes
to none of these four coefficients. In a multiple `u r v` with at least one
positive-length multiplier, the terms containing c cannot become the c-free
paths xab or aby; the terms xab and aby acquire length at least four; and the
terms xc and cy acquire length at least three. Thus such a multiple contributes
to none of the four coefficients either. Only scalar multiples of the bare
relation r contribute, and their coefficients satisfy (1). Vertex-idempotent
multipliers either preserve the whole r or give zero, since its four paths have
the same endpoints.

Now let R be any set of nonzero relations generating I. At least one relation
ρ in R has `[xc]ρ != 0`. Otherwise no two-sided multiple of any generator could
have a nonzero xc coefficient: all generators lie in `I ⊆ J²`, and any
positive-length multiplier raises their path lengths beyond two. This would
contradict `[xc]r=1` and `r in (R)`.

For this chosen ρ, equation (1) shows that all four paths xc, cy, xab, aby occur
with nonzero coefficients. Their union contains all five arrows and all three
vertices of Q. Consequently the support quiver `Q_ρ` equals Q.

For every partition of R into two nonempty groups, one group contains this ρ
and therefore has support Q. The other group contains a nonzero relation in
`I ⊆ J²`; its support contains at least one arrow. Thus the two groups' support
quivers share an arrow. The union of all relation supports is also Q. These are
exactly conditions (i) and (ii) of the original fixed-presentation definition,
for every generating set R. This proves the claimed minimality.

## What the example does and does not settle

The original fixed-presentation hypothesis holds, I is nonzero, and Q has
three vertices. Therefore the literal Conjecture 2.1 in arXiv:1709.05841v1 is
false.

By contrast, A0 is a gluing of B on the arrows x,y,c with the hereditary path
algebra on the arrows a,b, along their shared endpoint vertices. The two arrow
sets are disjoint, and their ideals together generate I0. Thus A, being
isomorphic to A0, is not minimal under the later intrinsic definition. The
construction exposes the presentation-dependence of the earlier definition;
it supplies no counterexample to the later conjecture about intrinsic gluing.

## Finite computational supplement

The adjacent author program `geometric_irreducibility_certificate.py` records
the two fixed quotient algebras over GF(3), their dimensions, Loewy lengths,
projective radical layers, and the vanishing of the relations after the two
arrow substitutions. The all-field statement, all-dimension geometric
irreducibility, and quantification over all relation-generating sets are proved
above and are outside the scope of that finite certificate.


## Source and current-status appendix

# Source and status screen: the fixed-presentation minimality conjecture

Date: 2026-09-27. Agent: /root. This is source/eligibility work, not a review
of the constructing agent's mathematical argument.

## Exact recorded target and the later change of definition

The allocated target is the formal conjecture `conj:main` in Grzegorz
Bobiński and Jan Schröer, *Algebras with irreducible module varieties I*,
arXiv:1709.05841v1 (2017), source `arxiv-source.tex:723–727`.
It states that a minimal geometrically irreducible presentation A=KQ/I with
I nonzero has at most two vertices. The paper's definition at lines658–675
quantifies over all sets of relations generating the fixed ideal I: their
supports cover Q and every partition of a generating set has overlapping
arrow supports. Its relation/support convention is at lines572–584.
The ground field is algebraically closed. The version history was checked:
v1 remains the only arXiv version.

The exact formal excerpt was already recorded in entry144 of
`.research-scratch/homological-implications/2026-09-27-ninth-campaign/papers/local-formal-conjectures.json`,
with the versioned source and locator, before the twentieth campaign renewal.
The constructing agent's internal thread/index check found no matching closure
or separate allocation. The target was selected locally, not discovered from
an external search. The recorded source and pool hashes are preserved in
`source-artifacts.json` alongside this screen.

**The later conjecture is different.** In *Algebras with irreducible module
varieties II: Two vertex case*, arXiv:1801.03677v1, source180–193, an algebra
is a gluing if it is Morita equivalent to an arrow-disjoint gluing, and is
minimal when no such presentation exists. This is an intrinsic condition.
The introduction of Bobiński–Zwara, arXiv:2311.06173v2, source82, retains
that intrinsic gluing conjecture and recalls the no-shortcuts result.
The current construction is expressly a refutation of the 2017 fixed-
presentation formulation only; it is not a counterexample to the later
intrinsic classification. No inference from one definition to the other is
made. No earlier explicit refutation of the 2017 formulation was located in
the screened sources. The change in definition is recorded as known literature,
not presented as a new discovery or as a settlement of the intrinsic conjecture.

The publication of paper I is *Advances in Mathematics*343(2019),624–639,
DOI10.1016/j.aim.2018.11.024. The source-only helper acquired its exact version
of record from the public ITB institutional library and visually checked
Section2.3, p.629. The published definition explicitly quantifies over
**every presentation** A=KQ/I. Its Outlook, p.639, gives the classification
conjecture under that stronger definition. Thus this qualification is already
present in the published paper I, not merely in later followups. The present
example does not refute the published conjecture. The helper's full acquisition
provenance and locators are appended to the durable note. This successful
acquisition supersedes the root's unsuccessful publisher access attempts.

## Named positive ingredient

Bobiński–Zwara, *Two vertex geometrically irreducible algebras*,
arXiv:2311.06173v2, Theorem1.1, source96–110, includes A(1,2,1).
The standing field at80 is algebraically closed of arbitrary characteristic;
source138 identifies geometric irreducibility with irreducibility of every
fixed-dimension-vector representation variety. These are the exact named
inputs in the author's construction; the source scope was matched, without
rechecking the construction. Its original notation and signs are retained in
the source; the author records the change of one loop's sign.

The earlier Bobiński paper III, arXiv:1810.12391v1, source117–130, also proves
the A(m,1) family geometrically irreducible and discusses the gluing conjecture.
It supplies supporting provenance, rather than an independent audit.

## Forward citations and current status

The completed command was:

```
uv run python tools/reference_citations.py arxiv:1709.05841v1 --json
```

Raw output is `bs-citations.json` alongside this screen. Semantic Scholar
resolved the correct title, authors and DOI, identity
`6c4a36d86efc45dc0725109a3eec5d5f9387b468`, retrieving6/6 records.
OpenAlex resolved the correct journal identity `W2754169987`, retrieving5/5.
The merged list contains six distinct works. Both providers completed after
transient Semantic Scholar429 retries. Completion concerns those provider
graphs, not all literature.

| Citing work | Exact scope screened |
| --- | --- |
| Bobiński–Schröer II, arXiv:1801.03677v1 | Primary TeX180–193 changes minimality to intrinsic gluing; the no-shortcuts theorem does not cover a shortcut construction. The distinction is substantive and explicitly preserved. |
| Bobiński III, arXiv:1810.12391v1 | Primary TeX117–130 concerns the same gluing classification and proves geometric irreducibility of the A(m,1) family. No fixed-presentation counterexample or full intrinsic closure located. |
| Bobiński–Zwara, arXiv:2311.06173v2, DOI10.1016/j.jpaa.2024.107707 | Primary introduction82 states the intrinsic conjecture; Theorem1.1 completes only the two-simple classification. This is also a construction ingredient. |
| Kinser–Lőrincz, arXiv:1810.10997v4, DOI10.1017/S1474748021000219 | Current final version's abstract and primary TeX560–581 concern node splitting, normality and singularities of components; fixed-presentation minimality is not the subject. No matching target closure located in this scoped reading. |
| Čmrlec, arXiv:2410.18992v1, DOI10.1016/j.jpaa.2026.108388 | Current preprint introduction and TeX86–98 cite the stratification method for a different family of local truncated algebras. No minimal-presentation or intrinsic gluing closure found. Journal bibliographic record is current; separately typeset full text was not checked. |
| Magaña–Ngo, DOI10.1007/s40306-021-00457-8 | Official publisher abstract describes mixed commuting varieties of nilpotent3×3 matrices. Full text is subscription-only and was not accessed; this is an abstract-level screen, not theorem verification. |

Version histories for the five arXiv works were checked against official pages.
Only supporting/current-status sources for the already selected target were
fetched. Newly fetched sources do not enlarge the conjecture pool.

Focused public searches included the exact title with minimality,
`"minimal geometrically irreducible" conjecture counterexample`,
`"Bobiński" "Schröer" "minimal" "presentation"`,
`"1709.05841" "counterexample"`, and
`"geometrically irreducible algebras" "correction"`.
They produced the original papers, known followups and unrelated matches,
with no exact previous presentation-dependent refutation found. Search-engine
recency labels were not treated as publication dates. Publication priority is
not certified; the access limits above and the changed later definition are
material qualifications.


## Published-source comparison by the source-only helper

# Bobiński–Schröer I: published-definition check

Source-only task authorized by the parent, 2026-09-27. No candidate proof,
construction, or certificate was inspected or audited.

## Outcome

The 2019 version of record was acquired from the public ITB digital library
and visually checked. It **changes the quantifier in the minimality
definition**: published Section 2.3, page 629, starts by requiring the
condition for each presentation A=KQ/I. The 2017 arXiv text did not contain
this universal presentation quantifier.

The published paper's final Outlook, page 639, states the classification
conjecture for an algebra that is minimal in this published sense and whose
quiver has a loop. The proposed list is the truncated polynomial rings and
B(m,2), B(m,m). Thus a result about only fixed-presentation minimality
cannot be advertised as a refutation of the published conjecture without
establishing its stronger hypothesis.

## Acquisition and identity

Paper: G. Bobiński and J. Schröer, *Algebras with irreducible module varieties I*,
Advances in Mathematics 343 (2019), 624–639.
DOI: https://doi.org/10.1016/j.aim.2018.11.024.

Public institutional record:
https://digilib.itb.ac.id/gdl/view_data/algebras-with-irreducible-module-varieties-i/Algebras-with-irreducible-module-varieties

The institution's displayed attachment is explicitly marked PUBLIC:
`2019_EJRNL_GRZEGORZ_BOBINSKI_1.pdf`, file 155517. Its normal public download
button calls `https://digilib.itb.ac.id/gdl/generate_token/155517`, opens
the returned public PDF viewer, and that viewer's data-url provides the
PDF stream. The paper was downloaded through this displayed public route;
no authentication, permission bypass, author contact, or citation-provider
job was used.

Preserved original:
`references/items/papers/bobinski-schroer-2019-irreducible-I/original/itb-published.pdf`

363122 bytes; SHA256:
`f490e275fdf5d7a3cdd8a22fe6ca7a9232d99e5a1880dc4f49dbfed349c7c164`.

The first page has the correct publisher journal header, authors, DOI,
pagination, and article history: received 2017-09-25, revised 2018-09-19,
accepted 2018-11-19, online 2018-12-05. The original contains 16 PDF pages.

## Exact locators and derivatives

Published definition: PDF page 6 = printed page 629, Section 2.3.
Prepared text:
`references/derived/text/bobinski-schroer-2019-irreducible-i.txt`, lines250–256.
Rendered and visually checked:
`bs-published-pages/itb-published_p6.png` in this directory.

Published conjecture: PDF page 16 = printed page 639, Section 7, Outlook.
Prepared text:
`references/derived/text/bobinski-schroer-2019-irreducible-i-final.txt`,
lines136–141. It uses the word conjecture in prose; it is not numbered.

Preprint comparison:
`references/items/arxiv/1709.05841v1/source/arxiv-source.tex`,
minimality paragraph starting at line658 and formal Conjecture around723.

Preparation used the repository utilities:

    uv run python tools/prepare_reference.py references/items/papers/bobinski-schroer-2019-irreducible-I/original/itb-published.pdf --slug bobinski-schroer-2019-irreducible-I --pages 1-6
    uv run python tools/prepare_reference.py references/items/papers/bobinski-schroer-2019-irreducible-I/original/itb-published.pdf --slug bobinski-schroer-2019-irreducible-I-tail --pages 7-9
    uv run python tools/prepare_reference.py references/items/papers/bobinski-schroer-2019-irreducible-I/original/itb-published.pdf --slug bobinski-schroer-2019-irreducible-I-final --pages 13-16
    uv run python tools/render_pdf_pages.py --pdf references/items/papers/bobinski-schroer-2019-irreducible-I/original/itb-published.pdf --pages 6-7 --out-dir .research-scratch/homological-implications/2026-09-27-twentieth-campaign/homological/bs-published-pages --dpi 160

The ScienceDirect PDF route returned 403. The UMK author's publication list
linked only to the DOI. An older Benson local-library filename search did
not find this title. These failed access routes are superseded by the
successful public institutional acquisition above.


## Frozen author handoff and computational provenance

# Constructing handoff: fixed-presentation minimality

Author: `/root/fresh_candidates`, 2026-09-27.

## Final assertion and limitation

The fixed presentation

```
Q: x:1->1, y:2->2, c:1->2, a:1->3, b:3->2,
I=(x²,y²,xc-cy+xab-aby)
```

is a counterexample to the literal 2017 arXiv:1709.05841v1 Conjecture 2.1,
using that version's fixed-presentation definition of minimality. This holds
over every algebraically closed field. The quotient is connected, has dimension
15 and three simple modules, and is geometrically irreducible in every dimension.
For every generating set of this fixed ideal, some relation uses all arrows.

The same algebra is isomorphic to an intrinsically nonminimal gluing. Therefore
the later intrinsic gluing conjecture in arXiv:1801.03677v1 is NOT refuted.
The full journal version of paper I has not been examined by this agent.
Root handles the exact-source/current-target eligibility comparison and novelty
screen. No publication-priority assertion is made.

## Author status and files

The argument in `proof.md` is complete within the explicitly limited scope;
the constructing author knows no remaining mathematical gap. This is not an
independent audit, root recheck, or owner check. Normal author construction and
fixed-certificate verification were performed. Root may transfer the proof
without mathematically rewriting it, adding its separate source-status appendix.

All files in this handoff are beneath
`.research-scratch/homological-implications/2026-09-27-twentieth-campaign/fresh/`:

| File | SHA256 |
| --- | --- |
| `proof.md` | `848a4b91a490762daece4ebda0d9c9d1babf2d4f0bb5ec2e9cc42bad1e9df3c5` |
| `geometric_irreducibility_certificate.py` | `579bd91558a2ac9a065e63007798262d133786e9db0754373d89113429ec08c1` |
| `certificate.json` | `8816dfe8cc6530399ba397d2007d151bc5b1569d701f2398f69bd36e87cdcf76` |

No canonical file was edited, no commit was made, and this agent produced no
`data/` files. The JSON above is the only machine-generated local data artifact.

## Exact computation

Backend: source-faithful Rust QPA Python binding, package `qpa-rust 0.1.0`;
Python 3.12.11; field GF(3); right modules; path products follow traversal order.
There is no random input. Preflight passed before the first QPA probe:

```bash
uv run python tools/research_preflight.py --profile qpa
```

The reported engine root was `<local-path>`; the GF(5)
truncated-algebra smoke computation passed. No engine revision gate was used.

Certificate generation and author verification both exited zero and printed
PASS:

```bash
uv run python .research-scratch/homological-implications/2026-09-27-twentieth-campaign/fresh/geometric_irreducibility_certificate.py generate .research-scratch/homological-implications/2026-09-27-twentieth-campaign/fresh/certificate.json
uv run python .research-scratch/homological-implications/2026-09-27-twentieth-campaign/fresh/geometric_irreducibility_certificate.py check .research-scratch/homological-implications/2026-09-27-twentieth-campaign/fresh/certificate.json
```

Both command-line arguments are required. There is no default path. Generate
creates the parent directory if necessary and writes its timestamped JSON to
the supplied path; check reads that file, validates its fixed schema and input,
recomputes only the two fixed algebras, and compares the recorded exact outputs.
It does not redo any discovery search. Relocating the script and certificate
only requires replacing their path arguments.

Generation timestamp: `2026-09-27T11:00:14.542013+00:00`.

Both fixed algebras have dimension 15, Loewy length 5, and right projective
dimension vectors `[[2,6,2],[0,2,0],[0,2,1]]`. The radical layer vectors are

```
P1: [1,0,0], [1,1,1], [0,2,1], [0,2,0], [0,1,0]
P2: [0,1,0], [0,1,0]
P3: [0,0,1], [0,1,0], [0,1,0].
```

The certificate additionally checks `xaby != 0` and the three defining relations
after each inverse arrow substitution. It certifies those fixed finite-field
calculations only. The symbolic proof, rather than this certificate, supplies
all-field admissibility, all-dimension geometric irreducibility, and minimality
for every generating set of I.

## Exact source dependencies

1. **Original target and definition.** Bobiński–Schröer,
   *Algebras with irreducible module varieties I*, arXiv:1709.05841v1.
   Local `source/arxiv-source.tex:658–676` defines fixed-presentation minimality;
   `723–727` is the formally labelled target. Official arXiv version history was
   checked: v1 is the only arXiv version. Existing-target selection record:
   ninth-campaign `papers/local-formal-conjectures.json`, entry 144 (zero-based).
2. **All-dimension irreducibility input.** Bobiński–Zwara,
   *Two vertex geometrically irreducible algebras*, arXiv:2311.06173v2.
   The latest arXiv version is v2, revised 6 May 2024. Source line 80 states
   algebraically closed field of arbitrary characteristic; `85–92` defines
   `A(n,m,l)`; Theorem 1.1 at `96–110` includes `A(1,2,1)`; line 138 explicitly
   passes to all dimension-vector representation varieties. Changing one loop's
   sign identifies the needed B. This is a proved ingredient, not a prior
   resolution of the fixed-presentation target.
3. **Later stronger definition.** Bobiński–Schröer,
   *Algebras with irreducible module varieties II: Two vertex case*,
   arXiv:1801.03677v1 (only arXiv version). Source `179–193` defines gluing up to
   Morita equivalence, defines intrinsic minimality, and states the related
   conjecture. Our example does not satisfy this definition. The later
   Bobiński–Zwara introduction (line 82) also refers to this intrinsic conjecture.

Parent owns the provider forward-citation output and current publication
comparison. The mathematical handoff should be combined with that separate
eligibility record before any assertion that an active campaign target has
been closed. In particular, it must never be summarized as a refutation of the
current intrinsic gluing classification conjecture.

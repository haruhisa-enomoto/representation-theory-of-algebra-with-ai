# A finite heart does not force all bounded hearts to be finite

Date: 2026-09-27T19:19:47+09:00
Agent: /root
Constructing author: /root/homological_candidates
Source eligibility screen: /root/paper_candidates
Status: proved/agent; Broomhead–Pauksztello–Ploog Conjecture 2.7(iii) refuted;
not independently audited or owner-checked.

## Outcome and provenance

Over every finite field, an eight-dimensional connected algebra A of global
dimension 2 has a standard heart with exactly ten indecomposable isomorphism
classes. Its bounded derived category is discrete with respect to that heart,
yet contains another bounded heart with infinitely many indecomposables.
This is a refutation of the stated arbitrary-field conjecture. No conclusion
about its other parts or an algebraically closed variant is asserted.

The target was already recorded in commit `4c4e6c24f`,
`threads/homological-implications/OPEN-RESOLUTION-CAMPAIGN.md:941–945`,
before the owner's restriction to existing repository targets. The precise
candidate was in the seventeenth campaign's scratch handoff. The present
selection therefore did not expand the conjecture pool through web discovery.

The complete constructing proof, source-only screen and author handoff below
are preserved unchanged. Their mathematical arguments were not independently
rechecked by the lead. Structural checks verify transfer integrity and records
only. The [reproduction manifest](../../../results/homological-implications/bpp-finite-heart-counterexample.md) identifies the copied
program and local certificate, their hashes and actual author-run checks.

## Frozen constructing proof

# A finite heart and an infinite heart in one discrete derived category

Author: `/root/homological_candidates`, 2026-09-27.

Evidence: complete constructing-agent argument (`proved/agent`), with a fixed
F₂ QPA certificate. It has not been independently audited or owner-checked.
This note contains the author's proof, not a manuscript or a review of another
agent's argument.

## Target and scope

Broomhead–Pauksztello–Ploog, *Discrete triangulated categories*,
arXiv:1512.01482v3, Conjecture 2.7(iii), asserts that if a Hom-finite
Krull–Schmidt triangulated category D is discrete with respect to a bounded
heart H and H has only finitely many indecomposable objects, then every bounded
heart in D has only finitely many indecomposable objects.

The ground field in the source is arbitrary: `source/dtc.tex`, line 134,
fixes a field without an algebraic-closure or infinitude hypothesis.
Definition 2.1, lines 235–245, gives the heart-discreteness definition, and
line 263 defines a finite heart by finiteness of its indecomposable isomorphism
classes. The formal conjecture is at lines 364–372. The discussion of
Vossieck's original algebraically closed setting at line 253 is not a
restriction on this conjecture. The paper explicitly discusses finite fields
both in Remark 1.3(3) and in its final examples.

**Theorem.** Over every finite field k there is an eight-dimensional connected
algebra A of global dimension 2 such that D = Db(mod A) is discrete with
respect to H = mod A, H has exactly ten indecomposable isomorphism classes,
and D has another bounded heart H′ with infinitely many indecomposable
isomorphism classes. Consequently Conjecture 2.7(iii), with its stated field
scope, is false.

Here `mod` means finite-dimensional right modules. Paths are written and
multiplied from left to right. No conclusion is claimed about a version
restricted to algebraically closed fields. The theorem refutes part (iii);
it does not assert a refutation of the other parts of Conjecture 2.7.

## 1. The algebra and its ten indecomposables

Let Q have vertices 1, 2, 3, 4 and arrows

```
a: 1 → 2,    b: 1 → 3,    c: 2 → 4,    d: 3 → 4.
```

Set A = kQ/(ac, bd). These are all the length-two paths, so the radical of A
has square zero and dim_k A = 4 + 4 = 8. The quiver is connected, so A is
connected. Write S_i for the simple module at i and P_i = e_i A.

The indecomposable A-modules, over any field, are precisely:

1. the four simples S_1, S_2, S_3, S_4;
2. the four arrow modules, with k at the two endpoints of one arrow, its
   map the identity, and zero vector spaces elsewhere;
3. the outgoing fork, with dimension vector (1,1,1,0) and a = b = 1;
4. the incoming fork, with dimension vector (0,1,1,1) and c = d = 1.

Here is an elementary completeness argument. An A-module consists of vector
spaces V_i and maps a, b, c, d with c∘a = 0 and d∘b = 0. Choose vector-space
complements V_2 = im(a) ⊕ W_2 and V_3 = im(b) ⊕ W_3. The representation is
the direct sum of

```
(V_1, im(a), im(b), 0; a, b, 0, 0)
```

and

```
(0, W_2, W_3, V_4; 0, 0, c|W_2, d|W_3).
```

These are representations of an outgoing and an incoming two-arrow fork.
For completeness, an outgoing fork f:V→U, g:V→W decomposes into the six
usual one-dimensional-support fork representations by elementary linear
algebra. Put C = ker(f)∩ker(g), choose complements A_0 and B_0 with
ker(g) = C⊕A_0 and ker(f) = C⊕B_0, and choose a complement D_0 to
ker(f)+ker(g) in V. Then

```
V = C ⊕ A_0 ⊕ B_0 ⊕ D_0,
im(f) = f(A_0) ⊕ f(D_0),
im(g) = g(B_0) ⊕ g(D_0).
```

Both restrictions of f and g to D_0 are injective. Choosing bases in these
summands and in complements to im(f) and im(g) splits the fork into copies
of its three simples, its two arrow representations and its full fork.
Dualizing vector spaces gives the corresponding decomposition of an incoming
fork. Applying these decompositions to the two displayed summands gives
exactly the ten representations listed above.

Every listed representation is indecomposable: its nonzero spaces are
one-dimensional, its nonzero arrow maps connect its support, and therefore
every endomorphism is a common scalar on that support. Its endomorphism ring
is k. The ten dimension vectors are different, so the ten representations
are pairwise nonisomorphic. This proves the complete count, over any field.

## 2. Global dimension and simple Ext groups

The following are minimal projective resolutions:

```
0 → P_4 ⊕ P_4 → P_2 ⊕ P_3 → P_1 → S_1 → 0,
0 → P_4 → P_2 → S_2 → 0,
0 → P_4 → P_3 → S_3 → 0,
S_4 = P_4.
```

For the first resolution the map P_2⊕P_3→P_1 sends the two generators
to a and b. Its kernel is rad(P_2)⊕rad(P_3), the two copies of S_4.
The injections of P_4 into P_2 and P_3 send its generator to c and d.
All images of nonaugmentation differentials lie in radicals. In particular,
the simple projective dimensions are (2,1,1,0), and gldim A = 2.

Applying Hom_A(-,S_j) to these minimal resolutions produces zero
differentials. Consequently, apart from Hom_A(S_i,S_i)=k, the nonzero
simple Ext groups are exactly

```
Ext¹(S_1,S_2) = k,    Ext¹(S_1,S_3) = k,
Ext¹(S_2,S_4) = k,    Ext¹(S_3,S_4) = k,
Ext²(S_1,S_4) = k².
```

All higher Ext groups vanish. Thus Ext^p(S_i,S_j) has a basis indexed by
the length-p paths from i to j in Q.

The two products along the diamond are linearly independent in
Ext²(S_1,S_4). Indeed, the short exact sequence

```
0 → S_2 ⊕ S_3 → P_1 → S_1 → 0
```

gives the dimension-shifting isomorphism

```
Ext¹(S_2 ⊕ S_3,S_4) → Ext²(S_1,S_4).
```

On the two direct summands this sends a generator of Ext¹(S_2,S_4),
respectively Ext¹(S_3,S_4), to its Yoneda product with the corresponding
class in Ext¹(S_1,S_2), respectively Ext¹(S_1,S_3). The connecting map is
an isomorphism and its domain is k⊕k, so the two products are nonzero and
independent. This also specifies the multiplication needed below, rather
than only the dimensions of the Ext groups.

## 3. A tilting object with hereditary endomorphism algebra

Set h_1=0, h_2=h_3=1, h_4=2, and put

```
T = S_1 ⊕ S_2[1] ⊕ S_3[1] ⊕ S_4[2]
```

in D = Db(mod A). If T_i=S_i[h_i], then

```
Hom_D(T_i,T_j[m]) = Ext_A^(h_j + m − h_i)(S_i,S_j),
```

with negative Ext interpreted as zero. Every path from i to j has length
h_j−h_i. The calculation in Section 2 therefore shows that
Hom_D(T,T[m])=0 for every m≠0. Each S_i is a shift of a direct summand of
T. Composition series generate all finite-dimensional modules from the
simples, and bounded truncation triangles generate D from those modules.
Thus thick(T)=D. Because gldim A=2, all T_i are perfect and T is a tilting
complex in Kb(proj A).

Use the ordinary composition convention for B=End_D(T): the product of
endomorphisms f and g is f∘g. Then e_j B e_i is Hom_D(T_i,T_j). The
degree-zero endomorphisms therefore give arrows opposite to those of Q
when B is expressed with the left-to-right path multiplication convention.
By the Yoneda-product calculation there are no relations between the two
length-two paths. Sending the four arrows to the corresponding nonzero
Ext¹ classes gives

```
B ≅ k Q^op.
```

This is an isomorphism: the four idempotents, four arrows and two independent
length-two products form a basis on both sides. In particular dim_k B=10.
The quiver Q^op is finite and acyclic, so B is hereditary and gldim B=1.

We use Rickard's tilting theorem in the following precise form: a tilting
complex T in Kb(proj A) whose endomorphism ring is B yields an equivalence
Kb(proj A) ≃ Kb(proj B). The primary source locator is Jeremy Rickard,
*Derived equivalences as derived functors*, J. London Math. Soc. (2) 43
(1991), 37–48, Theorem 1.1(d)⇔(e), printed p.38. The source uses right
modules (printed p.37), as we do. The local prepared text is
`references/derived/text/rickard-1991-derived-functors.txt`, page marker 2;
its original is the Benson file
`maths-papers/r/rickard/derived-equivalences-as-derived-functors.pdf`.

Since A and B both have finite global dimension, their perfect categories
are their bounded derived categories of finite-dimensional modules. We
obtain a triangle equivalence

```
F: Db(mod A) → Db(mod B).
```

Only existence of this equivalence is needed. There is no assumption that
a choice of endomorphisms in the homotopy category has already supplied a
strict bimodule model for T.

The inverse image H′=F⁻¹(mod B) of the standard heart is the heart of the
transported bounded t-structure. The restriction F:H′→mod B is an exact
equivalence of abelian categories, so it preserves indecomposable objects
and their isomorphism classes.

## 4. Infinitely many indecomposables in the second heart

Write the arrows of Q^op as

```
a*:2→1,    b*:3→1,    c*:4→2,    d*:4→3.
```

For every integer r≥1, define a right B-module N_r with k^r at every
vertex, the identity map on a*, b*, c*, and the single nilpotent Jordan
block J_r on d*. There are no relations to check.

An endomorphism of N_r is a quadruple of linear maps, one at each vertex.
Compatibility with the three identity arrow maps forces all four maps to
be one matrix X. Compatibility with d* is exactly XJ_r=J_rX. A single
Jordan block is cyclic; identifying its vector space with k[t]/(t^r),
with t acting as J_r, identifies its commuting endomorphisms with

```
End_B(N_r) ≅ k[t]/(t^r).
```

This ring is local over every field. Hence N_r is indecomposable. The
dimension vector (r,r,r,r) distinguishes the different N_r. It follows
that mod B, and therefore H′, contains infinitely many indecomposable
isomorphism classes. This is a proof for every r, not an extrapolation
from a finite computation.

## 5. Discreteness over a finite field

Now assume that k is finite. The category D is k-linear, Hom-finite and
Krull–Schmidt, as the bounded derived category of a finite-dimensional
algebra of finite global dimension. The standard t-structure is bounded
and has heart H=mod A.

Identify K₀(D)=K₀(H)=Z⁴ using the simple classes. The class of an
A-module is exactly its dimension vector. For any fixed dimension
vector there are only finitely many A-modules up to isomorphism: there
are only finitely many possible arrow matrices over k, and the relations
select a subset of this finite set.

Let v:Z→K₀(D) be any function. We prove finiteness of the set of objects
X, up to isomorphism, satisfying [H^i(X)]=v(i) for all i. If v has infinite
support or a value that is not a nonnegative dimension vector, no such
bounded object exists. Otherwise there are only finitely many choices for
each cohomology module and only finitely many relevant degrees.

Fix one such finite sequence of cohomology modules. Induct on the length
of its supporting interval. A complex with a single nonzero cohomology
module is its corresponding shift. At an induction step the truncation
triangle has the form

```
L → X → H^n(X)[−n] → L[1],      L=τ≤(n−1)X.
```

There are only finitely many possibilities for L by induction. For fixed
L and H^n(X), the last morphism belongs to the finite set
Hom_D(H^n(X)[−n],L[1]): this vector space is finite-dimensional and the
field is finite. Each such morphism determines its triangle middle term
up to isomorphism. Hence only finitely many X occur. The case of all-zero
cohomology contributes only the zero object. This proves precisely that
D is H-discrete in Definition 2.1 of the target source.

Combining this with Sections 1 and 4 proves the theorem: H is finite,
D is H-discrete, and the bounded heart H′ is infinite. The finite-field
specialization makes discreteness easy, but the assertion that finiteness
of a heart persists across bounded t-structures remains substantive and
is contradicted by these two hearts.

## 6. Author's finite certificate and its limits

The accompanying program `bpp_finite_heart_certificate.py` uses the
source-faithful QPA Rust port through its Python binding over F₂. It
constructs A from the displayed quiver and relations, checks dim A=8,
the four simple projective dimensions and their projective-resolution
terms, the complete Ext⁰/Ext¹/Ext² dimension matrices, and a complete
Auslander–Reiten knitting census of exactly ten indecomposables. It
also constructs B=kQ^op, checks dim B=10 and the simple projective
dimensions (0,1,1,1), and constructs N_1,…,N_4, checking indecomposability
and endomorphism-space dimensions 1,…,4.

The program checks a fixed instance; it performs no candidate search.
The Yoneda multiplication, tilting equivalence, H-discreteness and the
infinite family are established in the written proof. The finite QPA
checks alone do not assert those categorical or infinite-scope facts.
The full mathematical argument works over every finite field, whereas
the computational certificate has exactly its stated F₂ scope.

## Frozen source eligibility screen

# Broomhead–Pauksztello–Ploog Conjecture 2.7(iii): source and status screen

Prepared 2026-09-27 by `/root/paper_candidates`. This is a literature eligibility screen, not a review of the constructing agent's mathematics. No construction or certificate was inspected.

## Result and limits

The recorded target remains eligible within the completed search coverage: no matching prior resolution of Conjecture 2.7(iii) was located. Its printed scope includes arbitrary fields, hence finite fields. The closest later positive results impose algebraic closedness; Yao–Yang explicitly addresses part (iv), not part (iii).

This is not a certification of publication priority or exhaustive coverage. Semantic Scholar and OpenAlex returned all records they reported for their resolved identities, but indexing can omit work. Publisher-formatted full text of BPP's version of record was not accessed. The current arXiv version, explicitly described by its authors as the final version after referee report, and the separately downloaded Lancaster author manuscript both retain the conjecture with the same field scope.

## Existing repository target and ownership

The root agent established that this target was recorded before the owner's restriction to repository-recorded conjectures: commit `4c4e6c24f`, `threads/homological-implications/OPEN-RESOLUTION-CAMPAIGN.md:941–945`, with the earlier scratch handoff linked there. Its internal ownership/settlement check found no matching existing closure or separate allocation. The root's evidence is `../root/internal-target-eligibility.json`. This source screen relies on that internal check and performs no mathematical recheck of prior closures.

## Exact target and field conventions

Nathan Broomhead, David Pauksztello and David Ploog, *Discrete triangulated categories*, arXiv:1512.01482v3, Conjecture 2.7(iii), published in *Bulletin of the London Mathematical Society* 50 (2018), 174–188, DOI [10.1112/blms.12125](https://doi.org/10.1112/blms.12125).

The [official arXiv history](https://arxiv.org/abs/1512.01482) was checked on 2026-09-27. Version 3, dated 2018-02-13, is still current and its comment says it is the final version after referee report. The exact local TeX locator is `references/items/arxiv/1512.01482v3/source/dtc.tex:364–372`.

In mathematical terms, the assertion is: if a Hom-finite Krull–Schmidt triangulated category D is discrete with respect to a bounded heart H, and H has only finitely many indecomposable isomorphism classes, then every bounded heart in D has only finitely many indecomposable isomorphism classes.

Load-bearing source conventions:

- `dtc.tex:134` fixes an arbitrary field k. There is no algebraic-closedness hypothesis on this general setup or Conjecture 2.7.
- `dtc.tex:237–245` defines H-discreteness by finiteness of isomorphism classes for each function assigning Grothendieck classes to all H-cohomologies. It also defines the finite-hearts property.
- `dtc.tex:257–264` defines a finite heart as one with finitely many indecomposable isomorphism classes, distinct from mere abelian discreteness.
- `dtc.tex:208` expressly observes that Hom-finiteness over a finite field implies cone finiteness. The examples table includes the Kronecker category over a finite field. Thus finite fields are deliberately within the paper's general framework.
- `dtc.tex:253` separately explains Vossieck's original algebraically closed setting. That restricted comparison does not modify the general field fixed earlier or the conjecture's hypotheses.

### Separate author-manuscript comparison

The [Lancaster-hosted PDF](https://eprints.lancs.ac.uk/id/eprint/89801/1/dtc.pdf) was downloaded to `references/items/papers/bpp-discrete-triangulated-2018/original/dtc-author.pdf`. SHA256: `592ff6812ca847f53912f5a4b88a7c962083b0db8b93142aed0f8d8bf4e9da6f`.

This is an author-layout manuscript of 14 pages, not publisher-formatted journal pages. Its PDF metadata gives creation date 2017-11-29. The repository landing-page acceptance/version metadata was not obtained, so the file is called an author manuscript here rather than certified as the version of record. It was prepared using:

```text
uv run python tools/prepare_reference.py references/items/papers/bpp-discrete-triangulated-2018/original/dtc-author.pdf --slug bpp-discrete-triangulated-2018
```

The text derivative is `references/derived/text/bpp-discrete-triangulated-2018.txt`; preparation metadata is alongside it. The arbitrary-field setup is on manuscript page 3, and Conjecture 2.7 is on page 7, text lines 411–418. Part (iii) is unchanged. This was a text/source comparison; no visual proof audit is claimed.

## Forward-citation coverage

The constructor's completed query is preserved at `../homological/bpp-citations.json`. It resolved:

- Semantic Scholar: correct BPP title/authors, arXiv 1512.01482, DOI 10.1112/blms.12125, identity `0194d1f924a18667cd164e7c504d2eaa7c7eaa8c`; 11 reported and 11 retrieved, complete.
- OpenAlex: the corresponding Lancaster institutional record, identity `W3122109967`; 6 reported and 6 retrieved, complete. This is not a separately established exhaustive journal-DOI citation graph.

The merged output has 11 records, representing 9 distinct works. Yao–Yang appears as both preprint and journal article. The two Adachi–Mizuno–Yang titles are versions of arXiv:1708.08168: [the official v1 page](https://arxiv.org/abs/1708.08168v1) confirms the early title *Silting-discrete triangulated categories and contractible stability spaces*, while the current v3 is *Discreteness of silting objects and t-structures in triangulated categories*.

| Provider record(s) | Primary source screened and conclusion |
| --- | --- |
| 1. Fushimi–Xing, *A classification of derived-discrete graded algebras* | Current arXiv:2606.15274v1, `source/main.tex:98` assumes algebraic closedness. Lines 239–242 recall discreteness invariance between length hearts, citing AMY; this is distinct from finiteness of all indecomposable classes. Its newly resolved clock-condition conjecture is a different target. No matching closure of BPP 2.7(iii) in arbitrary-field scope found. |
| 2. Halpern-Leistner–Robotis, *Properties of deformed mass and phase functions* | Current arXiv:2606.00396v1. Its abstract and the BPP citation context at `source/main.tex:1364` concern mass/phase convergence and possible extensions from ADE categories to discrete categories. No finite-heart-conjecture closure found. |
| 3. Benitez–Costa, *From the homotopy category of projective modules over gentle algebras to poset representations* | Current arXiv:2501.09179v1, also journal DOI 10.1016/j.jalgebra.2025.10.047. Its main subject is the functor from a perfect category to a poset-representation category. `source/arxiv-source.tex:1070` assumes an algebraically closed field in the algebra section. Primary abstract and source context supply no matching finite-heart result. The separately typeset journal text was not accessed. |
| 4. Chang–Jin–Schroll–Wang, *On the tau-tilting finiteness and silting-discreteness of graded (skew-) gentle algebras* | Current arXiv:2512.24316v1 (official history rechecked). `source/arxiv_version__2_.tex:343` assumes algebraic closedness. The finiteness results concern graded gentle/skew-gentle categories; the derived-discreteness implication near line 311 cites known results. No full BPP 2.7(iii) closure found. |
| 5 and 7. Yao–Yang, *The equivalence of two notions of discreteness of triangulated categories* | Current arXiv:1811.03798v1 and journal DOI 10.1007/s10468-020-09991-9, *Algebras and Representation Theory* 24 (2021), 1295–1312. `source/arxiv-source.tex:283` assumes algebraic closedness; the main theorem at lines 691–692 compares two discretenesses for an ST-triple. Lines 859–883 establish cone-finiteness equivalences and expressly identify the result as BPP Conjecture 2.7(iv) in their setting. The official journal abstract agrees; journal full text was not accessed. |
| 6. Chao Zhang, *On the representation type of subcategories of derived categories* | Published paper DOI 10.1142/S0219498820500322, full publisher-layout PDF obtained from the author's university site. `references/derived/text/zhang-2019-representation-subcategories.txt:27` assumes algebraic closedness. The paper concerns characterizations of derived discreteness and Brauer–Thrall properties for subcategories, not bounded-heart finiteness. No matching closure found. |
| 8 and 9. Adachi–Mizuno–Yang, the two titles identified above | Current arXiv:1708.08168v3, DOI 10.1112/plms.12176. `source/arxiv-source.tex:1844–1873` is the closest relevant positive result: an ST-pair over an explicitly algebraically closed field, with a length heart having finitely many simples and relative discreteness. Its proof concludes finiteness of indecomposables in every bounded heart using second Brauer–Thrall. This is a meaningful restricted positive result, not a resolution covering finite fields. |
| 10. Kalck–Yang, *Derived categories of graded gentle one-cycle algebras* | Current arXiv:1611.01903v4, DOI 10.1016/j.jpaa.2017.11.011. The BPP reference at `source/arxiv-source.tex:229–234` is background on discreteness. The results describe specific graded gentle categories and their triangulated hulls. No matching general finite-heart statement found. |
| 11. Broomhead–Pauksztello–Ploog, *Discrete derived categories I: homomorphisms, autoequivalences and t-structures* | Current arXiv:1312.5203v2, DOI 10.1007/s00209-016-1690-1. `source/one-discrete.tex:92` fixes an algebraically closed field. The proposition labelled `prop:length` at lines 1152ff, with its interpretation at 1194, proves finite hearts for the specified derived-discrete algebras Lambda(r,n,m). This restricted earlier result motivates the later general conjecture; it does not settle it. |

All listed arXiv version histories were checked during this screen. The primary sources were acquired solely to check the existing BPP target, not to expand the conjecture pool. Source originals and hashes are recorded in `sources-manifest.json` alongside this note. The Chao Zhang PDF came from `https://math.gzu.edu.cn/_upload/article/files/ec/7f/8a964edc4e8b91645fed7953777b/7b3810b9-88f9-4827-94be-88f1d7d56f1d.pdf` and was processed by the repository preparation tool.

The root's complementary focused public status searches are recorded separately in `../root/public-status-screen.json`. Those searches found no exact prior resolution. The conclusion of this combined coverage is provisional eligibility, not proof of nonexistence of prior work.

## Frozen constructing-author handoff

# BPP finite-heart counterexample: constructing-author handoff

Prepared 2026-09-27 by `/root/homological_candidates` for `/root`.

## Outcome and scope

The complete author proof refutes Broomhead–Pauksztello–Ploog,
arXiv:1512.01482v3, Conjecture 2.7(iii), over **every finite field**.
For the radical-square-zero diamond A, dim A=8 and gldim A=2. Its standard
heart has exactly ten indecomposables and Db(mod A) is discrete relative
to that heart. A tilting object with shifts (0,1,1,2) has endomorphism
algebra B=kQ^op, a ten-dimensional hereditary algebra. Transporting mod B
gives a bounded heart containing indecomposables N_r for every r≥1.

No mathematical gap remains in the constructing author's argument. Evidence
status is `proved/agent`; independent audits, lead proof rechecks and owner
checking were not performed. This is a finite-field refutation of the
stated conjecture, not a result for an algebraically closed variant. Parts
(i), (ii) and (iv) are not claimed refuted.

## Frozen files

All files are currently under
`.research-scratch/homological-implications/2026-09-27-eighteenth-campaign/homological/`.
The proof, program and certificate are final and frozen for unchanged transfer.

| File | SHA256 |
| --- | --- |
| `proof.md` | `98be6655fbf5a969e109e90911e87a91ba4efb274318b936788a5da4fde5f2ff` |
| `bpp_finite_heart_certificate.py` | `6ccfdf3d90c162d3d9183115c36cbdb98adcae4773497d1b825f051d0a13644c` |
| `certificate.json` | `e925dd27d7c91c7a3752fde9e7d820e8acf47bf75be4c06bdc3c090b37519248` |

No canonical file, experiment, result summary, manuscript or commit was edited
by this agent. No `data/` output was created; the JSON is in scratch pending
root's durable transfer. Reference acquisition used the normal ignored source
workspace and its catalog.

## Exact computational scope and run

Backend: source-faithful QPA Rust port, Python package `qpa-rust` 0.1.0;
Python 3.12.11. Field: F₂. Modules are finite-dimensional right modules;
paths and row-vector actions are read left to right. Inputs are fixed and
deterministic, with no search or random seeds.

The program checks:

- A=kQ/(ac,bd), with Q the four-arrow diamond, dim A=8;
- simple projective dimensions (2,1,1,0), and exact projective-resolution
  dimension vectors through degree 3;
- the Hom, Ext¹ and Ext² matrices for all sixteen ordered simple pairs;
- a complete AR-knitting census of ten indecomposable modules, with no cap
  and with the queue exhausted;
- B=kQ^op, dim B=10 and simple projective dimensions (0,1,1,1);
- N_r for 1≤r≤4, including the explicit matrices, indecomposability and
  endomorphism-space dimension r.

The symbolic proof supplies all higher-r, all-finite-field, multiplication,
derived-equivalence, and discreteness assertions. The computation does not
claim those assertions by extrapolation.

The actual current-session preflight command, from repository root, was:

```text
uv run python tools/research_preflight.py --profile qpa
```

It returned:

```text
Research resource preflight (qpa)
[OK] Python QPA: <local-path> qpa-rust 0.1.0; GF(5) truncated-algebra smoke computation passed
```

The final successful author-run generation/verification command was:

```text
uv run python .research-scratch/homological-implications/2026-09-27-eighteenth-campaign/homological/bpp_finite_heart_certificate.py --output .research-scratch/homological-implications/2026-09-27-eighteenth-campaign/homological/certificate.json
```

It exited 0 and printed:

```text
PASS: wrote .research-scratch/homological-implications/2026-09-27-eighteenth-campaign/homological/certificate.json
GF(2): dim A=8, gldim A=2, 10 indecomposables; dim B=10, gldim B=1; N_1,...,N_4 indecomposable.
```

Every displayed invariant is an assertion in the program. Its optional
`--check` mode recomputes the fixed instance and compares mathematical data
with the stored certificate; it deliberately does not require an identical
backend version. A future replay command, **not additionally run in this
session**, is:

```text
uv run python .research-scratch/homological-implications/2026-09-27-eighteenth-campaign/homological/bpp_finite_heart_certificate.py --check .research-scratch/homological-implications/2026-09-27-eighteenth-campaign/homological/certificate.json
```

After transfer, replace the scratch program/output paths with root's durable
experiment/data paths. The program expects its working directory to be the
repository root, where it imports the maintained AR-knitting orchestrator.

## Source and eligibility handoff

Existing target record: `threads/homological-implications/OPEN-RESOLUTION-CAMPAIGN.md`
around lines 941–945, plus the seventeenth campaign's BPP scratch handoff.
Root owns the internal settlement/ownership evidence.

Exact target source: `references/items/arxiv/1512.01482v3/source/dtc.tex`.
The arbitrary-field setup is at line 134; definitions are at lines 235–264;
the formal conjecture is at lines 364–372. The current v3 is identified by
its authors as the final version after referee report. Citation data are in
`bpp-citations.json` in this directory: correct identities, Semantic Scholar
11/11 and OpenAlex 6/6, complete pagination, 11 merged records.

The complementary source-only screen is
`../papers/source-screen.md`, with its own manifest. It examined all eleven
records (nine distinct works), the current preprint and a separate Lancaster
author manuscript, and found no matching prior resolution. It records the
publisher-full-text access limit and the nonexhaustiveness of citation
indexing. No publication-priority certification is made. That source helper
did not inspect the construction or certificate.

The tilting input is Rickard, *Derived equivalences as derived functors*,
J. London Math. Soc. (2) 43 (1991), 37–48, Theorem 1.1(d)⇔(e), printed
p.38; right-module convention printed p.37. It gives the equivalence of
perfect categories, and finite global dimensions identify those categories
with the required bounded derived categories. The already-prepared primary
text is `references/derived/text/rickard-1991-derived-functors.txt`, page
marker 2. The original PDF hash recorded in its preparation metadata is
`4c400b434755ec09ed1229eeb2395d4f8d97699aa78186fe78d8dc0d06957068`.

Source-fetch and citation-provider slots have been released; no process is
running and no further source operation is pending with this agent.

## Durable paths and canonical implications

The source screen's historical scratch paths refer to material now preserved
in this note or in the following local data files:

- `data/homological-implications/bpp-finite-heart/certificate.json`;
- `data/homological-implications/bpp-finite-heart/forward-citations.json`;
- `data/homological-implications/bpp-finite-heart/source-artifacts.json`;
- `data/homological-implications/bpp-finite-heart/source-eligibility.json`.

The last file preserves both the internal existing-target check and the
root's focused public status queries. The source-artifacts manifest preserves
original-source hashes. These data are local and ignored by Git; regeneration
instructions and expected computational invariants are in the tracked manifest.

1. Record Claim 206, with the exact finite-field theorem and constructing-agent
   provenance, and add Conjecture 2.7(iii) to the settled-target index.
2. Complete the eighteenth renewed resolution goal. Preserve the standing
   repository-only selection rule and deferred independent audits.
3. Correct the umbrella's stale unallocated label for Marczinzik–Owens:
   the existing Boehmler–Marczinzik campaign remains owner-paused. No separate
   target was resumed. The existing Martínez–Mendoza Conjecture 3 fallback
   remains unresolved and unallocated; no new attack result is claimed.
4. No manuscript was edited. The scope of the finite computation is F₂ and
   the displayed four members of the infinite family; the author's symbolic
   proof supplies the unrestricted family and every-finite-field assertion.

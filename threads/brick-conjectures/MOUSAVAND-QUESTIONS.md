# Mousavand's brick-related conjectures and open problems

Date: 2026-10-04T15:17:57+09:00
Agent: /root

This inventory supplements [STATUS.md](STATUS.md) with questions from
Mousavand's papers with coauthors, research statement, public problem pages,
and related research announcements. It records exact questions and their
present evidence; the [claim catalog](CLAIMS.md) remains the authority for
established project results. The owner requested these additions on October 4.
The earlier campaign allocation is finite-size semibrick uniqueness. The owner
subsequently authorized a separate [brick no-gap campaign](BRICK-NO-GAP-CAMPAIGN.md).

Unless specified otherwise, k is algebraically closed, A is a basic connected
finite-dimensional k-algebra, and modules are finite-dimensional left modules,
counted up to isomorphism. Minimal brick-infinite means brick-infinite with
every proper quotient brick-finite. A generic brick is infinite-dimensional,
has a division endomorphism ring, and has finite length over that ring.

“Open” below means open in the inspected source and not resolved by the
checked thread records or inspected follow-ups. It is not an exhaustive
literature or unpublished-results certificate. Existing agent proofs retain
their evidence status; this inventory performs no independent proof audit.

## The eight Brick Lodge conjectures

The November 22, 2026 [Brick Lodge list](https://kaveh-mousavand.github.io/brick-lodge/open-conjectures.html) numbers the conjectures below. For items 1–7, fix a basic connected finite-dimensional algebra A over an algebraically closed field of any characteristic. Write n for the number of simple modules. Item 8 has its own categorical scope.

**Items 1, 2, 4, 5, 6 and 7 are equivalent.** For each fixed A, the six conditions in the middle column of those rows are equivalent, and each implies brick-infinitude. The common open implication asks whether brick-infinitude forces any of them. The equivalence is `proved/agent` and has passed an independent agent audit. Mousavand–Paquette supply the implication from a missing rational ray to a stable family, in arbitrary characteristic. [Network Claim 9 and audit](../brick-semibrick-bicompact/CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction), [Mousavand–Paquette, Theorem A](https://arxiv.org/abs/2609.31417v2).

| Lodge item | Condition at a brick-infinite A, or separate scope | Repository conclusion |
|---|---|---|
| 1. Demonet, g-vectors | A rational ray lies outside the support of the τ-tilting fan (E-infinitude). | Equivalent group |
| 2. Mousavand, second brick Brauer–Thrall | Infinitely many nonisomorphic bricks have one common dimension. | Equivalent group |
| 3. Mousavand, rigid bricks | Some brick B has Ext¹(B,B)≠0. This is the contrapositive of the site's all-bricks-rigid formulation. | Follows from item 2. The converse implication between conjectures is open. |
| 4. Enomoto, semibricks | There is an infinite set of pairwise Hom-orthogonal bricks, with no dimension restriction. | Equivalent group |
| 5. Mousavand–Paquette, generic brick | There is an infinite-dimensional brick of finite length over its endomorphism division ring. | Equivalent group |
| 6. Stability, stable second brick Brauer–Thrall | Infinitely many nonisomorphic bricks of one dimension vector are stable at one integral weight. | Equivalent group |
| 7. Mousavand–Paquette, Hom-orthogonality | There are n+1 pairwise Hom-orthogonal bricks, equivalently an infinite family of pairwise Hom-orthogonal nonzero modules of one dimension. | Equivalent group. The equivalence of the first two clauses is proved. |
| 8. Sentieri, local brick-finiteness | In an abelian length category, wide generation of all torsion classes and wide cogeneration of all torsion-free classes should force finitely many bricks through each simple composition factor. | Proved in finite rank, including mod A. The infinite-rank question remains open. [Source and partial results](STATUS.md#related-results-and-open-questions). |

The reverse direction in item 7 also explains how an infinite semibrick in item 4 can lead to bounded dimension. Choose n+1 bricks from it. Their composition vectors are dependent in ℤⁿ. Split an integral relation into its positive and negative parts. The corresponding direct sums X and Y have the same nonzero class and Hom(X,Y)=0 by orthogonality. Network Claim 9 produces a missing integral weight. Mousavand–Paquette then give a stable family at one weight and one dimension vector. Distinct bricks in that family are Hom-orthogonal. Conversely, an infinite orthogonal family of nonzero modules of one dimension contains two of the same vector, so the same argument starting from X,Y applies even if the modules were not assumed bricks. Ordinary dimension in item 2 suffices because only finitely many dimension vectors have a given total dimension. [Proof of the equal-class criterion and the fixed-dimension implication](../brick-semibrick-bicompact/notes/2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md).

For item 3, a rigid module has an open orbit. Each fixed-vector representation variety has finitely many irreducible components, hence only finitely many rigid orbits. Thus item 2 would give *infinitely many* nonrigid bricks, proving even the cofinite-rigidity version in the [status map](STATUS.md#brick-brauer-thrall-and-neighboring-questions). A single nonrigid brick can occur even in finite representation type. The simple over k[ε]/(ε²) has a nonsplit self-extension. We have no deduction of the six conjectures from item 3. For item 8, wide generation of torsion classes is a different condition from functorial finiteness of all wide subcategories in network Claim 9. [Sentieri's finite-rank theorem and general question](SOURCES.md#sentieri-wide).

The fixed-vector stable-brick assertion of Chindriș–Kinser–Weyman is therefore proved at agent level. A fixed-vector brick family suffices to obtain a stable family, possibly at a different vector. Lodge item 6 starts with brick-infinitude alone.

### Related questions in the earlier inventory

- **Finite-size semibrick uniqueness.** A semibrick of size n other than the ordinary simples also forces E-infinitude by network Claim 9. This criterion is separate from the wording of Lodge item 7.
- **Brick-directed geometry.** Uniqueness of a brick component and common enlargement of semistability regions remain open generally. [Geometric questions](STATUS.md#geometric-questions-for-brick-directed-algebras).
- **Explicit numerical test for brick-finiteness.** MP-GENERIC, TeX lines 1295–1297, asks for an explicit b(d,m) so absence of an infinite brick family of length below b forces finiteness for dimension-d, rank-m algebras. Claim 6 gives nonexplicit bounds. [Claim 66](notes/2026-12-23-161105-at-most-one-generic-brick-for-a-tame-minimal-brick-infinite-algebra.md) gives d(2d)^(m−1) as an explicit upper bound on a witnessing length for tame algebras that admit a fixed-dimensional family. The implication from brick-infinitude remains necessary.

## Additional conjectures and precise questions

### Coincidence of four tameness notions

**Refuted.** Mousavand–Paquette ask whether brick-tameness, g-tameness,
E-tameness and stable tameness coincide. Over every algebraically closed
field of characteristic zero, a basic connected 16-dimensional algebra is
stably tame and fails brick-tameness. Its curve bound descends to each stable
moduli space, while its elliptic family escapes rational parametrization.
[Claim 59](CLAIMS.md#59-stable-tameness-does-not-imply-brick-tameness) ·
[Lodge Question 1](https://kaveh-mousavand.github.io/open-questions.html) ·
[MP-SURVEY, §7, Figure 2, TeX lines 893–977](SOURCES.md#mp-survey).

Here brick-tameness concerns parametrization of almost all bricks of each
dimension vector by finitely many rational one-parameter families; g-tameness
means density of the tau-tilting fan; E-tameness means E(theta,theta)=0 for
every integral presentation class; stable tameness bounds nonempty stable
moduli spaces by dimension one. For E, the two presentations vary independently
and E is the minimum dimension of Hom(X,Y[1]) in the homotopy category.
These are the survey's definitions, not classical representation-tameness.
The survey already distinguishes wild brick-tame algebras from tame algebras.

### No gaps in brick dimensions in finite representation type

**Open.** If A is representation-finite and has a brick of k-dimension d>1,
must it have a brick of dimension d-1? Source:
[Lodge Question 2](https://kaveh-mousavand.github.io/open-questions.html),
attributed to Mousavand and publicly shared in September 2026; the page
lists no preprint for this question.

The owner allocated this exact question to the
[no-gap campaign](BRICK-NO-GAP-CAMPAIGN.md) on October 4, 2026.

Retain both basicness and representation-finiteness. This is distinct from
the [indecomposable no-gap thread](../no-gap-indecomposable-lengths/LEDGER.md):
an indecomposable of the desired length need not be a brick.
A [proof](notes/2026-10-17-231924-biserial-brick-accessibility-via-gentle-endpoints.md)
establishes brick accessibility and hence no-gap for all basic
representation-finite biserial algebras over algebraically closed fields
(Claim 52, `proved/agent`, subsequently accepted by an independent agent
audit). The [October 18 continuation](notes/2026-10-18-084202-brick-finite-special-biserial-accessibility-and-general-descent.md)
extends accessibility to brick-finite special-biserial algebras and their
central-radical extensions; the subsequent independent agent audit also
accepted this extension. The owner has resumed ordinary investigation of the unrestricted
question, which remains open.

### Does an infinite rigid semibrick force wildness?

**Strict version refuted, ordinary wildness open.** Suppose A admits an infinite semibrick S with Ext^1(B,B)=0 for
every B in S. Must A be wild? Must it be strictly wild? These are separate
strengths of the source's parenthetical “(strictly) wild”. Sources:
[Lodge Question 3(2)](https://kaveh-mousavand.github.io/open-questions.html)
and [Mousavand's MathOverflow question, part 2](https://mathoverflow.net/questions/513923/infinite-semibrick-consisting-of-rigid-modules).
The hypothesis does not require Ext^1(B,C)=0 for distinct members.

[Claim 67](notes/2026-12-23-161630-an-infinite-rigid-semibrick-over-a-brick-tame-wild-algebra.md) gives a negative answer for strict wildness even
with pairwise Ext¹ vanishing. Over every algebraically closed field
of characteristic zero a 16-dimensional wild but rationally brick-tame
algebra admits such an infinite semibrick. The status is proved/agent.

The existence part, Question 3(1), is already answered affirmatively at
`proved/agent` by [Claim 8](CLAIMS.md#8-an-infinite-ext-orthogonal-rigid-semibrick-in-global-dimension-two),
over algebraically closed fields of characteristic zero. It even supplies
pairwise Ext-one vanishing. That example does not settle necessity of wildness.
The Lodge's summary of MathOverflow incorrectly replaces existence of some
algebra by a statement about every brick-infinite algebra; the actual post
has the existential quantifier used here.

### Dense orbit property forces brick-finiteness

**Open.** If every irreducible component of every representation variety of
A has a dense base-change orbit, must A be brick-finite? Source:
[M-NONDISTRIBUTIVE](SOURCES.md#m-nondistributive), Conjecture 6.6(1),
TeX lines 1172–1180; field convention at 262 and 1081. The statement is
over algebraically closed fields; the recalled CKW results in that section
have their additional characteristic-zero hypothesis.

Conjecture 6.6(2), finiteness of bricks in each dimension implying finiteness
in total, is the already-recorded second brick BT. The first assertion is
a weaker consequence, not a new equivalent formulation. Kinser–Lara,
[arXiv:2204.02847v3](https://arxiv.org/abs/2204.02847v3), TeX lines 514–516
and 1515–1519, still discuss it as a consequence of their stronger conjecture.

### The full Hom-orthogonal formulation

The full three-way formulation is equivalent to second brick Brauer–Thrall. In the source order, (i) an infinite Hom-orthogonal family of one dimension and (ii) an (n+1)-element semibrick are now equivalent at each fixed algebra. The remaining implication is from (iii) brick-infinitude to either one. The [numbered Lodge comparison](#the-eight-brick-lodge-conjectures) gives the argument.

Sources include Mousavand's [research statement, p. 5](https://kaveh-mousavand.github.io/assets/docs/research-statement.pdf) and [MP-ORTH](SOURCES.md#mp-orth), TeX lines 227–241, 545–572 and 580–607.

### Two equal component classes imply equality of all three

**Open.** Let I, B, and T be, respectively, the sets of generically
indecomposable components, brick components, and generically indecomposable
tau-regular components of the representation varieties of A. If any two
of I, B, T coincide, must all three coincide?

Source: [MP-GEOMETRY](SOURCES.md#mp-geometry), TeX lines 1008–1027.
Equality is between sets over all dimension vectors. This differs from
the uniqueness question for brick-directed algebras at one fixed vector.
The subsequent theorem gives consequences of the hypothesis, not a general
answer to the question.

### Finiteness of generic bricks under minimality

**Yes in the tame case, proved/agent.** In fact a tame minimal
brick-infinite algebra has at most one generic brick, by
[Claim 66](notes/2026-12-23-161105-at-most-one-generic-brick-for-a-tame-minimal-brick-infinite-algebra.md). The [Cartan test](notes/2026-12-23-161105-the-cartan-form-and-homogeneous-brick-families.md) decides between zero and one
and determines the possible endolength. This answers the displayed
question in [MP-GENERIC](SOURCES.md#mp-generic), TeX lines 1308–1310.
Here “generic-brick-domestic” means finitely many generic bricks
up to isomorphism, as defined at lines 920–924. Existence from
brick-infinitude is a separate issue. The following question at
line 1312, finiteness for **arbitrary** minimal brick-infinite
algebras, remains open.

### Non-distributivity and unfaithful bricks under minimality

**Refuted.** A minimal brick-infinite algebra can be nondistributive and
have just five unfaithful bricks. The eight-dimensional example works over
every algebraically closed field. [Proof and exact count](notes/2026-11-18-094400-five-unfaithful-bricks-in-a-nondistributive-minimal-brick-infinite-algebra.md).

Mousavand–Paquette ask for the equivalence after Theorem 5.4 of
[Minimal (τ-)tilting infinite algebras](https://doi.org/10.1017/nmj.2022.28)
([MP-MINIMAL](SOURCES.md#mp-minimal), TeX line 743). The implication from
infinitely many unfaithful bricks to nondistributivity holds as before.

### Cardinalities of maximal chains of torsion classes

**Open.** Let k have infinite cardinality kappa and A be brick-directed.
Is A brick-infinite if and only if tors A has 2^kappa distinct maximal
chains, each of cardinality kappa, consisting of left modular elements?
Source: [AIMP-INFINITE](SOURCES.md#aimp-infinite), Remark–Question at
TeX lines 1284–1304. The unresolved direction is from brick-infinitude.

Brick-directed means there are no cycles of nonzero noninvertible maps
between bricks. A lattice element x is left modular when
(y join x) meet z = y join (x meet z) for every y<=z.
The question concerns torsion classes of modules, not arbitrary lattices.
Keep kappa=|k|; an infinite countable semibrick alone does not supply the
stated cardinality over every uncountable field.

## Further research problems stated in the sources

These are recorded as research problems, not sharpened into conjectures
that the authors did not formulate.

- **Classify minimal brick-infinite algebras by bound quivers**, in general
  and for the non-distributive subfamily. The distribution announcement,
  pages 8–9, states both objectives; MP-MINIMAL, line 744, reiterates the
  latter. The general classifications remain open in the inspected sources.
  MP-GENERIC's biserial classification is an existing solved restriction.
- **Count special biserial classes at fixed rank n.** Determine the numbers
  of isomorphism classes of minimal representation-infinite special biserial
  algebras with n simples, separated by tau-tilting finiteness; also determine
  the number of minimal tau-tilting infinite special biserial algebras with
  n simples. M-BISERIAL, TeX lines 2294–2300. The source allows arbitrary
  ground fields for special biserial algebras. These counting problems
  are distinct from deciding finiteness for each individual algebra.
  Answered at proved/agent by [Claim 61](notes/2026-12-23-155016-counting-the-two-minimal-infinite-types-of-special-biserial-algebras.md).
  [Counting node gluings](notes/2026-12-23-155016-counting-node-gluings-of-cycles-barbells-and-wind-wheels.md) gives the factorial asymptotic in the first case.
  The other two counts are both asymptotic to n² 2^n/32.
  [The first forty ranks](../../results/brick-conjectures/special-biserial-counts.md) were also computed.
- **Characterize brick-tameness versus brick-wildness using generic bricks.**
  MP-GENERIC, line 1302, explicitly proposes this problem without a precise
  necessary-and-sufficient condition. [Claim 62](notes/2026-12-23-160106-rational-brick-tameness-from-generic-bricks-and-two-incidence-tests.md) gives such a criterion via generic bricks over curves and their appearances at two parameters. [Claim 63](notes/2026-12-23-160106-one-rational-generic-brick-and-an-elliptic-family-in-dimension-four.md) shows that even the full list of generic endomorphism rings and endolengths cannot suffice alone. For strict wildness the [generic-brick criterion](../brick-semibrick-bicompact/notes/2026-11-18-075148-matrix-specializations-of-generic-bricks.md) gives an exact test via the free skew field on two generators. The implication from failure of rational brick-tameness to strict wildness is refuted in characteristic zero by [Claim 58](CLAIMS.md#58-an-elliptic-family-refutes-ringels-brick-tame-dichotomy).
- **Compare brick-domesticity and generic-brick-domesticity.** MP-GENERIC,
  lines 924–931, asks for further study of the relation between finitely
  many generic bricks and a uniform bound on the number of one-parameter
  brick families per dimension for tame algebras. The parameters and
  finiteness notions must not be identified without an argument.
  [Claim 64](notes/2026-12-23-160106-counting-brick-families-and-generic-bricks-for-tame-algebras.md) gives the exact relation. If g_d counts generic
  bricks of endolength d, the two measures are Σ g_d and sup g_d.
  All finite profiles with g₁=0 occur for connected gentle algebras.
  The bounded infinite-support case remains open here. [Claim 65](notes/2026-12-23-161105-the-cartan-form-and-homogeneous-brick-families.md) gives unbounded growth if a quotient has nonzero Cartan pairing on its indicated cone.
- **Classify spread-directed posets**, including infinite posets. Answered
  at proved/agent by [Claim 60](notes/2026-12-23-122202-spread-directedness-on-comparable-pairs.md). There is no cycle of nonzero
  noninvertible maps between connected spread modules iff the graph on
  comparable pairs with (a,b)→(c,d) for c≤b and a≰d is acyclic.
  See the [research statement, p. 6](SOURCES.md#mousavand-public).
- **Restricted tau-convergence route.** MP-E-INFINITE, TeX lines 196–211,
  asks which minimal brick-infinite g-tame algebras with almost all bricks
  faithful satisfy tau-convergence. The unrestricted assertion is false,
  as recorded below. The source proposes an investigation, not a proved
  general reduction to an automatic convergence property.

MP-GENERIC, line 1302, also relays a folklore conjecture attributed to
**Ringel**: does failure of brick-tameness force strict wildness? The [audited elliptic example](notes/2026-12-06-173257-six-negative-results-proof-audit.md#i-ringels-dichotomy) refutes this neighboring conjecture over every algebraically closed field of characteristic zero. The rigid-semibrick wildness question has a separate hypothesis.

## Source questions already answered by existing records

- **Infinite rigid semibricks:** Claim 8 supplies an affirmative existence
  answer and refutes finiteness even with pairwise Ext-one vanishing.
  Its status remains `proved/agent`, without an independent or owner check.
- **Linear endomorphism bound:** MP-GEOMETRY, TeX lines 892–893, asks whether,
  for each minimal brick-infinite A, some constant C_A bounds
  dim End(T) <= C_A dim T for all indecomposable tau-rigid T.
  This is **refuted**. The refutation is an unstated but
  [immediate consequence of the literature](notes/2026-10-04-161608-linear-endomorphism-bound-follows-from-the-literature.md):
  MP-GEOMETRY line 888 notes that a positive definite Cartan form rules out
  tau-convergence and that a positive answer would force tau-convergence,
  and MP-E-INFINITE Example 4.1 shows that Wang's minimal brick-infinite
  Omega_3 is not tau-convergent. Neither source states the refutation, so
  do not present it as a new answer. What is new here, at `proved/agent`, is
  the explicit faithful family of
  [brick-semibrick-bicompact:64](../brick-semibrick-bicompact/CLAIMS.md#64-positive-euler-minima-and-quadratic-endomorphism-growth-occur-under-brick-infinitude),
  with dim T_r=5r-1 and dim End(T_r)=r^2-r+1. On 2026-10-04 the owner judged
  the draft `paper/linear-endomorphism-bound/` probably not worth sending.
- **Unrestricted minimal tau-convergence:** the same source's suggested
  property fails by [brick-semibrick-bicompact:64](../brick-semibrick-bicompact/CLAIMS.md#64-positive-euler-minima-and-quadratic-endomorphism-growth-occur-under-brick-infinitude). MP-E-INFINITE, lines 416–442,
  independently supplies the literature example already audited in this
  thread. Do not allocate the unrestricted property as open.
- **Almost all bricks tau-rigid implies brick-finiteness:** MP-TAU's
  introductory question is answered in that paper; see Claim 2. It must
  not be confused with ordinary Ext-one rigidity.

## Coverage and source checks

The public research list, Lodge pages, research statement, and distribution
announcement were accessed on October 4, 2026. The statement describes its
context as October 2025, so it is not used to override the September 2026
literature update. Its pages 5–6 and the announcement's page 9 were checked
visually after repository-managed PDF extraction.

Question-bearing passages were inspected in arXiv:1904.11514v1,
1910.02251v1, 2103.12700v2, 2209.05696v2, 2311.14863v3,
2407.20877v2, 2506.13602v2, 2508.11789v1, 2604.20947v1,
2606.27063v2, and 2609.31417v1. A scan of 1707.07665v2,
1808.10346v1, and 2510.22377v1 found no additional explicit open
brick question to add. Survey exercises are not open research problems.
Older motivating questions answered by the same paper or its later biserial
classification are not reopened. Cluster-associahedron projects were outside
this brick-related inventory. This is not a claim to have searched every
thesis page, talk, or private communication.

Forward-citation queries completed both Semantic Scholar and OpenAlex
pagination for 1904.11514v1 (22 combined records), 1910.02251v1 (21),
2103.12700v2 (7), 2209.05696v2 (9), 2311.14863v3 (8), and
2604.20947v1 (0). Returned titles were screened; relevant existing sources
and Kinser–Lara's dense-orbit discussion were compared. Provider coverage
is not exhaustive, and most returned papers were not read in full. The
queries support this inventory, not publication priority or a fresh campaign
allocation. Raw responses are disposable session scratch, not proof evidence.

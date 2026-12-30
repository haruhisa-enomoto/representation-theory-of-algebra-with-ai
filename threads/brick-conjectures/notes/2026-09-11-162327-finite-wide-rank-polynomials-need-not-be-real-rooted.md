# Finite wide-subcategory rank polynomials need not be real-rooted

Date: 2026-09-11T16:23:27.532290+09:00
Agent: /root
Status: proved/agent; exact QPA verification over Q, F2 and F5

## Statement and source

The answer to the real-rootedness question in Aoki–Higashitani–Iyama–Kase–Mizuno,
*Fans and polytopes in tilting theory I: Foundations*,
[arXiv:2203.15213v4](https://arxiv.org/abs/2203.15213v4),
`source/arxiv-source.tex`, lines 1609–1614, part (a), is negative.
The same source proves h_j = number of j-element semibricks at lines
1370–1374. Since semibricks are the simple-object sets of wide subcategories,
this is also the wide-subcategory rank polynomial.

Over C, consider A = C Q / J², where J is the arrow ideal and Q has vertices
0,...,7 and arrows

```text
0 -> 1,  0 -> 2,  0 -> 3,
4 -> 0,  4 -> 5,  4 -> 6,  7 -> 6.
```

Thus precisely the three paths 4 -> 0 -> i, for i=1,2,3, are relations.
The algebra has dimension 15 and finite representation type. Its polynomial is

```text
W_A(x) = 1 + 31x + 231x² + 689x³ + 980x⁴
             + 689x⁵ + 231x⁶ + 31x⁷ + x⁸.
```

It has exactly four real roots and four nonreal roots. The same counterexample
works over every characteristic-zero field. The certificate also verifies it
over F2 and F5. No assertion for every positive characteristic is needed here.
The proof has been checked by the authoring agent, not by the owner or a second
agent. Exact finite calculations are recorded in the
[verification manifest](../../../results/brick-conjectures/nonreal-wide-polynomial.md).

## Decomposition at vertex 0 and completeness

We use representations with maps in the displayed arrow directions; the
certificate realizes these as QPA right modules with row-vector matrices.
For a representation M write

```text
V = image(M_4 -> M_0),
K = intersection of the kernels of M_0 -> M_i, i=1,2,3.
```

The relations say V is contained in K. Choose vector-space complements
K = V direct-sum W and M_0 = V direct-sum W direct-sum U.
Then M is a direct sum of three representations: one on {0,1,2,3},
with space U at 0; one on {0,4,5,6,7}, with space V at 0; and a sum
of copies of the simple S_0 with space W. There are no other connecting
arrows. The first full subquiver is D4 with central source 0. The second
is D5 with leaf sink 0. This decomposition applies over every field.

Over C each of these hereditary Dynkin categories has one indecomposable
for every positive root, giving 12 and 20 indecomposables. Their only common
indecomposable is S_0. Therefore A has exactly 12+20−1 = 31 indecomposables.
In particular it is representation-finite and hence tau-tilting finite.
All these indecomposables are bricks.

The rational certificate constructs the two Dynkin families by applying
inverse Auslander–Reiten translation to the indecomposable projectives.
It reaches 12 and 20 distinct dimension vectors and supplies 31 distinct
inflated modules after identifying S_0. Their exact endomorphism dimensions
are all one. Extension of scalars Q -> C preserves all the Hom dimensions:
Hom is the kernel of a finite matrix of rational linear equations. Thus the
31 modules remain distinct bricks over C and exhaust the list just proved.
This argument also gives completeness and the same Hom table over every
characteristic-zero field: after extension to C in the finitely generated
coefficient case, or equivalently by split Dynkin classification and field
extension, the same positive-root representatives exhaust the two families.

As a separate completeness check, the verifier runs the maintained full
Auslander–Reiten knitting algorithm over F2 and F5. Each queue exhausts at
31 indecomposables, and each resulting module is isomorphic to a certificate
module. All 961 Hom dimensions agree with the rational table. The knitting
backend does not support decomposition over Q; the rational/C completeness
argument is the Dynkin decomposition above, not a claimed rational knitting run.

## The polynomial identity

For a finite brick category, let W(x) count semibricks by cardinality.
Put P=W_D4, R=W_D5 and T=W_A4, where A4 is the D5 subquiver after deleting
its leaf 0. Deleting 0 from D4 leaves three isolated vertices, with polynomial
(1+x)³.

Every semibrick belongs to at least one of the following two classes:

1. semibricks in D4 together with semibricks in D5 supported away from 0;
2. semibricks in D5 together with semibricks in D4 supported away from 0.

To justify exhaustiveness, take a nonsimple D4 brick X with X_0 nonzero
and a nonsimple D5 brick Y with Y_0 nonzero. Since 0 is a source in D4
and a sink in D5, any nonzero linear map X_0 -> Y_0, extended by zero at
all other vertices, is an A-module morphism. Hence X and Y cannot belong
to one semibrick. If S_0 occurs, neither type can occur alongside it:
there is a nonzero map X -> S_0 and a nonzero map S_0 -> Y. This proves
the claimed union. Objects on the disjoint remaining supports have no Hom
maps between them, so their semibrick counts multiply.

The overlap consists of semibricks supported away from 0 in both pieces,
with an optional S_0. Inclusion–exclusion therefore gives

```text
W_A = P T + (1+x)³ R − (1+x)⁴ T.
```

The three small Dynkin counts are

```text
P = 1 + 12x + 24x² + 12x³ + x⁴,
R = 1 + 20x + 70x² + 70x³ + 20x⁴ + x⁵,
T = 1 + 10x + 20x² + 10x³ + x⁴.
```

These counts are verified directly from the complete rational Hom table by
restricting to the indicated supports and enumerating all Hom-orthogonal
subsets. The verifier also counts semibricks directly in the entire 31-brick
catalog, without using this identity, and obtains the displayed W_A.
The small counts, the polynomial identity, and the direct whole-category
count all agree.

## Exact failure of real-rootedness

Set q(y)=y⁴+31y³+227y²+596y+520. Direct expansion gives

```text
W_A(x) = x⁴ q(x + x⁻¹),
discriminant(q) = −94,385,808.
```

A real quartic with negative discriminant has exactly two real roots and
one nonreal conjugate pair. Moreover q(−22)=1444, q(−21)=−4499,
q(−5)=−35 and q(−4)=40. Its two real roots are therefore in (−22,−21)
and (−5,−4), both below −2. Each yields two distinct negative real solutions
of x+x⁻¹=y. Each nonreal root of q yields two nonreal roots of W_A.
Consequently W_A has exactly four real and four nonreal roots.
The verifier checks the identity, discriminant and exact rational root
isolation independently of numerical approximations.

This refutes only the real-rootedness assertion. In particular

```text
W_A(x) = (1+x)⁸ + 23x(1+x)⁶ + 65x²(1+x)⁴
                    + 28x³(1+x)² + 4x⁴,
```

so this example has nonnegative gamma coefficients. The symmetric Boolean
decomposition and strongly Sperner questions are not refuted by this result.

## Source and novelty audit

The question was already recorded in the brick source guide before allocation
56, at the exact Aoki et al. locator above. Enomoto's current public Questions
page, checked September 11, discusses the related strongly Sperner and
symmetric Boolean assertions; it does not currently explicitly state
real-rootedness. The earlier allocation note's attribution of that exact
assertion to the public page is corrected here. The formal Aoki et al.
question is the source for this resolution.

The source catalog, preceding local screens, official arXiv page and focused
public searches were checked. The forward-citation command
`uv run python tools/reference_citations.py arxiv:2203.15213v4` retrieved five
OpenAlex records: Hanson's facial order paper, two records of Yurikusa's dense
fan paper, Pilaud–Santos–Ziegler's associahedron survey, and Fujita–Murakami's
deformed Cartan paper. No settlement of this exact question was identified.
Semantic Scholar returned HTTP 429, so citation coverage is incomplete and
no publication-priority claim is made. This is a new internal construction,
not a literature-only settlement.

Exploration in `.research-scratch/brick-conjectures/real-roots/` first tested
arrow-deletion families D4,D5,D6,E6,E7,E8 and single-component vertex folds.
All those completed tests were positive. Two-component twists completed E6
and E7 and reached at least 100 positive E8 cases before being interrupted
once the smaller D4–D5 candidate was found; that E8 stratum is incomplete.
The successful change was gluing only one source/sink vertex, which yields
the displayed subtraction identity. Only the small candidate certificate is
promoted to durable computational evidence. No search job remains running.

## Canonical implications

Allocation 56 is resolved negatively at proved/agent status, with exact
computational support as specified above. This completes the renewed
three-source free-choice goal. Allocation 54 remains open. Historical totals
are 56 allocations / 40 resolutions (17 positive, 23 negative); omitting
disputed allocation 55 gives 55 allocations / 39 resolutions. All owner
exclusions remain in force. No next target is allocated.

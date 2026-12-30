# An explicit source-only weight certificate for the 48-dimensional ADR repair

Date: 2026-10-24T06:26:55+09:00
Agent: /root/graded_realization (construction); /root (promoted verification)
Status: verified-computationally over GF(2) for the certificate; the
rank-minor implication and filtered-top lemma below are proved/agent.
Not independently audited or owner-checked.

The successful fifteen-object repair can now be recovered from finite
source data alone. Explicit weights and source projective differentials
satisfy the multiplication inequalities, and fourteen nonzero source minors
have total weight gap zero. Consequently the associated graded algebra has
simple projective dimensions 1,2,3,4 and global dimension four, with the
original Cartan matrix. The verifier does not construct a target algebra
or a target resolution and does not use their finite global dimension.

This upgrades the matching-Betti observation to actual compatible source
coordinates and rank witnesses. The known repaired filtration guided the
chosen weights and path representatives; it is not an assumption in their
verification.

## 1. Source, basis and weights

Let

    R=GF(2)<x,y>/(x^2,y^3,yx-xy^2),    A=ADR(R).

Use QPA's right-module convention and vertices 0,1,2,3. The eight arrows
in the supported ADR presentation are written c1,...,c8 here, although
the engine names them a1,...,a8:

    c1:0->1, c2:1->0, c3:1->2, c4:2->0,
    c5:2->1, c6:2->3, c7,c8:3->2.

Paths are written in traversal order. Choose arrow weights

    (1,2,2,2,2,2,5,3).

The verifier contains forty-eight explicit source paths forming a Peirce
basis, grouped by their starting vertices. The certificate records every
path, its endpoints, weight and coordinates in the standard source
projective. A path's weight is the sum of its arrow weights; the four
vertex paths have weight zero. The largest basis weight is thirteen.
QPA verifies that these paths are bases of the four projectives.

Every product of two basis elements is computed in A. For each nonzero
structure coefficient x_a x_b containing x_c, the verifier checks

    w_c>=w_a+w_b.

All 2304 products are checked. Exactly 231 are nonzero, and nineteen
nonzero structure coefficients have a strict weight inequality. Thus
the source multiplication is not being assumed homogeneous. Set

    F^r A=span{x_a : w_a>=r}.

This is a finite multiplicative filtration with F^0 A=A, F^1 A=rad A.
Its associated graded B has degree-zero algebra GF(2)^4 and exactly the
same Peirce dimensions, hence the same Cartan matrix, as A.

The fixed basis was initially found by lifting path representatives from
the known repaired presentation. That discovery step guided the construction. The standalone verifier
embeds the chosen source paths and constructs only A; it has no
dependency on a target algebra or on exploratory files.

## 2. Explicit shifted projective terms

Write P_i=e_i A and P_i<s> for the canonical projective filtration with
generator in degree s. The projective dimensions are respectively
15,14,12,7. The constructed source resolutions have the following terms,
listed from degree zero upwards:

```text
S0: P0,
    P1<1>.

S1: P1,
    P0<2> + P2<2>,
    P1<3>.

S2: P2,
    P0<2> + P1<2> + P3<2>,
    P2<5> + P0<4> + P2<4>,
    P1<5>.

S3: P3,
    P2<5> + P2<3>,
    P0<7> + P1<7> + P3<7> + P3<5>,
    P2<10> + P0<9> + P2<9>,
    P1<10>.
```

Augment each complex by its simple in degree zero as an internal grading.
The following displayed matrices describe the unaugmented differentials.
Columns index source projective generators and rows index target summands,
in the orders above. A path entry is the corresponding generator image in
the target right projective.

For S0, the only differential is [c1]. For S1 they are

```text
d1=[c2 c3],          d2=[c1
                        c5].
```

Define

```text
T=[c1c3  0   0
     0   c2  c3
     c8  0   c7],          v=[0
                              c1
                              c5].
```

For S2 the differentials are

```text
d1=[c4 c5 c6],       d2=T,       d3=v.
```

For S3 they are

```text
d1=[c7 c8],

d2=[   c4    c5  c6  0
     c4c1c2   0   0  c6],

d3=[T
    0 0 0],          d4=v.
```

These are actual source maps, including the nonhomogeneous correction
c4c1c2 in the first column of d2 for S3. That column has initial degree
seven in its first component and degree eight in its second, so its
second component disappears in the associated graded complex. The
certificate proves that this loss does not reduce the differential rank.

The same matrices T and v recur, with a five-degree shift, in the last
two nontrivial steps of S3. The balanced source relation

    c6c8+c4c1c3=0

has both terms of weight five. Preserving this balance keeps the two
components of T's first column in the same degree. In contrast, the
source relations c2c1+c3c5 and c5c3+c6c7 have unequal term weights.
Thus preserving every source relation term is unnecessary; preserving
the ranks of the whole source complexes is the operative condition.

## 3. Actual coordinate construction

At each nonterminal step the program starts with a source kernel
inclusion K->P, where P has its weighted projective basis. For every
distinct weight r, in descending order, QPA constructs the submodule
F^r P and its intersection with K. The dimension of F^r P is checked
against the number of weighted basis vectors of weight at least r.

Projecting K to its ordinary top K/(K rad A), the program chooses a basis
of that top from the deepest intersection stages first. Each chosen
vector is supported at one vertex and gives a homomorphism from that
vertex's indecomposable projective. Their direct sum is the next cover,
with each generator shifted to its selected filtration degree.

QPA checks surjectivity and equality of top dimension vectors. It also
constructs an isomorphism from this adapted projective cover to QPA's
standard projective cover of the same K, and verifies the commuting
cover square. These ten explicit projective-coordinate isomorphisms
are in the certificate, alongside all generator images in the previous
weighted projective basis.

Every nonzero kernel-cover pair passes QPA's short-exact-sequence check.
At the four zero-kernel endpoints, the established API workaround checks
the cover is an isomorphism and its two-term complex has zero homology.
The unaugmented differentials induce zero maps on tops, so the constructed
source resolutions are minimal.

This procedure is finite here: there are ten nonzero kernels and fourteen
projective terms in total. It is not an unbounded target resolution search.

## 4. The fourteen source rank witnesses

For a differential, the certificate uses a row-action scalar matrix D:
rows index source basis vectors, columns target basis vectors. If the
corresponding weights are u_i and v_j, every nonzero entry satisfies

    v_j-u_i>=0.

The Rees matrix entry is D_ij t^(v_j-u_i). The program chooses a nonzero
maximal-rank source minor with source-index set I and target-index set J
and verifies

    det D[I,J]=1 in GF(2),
    sum_(j in J) v_j - sum_(i in I) u_i=0.

All determinants of this size in the Rees matrix equal the original
minor multiplied by the power of t given by that total weight gap.
Hence each selected minor survives at t=0. These are precisely Claim
87's rank-preservation witnesses, with the row convention transposed.

The source ranks, including each augmentation first, are

```text
S0: 1,14
S1: 1,13,14
S2: 1,11,25,14
S3: 1, 6,18,25,14.
```

QPA's scalar-space operation ComplementInFullRowSpace checks all ranks
and the selected square minors. Over GF(2), a full-rank square matrix has
determinant one. No floating-point rank or hand-written elimination is
used. All fourteen minors, their index sets, the scalar source matrices,
and both lists of basis weights are recorded.

The source complexes are exact, and every differential retains its rank.
Their associated graded complexes are therefore exact, with terms the
displayed shifted B-projectives. Minimality survives because every
unaugmented coefficient belongs to rad A and every radical basis element
has positive weight. Thus the simple B-projective dimensions are exactly
1,2,3,4. This proves gldim B=4 from the source certificate alone.

## 5. A general source-top compatibility test

The generator selection above has a general explanation. Let K be a
finite filtered right A-module, with the induced filtration on KJ and
the quotient filtration on K/KJ, where J=rad A. Write B=gr A. There is
a canonical surjection

    gr K / ((gr K) B_+) -> gr(K/KJ),

whose kernel is

    gr(KJ) / ((gr K) B_+).                         (1)

The inclusion in (1) follows from filtered multiplication. The standard
induced/quotient filtration sequence identifies gr(K/KJ) with
gr K/gr(KJ), proving the assertion.

If (1) is zero, any basis of the ordinary top adapted to its quotient
filtration lifts to a homogeneous basis of the graded top. Giving those
lifts their filtration degrees produces a strict filtered projective
cover by graded Nakayama and finite-filtration lifting. Conversely, a
strict filtered cover with exactly the ordinary top multiplicities forces
(1) to be zero, by equality of the two graded-top dimensions.

Thus the top defect (1) is the precise local obstruction to this minimal
source-generator procedure. It can be nonzero; finite ordinary projective
dimension does not rule it out. In this fixed ADR construction it vanishes
at all ten selected kernels, as witnessed by the strict minimal covers.
The repeated matrices T and v explain its concrete successful tail.
No assertion that this happens for arbitrary ADR algebras is made.

## 6. Reproduction, provenance and scope

The self-contained [verifier](../../../experiments/cartan-determinant-proof/verify_source_weight_construction.py)
embeds the source path list and uses qpa-rust 0.2.1 over GF(2).
The [computation manifest](../../../results/cartan-determinant-proof/source-weight-construction.md)
records reproduction commands, exact counts, resource guards, and the
retained certificate checksum. Its default output is disposable scratch;
the promoted run selected the durable local data path explicitly.

Source-faithful operations include ADRAlgebraOfAlgebra, algebra element
multiplication, projective path coordinates, vector-space bases and
coefficients, SubrepresentationInclusion, IntersectionOfSubmodules,
TopOfModuleProjection, HomFromProjective, LiftingMorphismFromProjective,
and ComplementInFullRowSpace. No alternative algebra or module engine,
library modification, experiment import, or target computation occurs.

The weights were guided by the existing
[structural identification](2026-10-24-045442-image-repair-restores-a-heredity-chain.md),
which identifies this weighted associated graded algebra with D15 after
reversing vertices and arrows. The present finite-global-dimension
certificate does not depend on checking that identification again.
The computation has exactly the stated GF(2) scope; no universal
source-weight feasibility or general ADR theorem follows.

## Canonical implications

The previously existential compatible coordinates for Claim 73's repair
are now explicit, with all source ranks certified as required by Claim 87.
The general top-defect quotient in Section 5 identifies the precise
local condition for the minimal source-generator construction. It
vanishes at every selected kernel here, not at every kernel in general.

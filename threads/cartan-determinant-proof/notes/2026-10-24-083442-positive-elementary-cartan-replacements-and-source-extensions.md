# Positive elementary Cartan factorizations and their source certificates

Date: 2026-10-24T08:34:42+09:00
Agent: /root/geometric_orientation (construction); /root (integration)
Constructing agent: /root/geometric_orientation
Status: proved/agent for the elementary arguments; not independently
audited or owner-checked. The generalized Green construction is credited
to the primary source identified in Section 8.
Fields: all constructions work over every field. Source algebras are
split basic, and matrices use right projectives as rows.

A factorization of a Cartan matrix into nonnegative elementary shears
does give an explicit positively graded algebra of finite global dimension
with that same Cartan matrix. Both graph conditions in the proposed
colored-arrow construction hold: surviving transitions strictly increase
the factor label, while forbidden transitions strictly decrease it.

This realizes a genuine replacement, with no filtration, degeneration,
or derived-equivalence condition on the original algebra. The unresolved
step is producing the factorization from arbitrary finite source
resolutions. It is not supplied by unimodularity, even if determinant
one is already known.

## 1. The realization theorem

Suppose an n-by-n nonnegative integer matrix C is supplied with

    C=T_1 T_2 ... T_s,
    T_r=I+m_r E_(i_r,j_r),
    m_r>=1,       i_r!=j_r.                                 (1)

For s=0, take C=I. Then over every field there is a finite-dimensional
split basic quadratic monomial algebra B with

    C(B)=C,
    gldim B<=s,
    C_B(t)=product_(r=1)^s (I+m_r t E_(i_r,j_r)).              (2)

In particular det C_B(t)=1. One may give the arrows of factor r any
common positive integer degree d_r, replacing t in that factor by
t^(d_r); the determinant remains one.

This is the ordinary positive-factor instance of generalized Green
algebras. Sections 2--3 give an elementary proof, including the bound
on actual simple resolutions, so that the two graph conditions are
visible and no DG-to-ordinary inference is needed.

## 2. Increasing labels give the finite algebra and its Cartan matrix

Take vertices 1,...,n. For factor r introduce m_r distinct arrows from
i_r to j_r, all carrying label r. Impose the quadratic monomial relations

    alpha beta=0 whenever alpha,beta are composable
    and label(alpha)>=label(beta).                          (3)

Products of paths are written in traversal order. Normal paths have
strictly increasing label sequences. In particular their lengths are
at most s, so the quotient B is finite-dimensional with this normal
path basis. Its radical is spanned by the nonempty normal paths and
has (s+1)-st power zero.

Expanding the right side of (2), selecting the identity in some factors
and the elementary term in others, counts exactly these normal paths.
The elementary-matrix product is nonzero precisely when the selected
arrows compose, and its multiplicity is the number of choices among
the parallel arrows of the selected factors. The factor order forces
their labels to increase. The power of t records path length. Therefore
the i,j entry equals dim_t(e_i B e_j), proving the Cartan formula in (2).

Every T_r(t)=I+m_r t E_(i_r,j_r) has determinant one because i_r!=j_r.
Taking determinants gives the polynomial identity in the theorem.

## 3. Decreasing forbidden labels give finite projective resolutions

The strictness on the forbidden side requires a separate observation.
Two arrows with the SAME label r cannot compose: they all have source
i_r and target j_r, and i_r!=j_r. Thus for a composable pair in (3),

    label(alpha)>label(beta).                              (4)

The graph whose vertices are arrows and whose edges are forbidden
composable pairs is therefore acyclic as well, with labels strictly
decreasing along every edge. Finiteness of the ordinary path graph alone
would not establish this assertion; (4) is the additional reason it holds.

For an arrow alpha ending at j, the projective cover of the right ideal
alpha B is

    P_j -> alpha B,       e_j maps to alpha.

Its kernel is the direct sum of beta B over the arrows beta starting at
j for which alpha beta is forbidden. This follows directly from the
monomial basis: the normal paths in the kernel are partitioned by their
first arrow beta, while all remaining normal paths stay independent
after multiplication by alpha.

Induction on the label using (4) gives

    pd_B(alpha B)<=label(alpha)-1.

The radical of P_i is the direct sum of alpha B over the arrows starting
at i. Hence every simple has projective dimension at most s. This proves
the global-dimension assertion in (2), using actual finite resolutions.
For s=0 the algebra is semisimple.

## 4. A source criterion that supplies the factorization

Here is a concrete sufficient certificate in the original module
category, rather than an assumption about the determinant.

Let A have simples S_1,...,S_n and corresponding indecomposable right
projectives P_1,...,P_n. Suppose one is supplied with a finite sequence
of n-tuples of actual A-modules

    M^(0)=(S_1,...,S_n),       M^(s)=(P_1,...,P_n),

such that each step changes only one component i. For some j!=i and
integer m>=1, the old and new components occur in an actual short exact
sequence of either form

    0 -> M_i^(r-1) -> M_i^r -> (M_j^(r-1))^m -> 0,

or

    0 -> (M_j^(r-1))^m -> M_i^r -> M_i^(r-1) -> 0.            (5)

Let R_r be the matrix whose i-th row lists the composition multiplicities
of M_i^r. Exactness gives

    R_r=(I+m E_ij) R_(r-1).

Since R_0=I and R_s=C(A), the reversed list of these elementary matrices
gives (1). Sections 1--3 then construct a graded finite-global-dimension
replacement for A with the same Cartan matrix.

This criterion is checkable using the displayed modules and exact maps.
It does not assume det C(A)=1, nor infer module embeddings from entrywise
dimension-vector inequalities. It is stronger than a purely numerical
factorization, since a factorization need not lift to such extensions in
the original algebra. It is not claimed that all finite-global-dimension
sources admit this certificate.

Ordinary finite projective resolutions do not themselves give (5).
Their Euler identities have alternating signs, and their kernels need
not be sums or extensions of the other modules in one currently retained
n-tuple. The missing source assertion is a construction of such a positive
extension sequence, or a different way to obtain the positive elementary
word. Replacing this assertion by signed elementary reduction only gives
an integral K_0 calculation and loses the ordinary-algebra realization
in Sections 2--3.

## 5. A non-quasi-hereditary source with the exact extension certificate

Use the supplied Happel algebra with arrows

    a,b:0->1,       v:1->0,
    av=0,          vb=0.

Its normal basis is e_0,e_1,a,b,v,bv,va,bva. Put

    X=P_0/bA.

The basis of X is (e_0,a), so there is an exact sequence

    0 -> S_1 -> X -> S_0 -> 0.

Multiplication by v identifies X with vA, with basis (v,va). Hence

    0 -> X -> P_1 -> S_1 -> 0.

Multiplication by b identifies P_1 with bA, with basis (b,bv,bva), so

    0 -> P_1 -> P_0 -> X -> 0.

The successive tuples are

    (S_0,S_1),       (X,S_1),       (X,P_1),       (P_0,P_1).

Thus the exact source maps supply

    C(A)=(I+E_01)(I+E_10)(I+E_01)
        =[[2,3],[1,2]].                                    (6)

The colored realization is the familiar three-factor Green/Happel
algebra. This example shows that the source certificate need not arise
from a primitive heredity chain. It is a supplied known source, not a
new finite-global-dimension case or a new proof of CDC.

## 6. Determinant one is not sufficient for positive factorization

Every nonempty product in (1) has a pair of entrywise comparable columns.
Indeed, if its last factor is I+m E_ij and the preceding product is D,
then

    column_j(C)=column_j(D)+m column_i(D)
                  >=m column_i(C)>=column_i(C).             (7)

All entries involved are nonnegative. A corresponding comparability of
rows follows from the first factor. Simultaneously relabelling vertices
or transposing the matrix cannot avoid the relevant obstruction.

For a concrete nonnegative unimodular matrix, take

    C_*=[[1,12,2],
         [5, 1,2],
         [2, 2,1]].                                        (8)

Its determinant is

    (1-4)-12(5-4)+2(10-2)=-3-12+16=1.

Its columns are (1,5,2), (12,1,2), and (2,2,1). Every pair is
incomparable entrywise. Its rows are likewise pairwise incomparable.
Consequently C_* is not a positive elementary product, nor is its
transpose or any simultaneous permutation of its rows and columns.

The matrix in (8) is the Cartan matrix of a split radical-square-zero
algebra: use C_*-I as its arrow-multiplicity matrix. That algebra has
dimension 28 and infinite global dimension, since its quiver contains
directed cycles. No finite-global-dimension realization of C_* is claimed.
Thus this is an exact obstruction to deducing (1) from unimodularity or
from determinant one alone, not a counterexample to a proposed universal
factorization theorem restricted to finite-global-dimension Cartan matrices.
The latter theorem is neither proved nor refuted here.

## 7. A finite numerical recognition test

Positive factorization itself has a finite exact decision procedure.
Start with C>=I entrywise. Reverse a possible final factor by subtracting
one column from a distinct column, retaining only matrices which remain
entrywise at least I. Branch over every such choice, and stop successfully
at I. If all branches terminate elsewhere, no factorization exists.

Completeness follows from (7): each positive elementary factor of
multiplicity m may be split into m copies of I+E_ij, and reversing the
last unit factor leaves a preceding positive product, which is still
entrywise at least I. Soundness follows by reversing a successful list
of subtractions.

The sum of entries decreases at every subtraction by the positive sum
of the subtracted column. Therefore each branch has at most

    sum_(i,j) C_ij - n

steps. There are finitely many possible column pairs at each step, so
this is a terminating recognition procedure. It uses no global-dimension
test and supplies a word whenever one exists. It is not a proof that
the word exists for every source Cartan matrix, and no census is proposed
or performed here.

## 8. Primary source and the ordinary-versus-DG boundary

The local catalog was checked first. The relevant existing primary
construction is Dmitri Orlov, *Smooth DG algebras and twisted tensor
product*, [arXiv:2305.19799v2](https://arxiv.org/abs/2305.19799v2), available at

    references/items/arxiv/2305.19799v2/source/arxiv-source.tex.

Exact checked locators are:

- lines 1027--1035: the special twisting kills reverse-order products of
  radical elements from different factors;
- lines 1506--1516: generalized Green DG algebras from single-arrow
  factors, their zero differential, and their smoothness;
- lines 1836--1841 and the following proof: multiplication of their
  Euler matrices, in the source's opposite matrix convention;
- lines 1863--1871: the elementary factor associated to a degree-d arrow
  has sign (-1)^d, and signed elementary words realize SL(n,Z) in the
  smooth DG setting.

Taking the factors in cohomological degree zero gives the ordinary
positive-factor construction used here. Our path length is then an
additional internal grading, not a cohomological degree contributing
a negative Euler sign. Parallel multiplicities can also be obtained by
repeating a single-arrow factor; those equal-endpoint arrows cannot
compose with each other.

The source's arbitrary SL(n,Z) realization uses odd cohomological degrees
for negative elementary entries. It does not turn a signed factorization
of C(A) into an ordinary algebra with that Cartan matrix. That would erase
the very distinction between dimensions and alternating Euler dimensions.
Sections 2--3 prove the ordinary scope directly rather than transferring
the broader DG statement without its degree hypotheses.

## 9. Consequence for the same-Cartan replacement route

A positive elementary word is a concrete, sufficient replacement
certificate. It may be found numerically by Section 7 or supplied by
actual source extensions as in Section 4. The resulting graded algebra
has exactly the original Cartan matrix and a finite resolution bound;
its component and derived-equivalence class are irrelevant to the CDC
implication.

What is not obtained is a universal procedure converting finite source
projective resolutions into a positive word or an extension certificate.
The determinant sign cannot be assumed during that conversion, and even
knowing the positive sign does not suffice for arbitrary nonnegative
matrices, as (8) shows. A stronger source mechanism or a broader graded
realization class is still required for a field-wide proof.

## Canonical implications

Claim 106 records the positive elementary realization and its actual source
extension certificate. The construction is credited to Orlov's generalized
Green algebras; the arguments above establish its ordinary graded scope
directly. The factorization test is finite, but universal availability for
finite-global-dimension source Cartan matrices remains open. The matrix in
Section 6 is not supplied with such a source realization.

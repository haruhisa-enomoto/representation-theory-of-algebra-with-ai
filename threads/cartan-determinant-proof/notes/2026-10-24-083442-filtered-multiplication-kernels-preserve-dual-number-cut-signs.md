# Nonprojective multiplication kernels and Tor-independent sign factors

Date: 2026-10-24T08:34:42+09:00
Agent: /root/field_reductions (construction); /root (extension and integration)
Constructing agent: /root/field_reductions
Additional construction: /root proposed the filtered-kernel extension
and its nonnegative spectral-radius certificate in Section 4.
Status: proved/agent over every field; not independently audited or
owner-checked.

This note develops the dual-number cut method beyond projective
multiplication kernels. It proves a sufficient condition in terms of
three actual Tor calculations, extends it to filtered kernels using a
finite graph certificate, and gives a seven-dimensional source
showing that finite global dimension of source and quotient does not
force the multiplication kernel to be projective. The example satisfies
the new condition.

The general CDC target remains open. Neither an external tensor-product
decomposition of the kernel nor the Tor vanishings below are asserted
for every cut. All arguments here are mathematical constructions; no
computer calculation or independent audit was used.

## 1. The cut and its stable incident modules

Let A be finite-dimensional and split basic over a field k. Let e be a
primitive idempotent with

    R=eAe = k[epsilon]/(epsilon^2),

and put f=1-e. Assume that A and B=A/AeA have finite global dimension.
Write

    D=fAf,  M=fAe,  N=eAf,
    K=ker(M tensor_R N -> D),

where the map is multiplication. The kernel K is a B-bimodule. It is
also the full kernel of Ae tensor_R eA -> A: its components incident to
e vanish, since multiplication R tensor_R eA -> eA and
Ae tensor_R R -> Ae is an isomorphism.

We use Peirce matrices, so C(B)_(ij)=dim f_i B f_j. This is the canonical
simple-row/projective-column convention for left modules. Dimension
vectors of left modules are columns; a right-module dimension vector
is written as a transposed column when it acts on the left of a matrix.

Define the actual stable incident modules

    U = ker(M --(-)epsilon--> M)/(M epsilon),
    V = ker(N --epsilon(-)--> N)/(epsilon N).       (1)

Here U is a left B-module and V is a right B-module. To verify the
descent from D, note that the kernel of D -> B is the image of MN. If
x epsilon=0 and m in M, n in N, then

    (mn)x = m(nx),      (nx)epsilon=0.

The annihilator of epsilon in R is k epsilon, so (mn)x belongs to
M epsilon. Thus MN annihilates U. Similarly, if epsilon y=0, then
epsilon(ym)=0, and y(mn) belongs to epsilon N; hence MN annihilates V.
The numerator and denominator in (1) are D-submodules on the indicated
sides, since the D and R actions commute.

Let u=dim U and v=dim V. On each Peirce component a finite R-module
is a sum of copies of R and k. A free summand contributes zero to (1),
and a simple summand contributes k. Thus u and v are precisely the
stable simple-multiplicity vectors used in Claim 103.

The actual dual-number tensor calculation in Claim 103 gives

    S = C(B)-dim_Peirce K + u v^T/2,
    det C(A) = 2 det S.                            (2)

For completeness, if m_i=dim f_iAe and n_j=dim eAf_j, direct decomposition
into free and simple R-summands gives

    dim_Peirce(M tensor_R N)=(m n^T+u v^T)/2.

The exact multiplication sequence yields
dim D=C(B)+dim(M tensor_R N)-dim K. Taking the Schur complement of
the scalar corner entry dim R=2 proves (2). The positive Tor tail over
R has dimension matrix u v^T in every homological degree; (2) does not
discard or truncate it.

We use the trace equality already supplied by Claim 67:

    dim HH_0(B,K)=dim HH_0(R)-1=1.                 (3)

Its scope is exactly the present split basic finite-global-dimension
source and quotient. Alternatively, (3) can be included as an explicit
hypothesis in the theorem below. No new proof or independent audit of
that earlier Hochschild-localization result is undertaken here.

## 2. A sign theorem for an external tensor-product kernel

Theorem. In the setting of Section 1, suppose there are a finite left
B-module X and a finite right B-module Y such that

    K ~= X tensor_k Y                              (4)

as B-bimodules. Suppose also that, for every i>0,

    Tor_i^B(Y,X)=0,
    Tor_i^B(Y,U)=0,
    Tor_i^B(V,X)=0.                                (5)

Then

    det C(A) = det C(B)
        dim(Y tensor_B U) dim(V tensor_B X),        (6)

and both tensor-product dimensions in (6) equal one. In particular
det C(A)=det C(B), so CDC for the quotient implies CDC for A.

The modules X and Y need not be projective. Since B has finite global
dimension, the three tests in (5) use finite projective resolutions;
there is no infinite homological vanishing oracle in this criterion.

Proof. First recall the Euler tensor formula, including its convention.
For a finite right B-module Y and a finite left B-module X, put
y_i=dim Yf_i and x_i=dim f_iX. A finite projective resolution Q_* -> Y
has an alternating projective-multiplicity row p^T satisfying

    y^T=p^T C,       C=C(B).

Tensoring with X and taking Euler characteristics gives

    sum_(i>=0) (-1)^i dim Tor_i^B(Y,X)
        = p^T x = y^T C^(-1)x.                    (7)

This is an identity obtained from an actual finite resolution, not an
assumption about a matrix inverse being nonnegative.

Hochschild coinvariants of (4) satisfy

    HH_0(B,X tensor_k Y) ~= Y tensor_B X.          (8)

Explicitly, the class of x tensor y maps to y tensor x. The commutator
relation bx tensor y-x tensor yb becomes the balancing relation in the
tensor product, and these are exactly its defining relations. Combining
(3), (5), (7) and (8) gives

    y^T C^(-1)x=dim(Y tensor_B X)=1.               (9)

The remaining two Tor vanishings similarly identify

    alpha = y^T C^(-1)u = dim(Y tensor_B U),
    beta  = v^T C^(-1)x = dim(V tensor_B X).        (10)

Both are nonnegative integers supplied by actual modules.

The Peirce matrix of K is x y^T, so (2) reads

    S=C-x y^T+u v^T/2.

For a=C^(-1)x and b^T=y^T, equation (9) says b^T a=1. The elementary
rank-one projection identity

    det(I-a b^T+z w^T)=(b^T z)(w^T a)             (11)

holds whenever b^T a=1. One proof uses
adj(I-a b^T)=a b^T and the determinant formula for a rank-one update;
this also covers a one-by-one matrix. Apply (11) over the rational
numbers with z=C^(-1)u/2 and w=v. Factoring C in (2) proves (6).

Finite global dimension of A and B gives det C(A),det C(B) in {1,-1}.
Their ratio is therefore a unit in Z. By (6) that ratio is the
nonnegative integer alpha beta, so it equals one. Nonnegative integral
alpha and beta with product one must both equal one. This completes
the proof.

Taking X=B e_p and Y=e_q B recovers the indecomposable projective-kernel
case of Claim 104. In that case all three vanishings are automatic.
The new content is that projectivity can be replaced by these actual
Tor-independent pairs; the next section exhibits a nonprojective kernel
to which the replacement applies.

## 3. A seven-dimensional source with a nonprojective kernel

This example is defined over every field. Use paths written in traversal
order, and let A be the bound path algebra

    a:1->2,  b:2->1,  c:3->2,
    ba=0,    cb=0.                                (12)

Its basis is

    e_1,e_2,e_3,a,b,c,ab.

Indeed every path of length at least three contains ba or cb, and the
only nonzero path of length two is ab. Thus dim A=7.

Use right projectives P_i=e_i A to display the resolutions. They have
bases

    P_1=(e_1,a,ab),    P_2=(e_2,b),    P_3=(e_3,c).

Their radicals are

    rad P_1=aA ~= P_2,
    rad P_2=bA ~= S_1,
    rad P_3=cA ~= S_2.                            (13)

The first isomorphism sends e_2 to a and b to ab. The other two are
one-dimensional simples because ba=cb=0. These are radicals of
projective covers, so the minimal right simple projective dimensions
are respectively 1,2,3. In particular gldim A=3. Equivalently, the
minimal resolutions after the projective covers are obtained by
successively replacing the kernels in (13); all maps send a generator
to the displayed radical path.

Cut at e=e_1. With epsilon=ab, the corner is

    R=e_1Ae_1=k[epsilon]/(epsilon^2).

The quotient B=A/Ae_1A is the path algebra of the single arrow c:3->2.
It is hereditary. In the ordering (2,3) its Peirce Cartan matrix is

    C = [[1,0],
         [1,1]].                                 (14)

The incident modules are

    M=fAe_1=kb,     N=e_1Af=ka,

both annihilated by epsilon. The multiplication map M tensor_R N -> D
is zero because ba=0. Therefore

    K = k(b tensor a),                           (15)

the simple bimodule supported at (2,2). Here D=fAf already equals B,
and the induced left action of c on M is zero because cb=0.

Let X be the left B-simple at vertex 2 and Y the right B-simple at
vertex 2. Then

    K ~= X tensor_k Y,    U=X,    V=Y.             (16)

The right module Y=e_2B is projective because no arrow starts at
vertex 2. Thus all three positive Tor groups in (5) vanish: their
first arguments are Y or V=Y. Moreover Y tensor_B X=k, so both
dimensions in (6) are one. The new theorem applies.

Nevertheless K is not projective as a B-bimodule. Its minimal
projective bimodule resolution is

    0 -> B e_3 tensor_k e_2B
      -> B e_2 tensor_k e_2B
      -> K -> 0,                                 (17)

where the first map sends e_3 tensor e_2 to c tensor e_2. The two
projective terms have dimensions one and two, respectively, and the
cokernel is (15). The sequence is not split: the left module B e_2
has basis e_2,c, and its top is X; multiplication by c maps the e_2
component nontrivially to the vertex-3 component. Hence the left-module
sequence 0 -> B e_3 -> B e_2 -> X -> 0 is not split. Since e_2B is
one-dimensional, the bimodule sequence cannot split either. Thus

    pd_(B tensor_k B^op) K = 1.                   (18)

This proves that finite global dimension of A and B, even with a
dual-number primitive corner and dim HH_0(B,K)=1, does not imply the
projectivity required by Claim 104. The example does not obstruct
orientation: it supplies a genuine instance of the broader theorem.
It is itself positively graded by path length, so it is not offered
as a difficult new CDC case.

## 4. Filtered kernels and a finite graph certificate

The following extension was proposed by /root. The argument below proves
the Hochschild additivity, the determinant formula and the spectral
positivity needed to make that construction precise.

Theorem. Retain the cut hypotheses of Section 1. Suppose the actual
B-bimodule K has a finite filtration

    0=K^(0) subset K^(1) subset ... subset K^(r)=K

with factors

    K^(i)/K^(i-1) ~= X_i tensor_k Y_i,              (20)

where X_i is a finite left B-module and Y_i is a finite right B-module.
Suppose that for all i,j and every h>0,

    Tor_h^B(Y_i,X_j)=0,
    Tor_h^B(Y_i,U)=0,
    Tor_h^B(V,X_j)=0.                              (21)

Define the nonnegative integer matrix and vectors

    H_ij=dim(Y_i tensor_B X_j),
    a_i =dim(Y_i tensor_B U),
    b_j =dim(V tensor_B X_j).                      (22)

If the spectral radius rho(H) is at most one, then

    det C(A)/det C(B) = b^T adj(I-H) a = 1.        (23)

In particular this cut preserves the Cartan sign. No splitting of the
filtration (20) is assumed. Its terms need not be projective on either
side, and its extensions are not replaced by direct sums of bimodules.

Proof of the trace normalization. For a left B-module X and a right
B-module Y there is a natural isomorphism

    HH_h(B,X tensor_k Y) ~= Tor_h^B(Y,X).           (24)

To see it directly, the Hochschild bar chain group
(X tensor Y) tensor B^tensor h is reordered as
Y tensor B^tensor h tensor X. Its differential is the two-sided bar
differential: the first face uses the right action on Y, the last
uses the left action on X, and the internal faces multiply adjacent
B-factors. Over k this two-sided bar complex computes Tor. The case
h=0 recovers (8).

The diagonal instances of (21) imply that every filtration factor in
(20) has zero positive Hochschild homology. For a short exact sequence

    0 -> K^(i-1) -> K^(i) -> X_i tensor_k Y_i -> 0,

the Hochschild long exact sequence therefore gives the short exact
sequence in degree zero

    0 -> HH_0(B,K^(i-1)) -> HH_0(B,K^(i))
      -> Y_i tensor_B X_i -> 0.                    (25)

It also shows inductively that HH_h(B,K^(i))=0 for h>0. In particular,
the supplied actual-kernel trace equality (3) and (25) give

    trace H = sum_i dim(Y_i tensor_B X_i)
            = dim HH_0(B,K)=1.                    (26)

This is the essential additivity step. Ordinary right exactness of
HH_0 alone would not justify (26).

Proof of the determinant formula. Put x_i=dim X_i and y_i=dim Y_i,
and form the n-by-r matrices X=[x_1 ... x_r], Y=[y_1 ... y_r], where
n is the number of simples of B. Exactness of the filtration gives

    dim_Peirce K=X Y^T.

The Euler formula (7) and the actual Tor vanishings (21) give

    H=Y^T C^(-1)X,
    a=Y^T C^(-1)u,
    b^T=v^T C^(-1)X.                              (27)

Let delta=v^T C^(-1)u. The following exact identity follows from (2):

    det C(A)/det C(B)
      =(2+delta) det(I-H)+b^T adj(I-H)a.           (28)

For clarity, this also holds when I-H is singular. Set P=C^(-1)X,
Q=Y^T, and z=C^(-1)u. The matrix whose determinant occurs in (2) after
factoring C is I-PQ+z v^T/2. Sylvester's identity gives
det(I-PQ)=det(I-QP). When I-QP is invertible,

    (I-PQ)^(-1)=I+P(I-QP)^(-1)Q.

The rank-one determinant formula for adding z v^T/2 now proves (28).
To include the singular case, replace P by tP, prove the identity over
the rational-function field in t (the inverse exists at t=0), clear
denominators and set t=1. This proves the polynomial identity without
inverting I-H at the value of interest.

Proof of positivity. Since H is a nonnegative integer matrix and its
trace is one, there is an index p with H_pp=1. For every t>1 the
hypothesis rho(H)<=1 gives the nonnegative resolvent

    (tI-H)^(-1)=sum_(l>=0) H^l/t^(l+1).           (29)

Its p,p entry is at least sum_l t^(-l-1)=1/(t-1), because
(H^l)_pp>=1. If I-H were invertible, its inverse would remain bounded
as t decreases to one, contradicting this lower bound. Consequently

    det(I-H)=0.                                  (30)

For t>1, det(tI-H)>0: it has no zero on that real interval and is
positive for large t. Combining this with (29) shows

    adj(tI-H)=det(tI-H)(tI-H)^(-1)>=0

entrywise. The adjugate is a matrix of polynomials in t, so taking
t down to one gives

    adj(I-H)>=0.                                 (31)

Equations (28)--(31) make det C(A)/det C(B) a nonnegative integer.
Unimodularity of both source and quotient forces it to be one. This
proves (23).

The spectral-radius hypothesis has an elementary finite graph test.
Give H its directed multigraph, with H_ij edges from i to j. Then

    rho(H)<=1

if and only if every strongly connected component is either a single
vertex with no loop, or a directed cycle with every edge of
multiplicity one. Intercomponent arrows may have arbitrary
multiplicity; their graph is acyclic.

Here is a proof. Put H in block triangular form by strongly connected
components. The spectral radius is the maximum of their spectral
radii. In a component containing a cycle, every row of its adjacency
matrix has sum at least one. If a row has sum at least two, then every
vertex can reach such a row in at most s-1 steps, where s is the number
of vertices in that component. Choosing two outgoing edges there and
extending within the component shows that every vertex has at least
two walks of length s. Thus, for its adjacency matrix G,

    G^(ls) 1 >= 2^l 1.

Choose t>1 with t^s<2. The Neumann series for tI-G then diverges,
contradicting rho(G)<=1. Hence every row has sum exactly one. Strong
connectivity makes such a component a single directed cycle, with
unit edge multiplicities. Conversely, those cycle blocks have
spectral radius one and the isolated zero blocks have spectral
radius zero, proving the test. Equation (26) says that exactly one
of the cycle blocks is a loop.

This theorem contains both earlier sufficient structures:

- For r=1, equations (21) and (26) give H=[1], recovering Section 2.
- For the projective-path extension in Claim 104, take the external
  tensor-product projectives as the filtration factors, with the
  distinguished factor first. All the Tor groups in (21) vanish.
  Tensor nilpotence of the remaining projective bimodule K0 means
  that the corresponding submatrix H0 is nilpotent. The unique-return
  condition says that the distinguished diagonal entry is one and
  that every product H_(0,*) H0^l H_(*,0) vanishes. These are precisely
  the nonnegative counts of returns through positive tensor powers
  of K0. Thus no directed cycle passes through the distinguished
  vertex except its loop; H0 has no directed cycle. The graph test
  gives rho(H)=1, so (23) applies.

No assertion is made that finite global dimension forces (21), or
that the actual matrix H must satisfy the finite graph test. The
theorem is an explicit sufficient certificate, not an automatic
decomposition of every multiplication kernel.

## 5. What a finite kernel resolution does and does not supply

In the example, (17) gives the actual Euler decomposition

    [K]=[B e_2 tensor_k e_2B]-[B e_3 tensor_k e_2B].

Thus, if dim_Peirce K=C Z C, the projective Euler matrix is

    Z = [[ 1,0],
         [-1,0]].                                (19)

The negative entry is forced by the resolution. It cannot be treated
as a nonnegative multiplicity of projective defect paths. This
pinpoints the failure of the most direct automatic extension of the
projective-kernel argument: a finite projective resolution does not
make its alternating multiplicity matrix nonnegative.

Theorem 2 replaces that unavailable positivity with three specific
derived tensor products concentrated in degree zero. Only their
Euler values enter the determinant, but their nonnegativity follows
from actual Tor vanishing, not from a proposed sign convention or a
determinant identity alone. The use of source finite global dimension
is explicit: it supplies unimodularity and, together with quotient
finite global dimension, the trace equality (3).

The following remain open in this argument:

- existence of a cut whose actual kernel admits (4) and (5), for a
  general finite-global-dimension source;
- existence of the filtered replacement (20)--(21) with spectral
  radius at most one for kernels not covered by the tensor-product case;
- a way for higher multiplication in the derived quotient to force
  the three concentration statements, or an alternative positivity
  argument when they fail.

No assertion is made that (5) is automatic. No universal positive
orientation is inferred from the single Hochschild trace (3).

## 6. Dependencies and constructing provenance

The two stable-module actions, the Tor-independent sign theorem, and
the seven-dimensional nonprojectivity boundary are new constructions
by /root/field_reductions for this task. They use no new literature
claim. The filtered-kernel extension, its proposed spectral hypothesis
and the intended determinant certificate were supplied by /root;
/root/field_reductions supplied the complete bar, exact-sequence,
adjugate and finite-graph arguments in Section 4. The following supplied
canonical statements are used with
their recorded provenance, without independent rechecking:

- Claim 67, Section 2 of
  `threads/cartan-determinant-proof/notes/2026-10-02-025252-primitive-corner-trace-equality-and-rank-two-growth.md`,
  for the primitive-corner Hochschild trace equality (3).
- Claims 103--104,
  `threads/cartan-determinant-proof/notes/2026-10-24-081411-rational-euler-evaluation-and-sign-preserving-dual-number-cuts.md`,
  for the existing dual-number Euler setup and the projective-kernel
  result being extended. The elementary tensor calculation needed
  for (2) is restated in Section 1 to fix conventions.

## Canonical implications

This strengthens Claim 104 from projective multiplication kernels to
filtered external tensor products with the stated Tor and graph conditions.
The earlier projective and rank-two consequences remain available. The
seven-dimensional example rules out automatic kernel projectivity, while
satisfying the broader criterion. No field-wide case of CDC is resolved.

# Actual cut kernels can have unbounded tensor growth at global dimension four

Date: 2026-10-24T08:54:52+09:00
Agent: /root/field_reductions (construction); /root (integration)
Status: proved/agent over every field; not independently audited or
owner-checked.

The spectral condition in Claim 104 is not automatic. This note constructs
finite-global-dimension sources with actual dual-number cuts, semisimple
quotients, projective multiplication kernels and arbitrarily large kernel
graph spectral radius. All the Tor conditions of Claim 104 hold. The source
global dimension is always four.

The derived quotient has bounded homology dimensions despite that tensor
growth. Its multiplication supplies explicit quadratic relations killing
the extra paths. This rules out bounding kernel tensor growth merely by
the growth of the actual positive quotient homology.

A separate theorem extracts a usable positive cancellation from the same
source geometry: a central simple quotient vertex identifies the stable
incident modules with the corresponding kernel column and row. Eliminating
that vertex leaves only a derived tensor-nilpotent kernel block. This
preserves the quotient's Cartan sign without a bound on the full kernel
graph radius.

No universal cut or endpoint identification is asserted. The theorem gives
a sufficient source certificate and does not resolve CDC in full.

## 1. A fixed-global-dimension family

Fix an integer m>=1 and write n=m+1. Let A_m have vertices 0,1,...,n,
arrows

    a_i:0->i,   b_i:i->0        (1<=i<=n),

and monomial quadratic relations killing every composable path of length
two except

    a_1 b_1,       b_i a_j for i,j>1.              (1)

Paths are written in traversal order. Put epsilon=a_1b_1. Every path of
length three is zero. Indeed a path a_i b_i a_j either has i>1 and
contains the zero subpath a_i b_i, or has i=1 and contains b_1a_j=0.
A path b_i a_j b_j either has i,j>1 and contains a_jb_j=0, or already
has b_i a_j=0. Thus a basis consists of the vertices, arrows, and the
1+m^2 paths in (1), and

    dim A_m=m^2+3m+5,       J_(A_m)^3=0.           (2)

The ordinary quiver is strongly connected.

The right projectives P_i=e_iA_m have bases

    P_0: e_0, a_1,...,a_n, epsilon;
    P_1: e_1, b_1;
    P_i: e_i, b_i, b_i a_2,...,b_i a_n  (i>1).

Their radicals have the following actual decompositions and covers:

    rad P_0 = a_1A_m direct_sum sum_(i>1) a_iA_m
            ~= P_1 direct_sum sum_(i>1) S_i,
    rad P_1 = b_1A_m ~= S_0,                       (3)

and, for every i>1,

    0 -> P_1 -> P_0 -> b_iA_m -> 0.               (4)

In (3), a_1A_m has basis a_1,epsilon and is isomorphic to P_1 by sending
e_1 to a_1 and b_1 to epsilon. The a_iA_m for i>1 are simple because
a_i b_i=0. In (4), the projective-cover map sends e_0 to b_i; its kernel
has basis a_1,epsilon, hence is the copy of P_1 just described. The
sequence is minimal and nonsplit.

Consequently the minimal right simple projective dimensions are

    pd S_i=2 (i>1),     pd S_0=3,     pd S_1=4.    (5)

These equalities follow successively from (4), the projective cover of
S_i, and the two radical descriptions in (3). Every displayed kernel
lies in the radical of its projective cover. Hence

    gldim A_m=4.                                  (6)

This is a direct all-field resolution argument, not a computational
claim or an inference from the Cartan determinant.

## 2. The actual cut and its kernel graph

Cut at e=e_0 and put f=1-e. Then

    R=eA_me=k[epsilon]/(epsilon^2),
    B=A_m/A_meA_m=k^n.                             (7)

Thus the quotient has global dimension zero. The incident modules are

    M=fA_me=span(b_1,...,b_n),
    N=eA_mf=span(a_1,...,a_n).

Both are annihilated by epsilon. Therefore the stable incident modules
of Claim 104 are U=M and V=N, with dimension vectors

    u=v=1_n.                                     (8)

The multiplication map M tensor_R N -> fA_mf takes b_i tensor a_j to
b_i a_j. By (1), it is injective on the span with i,j>1 and zero on
every other basis element. Hence the actual kernel K is

    K=span{ b_i tensor a_j : i=1 or j=1 }.         (9)

Its Peirce-dimension matrix, in the ordering 1,2,...,n, is

    F = [[1, 1_m^T],
         [1_m, 0_(m,m)]].                        (10)

As B=k^n, K is projective as a B-bimodule. It is the direct sum of the
2m+1 external simple tensor factors supported at (1,1), (1,j) and
(j,1) for j>1. This direct-sum decomposition gives a filtration of the
kind in Claim 104. Every positive Tor group required there vanishes,
since B is semisimple.

To distinguish the actual factor graph from its smaller Peirce matrix,
let X have one column e_i and Y one column e_j for each factor supported
at (i,j). Then

    F=XY^T,        H=Y^TX.                        (11)

The latter is exactly Claim 104's matrix H_st=dim(Y_s tensor_B X_t).
The nonzero eigenvalues of XY^T and Y^TX agree, by the rectangular
determinant identity. On the span of the first coordinate and the sum
of the remaining m coordinates, F has characteristic polynomial
lambda^2-lambda-m; it is zero on the remaining m-1-dimensional subspace.
Thus

    rho(H)=rho(F)=(1+sqrt(1+4m))/2 > 1.            (12)

It tends to infinity with m, although gldim A_m stays equal to four.
Also trace H=trace F=1, in agreement with the actual Hochschild trace.

For m=1 this is the nine-dimensional algebra with arrows

    a:0->1, b:1->0, c:0->2, d:2->0

and relations ba=bc=da=cd=0. Its only surviving length-two paths are
ab and dc. Its kernel graph radius is the golden ratio.

This disproves both automatic rho(H)<=1 and any bound on rho(H)
depending only on source global dimension, even for projective K and
semisimple B. It does not refute sign preservation: the next sections
give an explicit positive certificate for this family.

## 3. Why the actual quotient homology does not bound tensor growth

Let Q=A_m/^L A_meA_m be the derived quotient, using the homological
convention from Claim 101. Its homology is

    H_0(Q)=B,       H_1(Q)=K,
    H_r(Q)=Tor_(r-1)^R(M,N) for r>=2.

Since both incident modules are sums of copies of the simple R-module,
the one-periodic epsilon resolution gives

    dim H_r(Q)=n^2 for every r>=2.                (13)

This boundedness is compatible with the exponential growth of the
ordinary tensor powers K^tensor_B l, whose Peirce matrices are F^l.
Here the failure is visible in actual multiplication, not just in the
dimensions of two unrelated constructions.

Write the contracting generator of the derived quotient as z, with
|z|=1 and dz=e. The kernel classes in (9) are represented by

    kappa_ij = [b_i z a_j]       (i=1 or j=1).

The normalized bar model over R has degree-r positive chains

    M tensor (k epsilon)^tensor(r-1) tensor N.

Its differential vanishes for r>=2 because M epsilon=epsilon N=0 and
epsilon^2=0; its degree-one differential is precisely multiplication
M tensor N -> fA_mf. Thus, for every r>=2, a basis of H_r(Q) is

    q_r(i,j)=[b_i z epsilon z ... epsilon z a_j],

with r copies of z, indexed by every i,j. In these representatives,
the product of two positive classes uses the middle product a_j b_k.
That product is epsilon exactly when j=k=1, and is zero otherwise.
In particular,

    kappa_i1 kappa_1j=q_2(i,j),
    kappa_1j kappa_j1=0 for j>1.                  (14)

More generally a product of positive classes is the corresponding
q_(r+s)(i,l) if their common intermediate vertex is 1, and zero if it
is another vertex. These formulas follow by concatenating the displayed
bar representatives; no transferred or conjectural multiplication is
being assumed.

Consequently H_*(Q) is generated by K in degree one, and the kernel of
the multiplication map

    T_B(K) -> H_*(Q)

is the ideal generated by the m quadratic relations
kappa_1j kappa_j1=0 for j>1. Indeed, all surviving paths of length at
least two have every internal vertex equal to 1. They are exactly

    kappa_i1 kappa_11^(r-2) kappa_1j,

one for each endpoint pair, giving the basis in (13). The algebra
relations alone therefore account for the loss of exponential tensor
growth.

This is a precise obstruction to the proposed growth route: finite
source global dimension and bounded positive derived-quotient homology
do not prevent branching cycles in K's tensor graph. Any argument
deducing the graph bound would need an extra injectivity or survival
statement for tensor words, and (14) explicitly refutes such a
statement without additional hypotheses.

## 4. A positive cancellation through a central simple quotient vertex

The following sufficient theorem extracts the endpoint relation present
in the family. It makes no spectral-radius assumption on the full K.

Theorem. Let A be split basic and finite-dimensional over any field,
let e be primitive with eAe=k[epsilon]/(epsilon^2), and suppose A and
B=A/AeA have finite global dimension. Let K,U,V be the actual kernel
and stable incident modules from Claim 104. Suppose B has a central
primitive idempotent p with pB=k p. Put h=1_B-p and B0=hBh. Assume

    pKp != 0,
    U ~= Kp as left B-modules,
    V ~= pK as right B-modules.                   (15)

Let K0=hKh. If K0 is derived tensor-nilpotent over B0, meaning

    K0 tensor_(B0)^L ... tensor_(B0)^L K0 = 0      (16)

for some positive number of factors, then

    det C(A)=det C(B).                            (17)

If B0=0, the condition (16) is interpreted as automatic. It also has
an elementary sufficient instance: K0 projective as a B0-bimodule and
ordinary tensor-nilpotent. Neither projectivity nor a tensor-product
filtration of the full K is required by the theorem.

Proof. Since p is a central simple factor, Hochschild coinvariants split
as

    HH_0(B,K)=pKp direct_sum HH_0(B0,K0).

The off-diagonal blocks are killed in coinvariants by the commutator
with p. The actual trace equality of Claim 67 gives total dimension
one, so pKp!=0 implies dim pKp=1.

Order p first. Write the Cartan and kernel matrices as

    C(B)=[[1,0],[0,C0]],
    dim_Peirce K=[[1,r],[c,L0]],                   (18)

where C0=C(B0) and L0=dim_Peirce K0. By the actual module identifications
in (15), the stable incidence vectors are

    u=[1;c],          v^T=[1,r].                  (19)

The dual-number Schur expression from Claim 103 is consequently

    S = [[ 1/2, -r/2 ],
         [ -c/2, C0-L0+c r/2 ]].                 (20)

Taking the Schur complement of its upper-left entry cancels the
entire correction c r/2 and gives

    det C(A)=2 det S=det(C0-L0).                  (21)

This cancellation uses the actual endpoint identities (15); it is
not a consequence of the single trace equality.

For completeness, derived tensor nilpotence supplies the remaining
orientation rather than merely restating it as a determinant condition.
The functor K0 tensor_(B0)^L - acts on the Grothendieck group of finite
B0-modules with matrix

    W=L0 C0^(-1)

in the simple basis: it takes the projective B0 e_j to K0 e_j, and
a finite projective resolution gives the general formula. Finite
global dimension of B0 makes this an endomorphism of the bounded
derived category. Condition (16) makes a power of this functor zero,
so W is nilpotent. Therefore

    det(C0-L0)=det(I-W)det C0=det C0=det C(B).

Together with (21), this proves (17).

For the family A_m, choose p=e_1 in B=k^n. The basis maps

    Kp -> U,   b_i tensor a_1 |-> b_i,
    pK -> V,   b_1 tensor a_j |-> a_j

are B-module isomorphisms. Moreover hKh=0 by (9). Thus the theorem
proves det C(A_m)=det C(B)=1, for every m, while (12) makes the full
kernel graph radius arbitrarily large. The positive cancellation is
therefore usable strictly beyond the graph-radius hypothesis.

## 5. Scope and remaining construction problem

The family completely settles the automatic-graph question negatively,
even with all the Tor-independent external factors projective. It also
shows why high derived-quotient homology alone cannot recover that graph
bound: actual multiplication kills the offending tensor paths.

Theorem 4 retains one such cancellation as a source-side module
certificate. It does not prove that a general dual-number cut has a
central simple quotient factor, the endpoint identifications (15), or
the tensor nilpotence (16). In particular the existence of a useful
cut and the cancellation of more general interacting kernel paths
remain open. No general positivity of b^T adj(I-H)a is asserted when
det(I-H) is nonzero; in that setting Claim 104's full determinant
formula also retains its det(I-H) term.

The source family, its minimal resolutions, the actual bar multiplication,
and the central-simple-vertex theorem are new constructing arguments by
/root/field_reductions. The only imported mathematical inputs are the
supplied canonical primitive trace equality and dual-number cut formulas:

- Claim 67:
  `threads/cartan-determinant-proof/notes/2026-10-02-025252-primitive-corner-trace-equality-and-rank-two-growth.md`.
- Claims 101 and 103, for the derived quotient bar cone and actual
  dual-number tensor dimensions:
  `threads/cartan-determinant-proof/notes/2026-10-24-075058-singular-corners-force-infinite-tor-but-allow-euler-cancellation.md`
  and
  `threads/cartan-determinant-proof/notes/2026-10-24-081411-rational-euler-evaluation-and-sign-preserving-dual-number-cuts.md`.
- The filtered-kernel graph criterion being extended is Claim 104:
  `threads/cartan-determinant-proof/notes/2026-10-24-083442-filtered-multiplication-kernels-preserve-dual-number-cut-signs.md`.

These supplied arguments were not independently audited.

## Canonical implications

Claim 104 gains a second sufficient sign-preserving structure, using a
central simple quotient factor and actual endpoint module identifications.
The global-dimension-four family refutes automatic bounded kernel graph
radius even when all Tor conditions hold. Its actual bar products rule out
recovering that bound from homology growth alone. Suitable cuts and more
general cancellation structures remain to be constructed.

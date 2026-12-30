# Rational Euler evaluation and sign-preserving dual-number cuts

Date: 2026-10-24T08:14:11+09:00
Agent: /root/field_reductions (construction); /root (integration and attributed extensions)
Additional construction: /root supplied the extension by tensor-nilpotent
projective defect paths and its determinant calculation.
Status: proved/agent over every field; not independently audited or
owner-checked.

The results concern actual cuts of finite-dimensional split basic algebras.
They do not assert a universal choice of cut or redefine the CDC goal.
The main theorem preserves the Cartan sign through a singular dual-number
corner when the multiplication kernel has the stated projective structure.
The infinite Tor tail is retained and summed by a justified Abel limit.
For two-simple sources that kernel condition is automatic, giving a
positive subclass with no bound on source global dimension.

A second explicit finite-global-dimension source shows that existence of
an Abel sum alone does NOT identify it with a Schur complement. The
compatibility proof for dual numbers is essential.

## 1. The actual rational Euler matrix at a dual-number corner

Let e be primitive, f=1-e, and suppose

    R=eAe ~= k[epsilon]/(epsilon^2).

Put B=A/AeA, M=fAe, N=eAf and D=fAf. Denote by K the multiplication
kernel

    K=ker(M tensor_R N -> D).

This is a B-bimodule. It is the positive-degree-one homology of the
derived quotient Q=A/^L AeA. Use the homological convention

    H_0(Q)=B,  H_1(Q)=K,
    H_r(Q)=Tor_(r-1)^R(M,N), r>=2.                 (1)

These are the genuine homology groups of the bar cone, without a
stratifying assumption.

Index the remaining primitive idempotents by i,j. Every finite module
over R decomposes as a sum of regular and simple modules, so write

    f_i Ae ~= R^(a_i) direct_sum k^(u_i),
    eA f_j ~= R^(b_j) direct_sum k^(v_j).

Let m_i=2a_i+u_i and n_j=2b_j+v_j, and regard u,m as columns and v,n as
columns whose transposes are used on the right. Direct tensor calculation
gives, as Peirce-dimension matrices,

    dim(M tensor_R N)=(m n^T+u v^T)/2,
    dim Tor_h^R(M,N)=u v^T for every h>=1.          (2)

For the second formula, free summands have no positive Tor, while k has
the one-periodic free resolution with every differential multiplication
by epsilon. Tensoring that resolution with k makes every differential
zero. This proves the formula in all characteristics.

Let C=C(B) and let L be the Peirce-dimension matrix of K. The exact
multiplication sequence gives

    dim D = C + dim(M tensor_R N)-L.

Thus the Schur complement of the scalar corner entry 2 is

    S=dim D-m n^T/2=C-L+u v^T/2,
    det C(A)=2 det S.                              (3)

Equation (3) is also an actual rational Euler certificate. By (1)--(2),
the homology-dimension Poincare matrix of Q is

    H_Q(z)=C+z L+z^2 u v^T/(1-z).                  (4)

For 0<=s<1, the alternating series H_Q(-s) converges absolutely, entry
by entry. It has the genuine Abel limit

    lim_(s->1-) H_Q(-s)=C-L+u v^T/2=S.              (5)

No internal grading is needed here. The equality of this limit with the
Schur complement is proved by the module decomposition (2), not inferred
from the existence of a rational continuation. The ordinary alternating
series at s=1 usually diverges. If A has finite global dimension, Claim
101 ensures that u v^T is nonzero, so this is genuinely an infinite Tor
tail rather than a disguised finite complex.

## 2. A projective multiplication kernel preserves the quotient sign

Assume from now on that both A and B have finite global dimension. The
primitive-corner trace theorem in Claim 67 gives

    dim HH_0(B,K)=dim HH_0(R)-1=1.                  (6)

Suppose K is an indecomposable projective B-bimodule, say

    K ~= B e_p tensor_k e_q B.                     (7)

Hochschild coinvariants of this bimodule are e_q B e_p. Therefore (6)
implies dim e_q B e_p=1. Its Peirce-dimension matrix is

    L=C e_p e_q^T C,

where e_p,e_q on the right are coordinate vectors. Put x=C^(-1)u.
Factoring (3) by C gives

    S=C(I-e_p e_q^T C+x v^T/2).

The operator e_p e_q^T C is a rank-one projection because
e_q^T C e_p=1. For vectors a,b with b^T a=1,

    det(I-a b^T+x y^T)=(b^T x)(y^T a).

This follows by decomposing the space as k a direct_sum ker(b^T), or
by its rank-one adjugate. Applying it over Q yields

    det C(A)=det C(B) u_q v_p.                     (8)

The two factors u_q,v_p are nonnegative INTEGERS from actual R-module
decompositions. Since A and B have finite global dimension, each Cartan
determinant is a unit in Z. Consequently

    u_q=v_p=1,    det C(A)=det C(B).                (9)

Thus this singular-corner cut preserves the Cartan orientation. In
particular CDC for B implies CDC for A under (7). Infinite Tor and a
nonzero multiplication kernel are allowed. Source finite global
dimension is used through unimodularity and the Hochschild trace (6);
quotient finite global dimension is also load-bearing in (6).

## 3. Extension by projective defect paths with no extra return

The following additional construction was supplied by /root. Suppose

    K ~= (B e_p tensor_k e_q B) direct_sum K0,

where K0 is a projective B-bimodule and some tensor power of K0 over B
vanishes. Write its indecomposable projective multiplicity matrix as Z,
so

    dim_Peirce K0=C Z C,

with Z a matrix of nonnegative integers. Tensor products are ordinary
here because these bimodules are projective on both sides. Assume also
the finite return condition

    dim e_q(B direct_sum K0 direct_sum K0^tensor2
                      direct_sum ...) e_p=1.       (10)

The sum is finite by tensor nilpotence. This condition permits projective
defect paths but excludes extra returns between the distinguished pair.

Put Q0=I-ZC. Tensor nilpotence implies that ZC is nilpotent: left
tensoring by K0 acts on the projective Grothendieck group by ZC. Hence

    Q0^(-1)=sum_(r>=0)(ZC)^r,
    det Q0=1.

Both Q0^(-1) and (I-CZ)^(-1) have nonnegative integer entries. The return
condition is precisely

    e_q^T C Q0^(-1)e_p=1,                           (11)

since the successive summands are the Peirce dimensions of B,K0,K0^2,... .
The Schur matrix (3) is now

    S=C Q0-C e_p e_q^T C+u v^T/2.

After factoring C Q0, equation (11) again gives identity minus a
rank-one projection. The same determinant calculation yields

    det C(A)=det C(B)
       [e_q^T (I-CZ)^(-1)u]
       [v^T (I-ZC)^(-1)e_p].                       (12)

Each bracket is a nonnegative integer counting the indicated projective
defect paths with stable-module endpoints. Unimodularity forces both
brackets to equal one. Thus (9)'s sign preservation holds under this
larger set of explicit bimodule hypotheses as well.

The indecomposable case is Z=0; there (10) follows automatically from
(6). In the extended case tensor nilpotence implies HH_0(B,K0)=0: its
dimension is trace(ZC), and nilpotence makes this zero. Equation (6)
therefore still gives dim e_q B e_p=1. The additional content of (10)
is that no positive tensor power of K0 supplies another such return.

The general trace condition (6) alone does not imply projectivity of K,
the decomposition above, or the absence of these returns. Without such
a factorization the two nonnegative factors in (12) have not been
constructed. This is the exact remaining defect in this orientation
argument for a general quotient.

## 4. Rank two: dual-number and odd-periodic positive subclasses

Suppose A has two simples and finite global dimension, and one primitive
corner is R=k[epsilon]/(epsilon^2). The ordinary quiver has no loops.
Deleting the vertex e therefore gives B=k: every surviving positive
path at the remaining vertex would be a loop, or would have passed
through the deleted vertex. Equivalently, the quotient's radical equals
its square and hence is zero.

Equation (6) now says dim K=1, so K=k is automatically an indecomposable
projective B-bimodule. Equation (8) becomes

    det C(A)=u v.

Unimodularity proves

    det C(A)=1,  u=v=1.                             (13)

There is no bound on gldim A in this conclusion. All the homology groups
of the derived quotient have dimension one: H_0=k, H_1=k and H_r=k for
every r>=2. Its homological Euler series has Abel limit 1/2, positively
equal to the scalar Schur complement. Thus (13) is a genuine positive
rational certificate with a singular corner and an infinite Tor tail.

This yields a further conditional rank-two class. Let R be any primitive
corner, Delta=dim R, and let M be any one of the incident left or right
R-modules. Suppose its syzygies are eventually periodic with an ODD
period, allowing stable isomorphism modulo free summands. Then CDC holds
for A.

Here is a direct length proof. Every projective R-module is free, so an
exact sequence 0->Omega X->R^b->X->0 gives

    dim Omega X == -dim X (mod Delta).

An odd stable syzygy period therefore implies Delta divides 2 dim M.
On the other hand the two-by-two Cartan determinant has the form

    Delta d-(dim M)(dim N)=+1 or -1.

Consequently gcd(Delta,dim M)=1, so Delta divides two. If Delta=2, the
split local corner is the dual-number algebra and (13) applies. If
Delta=1, R=k; the trace formula gives K=0, and the ordinary tensor cut
with quotient k has determinant one directly. This proves the stated
odd-periodic subclass.

An even period gives no corresponding congruence: two syzygies already
preserve the length class modulo Delta. No claim is made that finite
source global dimension forces odd periodicity.

## 5. Abel summability need not agree with a Schur complement

The preceding compatibility is special; it cannot be transferred merely
because an infinite Tor sequence has a rational generating function.
Here is an explicit finite-global-dimension source witnessing the gap.

Let R=k[t]/(t^3), let L_i=R/(t^i) for i=1,2,3, and put

    A=End_R(L_1 direct_sum L_2 direct_sum L_3).

This algebra has dimension sum_(i,j) min(i,j)=14. The usual Auslander
construction gives global dimension two; for completeness the actual
simple functor resolutions are as follows. Write H_i=Hom_R(L,L_i) and
let T_i be its simple top. The maps are induced by the indicated quotient
and multiplication maps:

    0 -> H_1 --t--> H_2 --quotient--> H_1 -> T_1 -> 0;

    0 -> H_2 --(quotient,-t)--> H_1 direct_sum H_3
       --(t,quotient)--> H_2 -> T_2 -> 0;

    0 -> H_2 --t--> H_3 -> T_3 -> 0.               (14)

To verify exactness as functor resolutions, the displayed maps into L_i
generate all radical maps from L_1,L_2,L_3 into L_i. Their ordinary kernels
are respectively L_1,L_2,0. For the middle sequence, the kernel of
(t,quotient):L_1 direct_sum L_3->L_2 is the image of
(quotient,-t):L_2->L_1 direct_sum L_3. This map is injective. Applying
Hom_R(L,-) then gives (14), whose maps are radical and hence minimal.
Thus the simple projective dimensions are 2,2,1.

Cut at e selecting L_3=R. In the L_1,L_1 off-corner entry, the two incident
modules are

    Hom_R(L_3,L_1)=k,
    Hom_R(L_1,L_3)=t^2 R ~= k.

Their composite into End_R(L_1) is zero. The minimal resolution of k over
R alternates multiplication by t and t^2, so

    Tor_h^R(k,k)=k for every h>=0.

Its alternating homological series has the genuine Abel limit

    lim_(s->1-) sum_(h>=0) (-s)^h = 1/2.            (15)

But the corresponding Schur tensor entry is

    (dim k)(dim k)/dim R = 1/3.                    (16)

Equivalently, the L_1,L_1 entry of H_r(Q) has dimension one in EVERY
degree r>=0. Its Abel Euler value is 1/2, while the Schur complement's
entry is 1-1/3=2/3. Both are well-defined rational numbers and they differ.
The source has global dimension two throughout.

Thus even a genuine Abel sum of the derived-quotient homology need not
equal its formal Cartan Schur expression. An internal positive grading
does provide a coefficientwise Euler identity as in Claim 101, but it
retains internal shifts that the ungraded homological series in (15)
has discarded. One must either retain that grading or prove a separate
compatibility such as (2)--(5).

## 6. Rational compatibility for every radical-square-zero local corner

The following extension and example were supplied by /root after the
dual-number argument. They use rational continuation, with no claim of
Abel convergence when the displayed convergence radius is too small.

Let R=k direct_sum J with J^2=0 and dim J=r, so dim R=r+1. Let M be a
finite right R-module and N a finite left R-module. Put

    a=dim top M,  m=dim M,  c=(r+1)a-m,
    x=dim top N,  n=dim N,  d=(r+1)x-n,
    T=dim(M tensor_R N).

The kernels of the ordinary projective covers of M and N are the
semisimple modules k^c and k^d. Tensoring the cover sequence of M with N
gives

    h1:=dim Tor_1^R(M,N)=c x-a n+T.

Subsequent syzygies multiply semisimple multiplicities by r, so

    dim Tor_h^R(M,N)=c d r^(h-2), h>=2.             (17)

Thus the signed homological Tor series is the Taylor expansion at zero
of the explicitly determined rational function

    F(z)=T-z h1+z^2 c d/(1+r z).                   (18)

Its rational continuation is regular along 0<=z<=1. Direct substitution
and the two cover-length equalities give

    F(1)=a n-c x+c d/(r+1)=m n/(r+1).              (19)

This is proved from actual module covers and their finite recurrence,
not by stipulating a value for an arbitrary infinite series.

Apply (17)--(19) entrywise to an idempotent cut. If C_B is the quotient
Cartan matrix, L is the multiplication-kernel matrix, and h1,c d^T are
the corresponding Tor matrices, the signed homological series of the
derived quotient is the Taylor expansion of

    E_Q(z)=C_B-z L+z^2 h1-z^3 c d^T/(1+r z).

By (19), its rational value at z=1 is exactly

    dim(fAf)-m n^T/(r+1),                          (20)

the ordinary Schur complement. This extends rational compatibility to
every primitive radical-square-zero corner without a source grading.
It does not prove positivity of the determinant in general.

For r>1 the series generally has radius 1/r. It then cannot be evaluated
by an Abel limit as z approaches 1 within its original convergence
interval. Formula (20) is a finite-recurrence rational certificate, a
strictly different assertion from the Abel certificate of Section 1.

For a concrete positive example at every r>=1, take arrows

    a_1,...,a_r:1->2,  b:2->1,

retain exactly the length-two paths a_i b, and kill b a_i. All paths of
length three vanish. The radical of P1 is the direct sum of r copies
of P2 and rad P2=S1. Thus its simple projective dimensions are 1,2,
and its projective-row Cartan matrix is

    [[r+1,r],[1,1]].

Cut at vertex 1. The corner is R=k direct_sum k^r with square-zero
radical, the incident modules are M=k and N=k^r, and their multiplication
kernel is k^r. In every homological degree h>=0,

    Tor_h^R(M,N)=k^(r^(h+1)).

Consequently the derived-quotient Euler function is

    E_Q(z)=1-r z+r^2 z^2/(1+r z)=1/(1+r z).

Its rational value at 1 is the positive scalar 1/(r+1), exactly the
Schur complement. For r>=2 no genuine Abel evaluation at 1 is available.
This supplies actual finite-global-dimension sources distinguishing
rational continuation from Abel summability, while Section 5 shows that
even compatibility of an available Abel sum cannot be assumed for local
corners outside the square-zero class.

## 7. Inputs, provenance and precise scope

The finite-source trace input (6) is Claim 67, proved in

    threads/cartan-determinant-proof/notes/
    2026-10-02-025252-primitive-corner-trace-equality-and-rank-two-growth.md,

Section 2. Its hypotheses include finite global dimensions of A and
B=A/AeA. It gives the all-field split formula
dim HH_0(R)=1+dim HH_0(B,K), with no stratifying assumption.
The local source proof and conventions are used as supplied, without an
independent audit. The older three-simple peak note

    2026-10-02-002716-extremal-peak-quotient-forces-dual-number-corner.md,

Section 5, already uses the dual-number tensor-dimension calculation for
a specialized terminal-map obstruction. The present sign-preserving cut
theorem, its arbitrary-global-dimension rank-two consequence, the odd-
periodic extension and the actual Abel-Schur distinction are constructed
here from those ingredients.

The decomposition by tensor-nilpotent projective defects and the full
factorization (12) were supplied by /root and incorporated with that
constructing provenance. No independent audit of that contribution was
commissioned. The indecomposable-kernel calculation is its special case.
The radical-square-zero rational recurrence and the generalized
two-vertex example in Section 6 were also supplied by /root; their source
maps and finite recurrence are retained explicitly.

The derived quotient triangle and Tor indexing are the source-checked
bar model used in Claim 101. The ordinary algebra in Section 5 is the
classical Auslander algebra of the representation-finite algebra
k[t]/(t^3); (14) supplies the precise finite resolutions used here, so
no computational or additional literature assertion is needed for its
global dimension.

These results do not construct a suitable dual-number corner or a
projective multiplication kernel universally. At a general singular corner,
Claim 101 forces an unbounded Tor tail, but no recurrence or compatible
summation is supplied here. Even the presence of rational summability is
insufficient by Section 5. The full CDC goal remains open.
No computation is used.

## Canonical implications

Claim 103 records exact rational homological Euler evaluation at
radical-square-zero primitive corners and the failure of unrestricted
Abel--Schur compatibility. Claim 104 records the sign-preserving
singular-corner theorem and its rank-two consequences. The source of
orientation is the stated projective-kernel factorization and unique
return, not rationality alone. No universal supply of these cut data is
established.

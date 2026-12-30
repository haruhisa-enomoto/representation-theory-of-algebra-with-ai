# Noncentral cut cancellation with retained quotient and endpoint defects

Date: 2026-10-24T09:18:19+09:00
Agent: /root/field_reductions (construction); /root (integration)
Constructing agent: /root/field_reductions
Status: proved/agent over every field; not independently audited or
owner-checked.

This note removes centrality from the second sign criterion in Claim 104.
It replaces the central kernel block by an actual derived restriction
through a projective quotient. Its two-sided Tor corrections form a
bounded double-cone complex. Derived tensor nilpotence of that complex
preserves the Cartan sign. A further version retains failures of the
endpoint identifications as actual mapping cones.

The new assumptions are sufficient certificates, not automatic facts
about arbitrary finite-global-dimension sources. In particular the
projective quotient, the selected one-dimensional kernel component and
the required tensor nilpotence must be supplied. An explicit source
family realizes a noncentral quotient vertex and a nonzero degree-one
Tor defect with zero tensor square.

## 1. Actual cut data and the noncentral quotient

Let A be a finite-dimensional split basic algebra over a field k, let e
be primitive, and suppose

    eAe=k[epsilon]/(epsilon^2).

Put f=1-e, B=A/AeA, M=fAe and N=eAf. Assume A and B have finite global
dimension. Let

    K=ker(M tensor_(eAe) N -> fAf),
    U=ker(M --(-)epsilon--> M)/(M epsilon),
    V=ker(N --epsilon(-)--> N)/(epsilon N).

As recorded in Claim 104, these are respectively a B-bimodule, a left
B-module and a right B-module. For Peirce Cartan matrices and dimension
vectors u=dim U, v=dim V, the actual dual-number tensor calculation gives

    det C(A)=2 det(C(B)-dim_Peirce K+u v^T/2).     (1)

No finite Tor tail over eAe is assumed; (1) retains its proved rational
Euler contribution.

Let p be a primitive idempotent of B with

    pBp=k p.

Assume that multiplication is injective on

    Bp tensor_k pB -> B.                          (2)

Its image is I=BpB, so (2) identifies I with the external projective
B-bimodule Bp tensor_k pB. Put

    B0=B/I,        h=1_B-p.

No centrality of p is assumed. The exact sequence

    0 -> Bp tensor_k pB -> B -> B0 -> 0            (3)

is a length-one projective resolution on either side. For any B0-module
Z, tensoring (3) with Z gives B0 tensor_B^L Z ~= Z, because pZ=0.
Derived adjunction therefore identifies Ext_(B0)^i(X,Y) with
Ext_B^i(X,Y) for B0-modules X,Y. In particular

    gldim B0 <= gldim B.                          (4)

Order p first. Write

    C(B) = [[1,r_B],[c_B,D_B]],
    C0=C(B0)=D_B-c_B r_B.                         (5)

The second equality follows from the h,h corner of (3), where the
ideal is hBp tensor_k pBh. Consequently

    det C(B)=det C0.                              (6)

The quotient's finite global dimension and the identity (6) are thus
consequences of the actual projective ideal (2), not extra determinant
assumptions.

## 2. The retained derived kernel

Define the B0-bimodule complex

    T = B0 tensor_B^L K tensor_B^L B0.             (7)

It is bounded. More precisely, after restriction of scalars to B on
both sides, it is represented by the total double-cone complex with
terms

    degree 0: K,
    degree 1: (Bp tensor_k pK) direct_sum
              (Kp tensor_k pB),
    degree 2: Bp tensor_k pKp tensor_k pB.          (8)

The degree-one differential is the sum of the two action maps. The
degree-two differential has the usual opposite signs: it sends
x tensor k tensor y to (-x tensor ky, xk tensor y). Composing the
two differentials gives zero.

Indeed, the complex [Bp tensor pB -> B] is a bounded bimodule
resolution of B0 whose terms are projective as left and as right
B-modules. Tensoring it with K and with a second copy of that
resolution computes (7). Its outer B-actions need not factor through
B0 term by term; the total complex is the restriction of the actual
object (7) in the derived category. This distinction does not discard
any homology or require a splitting of K.

For a bounded complex W of finite B0-bimodules, let chi(W) denote its
Peirce Euler matrix, equivalently the alternating sum of its homology
dimension matrices. Set

    dim_Peirce K = [[d,r_K],[c_K,L_K]].

Taking the h,h corners in (8) yields the exact formula

    chi(T)=L_K-c_B r_K-c_K r_B+d c_B r_B.          (9)

The three correction terms are actual degree-one and degree-two
contributions. Replacing T by hKh, or by its ordinary degree-zero
quotient, would in general omit them.

## 3. A noncentral sign-preserving theorem

Theorem. Under the assumptions in Section 1, suppose

    dim pKp=1,
    U ~= Kp as left B-modules,
    V ~= pK as right B-modules.                   (10)

If the actual complex T in (7) has a zero positive derived tensor
power over B0, then

    det C(A)=det C(B).                            (11)

No tensor-product filtration or projectivity of K is required. The
nilpotence is imposed on the retained complex T, not on an ordinary
quotient that might forget its Tor homology.

Proof. With d=1, the endpoint isomorphisms in (10) give

    u=[1;c_K],          v^T=[1,r_K].

The matrix in (1) is therefore

    S = [[1/2, r_B-r_K/2],
         [c_B-c_K/2, D_B-L_K+c_K r_K/2]].

Taking its Schur complement at the scalar 1/2 and using (5) gives

    det C(A)
      =det(C0-L_K-c_B r_B+c_B r_K+c_K r_B)
      =det(C0-chi(T)).                            (12)

This equality locates the actual derived defect through the explicit
complex (8); it does not identify a potentially singular ordinary
quotient with a derived quotient.

Since B0 has finite global dimension and T is bounded, the functor

    T tensor_(B0)^L -

preserves the bounded derived category of finite B0-modules. Its action
on the Grothendieck group in the simple basis is

    W=chi(T) C0^(-1).                             (13)

To verify (13), evaluate the functor on the projectives B0 e_j and
then use actual finite projective resolutions. Derived tensor
nilpotence of T makes a power of this functor zero, hence makes W
nilpotent. Thus

    det(C0-chi(T))=det(I-W)det C0=det C0.

Equations (6) and (12) prove (11).

When p is central, r_B=c_B=0 and (7) reduces to hKh concentrated in
degree zero. This recovers Claim 104's central-simple criterion. In the
noncentral theorem the scalar condition dim pKp=1 must be included
explicitly: the equality dim HH_0(B,K)=1 does not by itself identify
pKp with a direct summand of the coinvariants when p is noncentral.
No such unproved extraction is used here.

## 4. Endpoint maps and their exact correction complexes

The endpoint isomorphisms can also be replaced by actual maps, provided
their remaining defects are retained. This gives a conditional theorem
with a fully specified complex, rather than declaring the defects zero.

Retain dim pKp=1 and (2). Suppose there are maps

    alpha:Kp -> U       of left B-modules,
    beta:pK -> V        of right B-modules,        (14)

whose p-components are isomorphisms. In particular dim pU=dim Vp=1.
In the derived categories over B0 put

    L = B0 tensor_B^L Kp,
    R = pK tensor_B^L B0,
    E = Cone(L -> B0 tensor_B^L U),
    F = Cone(R -> V tensor_B^L B0),                (15)

using the maps induced by alpha and beta. All these complexes are
bounded, and retain their actual differentials. Define the B0-bimodule
complex

    D = T direct_sum (L tensor_k F)[1]
          direct_sum (E tensor_k R)[1].           (16)

The shift [1] is homological, so it negates the Euler class. If D is
derived tensor-nilpotent over B0, then again det C(A)=det C(B).

Here is the exact identity underlying this extension. Write

    u=[1;c_K+x],       v^T=[1,r_K+y],

where x and y are Euler vectors of the endpoint defects; they need
not be nonnegative. Tensoring with the length-one resolution (3) gives

    chi(L)=c_K-c_B,         chi(R)=r_K-r_B,
    chi(E)=x,              chi(F)=y.              (17)

For example, the Euler vector of B0 tensor_B^L U is
u_h-c_B u_p=c_K+x-c_B, and subtracting chi(L) gives x. This
calculation retains the Tor correction even when the ordinary tensor
functor is not exact. The right calculation is the same.

Normalize C(B) by the two determinant-one block operations that
subtract c_B times its p-row and r_B times its p-column. Its normalized
matrix is diag(1,C0); the kernel matrix has lower-right block chi(T),
lower-left c'=c_K-c_B and upper-right r'=r_K-r_B. The normalized stable
vectors are [1;c'+x] and [1,r'+y]. Eliminating the scalar 1/2 in (1)
now gives, with no terms discarded,

    det C(A)=det(C0-chi(T)+c' y+x r')
            =det(C0-chi(D)).                      (18)

The second equality is the Euler formula for the actual external
tensor products in (16). Derived tensor nilpotence of D makes
chi(D) C0^(-1) nilpotent by the same functor argument as in (13).
Together with (6), this proves the asserted sign preservation.

If alpha and beta are isomorphisms, E and F vanish and D=T, recovering
Section 3. Without those isomorphisms, (16) exhibits the additional
objects whose tensor interactions have to be controlled. Mere equality
of the dimensions at p does not remove them. The nilpotence condition
is a statement about actual complexes and maps, not just about the
eigenvalues of their Euler matrices; no automatic nilpotence is claimed.

## 5. An explicit noncentral family with a nonzero Tor defect

Start from the family A_m in the supplied central-vertex note, for
m>=1. Recall its vertices 0,1,...,m+1, arrows

    a_i:0->i, b_i:i->0,

and the rule that the only surviving length-two paths are a_1b_1 and
b_i a_j for i,j>1. Its global dimension is four, and its right simple
S_1 has projective dimension four, by the previously supplied explicit
resolutions.

Adjoin a new vertex w and an arrow

    c:w->1,

with the additional relation c b_1=0. Denote the resulting algebra
by A_m^+. The old projectives and their resolutions are unchanged,
while the new right projective has basis e_w,c and radical cA_m^+=S_1.
Consequently

    dim A_m^+=m^2+3m+7,       gldim A_m^+=5.       (19)

This is again an all-field module construction. Cut at e=e_0. The
corner is still the dual numbers, and the quotient B has the arrow
c:w->1, with all vertices 2,...,m+1 isolated. Thus B is hereditary.
Choose p=e_1. It is noncentral, pBp=k, and Bp tensor_k pB maps
injectively onto the ideal with basis e_1,c. The quotient is

    B0=B/BpB=k^{m+1}

on the vertices w,2,...,m+1.

There is no new incident vector at w: c b_1=0, so e_wA_m^+e_0=0,
and there is no path from 0 to w. Hence K,U,V are the old modules,
extended by zero at w. Their new c-action is zero. The basis maps

    Kp -> U,   b_i tensor a_1 |-> b_i,
    pK -> V,   b_1 tensor a_j |-> a_j

are still B-module isomorphisms. Also dim pKp=1. This verifies every
endpoint condition in (10) at the noncentral p.

The derived defect T is nonzero. In the double cone (8), restricted
to h,h, one has

    hKh=0,          pBh=0,
    hBp=kc,
    pKh=span{b_1 tensor a_j : j>1}.

Therefore that complex has just the degree-one term

    T ~= direct_sum_(j=2)^(m+1)
           (S_w^left tensor_k S_j^right)[1]       (20)

as a B0-bimodule complex. All terms here have genuine B0-actions, and
the differential is zero. Since B0 is semisimple and j!=w for every
summand, every balanced product S_j^right tensor_(B0) S_w^left is zero.
Thus

    T != 0,        T tensor_(B0)^L T=0.           (21)

The noncentral theorem applies and gives det C(A_m^+)=det C(B)=1.
The quotient Tor correction in (20) is essential to the formula:
chi(T) is a negative, generally nonzero matrix, whereas the ordinary
kernel block hKh is zero.

For comparison with the other criterion in Claim 104, K still has
the external simple tensor factors supported at (1,1), (1,j), (j,1)
for j>1. Their right factors, and V, are projective right B-modules,
so all the required positive Tor groups vanish. Their factor graph
has the same nonzero spectrum as before, including radius

    (1+sqrt(1+4m))/2.

Thus the example also retains unbounded kernel graph radius. No central
simple quotient vertex with nonzero pKp is available: vertex 1 is
noncentral, and every other diagonal kernel component is zero.

## 6. Scope, source use and constructing provenance

Theorem 3 is an actual extension of the central-simple criterion:
noncentral incidence through Bp and pB is absorbed in the derived
restriction (7), with its two finite Tor corrections displayed in (8).
Theorem 4 records the further endpoint mapping-cone corrections. Both
positive conclusions follow from nilpotence of actual tensor functors;
they do not assume the determinant sign being proved.

The family in Section 5 verifies the noncentral theorem with a nonzero
derived defect. It does not prove that arbitrary sources have a vertex
satisfying (2), a one-dimensional pKp, suitable endpoint maps, or a
nilpotent corrected complex. Several interacting quotient vertices
are not eliminated automatically by this argument; their interactions
remain in T or D.

All new arguments in this note are constructions by
/root/field_reductions. The proposed direction, using a primitive
projective quotient and retaining endpoint defects, was assigned by
/root. Supplied inputs are used with their existing provenance:

- Claim 103's actual dual-number Schur formula:
  [2026-10-24-081411-rational-euler-evaluation-and-sign-preserving-dual-number-cuts.md](2026-10-24-081411-rational-euler-evaluation-and-sign-preserving-dual-number-cuts.md).
- Claim 104's stable incident modules and earlier criteria:
  [2026-10-24-083442-filtered-multiplication-kernels-preserve-dual-number-cut-signs.md](2026-10-24-083442-filtered-multiplication-kernels-preserve-dual-number-cut-signs.md).
- The central-vertex theorem and source family extended in Section 5:
  [2026-10-24-085452-unbounded-cut-kernel-growth-and-central-vertex-cancellation.md](2026-10-24-085452-unbounded-cut-kernel-growth-and-central-vertex-cancellation.md).

No earlier proof was independently audited. No new literature claim,
computer computation or data output underlies this note.

## Canonical implications

Claim 104 now includes cancellation through a noncentral heredity
vertex, retaining the actual derived kernel and endpoint mapping cones.
The former central-simple theorem is its special case. The noncentral
family realizes a nonzero tensor-nilpotent derived correction; it does
not supply the required structure for arbitrary finite-global-dimension
sources. The filtered-kernel and rank-two consequences remain in force.

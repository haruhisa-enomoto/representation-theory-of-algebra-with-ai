# Ext-finite Euler pairings and triangular homological repairs

Date: 2026-09-09T04:09:45+09:00
Agent: /root and /root/boundedness_construction
Status: proved/agent

The pairing, triangular and tensor arguments were independently audited by
/root/gsc_n2 and /root/gsc_n2/tau_orbit_transport_audit; /root checked the
complete proof. The connected-Euler and generic tensor arguments and the
general finite-pd-head extension are due to /root; the initial odd-return
rank argument and its synthesis with the triangular construction are due
to /root/boundedness_construction.

All modules are finite-dimensional right modules over an algebraically
closed field k. Characteristic zero suffices for all intended examples.
Write |A| for the number of simple types. Numerical ranks are over Q.
For an Ext-finite pair, meaning Ext_A^n(K,Y)=0 for n sufficiently large, put

    chi_A(K,Y)=sum_(n>=0) (-1)^n dim_k Ext_A^n(K,Y).

No finite Ext computation supplies any eventual-vanishing assertion below.

## 1. Connected automorphism families preserve finite Euler pairings

Let K,Y be A-modules, and let g,h belong to Aut(A)^0. Write K_g for
the twist with action v*a=v g(a). If (K_g,Y) and (K_h,Y) are Ext-finite, then

    chi_A(K_g,Y)=chi_A(K_h,Y).                                 (1)

Proof. Resolve K by finitely generated FREE A-modules.
Twist by x and identify each twisted free term with the original free
module by applying x^(-1) to its coordinates. After Hom_A(-,Y), this gives
a complex C_x with fixed term dimensions c_n and differential matrices
regular in x. The inverse map on the algebraic group is regular.

Let r_n(x) be the rank of C_x^n -> C_x^(n+1). Choose N beyond the Ext tails
at both g and h. At either point,

    r_N+r_(N+1)=c_(N+1).                                     (2)

Both ranks are lower semicontinuous, and their sum is everywhere at most
c_(N+1), since consecutive differentials compose to zero. Thus both ranks
are individually constant on an open neighbourhood of either point.
The connected algebraic group Aut(A)^0 is irreducible, so these two
nonempty open neighbourhoods intersect. Hence r_N(g)=r_N(h). Finally,

    chi_A(K_x,Y)=sum_(n=0)^N (-1)^n c_n - (-1)^N r_N(x)

at each of the two Ext-finite points, proving (1).

The intersecting neighbourhoods need not consist of Ext-finite points.
No openness of the full Ext-finite locus is used. The same proof works on
an irreducible connected algebraic subgroup. It survives field extension:
finite-dimensional Ext and its dimensions commute with scalar extension.

## 2. Stable odd returns give projective-Hom row formulas

Suppose

    Omega_A^d K is stably isomorphic to K_phi,                 (3)

where d>0 is odd and the image of phi in pi_0 Aut(A) has odd order. If
(K,Y) is Ext-finite, then chi_A(K,Y) is a rational linear combination of
the numbers dim Hom_A(P_v,Y), where P_v ranges over the indecomposable
projectives. The coefficients depend on K and its return, not on Y.

Here is the exact formula. Replace d and phi by d ell and phi^ell, where
ell is the odd order of phi in pi_0 Aut(A). Syzygies commute with twisting,
so the return remains odd; the new phi lies in Aut(A)^0 and fixes the
projective isomorphism types. Write K=P direct-sum N, with P projective
and N having no projective summand. Stable cancellation gives

    Omega_A^d N is isomorphic to N_phi direct-sum Q             (4)

for a projective module Q. Indeed any projective-factoring endomorphism
of a module without projective summands lies in the radical of its
endomorphism algebra. Thus a stable isomorphism between projective-free
modules lifts to an actual one; apply this after removing the projective
summands of the minimal syzygy. No self-injectivity is assumed.

Dimension shifting makes (N_phi,Y) Ext-finite. For the first d terms of
the minimal projective resolution of N, oddness and Euler additivity give

    chi_A(N,Y)+chi_A(N_phi,Y)
      =sum_(r=0)^(d-1) (-1)^r dim Hom_A(P_r(N),Y)
       -dim Hom_A(Q,Y).

Use (1) and add the original projective part:

    2 chi_A(K,Y)
      =2 dim Hom_A(P,Y)
       +sum_(r=0)^(d-1) (-1)^r dim Hom_A(P_r(N),Y)
       -dim Hom_A(Q,Y).                                      (5)

For an actual return of a projective-free K, Q=0. Over a self-injective
algebra minimal positive syzygies have no projective summands, again
giving Q=0. These are simplifications, not hypotheses of (5).

If Ext_A^{>0}(K,Y)=0, the left side is 2 dim Hom_A(K,Y).
For even d the two Euler terms subtract, so the proof does not express
the finite Euler characteristic as a projective-Hom row.

An earlier sufficient assumption was equality of the Zariski closures of
<phi> and <phi^2>. The present component-order condition is weaker. It
also covers finite even-order automorphisms inside Aut(A)^0.

## 3. Euler and Hom matrix ranks

Suppose every pair (K_i,Y_j) is Ext-finite. Suppose each K_i is a finite
direct sum of finite-pd modules and modules satisfying Section 2. Then

    F_ij=chi_A(K_i,Y_j),             rank F <= |A|.             (6)

For a finite-pd summand use its usual projective Euler formula; for an
odd-return summand use (5). Direct sums add rows. All rows lie in the SAME
space

    span_Q { (dim Hom_A(P_v,Y_j))_j : 1<=v<=|A| }.              (7)

Thus sums of such Euler matrices still have rank at most |A|, rather than
a bound multiplied by the number of matrices. If all positive Ext groups
vanish, replace F_ij by dim Hom_A(K_i,Y_j). If b source rows are outside
the stated class, the corresponding estimate is only rank F<=|A|+b.

This is an asymmetric pairing statement. It does not assume that either
K_i or Y_j is self-orthogonal. It is distinct from the existing theorem
that a self-orthogonal module with a twisted stable return is projective.

## 4. Arbitrary finite-pd heads with one terminal Tor

Let H,A be finite-dimensional, let L be an arbitrary finite H--A-bimodule,
and put Gamma=[[H,L],[0,A]], e=1_H. Let V_1,...,V_m be pairwise
Hom-orthogonal bricks over H, each of pd at most a fixed d>=1. Put

    X_i=V_i tensor_H eGamma,
    Y_i=V_i tensor_H L,
    K_i=Tor_d^H(V_i,L).

Assume Tor_s^H(V_i,L)=0 for 1<=s<d. If direct-sum X_i is self-orthogonal
and every K_i satisfies Section 3, then

    m <= |H|+|A| = |Gamma|.                                   (8)

There is no condition on projectivity or injectivity of the pieces of L
or on the form of its arrow maps, and H need not have finite global
dimension. Only the selected V_i have finite projective dimension.

Proof. Derived induction
C_i=V_i tensor_H^L eGamma is a bounded projective Gamma-complex with
homology X_i in degree zero and old K_i in degree -d. Truncation gives

    old K_i[d] -> C_i -> X_i -> old K_i[d+1].                   (9)

Derived adjunction gives Hom(C_i,X_j[n])=Ext_H^n(V_i,V_j).
Old A-projectives remain Gamma-projective, so
Hom(old K_i[d],X_j[n])=Ext_A^(n-d)(K_i,Y_j). The long exact sequence gives

    Ext_Gamma^n(X_i,X_j)=Ext_H^n(V_i,V_j)       for 0<=n<d,
    0 -> Ext_Gamma^d(X_i,X_j) -> Ext_H^d(V_i,V_j)
      -> Hom_A(K_i,Y_j) -> Ext_Gamma^(d+1)(X_i,X_j) -> 0,
    Ext_Gamma^n(X_i,X_j)=Ext_A^(n-d-1)(K_i,Y_j) for n>=d+2.

Consequently self-orthogonality forces all lower positive H-Ext to
vanish, the transgression to be an isomorphism, and
Ext_A^{>0}(K_i,Y_j)=0. If F is the Hom matrix, its rank is at most |A|.
The H-Euler matrix E_H has rank at most |H|, by resolving the perfect V_i.
The brick assumptions give

    E_H=I_m+(-1)^d F.

Thus m=rank I_m<=rank E_H+rank F<=|H|+|A|. Ordinary tensor-Hom adjunction
gives Hom_Gamma(X_i,X_j)=Hom_H(V_i,V_j), so the X_i remain pairwise
Hom-orthogonal bricks and their direct sum is basic.

For the three-vertex Neeman–Ranicki–Schofield (NRS) head,

    dim Ext_H^2(V_i,V_j)=(m-1)(m-2)+1-[i=j].

The exact resolution and conventions are in
[the terminal-Tor note, Section 1](2026-09-09-005844-injective-factorization-and-terminal-tor-obstructions.md). This matrix is c J_m-I_m, c=(m-1)(m-2)+1, and has full rational
rank m for m>=2. Thus the NRS application yields the stronger condition
m<=|A|. For a local old corner, two or more colours are already impossible
under the stated Tor and return assumptions.

## 5. Several Tor degrees, with componentwise Ext-finiteness

Allow arbitrary intermediate Tor in Section 4. Suppose that every
T_(i,s)=Tor_s^H(V_i,L), 1<=s<=d, satisfies Section 3 and every pair
(T_(i,s),Y_j) is independently known to be Ext-finite. Then
self-orthogonality of direct-sum X_i still implies (8).

Let Z_i be the truncation of C_i in degrees <=-1. Its cohomology in
degree -s is old T_(i,s). The triangle Z_i -> C_i -> X_i and the finite
cohomology filtration give

    I_m=E_H-sum_(s=1)^d (-1)^s F_s,
    (F_s)_ij=chi_A(T_(i,s),Y_j).                              (10)

All Euler characteristics are defined by the stated assumptions.
Every row of every F_s belongs to the same space (7), so their entire
sum has rank at most |A|. This gives (8).

Self-orthogonality of X has NOT been shown to imply the componentwise
Ext-finiteness assumed here. Unbounded derived Hom groups of different
Tor modules might cancel. The single-terminal-Tor version avoids this
additional hypothesis because its long exact sequence forces positive
Ext vanishing for that one homology module.

## 6. Tensor products of first-step return sequences

Let A=tensor_(j=1)^r A_j. Suppose each right A_j-module M_j has an exact
sequence

    0 -> (M_j)_(phi_j) -> P_j -> M_j -> 0,                     (11)

where P_j is projective and phi_j belongs to Aut(A_j)^0. Put
K=tensor_j M_j and P=tensor_j P_j. For ANY finite A-module Y with (K,Y)
Ext-finite,

    chi_A(K,Y)=2^(-r) dim Hom_A(P,Y).                          (12)

The target Y need not be a tensor product. The tensor K need not have
an odd return as an A-module. The groups Aut(A_j)^0 need not be tori or
commutative.

Proof. Let G be the product of the
connected groups Aut(A_j)^0. Pass to its function field k(G), with
generic point g=(g_j). In the free-resolution complex of Section 1,
vanishing of a cohomology group at the original point forces vanishing
at the generic point: every nonzero differential minor witnessing the
necessary rank at the original point stays nonzero in k(G). Therefore
if Ext^n(K,Y)=0 for n>N, the SAME bound N works for K_g. This reasoning
holds in every degree and uses no countable intersection of opens.
Every fixed left translate of g is also generic, so the bound holds
at all the translates used below.

For S a subset of the factors, let P_S denote K with M_j replaced by P_j
for j in S. For j outside S, tensoring (11) gives

    0 -> (P_S)_(phi_j) -> P_(S union {j}) -> P_S -> 0,         (13)

where phi_j acts only in its factor. Twist by g. The left endpoint has
j-th factor (M_j)_(phi_j g_j), whereas the right endpoint has
(M_j)_(g_j). The first is a LEFT translate of the generic point; no
commutation of g_j with phi_j is assumed.

Induction with the long exact Ext sequences shows that all generic
partial replacements, together with the finitely many translates
required for that induction, are Ext-finite against Y. Work now over
an algebraic closure F of k(G). The two endpoints of each sequence are
connected twists of each other: the relative twisting automorphism in
factor j is g_j^(-1) phi_j g_j, which lies in Aut(A_j)^0(F).
Equation (1) equates their finite Euler characteristics. Thus each
replacement doubles the Euler characteristic.

After all replacements, the middle is P_g, isomorphic to the projective
P because connected automorphisms fix projective isotypes. Hence
chi_A(P_g,Y)=dim Hom_A(P,Y), proving (12) for K_g. Compare K_g and the
original K using (1) over F to obtain (12) at the original point.
Ext dimensions are unchanged by scalar extension.

In particular finite sums of such tensor modules can be added to the
row class of Section 3. Equation (12) is a rational multiple of a
projective-Hom row, so Sections 4 and 5 remain valid for this enlarged
class.

For the following local factors take q of infinite multiplicative order
and lambda nonzero. In each case P_j=A_j:
* Quantum exterior Q_q=k<x,y>/(x^2,y^2,xy+q yx): the right module
  C_lambda with u x=v, u y=lambda v has Omega C_lambda=C_(q lambda).
  Take phi(x)=x, phi(y)=q y.
* Symmetric Liu--Schulz
  A_q=k<x,y,z>/(x^2,y^2,z^2,xy+q yx,yz+q zy,zx+q xz):
  M_lambda=A_q/(x+lambda y)A_q has Omega M_lambda=M_(lambda/q).
  Take phi(x)=x, phi(y)=q y, phi(z)=z.

Their diagonal automorphisms belong to the connected scaling groups and
their rank-one projective covers give (11). Consequently

    chi_A(tensor_j M_j,Y)=dim Y/2^r.

This holds for arbitrary Ext-finite targets Y, including targets that
are not tensor products. For positive-Ext-orthogonal pairs it is the
actual Hom dimension, so all parameter rows over this local tensor host
have rank at most one.

The right-module presentations and exact rank-one resolutions are proved
in the [quantum-exterior note](2026-09-09-032402-single-equivariant-lifts-and-the-nakayama-orbit-obstruction.md)
and the [Liu–Schulz note](2026-09-09-032402-liu-schulz-stabilizers-preserve-the-first-self-extension.md).
The latter also matches Marczinzik, arXiv:1608.04212v2, source lines
971–1008, after converting its parameter. These references support the
examples; the general pairing theorems above have independent proofs.

## Canonical implications

The general finite-dimensional homological ring epimorphism problem is
unresolved here. A finite target of larger rank restricts to an oversized
self-orthogonal module; a semisimple target restricts to a self-orthogonal
semibrick. The theorem excludes triangular repairs satisfying the stated
Tor pairing hypotheses. It does not say that all homological epimorphisms
have triangular form, that all old modules have an odd return, or that
the known quantum and tensor families exhaust possible Tor modules.

The remaining escapes include Tor modules outside the established
projective-Hom row classes and, with several Tor degrees, cancellations
between unbounded derived Hom groups of different homology modules.
Neither escape is shown feasible. No construction candidate was found.

Infinite projective dimension of a localization target is not failure
of compact generation of its localization kernel. Homological universal
localizations can have kernels generated by perfect cones. No general
K-theoretic rank assertion is used.

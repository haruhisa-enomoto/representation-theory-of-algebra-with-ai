# Exact colour Ext complexes from second-order deformations

Date: 2026-09-09T08:06:10+09:00
Agent: /root and /root/gsc_n2
Status: proved/agent
Provenance: the lead constructed the second-order deformation;
/root/gsc_n2 proved exactness of the induced complexes.
/root/boundedness_construction and /root/gsc_n2/tau_orbit_transport_audit
independently audited the full deformation, first-order class and
Bockstein argument; the latter also audited the elementary factor action.
Scope: p=m-2>=4, m>=6, any field. The theorem proves exactness for actual
colour maps on every original test target U_l. The
[complementary-target obstruction](2026-09-09-080610-noncoordinate-colour-maps-and-the-complementary-target-obstruction.md)
excludes their simultaneous omitted-map realization; this note does not
assert that passing the U_l identities produces a connecting bimodule.

Use the polarized notation U_i,E_i and the projective cover P_i of E_i.
For s!=i, alpha_s:Omega U_i->U_i sends x_s-y_s to 1 and the other
linear generators to zero. Put g_is=alpha_s dtilde_i on Omega E_i,
where dtilde_i:P_i->A is the row x_i,y_i,y_s. It has image in E_i.
The coordinate map gamma_i sends a syzygy vector to the sum of its
X_i and Y_i coordinates modulo ann U_i. Choose arbitrary scalars c_s
and put

    f_i=gamma_i+sum_(s!=i)c_s g_is : Omega E_i -> E_i.

For every l, the induced degree-one operator on Ext_A^*(E_i,U_l)
has square zero. This includes degree zero after passing from Hom
through the usual syzygy connecting map.

## Exactness theorem

Assume at least two coefficients c_(i,s) are nonzero for each colour i.
Extend f_i by zero to M=direct-sum_j Omega E_j. For each i,l put
H_i,l^n=Ext_A^n(E_i,U_l). The extension class of f_i induces a
degree-one operator d on these groups. For n>=1 its rank equals the
rank of the actual induced positive-Ext map into Ext_A^n(M,U_l),
under dimension shifting. In degree zero its rank refers to the
Yoneda action, and need not equal the rank of the actual Hom map.

The complex (H_i,l^*,d) is acyclic in every nonnegative degree.
Sections 1–4 prove d^2=0 for arbitrary scalar coefficients; Sections
5–7 prove exactness under the stated support condition.

## 1. A flat deformation of the coefficient algebra

Put R=k[t]/(t^3). Replace only factor i of A by

    B_i,R=R[x_i,y_i]/(x_i y_i-t^2, x_i^p-y_i^q),
    q=p+1.

This is free of rank D=p+q over R. Explicit monic reduction rules are

    xy -> t^2,
    y^q -> x^p,
    x^(p+1) -> t^2 y^(q-1).

Choose a monomial order with y^q>x^p, x^(p+1)>y^(q-1). The overlaps
of xy and y^q give the third rule; overlaps of xy with x^(p+1) give
t^2 times the second rule; and the remaining pair reduces by
x^(2p+1)=t^2 x^p y^(q-1) and y^(2q-1)=x^p y^(q-1).
Thus the standard monomials 1,x,...,x^p,y,...,y^(q-1) form an R-basis.
Let A_R be its tensor product with the other constant B factors.
Modulo t^2 this algebra is the trivial first-order deformation of A.

## 2. A free deformation of E_i with the desired first-order class

Write a_s=-c_s. For s!=i define a free rank-two R-module Y_s,R with
matrices, on a basis v_s,w_s,

    X_s = [[a_s t,0],[1,0]],
    Y_s = [[0,0],[1,-a_s t]].

They commute, X_s Y_s=0, and X_s-Y_s=a_s t I. The high-degree
relation holds because p>=4: X_s^p=(a_s t)^(p-1)X_s=0 and
Y_s^q=(-a_s t)^(q-1)Y_s=0 in R. Reduction at t=0 gives Y_s.
Form the free R-module

    U_i,R=B_i,R tensor (tensor_(s!=i)Y_s,R).

It is cyclic with relations x_s-y_s=a_s t for s!=i.
There is an A_R-linear epimorphism to a free rank-one R-module Z_R:
on Z_R let x_i=y_i=t and x_s=a_s t,y_s=0 for s!=i. The relation
x_i y_i=t^2 holds, and both high powers vanish. The epimorphism
uses the evaluation B_i,R->R and each covector v_s->1,w_s->0.
Put E_i,R=ker(U_i,R->Z_R). This kernel is R-free because the
sequence splits as R-modules, and it reduces to E_i.

The lifted generator row of E_i,R is

    x_i-t, y_i-t, y_s (s!=i).

For w in Omega E_i, its constant row value dtilde_i(w) belongs to
ann U_i=(x_s-y_s:s!=i). Evaluate it in U_i,R modulo t^2. The
coefficient of t is sum_s a_s alpha_s(dtilde_i(w)); the two shifted
generators contribute minus the sum of the X_i,Y_i coordinates.
Hence the short exact sequence from E_i,R/t^2 has extension map

    sum_s a_s g_is - gamma_i = -f_i.

This identifies its Yoneda class without assuming a deformation
classification or a multiplication formula for the Ext algebra.

## 3. All targets deform with zero first-order class

Every test module U_l extends to an R-free A_R-module U_l,R whose
reduction modulo t^2 is the trivial deformation.
If l=i, use the free B_i,R factor and the constant Y_s factors.
If l!=i, keep every other factor constant, and on its ith Y factor set

    X_i=Y_i=[[0,t^2],[1,0]].

Then X_i Y_i=t^2 I. Since p>=4, both X_i^p and Y_i^q vanish modulo
t^3. Modulo t^2 the matrices are precisely the original Y matrices.
This is an explicit flat target deformation with no first-order term.

The restriction p>=4 is essential in this construction: at p=3 the
matrix X_i^3=t^2 X_i need not vanish, matching the exceptional excess
rank found in the five-colour case.

## 4. The Bockstein calculation

Take a resolution P_R of E_i,R by finite free A_R-modules. It may be
chosen to reduce to a projective resolution of E_i: all its syzygies
are R-free, since each defining sequence splits over R. Apply
Hom_(A_R)(-,U_l,R). The resulting complex C_R has finite free R-terms
and reduces to a complex computing Ext_A^*(E_i,U_l).

After choosing R-bases, write its differential as

    d_R=d_0+t d_1+t^2 d_2.

The equation d_R^2=0 gives

    d_0 d_1+d_1 d_0=0,
    d_1^2+d_0 d_2+d_2 d_0=0.

Thus d_1 induces a degree-one map on H^*(C_R/t), and its square is
zero. Because the algebra and target are trivial to first order, this
Bockstein is, up to sign, the contravariant Yoneda action of the
first-order source extension. Its class is -f_i by Section 2.
Equivalently, lift the source extension to the free resolution: the
first-order coefficient of that differential is a comparison lifting
the extension map, while the target introduces no extra term.
Consequently the induced action of f_i on Ext_A^*(E_i,U_l) squares
to zero, as asserted.

This argument only uses a second-order deformation of the algebra
and its modules. It makes no claim that E_i deforms over a fixed A
to all orders, or that f_i has square zero in Ext_A^2(E_i,E_i).
The assertion concerns its action on the specified test targets U_l.

## 5. Elementary one-factor actions

The unit self-extension alpha of Y acts on Ext_B^n(Y,Y)=Y by multiplication
by1 when n is even and by x^(p-2)-y^(q-2) when n is odd. This follows from
the alternating rank-one resolution with maps x-y and x^(p-1)+y^(q-1).
Since p>=4, the latter coefficient vanishes in Y. Thus the resolution-index
complex is

    k --1--> k --0--> k --1--> k --0--> ... .               (3)

The same alternating action holds for xi_x in Ext_B^1(k,k) on
Ext_B^n(k,Y), which is one-dimensional in every degree. Here is a direct
proof without invoking cohomology operators. Put K_x=B/(y,x^2). The
sequence 0->k->K_x->k->0 represents xi_x. Both K_x and Y are self-dual.
Applying the rank-one resolution of Y to K_x gives alternating maps x and0,
so dim Ext_B^n(K_x,Y)=dim Ext_B^n(Y,K_x)=1 for all n>=0. If r_n is the
rank of the connecting xi_x action in the source long exact sequence,
then exactness gives

    r_n+r_(n-1)=1, r_(-1)=0.

Hence r_n is1 in even degrees and0 in odd degrees, proving (3).
This particular argument also works at p=3; the restriction p>=4 is needed
for the alpha action and the full square-zero deformation.

The extension eta=xi_x+xi_y represented by 0->k->Y->k->0 acts as zero
on Ext_B^*(k,Y). This follows from the same source exact sequence, now
with middle group Ext_B^n(Y,Y) of dimension2 and adjacent groups of
dimension1. The ranks of the connecting maps are all zero.

Tensor products carry the usual Koszul signs. A linear combination of
the operators (3), with at least one nonzero coefficient, is an acyclic
complex on the tensor product of the corresponding index spaces. One
factor has an explicit contracting homotopy, and its odd homotopy
anticommutes with the operators on other factors. This works also in
characteristic two.

## 6. The source exact-sequence filtration

Fix i,l, and let

    beta_n:Ext_A^n(k,U_l)->Ext_A^n(U_i,U_l)

be induced by U_i->k. There is a short exact sequence for EVERY n>=0:

    0 -> A_n=coker beta_n -> H_i,l^n
      -> K_(n+1)=ker beta_(n+1) ->0.                      (4)

The naturality identities of the actual maps from the [construction proof](2026-09-09-080610-noncoordinate-colour-maps-and-the-complementary-target-obstruction.md) are

    i_i f_i = alpha_i Omega i_i             stably,
    f_i Omega tau_i = tau_i Omega zeta_i,                 (5)

where i_i:E_i->U_i, tau_i:Omega k->E_i is the quotient map,

    alpha_i=sum_(s!=i)c_(i,s)alpha_s,
    zeta_i=eta_i-sum_(s!=i)c_(i,s)xi_(x_s).

The first identity discards the projectively trivial composite i_i gamma_i;
the second is the explicit generator-row identity of the construction.
Consequently (4) respects the degree-one actions alpha_i on A and zeta_i
on K, with the usual harmless sign on the shifted quotient. Together with the square-zero action proved in Sections 1–4,
it is a short exact sequence of complexes.

### Self target l=i

The map beta_n is injective and has image soc U_i in each weak-composition
component. Thus K=0 and

    H_i,i^n=(U_i/soc U_i) tensor F_(m-1)^n,

where F is the tensor product of m-1 one-dimensional-per-degree resolution
index spaces. The action alpha_i is the linear combination (3) on these
factors. At least one coefficient is nonzero. This complex is acyclic in
all nonnegative degrees, including degree zero.

### Cross target l!=i

The i-th degree of Ext_A^*(k,U_l) is a distinguished index. The map beta is
injective on the summands with that index zero, and zero on all summands
with that index positive. All other indices range over the m-2 common Y
factors s!=i,l. Consequently:

* A is a fixed coefficient space of dimension 2^m-1 tensored with the
  common-factor resolution-index space. The induced alpha_i action is
  the linear combination with coefficients c_(i,s), s!=i,l. The l-th
  direction is zero because its target is the injective B_l.
* K is the direct sum of the components with positive i-th index, tensored
  with the common-factor Ext_B^*(k,Y) spaces. In zeta_i, eta_i is zero by
  Section 5 and the l-th direction is zero by injectivity of B_l. Hence the
  differential is the same nonzero common-factor exterior combination,
  up to sign.

Because at least two c_(i,s) are nonzero, deleting the single index l
leaves a nonzero coefficient. Both pieces are therefore acyclic.
There is no truncation defect in K shifted as in (4): K_0=0, and for each
fixed positive i-index its common-factor complex begins at degree zero
with an injective outgoing differential. Its shift in (4) remains
acyclic in the allowed degrees n>=0. Thus (4) and the square-zero action imply that H_i,l
is acyclic for every cross target as well.

We have proved the full statement

    (Ext_A^*(E_i,U_l), f_i^*) is acyclic in degrees n>=0.   (6)

## 7. Exact ranks and the remaining construction problem

Put e_i,l(n)=dim H_i,l^n and rho_i,l(n)=rank d_n, with rho_i,l(-1)=0.
Then (6) gives

    rho_i,l(n-1)+rho_i,l(n)=e_i,l(n)       for all n>=0.    (7)

For n>=1, the ranks on the left are understood as the Ext degree-one
actions; for n>=2 both are directly the ranks of the actual induced
positive Ext maps into M. In particular all common-column identities,
which are required only for n>=3, hold:

    rho_l,l(n-1)+rho_l,l(n)-rho_i,l(n-1)-rho_i,l(n)
       =e_l,l(n)-e_i,l(n).

The exact dimensions, including n=0, are

    e_l,l(n)=(c_0-1)b_n,
    e_i,l(n)=b_n+(2^m-1)a_n  (i!=l),
    b_n=binom(n+m-2,m-2), a_n=binom(n+m-3,m-3),
    c_0=(2m-3)2^(m-1).

The sequences rho are uniquely determined by (7), beginning with
rho(0)=e(0). Equivalently their generating series are the corresponding
series for e divided by1+z.

Let H_i=ker(f_i:M->E_i), using the retained epimorphism. Its source long
exact sequence gives, for n>=1,

    dim Ext_A^n(H_i,U_l)
      =dim Ext_A^n(M,U_l)-rho_i,l(n)
          +e_i,l(n+1)-rho_i,l(n+1)
      =dim Ext_A^n(M,U_l).                               (8)

This is an equality of dimensions, not an isomorphism of modules H_i,
and not a claimed common kernel. It also does not establish compatible
omitted-map cokernels, the required first Tor vanishings, or a full
connecting bimodule. The exact rank obstruction excluding a single
correction direction has been removed for these maps; those remaining
module-level conditions are not established by this argument. The [complementary-target proof](2026-09-09-080610-noncoordinate-colour-maps-and-the-complementary-target-obstruction.md)
excludes this fixed scalar-correction family using W_k targets,
although all the U_l identities proved here remain valid. The general realization problem remains
open.

## Canonical implications

This gives an exact all-degree boundary for the choice of test targets:
the full U_l rank identities hold for actual maps that cannot belong to
any simultaneous omitted-map realization. The proof of failure uses
W_k, whose operators have different ranks. The square-zero assertion
in this note is restricted to the U_l targets.
The [augmentation theorem](2026-09-09-075724-all-degree-augmentation-vanishing-for-polarized-radicals.md) supplies the
exact dimensions used above. No algebra computation or data output
was used.

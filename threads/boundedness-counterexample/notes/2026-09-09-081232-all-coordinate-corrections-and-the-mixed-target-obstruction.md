# All-coordinate corrections pass the separate tests but fail a mixed probe

Date: 2026-09-09T08:12:32+09:00
Agent: /root/gsc_n2
Origination: /root proposed the all-coordinate correction and curved deformation;
/root/gsc_n2 found the mixed Y/Z probe and exact rank defect, including m=5.
Independent audit: /root and /root/gsc_n2/tau_orbit_transport_audit checked the
mixed calculation; /root/boundedness_construction checked the revised map and
deformation. The child also checked frame preservation and all-factor flatness.
Status: proved/agent. This excludes the specified maps, not all
maps out of shifted radicals or the general Boundedness construction.

## 1. The revised actual maps

Over a field k, fix m>=5, p=m-2, q=p+1, and

    B=k[x,y]/(xy,x^p-y^q), A=B^(tensor m), Y=B/(x-y),
    U_i=B_i tensor (tensor_(s!=i)Y_s), E_i=rad U_i,
    Z=B/(x+y^(q-1))=k[y]/(y^q), with x=-y^(q-1).

The minimal projective cover P_i=A^(m+1)->E_i has coordinates
X_i,Y_i,Y_s (s!=i), mapped to x_i,y_i,y_s. Let Omega E_i be its kernel.
Write K_i=Omega U_i=(x_s-y_s:s!=i). The map alpha_s:K_i->U_i sends
x_s-y_s to1 and the other displayed generators to0. Its [noncoordinate lift](2026-09-09-080610-noncoordinate-colour-maps-and-the-complementary-target-obstruction.md)
g_(i,s):Omega E_i->E_i uses the generator-row lift P_i->A.

Replace the old sum of only X_i,Y_i by

    Gamma_i(v)=v_(X_i)+v_(Y_i)+sum_(s!=i)v_(Y_s) mod K_i.

On Omega E_i this has image in E_i. Choose scalars c_(i,s) satisfying

    c_(i,s)!=1 for every s!=i,
    at least two c_(i,s) are nonzero in every row i.        (1)

The latter is the proposed candidate condition; the mixed contradiction
below uses only one nonzero coefficient in the selected row. Define

    f_i=Gamma_i+sum_(s!=i)c_(i,s)g_(i,s):Omega E_i->E_i,   (2)

and extend by zero on the other summands of M=direct-sum_i Omega E_i.
The theorem holds over every field whenever scalars satisfying (1) exist;
for example all c_(i,s)=2 over C.

The earlier kernel-frame and epimorphism properties survive. The frame
vectors beta_j^i have only an X_i or Y_i coordinate, so Gamma agrees with
the old map there, and every g_(i,s) vanishes. The epimorphism witnesses
now give y_i, x_i, and y_s-x_i; these still generate E_i. Every correction
vanishes on these witnesses because their generator-row value is zero.

The exact row computation changes the quotient action to

    f_i Omega tau_i=tau_i Omega zeta_i,
    zeta_i=sum_s eta_s-sum_(s!=i)c_(i,s)xi_(x_s),          (3)

where tau_i:Omega k->E_i is the quotient and eta_s=xi_(x_s)+xi_(y_s).
The image-side action still comes from alpha_i=sum c_(i,s)alpha_s,
because inclusion E_i->U_i composed with Gamma_i factors through P_i.

## 2. Why the previous separate target tests pass when m>=6

First, every Ext_A^*(E_i,U_l) complex induced by (2) is acyclic when p>=4.
In the source exact-sequence filtration, all eta_s in (3) act as zero
on Ext_A^*(k,U_l). The [exact-complex proof](2026-09-09-080610-exact-colour-ext-complexes-from-second-order-deformations.md)
therefore applies once square-zero action on the whole Ext group is
established. Condition (1) leaves a nonzero common Y direction after
any single target index is deleted.

Here is the concrete square-zero verification. Let R=k[t]/(t^3), and
deform every factor s to the monic flat algebra

    B_(s,R)=R[x_s,y_s]/(x_s y_s-lambda_s t^2, x_s^p-y_s^q),
    lambda_i=1, lambda_s=1-c_(i,s) (s!=i).

The standard monomials 1,x,...,x^p,y,...,y^(q-1) form an R-basis,
as follows from the monic Groebner relations xy-lambda t^2,
y^q-x^p, x^(p+1)-lambda t^2 y^(q-1).
For source factors s!=i put a_s=-c_(i,s) and use

    Y_s=[[0,lambda_s t^2],[1,-a_s t]], X_s=Y_s+a_s t I.

Then X_sY_s=Y_sX_s=lambda_s t^2 I and X_s^4=Y_s^4=0. The top row
(1,t) has eigenvalues y_s=t, x_s=(1+a_s)t, since lambda_s=1+a_s.
Use a free source factor i with x_i=y_i=t on its top quotient.
The kernel of the resulting surjection to R is R-free. The cover
vectors x_i-t,y_i-t,y_s-t show that its first-order class is

    sum a_s g_(i,s)-Gamma_i=-f_i.

Each target U_l has an R-free deformation constant modulo t^2: use the
free l-th factor and X_s=Y_s=[[0,lambda_s t^2],[1,0]] elsewhere. The
relations hold because p>=4. A degreewise R-free resolution and Hom
complex give d=d_0+t d_1+t^2d_2 and

    d_1^2+d_0d_2+d_2d_0=0.

Since the algebra and target are constant to first order, d_1 induces
f_i^* up to degree signs. This proves square-zero action and completes
the previously audited filtration proof of acyclicity. No square-zero
assertion for the mixed targets of Section 3 follows from this argument.

Second, take any tensor target consisting only of B and Z factors. If
there is at least one Z factor, all U_i and C_j are positive-Ext-perpendicular
to it. The action eta on Ext_B^*(k,Z) is an isomorphism in every degree,
and xi_x,xi_y occupy the complementary even/odd steps. Thus every Z-factor
term in (3) has nonzero coefficients in both parities: 1,1 at i or
1-c_(i,s),1 elsewhere. A highest Z-index proves that zeta_i is injective
for every colour. All colour rank identities consequently agree. If the
target is all B, positive Ext vanishes outright.

Thus, in particular for m>=6, (2) passes both the U_l target tests and
every separate B/Z tensor test. Those successes do not settle a simultaneous
omitted-map realization.

## 3. A mixed tensor gives unequal rank defects

Choose i!=j with c_(i,j)!=0, and take

    T=Y_j tensor (tensor_(s!=j)Z_s),
    kappa_n=dim Ext_A^n(k,T)=binom(n+m-1,m-1).

Every C_h has positive Ext zero against T: its one-factor resolutions
alternate x and y, acting on Y by epsilon,epsilon and on Z by
-y^(q-1),y in either order. These complexes are exact in positive degrees.
The omitted-map rank identities therefore apply to this target.

The base actions used below are elementary. The Z resolution alternates
v=x+y^(q-1) and w=x^(p-1)-y. Evaluating it in K_x=B/(y,x^2) gives x,0,
so Ext_B^n(K_x,Z) has dimension1 in every degree by self-duality.
The length-two extension LES makes xi_x even-isomorphism/odd-zero on
Ext_B^*(k,Z). Evaluation in K_y=B/(x,y^2) gives0,-y, hence Hom dimension2
and positive Ext dimension1; its LES makes xi_y even-zero/odd-isomorphism.
Therefore eta is an isomorphism in every degree, also at p=3.

### Colour j

Here Ext_A^{>0}(U_j,T)=0, so the source long exact sequence gives

    H_j^n:=Ext_A^n(E_j,T) ~= Ext_A^(n+1)(k,T), n>=1,
    e_j(n)=kappa_(n+1).

The eta_j term acts by zero on the Y_j factor. On every Z_s, s!=j,
the corresponding term of zeta_j has coefficients 1-c_(j,s),1 in the
two parities, both nonzero by (1). A highest Z_s index proves injectivity.
Thus the actual positive-Ext ranks satisfy

    rho_j(n)=kappa_(n+1), n>=1,
    rho_j(n-1)+rho_j(n)-e_j(n)=kappa_n, n>=2.              (4)

### Colour i

Only the Y_j factor contributes positive resolution indices to
Ext_A^*(U_i,T). Its coefficient space is Z_i tensor Y_j, of dimension2q.
The map beta_n:Ext_A^n(k,T)->Ext_A^n(U_i,T) has rank1 in every degree:
it is injective on the pure j-index and zero on every other index.
Its image is the fixed socle coefficient line. Hence

    0 -> A_n=coker beta_n -> H_i^n
      -> K_(n+1)=ker beta_(n+1) ->0,
    dim A_n=2q-1, dim K_(n+1)=kappa_(n+1)-1,
    e_i(n)=kappa_(n+1)+2q-2.                             (5)

The action on A is c_(i,j)alpha_j. The action on K is zeta_i and is
injective: its eta_i term raises the Z_i index invertibly, while all
other terms preserve that index. The highest-index argument also
applies after restriction to K, which excludes only the pure j-axis.

For a filtered linear map whose quotient map is injective, its kernel
is precisely the kernel of its subspace restriction. Thus (5) gives

    rho_i(n)=kappa_(n+1)-1+rank(alpha_j on A_n).           (6)

No square-zero hypothesis on H_i is used here.

For p>=4, alpha_j has even coefficient1 and odd coefficient0 on Y_j.
Its ranks on A therefore alternate 2q-1 and0. Equations (5),(6) yield

    rho_i(n-1)+rho_i(n)-e_i(n)=kappa_n-1.                 (7)

For p=3 (m=5,q=4), its odd coefficient is epsilon_j. On
(Z_i tensor Y_j)/soc this has rank q-1; its even rank is2q-1. Therefore

    rho_i(n-1)+rho_i(n)-e_i(n)=kappa_n+q-2
                                             =kappa_n+2. (8)

These assertions concern n>=2, so no degree-zero Hom/stable-Hom issue occurs.

## 4. Exact contradiction and scope

Any common omitted-map diagram with kernels C_h, cokernels E_h, and these
actual colour maps must satisfy, for n>=3,

    e_j(n)-e_i(n)
      =rho_j(n-1)+rho_j(n)-rho_i(n-1)-rho_i(n).

Equivalently the two defects in (4) and (7) or (8) must agree. For m>=6
they differ by1; for m=5 they differ by2. This is a contradiction already
at n=3 over every field satisfying (1).

Hence the all-coordinate scalar-correction family (2) cannot be realized
as such a common B-half, for any m>=5. The statement allows arbitrary
kernel embeddings and arbitrary total cokernel. It does not cover arbitrary
coefficient-module-valued correction classes, off-diagonal maps from other
Omega E_h summands, or other choices of middle module.

The m>=6 success against U_l and B/Z-only targets is valid and illustrates
why those tests were insufficient. The mixed Y/Z target supplies the missing
necessary identity. This is a closed candidate family, not a resolution of
the Boundedness conjecture.

## Canonical implications

This is the second family excluded in claim 100. Unlike the first, it
passes every separate B/Z test as well as all original U_l tests when
m≥6. The mixed target still gives an exact obstruction. All canonical
consequences are restricted to the stated maps and coefficients.
No algebra computation or data output was used.

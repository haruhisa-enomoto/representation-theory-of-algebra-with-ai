# Square-zero colour maps pass every B/Y/Z test but have no common repair

Date: 2026-09-09T08:49:21+09:00
Agent: /root/boundedness_construction, with /root
Status: proved/agent; independently audited by /root and /root/boundedness_construction
Scope: the explicit maps below over every field. Epimorphisms and residue
formulas hold for m>=5. Tensor compatibility holds for m>=6. The subsequent
three-dimensional-probe note excludes the common B-half for ALL m>=5,
indeed for every map from this middle; this note preserves the valid intermediate
compatibility and partial-frame results.

## 1. Actual epimorphisms

Put B=k[x,y]/(xy,x^p-y^q), p=m-2, q=p+1, A=B^(tensor m),
Y=B/(x-y). Let U_i have B at i and Y elsewhere, E_i=rad U_i,
M_i=Omega E_i, M=direct-sum_i M_i. Use the cover P_i=A^(m+1)->E_i
with coordinates X_i,Y_i,Y_s (s!=i) and generator row
(x_i,y_i,y_s). Let rho_X be the X_i-coordinate map to E_i and
g_(i,s) the [unit-direction lifts](2026-09-09-080610-noncoordinate-colour-maps-and-the-complementary-target-obstruction.md). Define

    f_i=rho_X-sum_(s!=i)g_(i,s):M_i->E_i,

extended by zero on the other summands of M.

These maps are epic. The following vectors lie in M_i and have the
specified values:

* X_i=y_i maps to y_i, because its lifted row value is zero in A.
* X_i=y_s,Y_s=-x_i maps to y_s, again with zero lifted row value.
* X_i=x_s-y_s maps to -x_i. Its coordinate value is zero modulo
  ann U_i, while its lifted row value is x_i(x_s-y_s), and only
  g_(i,s) has the nonzero value x_i.

These generate the radical E_i. The induced source direction is

    zeta_i=sum_(s=1)^m xi_(x_s),                         (1)

independent of i. In particular every scalar column has exactly one
occupied coordinate, so both-generator scalar-column obstructions do not apply to it.

## 2. A genuine square-zero extension class for p>=4

For R=k[t]/(t^3), keep the algebra A_R=A tensor_k R constant. At
factor i use its regular module. At every s!=i use the rank-two
source module with matrices

    X_s=[[t,0],[1,0]], Y_s=[[0,0],[1,-t]].

They satisfy XY=YX=0 and X^4=Y^4=0. For p>=4 the defining
relations hold. Equivalently the cyclic source relation is
x_s-y_s=t. Give the common rank-one top the character
x_s=t,y_s=0 in EVERY factor, using the regular factor evaluation
at i and covectors (1,0) elsewhere. All source and top modules are
R-free. Thus the kernel E_(i,R) is R-free.

Its covering row is (x_i-t,y_i,y_s). The first-order cocycle on a
lifted relation is sum_(s!=i)g_(i,s)-rho_X=-f_i. Both algebra and
any constant test module have trivial deformations. A free A_R
resolution gives a free Hom complex with differential

    d=d_0+t d_1+t^2 d_2,
    d_1^2+d_0d_2+d_2d_0=0.

Hence f_i acts square-zero on Ext_A^*(E_i,T) for EVERY finite
target T. Taking T=E_i and applying this to the identity class also
proves f_i^2=0 in Ext_A^2(E_i,E_i), unlike the earlier curved-algebra
argument which controlled only selected target actions.

## 3. All tensor B/Y/Z positive-degree actions are acyclic

Let Z=B/(x+y^(q-1)) and let T be any tensor of B,Y,Z factors.
Set S={s!=i:T_s=Y}. Use the exact source-LES filtration

    0 -> A_n=coker beta_n -> H_n=Ext_A^n(E_i,T)
      -> K_(n+1)=ker beta_(n+1) ->0,

where beta:Ext^*(k,T)->Ext^*(U_i,T). Let C_i(T) be the cyclic
coefficient quotient of U_i with factor T_i at i, factor Y at each
s!=i whose target is B or Y, and factor k at each other position.
Let F_S have one basis vector per nonnegative multi-index on S,
graded by total degree. The rank-one factor resolutions give
Ext^*(U_i,T)=C_i(T) tensor F_S. The beta image is soc C_i(T)
in each resolution multi-index supported on S: the B factors use
the socle inclusion into Hom(Y,B), Y factors use the socle inclusion
into Ext(Y,Y), and Z factors contribute their one-dimensional Hom.
Thus A_*=(C_i(T)/soc C_i(T)) tensor F_S. The action on A is the
negative sum of the unit alpha_s operators, s in S. For p>=4 these
are the exterior differentials, with even-to-odd coefficient1 and
odd-to-even coefficient0.

On F=Ext^*(k,T), the action is (1). For both Y and Z target factors,
xi_x has the same alternating pattern; a B target contributes only
degree zero. Thus if T has a nonfree factor, F is the acyclic tensor
exterior complex. The beta image is a one-dimensional coefficient
space tensored with F_S. Its induced differential is the same
exterior sum on S, up to the harmless source-LES sign.

If S is nonempty, A, F and im beta are acyclic. Therefore K is
acyclic as well. K_0=0, so shifting it to K_(n+1), n>=0, introduces
no cohomology. The square-zero statement in Section2 makes the
filtration a short exact sequence of complexes; H is acyclic.

If S is empty but T has a nonfree factor, im beta is k in degree
zero alone. The exact sequence 0->K->F->k[degree0]->0 gives
H^1(K)=k and all other cohomology zero. Its shift in the filtration
is concentrated in degree zero. A is also concentrated in degree
zero. Consequently H has no positive-degree cohomology. Its degree-
zero cohomology has dimension dim C_i(T), which causes no positive
Ext-rank obstruction.

If T is entirely free, all original positive Ext groups vanish and
the same conclusion is immediate. We have therefore proved

    H^n(Ext_A^*(E_i,T), f_i^*)=0 for every n>=1            (2)

for EVERY tensor B/Y/Z target, when p>=4.

Write e_i(n)=dim Ext^n(E_i,T) and h_i(n)=rank Ext^n(f_i,T).
For n>=2, both adjacent ranks are ordinary positive Ext maps, and
(2) gives

    h_i(n-1)+h_i(n)=e_i(n).                              (3)

All universal omitted-map adjacent-rank identities therefore hold
against this entire tensor probe family. If H_i=ker(f_i:M->E_i),
the source long exact sequence and (3) give

    dim Ext_A^n(H_i,T)=dim Ext_A^n(M,T), n>=1.            (4)

This is an equality of numerical Ext data, not an isomorphism of
the H_i or a common-arrow construction.

## 4. The m=5 maps are excluded by a mixed probe

At p=3, the source matrix above has X^3=t^2 X!=0, so Section2 does
not apply. In fact f_i^2 is nonzero. Its action on Ext^*(E_i,U_i)
is the nonzero operator sum_(s!=i)epsilon_s t_s: each unit factor
class squares to epsilon_s t_s, and mixed terms cancel. Applying
to the inclusion class in degree zero already gives nonzero output.

There is also an exact omitted-map obstruction, not merely failure
of the deformation. Fix j and take T=Y_j tensor Z_else. For colour
j, the positive-degree A part vanishes. Its H part is the shifted
exterior complex Ext^*(k,T), so its adjacent-rank defect is zero.

For i!=j, A_n=R=(Z_i tensor Y_j)/soc has dimension7 in each degree.
The induced action alternates a unit and multiplication by epsilon_j,
whose ranks are7 and3. Both F=Ext^*(k,T) and im beta (the one-Y
exterior index complex) are acyclic, so K is acyclic. A filtered map
always satisfies rank H_n>=rank A_n+rank K_(n+1), independently of
whether its square vanishes. Therefore

    h_i(n-1)+h_i(n)-e_i(n) >= (7+3)-7=3, n>=3.

This contradicts colour j's zero defect. Thus the explicit pure-axis
family is excluded at m=5. For m>=6 the later three-dimensional probe gives the stronger
full-middle exclusion, without restricting the maps.

## 5. The correct residue embeddings and an actual partial B construction

Put C_j=A/(x_j,y_s:s!=j) and z_j=y_j product_(s!=j)x_s.
The map theta_ji:C_j→E_i sends 1 to the image of z_j.
Recall beta_(j,i)^t:C_j->M_i sends
1 to z_j in the covering coordinate

    Y_t if t!=i;
    X_i if t=i=j;
    Y_i if t=i!=j.

These are monomorphisms. For t=i their lifted covering-row value
is zero. For t!=i it is zero unless j=t; in that case

    z_j y_j=-(x_j-y_j)z_j,

so g_(i,s)beta_(j,i)^t is -theta_ji precisely when s=t=j.
Consequently the exact, unquotiented formula is

    f_i beta_(j,i)^t=delta_tj theta_ji.                  (5)

Thus one must use beta_j^h=beta_(j,h)^j, rather than the former
beta_(j,h)^h. Embedded in the summand M_h of M, these satisfy

    f_l beta_j^h=delta_lh theta_jl.                      (6)

Over C use the [projective-frame coefficients](2026-09-09-073714-shifted-radical-middles-and-the-unrepairable-frame.md)
a_(h,k), k!=h, each with constant coefficient1. Define iota_j:C_j->M^m
to have zero j-th coordinate and kth coordinate, for k!=j,

    sum_(h!=k) beta_j^h a_(h,k).

Then

    f_l pr_k iota_j=a_(l,k)theta_jl if l!=k,
    f_k pr_k iota_j=0.

Exactly the same projective-frame basis calculation gives the FULL
chain-level Hom basis for every ordered pair j,l.

The kernel compatibility also survives, with a simpler socle check.
For a fixed k choose any h!=k. In that single M_h block, the socles
of the C_j for j!=k occupy distinct cover coordinates: X_h when
j=h, and Y_j when j!=h. All coefficients a_(h,k) have constant1,
so each nonzero socle maps to the socle of A in its own coordinate.
The projection is therefore injective on the whole socle, and hence
on direct-sum_(j!=k) C_j. This proves

    R=direct-sum_j iota_j(C_j),
    R intersect M_-k=iota_k(C_k).

Therefore L^0=M^m/R with its coordinate arrows is an ACTUAL finite
module construction with every required omitted kernel C_k. Its
omitted cokernel is Q_k=M/pr_k R, which maps epimorphically to E_k.
The remaining defects are

    D_k=ker(Q_k->E_k)=ker f_k/pr_k R.

These have positive dimension d-(m-1)c-e, with
d=dim M, c=dim C_i, e=dim E_i. Using the Q=k fibre product gives the
same partial NRS connecting bimodule as before: correct induced U_i,
correct second Tor direct-sum_(j!=i)C_j, and full chain-level Hom maps,
but first Tor direct-sum_(j!=i)D_j.

A repair would require a common actual submodule of L^0 mapping
isomorphically onto every D_k under the omitted quotients, or another
construction of the missing common B-half. Although (4) shows numerical
agreement on the B/Y/Z probes, the subsequent note
[three-dimensional probe](2026-09-09-084921-a-three-dimensional-probe-bounds-all-odd-syzygy-middles.md) proves that no
such repair retaining this middle exists, even if all maps are changed.
It uses N=B/(x-y^2) at one factor and free modules elsewhere. The unrepaired module is not
a self-orthogonal witness, since its first-Tor defects retain positive
Ext tails.

No algebra computation or data output was used.

## Canonical implications

This gives an exact example showing that all B/Y/Z Ext-rank tests can
pass while the required common diagram fails. The general obstruction
is Boundedness claim 100; the construction is not a counterexample.

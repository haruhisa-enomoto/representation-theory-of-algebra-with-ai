# The common quotient gives an infinite-relative-dimension adjunction

Date: 2026-10-24T15:47:42+09:00
Agent: `/root/geometric_orientation`
Status: proved/agent, all fields, not independently audited or
owner-checked. No computation or source scan is used.

/root proposed adjoining the actual common quotient Q and supplied
the determinant reduction. This note constructs the required Hom
spaces, basicness, and the ordinary endomorphism algebra from the
displayed maps. Infinite relative projective dimension is the separate
constructing result of /root/graded_realization in 2026-10-24-154041-absorbing-all-five-simple-summands-reveals-a-quotient-recurrence.md,
using 2026-10-24-154041-relative-projective-dimension-and-the-common-quotient-cover.md. It is attributed here, not audited.

The new algebra is basic with fifteen simples, dimension 14611,
and Cartan determinant −1. Its global dimension remains open.

## 1. The actual quotient

Use right Lambda-modules throughout. Let

~~~
Mnew=Mbar⊕Delta_u⊕Delta_c⊕Delta_d,
Gamma=End_Lambda(Mnew),       J=Hom_Lambda(Mnew,-).
~~~

The basic fourteen-object list Mnew and its actual maps are in
2026-10-24-154041-three-relation-graphs-give-a-negative-fourteen-simple-algebra.md. Write Xhat=H_old(rad_R P_2)⊂P_(P_2)
and b_0:P_(P_2)→P_(E_3) for the pure q_0 buffer inclusion.
The new module is the actual Lambda-cokernel

~~~
Q=P_(E_3)/b_0 Xhat,       pi:P_(E_3)→Q.             (1)
~~~

All three graphs satisfy g_i|Xhat=b_0. Nevertheless Q differs from
their cokernels: (1) removes b_0 Xhat, whereas Delta_i removes the
whole g_iP_(P_2).

## 2. Actual outgoing maps

A map Q→Y is exactly a map P_(E_3)→Y killing b_0 Xhat.
For an old projective target P_i, its U-source block factors through
X and therefore kills q_0; its V-source block also vanishes there.

For a target E_m, correction blocks kill q_0 because its image in
X is zero. Canonical intertwiners have these effects:

- toward E_1,E_2 they kill q_0;
- toward E_3 the constant scalar fixes q_0, while positive powers
  of t kill it, since t q_0=tau_0=0 in U_3;
- toward E_4,E_5,E_6 their nonzero values on q_0 are terminal
  translates among tau_0,tau_1,tau_2.

The tau vectors generate simple S_2 modules, so their maps vanish
on q_0 Xhat. Only the constant scalar endomorphism at E_3 fails
to kill this submodule, giving precisely one restriction condition.

Every map P_(E_3)→D_1 or D_2 lifts to its degree-zero projective
P_(E_1) or P_(P_2), and those lifts kill b_0 Xhat by the preceding
calculation. Every map P_(E_3)→Delta_i lifts to an endomorphism
of P_(E_3). Its restriction to b_0 Xhat is scalar, and its image
in Delta_i vanishes because b_0 Xhat=g_i Xhat. Thus these maps
also all descend through Q.

Let H be the Hom-Cartan matrix of Gamma in the order

~~~
P_0,P_1,P_2,E_1,E_2,E_3,E_4,E_5,E_6,D_1,D_2,
Delta_u,Delta_c,Delta_d.
~~~

We have proved, from actual maps, the outgoing row

~~~
q=dim Hom_Lambda(Q,Mnew)=row_(E_3)(H)−e_(E_3)^tr
 =(18,15,12,44,87,125,138,150,162,40,8,114,114,114). (2)
~~~

## 3. Endomorphisms and basicness

Every endomorphism of P_(E_3) preserves b_0 Xhat. Conversely, any
endomorphism of Q lifts along pi because P_(E_3) is projective.
Thus there is a surjective algebra map

~~~
End_Lambda(P_(E_3))→End_Lambda(Q).
~~~

Its kernel is Hom(P_(E_3),b_0 Xhat). Every map E_3→P_2 lands
in X, so this kernel has dimension dim Hom(E_3,P_2)=12. Therefore

~~~
dim End_Lambda(Q)=126−12=114.                       (3)
~~~

The source ring is local with residue field k, and the displayed
proper unital quotient has the same property. Thus Q is split
indecomposable. Its projective cover P_(E_3) has nonzero radical
kernel, so Q is not projective. Its cover differs from those of
D_1,D_2 and the other retained projectives. Finally the actual
exact sequences give

~~~
[Q]=[Delta_i]+[S],       S=H_old(S_2)≠0,
~~~

which distinguishes Q from every graph quotient. The enlarged list
is basic with fifteen objects.

Every radical endomorphism of Q factors through P_(E_3). Indeed
it lifts to an endomorphism of P_(E_3) with zero constant scalar.
Such a lift kills b_0 Xhat, so descends to a map Q→P_(E_3);
composition with pi is the original endomorphism. Both maps are
radical between distinct indecomposables. Hence there is no loop
at the newly added Q vertex. In fact

~~~
End(Q)/[add(Mnew)]=k.
~~~

The identity cannot factor through add(Mnew), since that would
make Q a summand of Mnew, contrary to the proved distinction.

## 4. Incoming maps from the exact approximation

2026-10-24-154041-relative-projective-dimension-and-the-common-quotient-cover.md constructs the actual right
add(Mnew)-approximation

~~~
P_(E_3)⊕D_2→Q
~~~

with kernel P_(P_2)⊕L_2, where L_2=Xhat/i_2P_Z. It also proves
that D_2→S is a right add(Mnew)-approximation with kernel L_2.
Applying J to these two exact sequences gives

~~~
n_Q=dim Hom_Lambda(Mnew,Q)
   =col_(E_3)(H)−col_(P_2)(H)+n_S,
n_S=e_(P_2)+e_(D_2).                               (4)
~~~

Thus the exact incoming column is

~~~
n_Q=(24,29,44,38,76,114,143,172,201,38,36,104,90,99)^tr. (5)
~~~

This identity follows from the actual approximation maps; it is
not an assumed Euler calculation. At E_3 it gives 114, agreeing
with (3).

There is also an exact new-vertex interpretation of the same map.
By Section 3 every radical endomorphism of Q factors through
P_(E_3). Hence P_(E_3)⊕D_2→Q is a radical right
add(Mnew⊕Q)-approximation, with its already proved kernel
P_(P_2)⊕L_2. Applying Hom(Mnew⊕Q,-) gives a projective
presentation of the radical of the new Q-projective. This does
not assert that L_2 has finite relative projective dimension.

## 5. The ordinary endomorphism algebra

Set

~~~
Gamma_Q=End_Lambda(Mnew⊕Q).
~~~

This is an actual finite-dimensional ordinary endomorphism algebra.
Multiplication is composition of module maps. For maps out of Q
use the annihilation condition of Section 2, and for maps into Q
use (1) and the actual approximation of Section 4. No finite
projective resolution of Q is assumed.

Its exact Hom-Cartan matrix is H bordered by (2),(5) and diagonal
entry 114. The determinant has an integral reduction. Multiplying
the previously constructed matrix gives

~~~
H(-1,2,-1,0,...,0)^tr=n_S.
~~~

On the three graph rows this reads respectively
−17+2·14−11=0, −14+2·12−10=0, and −15+2·13−11=0.
Equation (4) consequently gives

~~~
H^(-1)n_Q=(-1,2,-2,0,0,1,0,...,0)^tr,
q H^(-1)n_Q=−18+2·15−2·12+125=113.
~~~

The remaining diagonal entry after the corresponding integral
column operation is 114−113=1. Hence

~~~
det C(Gamma_Q)=det H·1=−1.                         (6)
~~~

The incoming column sums to 1208 and the outgoing row to 1141.
Therefore

~~~
dim_k Gamma_Q=12148+1208+1141+114=14611.
~~~

2026-10-24-154041-absorbing-all-five-simple-summands-reveals-a-quotient-recurrence.md proves that J(S) has infinite projective
dimension. The exact first-syzygy comparison in
2026-10-24-154041-relative-projective-dimension-and-the-common-quotient-cover.md then gives pd_Gamma J(Q)=infinity.
Thus this adjunction passes the necessary infinite-relative-dimension
condition of Claim 90. It does not follow that Gamma_Q has finite
global dimension. That question, including the remaining actual
approximation kernels, is left open here.

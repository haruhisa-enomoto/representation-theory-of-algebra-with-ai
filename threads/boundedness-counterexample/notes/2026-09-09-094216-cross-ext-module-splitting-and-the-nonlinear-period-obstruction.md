# Cross Ext splits as modules and excludes the nonlinear period candidate

Date: 2026-09-09T09:42:16+09:00
Agent: /root/boundedness_construction and /root; independently audited by /root/gsc_n2 and /root/gsc_n2/tau_orbit_transport_audit where stated
Status: proved/agent; independently audited
Scope: the module splitting holds over every field for the fixed polarized
family m>=5. The explicit nonlinear candidate is over characteristic2 at
m=5. This does not classify arbitrary even-syzygy maps.

## 1. Setup and claim

Use the notation of [central period candidate and colour obstruction](2026-09-09-094216-linear-radical-period-maps-cannot-realize-the-even-middle.md):

    B=k[x,y]/(xy,x^p-y^q), p=m-2, q=p+1, D=2m-3,
    A=B^(tensor m), Y=B/(x-y),
    U_i=B_i tensor Y_else, E_i=rad U_i,
    R=Y^(tensor m),
    a_n=binom(n+m-3,m-3), b_n=binom(n+m-2,m-2).

For i!=l and every n>=0 there is an A-module decomposition

    Ext_A^n(E_i,U_l) ~= (R/soc R)^(a_n) direct-sum k^(b_n).   (1)

The first summand is the canonical image of Ext_A^n(U_i,U_l), hence
the image part in the previously established source-LES filtration.
The chosen complementary semisimple summand need not be preserved by
cohomology operators. That compatibility is not used below.

The proof uses the exact base and augmentation calculations in the canonical
note [proof note](2026-09-09-075724-all-degree-augmentation-vanishing-for-polarized-radicals.md):
the simple has Betti numbers n+1; Ext_B^n(k,Y)=k for every n>=0;
the source top map Y->k induces a socle inclusion
Ext_B^n(k,Y)->Ext_B^n(Y,Y)=Y in every degree.

## 2. An explicit complex model for each augmentation factor

Let P_k be a minimal projective resolution of k and put

    C=Hom_B(P_k,Y).

Then C^n=Y^(n+1). Since the resolution is minimal and rad B acts on Y
through k epsilon, every differential is epsilon T_n for a scalar
(n+2)-by-(n+1) matrix T_n. Write r_n for its k-linear image dimension;
it is also the rank of T_n. The one-dimensional cohomology gives

    r_n+r_(n-1)=2(n+1)-1, r_(-1)=0.

Thus r_n=n+1. Each T_n has full column rank, so

    ker d_C^n=soc C^n.

Choose a socle cycle z_n representing the generator of H^n(C). The
map from the zero-differential complex having k in every nonnegative
degree to C, sending the degree-n generator to z_n, is a B-linear
quasi-isomorphism.

Use the rank-one periodic resolution P_Y with differentials
x-y and x^(p-1)+y^(q-1). The complex Hom_B(P_Y,Y) has zero
differential and one Y in each nonnegative degree. Let beta be the
comparison induced by Y->k. Since its cohomology map is the socle
inclusion in every degree, normalize z_n so that beta(z_n)=epsilon.
This gives a strictly commuting quasi-isomorphism diagram identifying
the entire comparison with the degreewise socle map

    k[one copy in every degree] -> Y[one copy in every degree].  (2)

At the source-free factor i, the target is Y and the comparison is
Hom(P_k,Y)->Hom(B,Y)=Y in degree0. The same socle-cycle model turns
it into the socle inclusion in degree0 and zero in higher degrees.

At the injective-target factor l, use the degree-zero models

    k -> Hom(P_k,B),  1 |-> soc B,
    Y -> Hom(P_Y,B),  1 |-> v=x^(p-1)+y^(q-1).

They are quasi-isomorphisms because B is injective and ann(x-y)=vB
is isomorphic to Y. The comparison again becomes the socle inclusion
k->Y: epsilon maps under the second display to xv=soc B.

All constructions are over the given field. No decomposition of a module
over an algebraic closure is involved. The complexes are bounded below,
with finite-dimensional terms, and their finite tensor totalizations
preserve these quasi-isomorphisms.

## 3. Tensoring and taking the cone

Tensor (2) and the two exceptional factor models. The comparison

    RHom_A(k,U_l) -> RHom_A(U_i,U_l)

is represented, up to a commuting diagram of quasi-isomorphisms, by a
map of zero-differential complexes. In degree n its source is a direct
sum of k indexed by the weak compositions among all factors except l;
its target is a direct sum of R indexed by the weak compositions among
all factors except i,l. The map is the socle inclusion on source
indices with i-coordinate0 and zero on the others.

There are b_n source indices and a_n surviving indices in degree n.
The triangle from 0->E_i->U_i->k->0 identifies RHom_A(E_i,U_l)
with its cone. The cone cohomology therefore splits, as A-modules, into

    (R/soc R)^(a_n) and
    k^(b_(n+1)-a_(n+1))=k^(b_n),

which proves (1), including the identification of its first summand.

## 4. What the splitting controls

Let theta be a natural cohomology operator of any positive degree and
r an element of rad A. Its action on Ext is A-linear. The image of
the complementary k summand under theta is therefore semisimple and
is killed by r. Consequently r theta kills that entire complementary
summand. The canonical first summand is preserved by theta, by
naturality of the source exact sequence.

It follows that for every sum of radical coefficients times natural
operators, the cross Ext-image rank is EXACTLY its rank on

    (R/soc R) tensor F_(m-2),                           (3)

with Hilbert function dim F_(m-2)^n=a_n. There is no additional image
from the source-LES quotient. This conclusion does not require the
splitting (1) to preserve theta.

On (3), chi_i and chi_l act zero, while chi_s for s!=i,l are the
period variables. This follows from the free source factor i and
free target factor l of Ext(U_i,U_l).

At m=5 in characteristic2, the Y resolution gives

    psi_i(U_l)=epsilon_i chi_i(U_l), i!=l.

Hence psi_i acts zero on all Ext_A^n(E_i,U_l): it vanishes on (3),
and the radical coefficient kills the semisimple complement. It also
acts zero on the self target U_i, whose i-th factor is free.

## 5. The proposed nonlinear candidate and its self rank

Now m=5, char k=2, p=3, q=4, D=7. For each i let a,b,c,d list the
other four indices, and put

    alpha_i=y_a+y_d,
    beta_i=y_b(x_i+y_c y_d),
    L_i=sum_(s!=i)chi_s, M_i=chi_b,
    delta_i=alpha_i L_i+beta_i M_i.                    (4)

Let f_i:Omega_A^2 E_i->E_i represent delta_i(E_i), or
delta_i(E_i)+lambda_i psi_i(E_i), extended by zero on other summands.
The scalars lambda_i are arbitrary. No common-arrow realization is
assumed in deriving the ranks.

The coefficient alpha_i is a free square-zero variable: replace y_a
by y_a+y_d. On the remaining coefficient algebra

    W=B_i tensor Y_b tensor Y_c tensor Y_d, dim W=56,

multiplication by beta_i has rank15 and square zero. Indeed the y_b
factor reduces its rank to that of x_i+y_c y_d on B_i tensor Y_cY_d.
Multiplication by x_i on B_i has Jordan form J_4 plus three J_1 blocks;
multiplication by y_c y_d on Y_cY_d has J_2 plus two J_1 blocks.
The ranks of their tensor sums are respectively 6, 6, and 3, totaling15.
The first rank6 follows from dim ker(J_4 tensor1+1 tensor J_2)=2;
the same block recursion used in the linear note proves it in
characteristic2 as well. The socle of W belongs to im beta_i, since

    (x_i+y_c y_d)(x_i^2 y_c y_d)=x_i^3 y_c y_d.

For clarity, a general elementary rank formula used here is this.
Let W have dimension d and a square-zero map beta of rank r, and add
a free coefficient alpha with alpha^2=0. For independent period forms
L,M, multiplication by alpha L+beta M has source-degree rank

    (d+r)f_n-r f_(n-2)

before quotienting a global socle. Decompose beta into r blocks J_2
and d-2r zero blocks. The former give 3f_n-f_(n-2), the latter f_n.
If the global socle is alpha times a vector in im beta, its image
intersection is the ideal (L,M), of rank 2f_n-f_(n-2). The quotient
rank is therefore

    (d+r-2)f_n+(1-r)f_(n-2).                          (5)

Applying (5) with d=56, r=15, f_n=b_n gives

    h_self(n)=69 b_n-14 b_(n-2),
    D_self(n)=-b_n+a_n-14(3d_n+d_(n-1)),              (6)

where now a_n=binom(n+2,2), b_n=binom(n+3,3), d_n=n+1.
The optional psi_i term is invisible on this target and does not alter (6).

## 6. Every cross rank and the contradiction

By Section4 only the coefficient action on (R/soc R) tensor F_3 is
needed. On R=Y^(tensor5), x_i becomes epsilon_i, so

    alpha_i=epsilon_a+epsilon_d,
    beta_i=epsilon_b(epsilon_i+epsilon_c epsilon_d).

If the target l=b, chi_b acts zero. The remaining form L_i is a
nonzero period form. Multiplication by alpha_i on R/soc R has rank15.
Thus

    h_i,b(n)=15 a_n,
    D_i,b(n)=-b_n-a_n-15d_n.                          (7)

If l!=i,b, the surviving L_i and M_i are independent. After removing
the free alpha_i variable, beta_i has rank4 on the remaining
16-dimensional coefficient algebra: the substitution
epsilon_i |-> epsilon_i+epsilon_c epsilon_d is invertible and
preserves square-zero relations in characteristic2. Its socle lies
in im beta_i. Formula (5), with d=16,r=4,f_n=a_n, yields

    h_i,l(n)=18a_n-3a_(n-2),
    D_i,l(n)=-b_n-a_n-3d_n-12                         (8)

for n>=3. The optional psi_i term vanishes on these groups too, by
Section4. Equations (6)-(8) are therefore exact for every scalar choice
of those corrections.

Fix a row i and the target l=b_i. The self defect of row l is always
(6), regardless of its choice of ordering of the other four indices.
Subtracting (7) from (6) gives

    D_l,l(n)-D_i,l(n)
       =2a_n-27d_n-14d_(n-1)
       =n^2-38n-25.

At n=39 this is14, contradicting the common-arrow identity. This is
an exact all-field-of-characteristic2 argument, not a finite Ext search.
Thus the proposed nonlinear family, including all scalar psi_i repairs,
cannot realize the prescribed omitted kernels and cokernels.

## 7. Scope

The module splitting and its radical-operator consequence are the reusable
result. The numerical family above is one application outside the preceding
linear coefficient theorem. General nonlinear operator combinations and
arbitrary even-syzygy maps are not excluded by this calculation alone.

The module splitting and radical-operator consequence were independently
checked by /root/gsc_n2 and /root/gsc_n2/tau_orbit_transport_audit, including
degree zero. The nonlinear ranks were checked by /root. The stronger
characteristic-two companion theorem subsumes this particular exclusion.
No algebra computation or data output was used.

## Canonical implications

Claim 99 gains the exact cross Ext decomposition as A-modules and its
canonical image summand. Natural operators with radical coefficients
therefore have exactly the image ranks on that summand. No general
omitted-map realization or classical counterexample is supplied.

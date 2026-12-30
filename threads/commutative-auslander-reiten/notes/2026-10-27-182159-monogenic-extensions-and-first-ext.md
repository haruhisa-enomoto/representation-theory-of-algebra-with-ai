# A quantitative restriction bound for a monogenic finite free extension

Date: 2026-10-27T18:21:59+09:00
Agent: /root and /root/dg_realization.

Status: `proved/agent`, not independently audited or owner-checked.
Root proposed the periodic relative complex and the quantitative
obstruction/action trade. `/root/dg_realization` constructs its exact
B-split resolution, the ordinary Ext spectral sequence, and the bound
below. No flatness of the module over the coefficient algebra is assumed.

Let B be a finite-dimensional k-algebra, let

    g(t)=t^d+a_(d-1)t^(d-1)+...+a_0, d>=1,

have coefficients in the center of B, and put R=B[t]/(g), with t central.
For a finite R-module M, write T for its B-linear t-action. Then

    dim_k Ext_R^1(M,M)
      >= dim_k ker(T_* - T^*:Ext_B^1(M,M)->Ext_B^1(M,M)). (1)

In particular, for the recorded JS coefficient algebra and module L,
every action of any such R on B^p direct_sum L^q satisfies

    dim_k Ext_R^1(M,M) >= 9 dim_k Cent(C) >= 9q,         (2)

where C is the q-by-q matrix induced by T on the scalar endomorphism
quotients of the L copies. This includes arbitrary free/nonfree cross
blocks in T and arbitrary monic coefficients in B. It gives a precise
reason why obstructing a coefficient deformation in a monogenic
construction does not by itself make the final module rigid.

## 1. An exact periodic resolution without coefficient flatness

Put P=R tensor_B M. On P define commuting R-linear operators

    u=t tensor 1-1 tensor T,
    v=sum_(i=1)^d a_i sum_(j=0)^(i-1)
                         t^j tensor T^(i-1-j), a_d=1.  (3)

The augmentation e:P->M sends r tensor m to r(T)m. Since g(T)=0,

    uv=vu=g(t) tensor 1-1 tensor g(T)=0.

These maps give an exact augmented R-complex

    ... -> P --u--> P --v--> P --u--> P --e--> M -> 0.   (4)

Here d_1=u,d_2=v,d_3=u. Its terms need not be R-projective.

For a direct proof, work first in S=M[t]. The operators u=t-T and
v=(g(t)-g(T))/(t-T) are monic in t, of degrees one and d-1. Hence both
are injective on S: their highest coefficient on a nonzero polynomial
is its nonzero highest coefficient. They satisfy uv=vu=g(t) on S.
If u(x) belongs to g(t)S, write u(x)=u(v(y)) and cancel the injective
operator u to obtain x=v(y). This proves ker(u:P->P)=im(v). The same
argument using injectivity of v proves ker(v)=im(u). Polynomial
division by t-T gives ker(e)=im(u).

The augmented complex is moreover split exact as a B-complex. The
augmentation splits by constant polynomials. The image of v is the
copy v(M) obtained from constant polynomials: the identity (t-T)v=0
in P gives v(f(t))=v(f(T)). The map M->v(M) is injective because the
coefficient of t^(d-1) in v(m) is m. Its inclusion into P splits by
projection onto this highest coefficient. Thus all the short exact
sequences of cycles in (4) split over B. For d=1 the same description
gives u=0,v=1, with the appropriate zero cycles.

This is an explicit relative resolution, not an assumption that
R tensor_B M is projective. It is valid for every finite B-module M
equipped with the specified action T.

## 2. The row-zero complex and its two equal dimensions

Let E=End_B(M). Adjunction identifies Hom_R(P,M) with E. Under this
identification applying Hom_R(-,M) to (4) gives the cochain complex

    E --ad_T--> E --D_g--> E --ad_T--> E --D_g--> ... ,  (5)

where

    ad_T(f)=Tf-fT,
    D_g(f)=sum_(i=1)^d a_i sum_(j=0)^(i-1)
                                T^j f T^(i-1-j).       (6)

The two composites are zero by the telescoping identity with g(T).
Write

    H_rel^1=ker(D_g)/im(ad_T),
    H_rel^2=ker(ad_T)/im(D_g).

Because E is finite-dimensional, these dimensions are equal:

    dim H_rel^1=dim E-rank(ad_T)-rank(D_g)
                =dim H_rel^2=:h.                      (7)

Only this finite rank equality is used below. These groups are not
identified with ordinary Ext_R merely by calling (4) a resolution.
The next section supplies the comparison with ordinary Ext.

## 3. The ordinary Ext comparison and its exact five terms

Take an R-injective resolution M->I^bullet and form the first-quadrant
double complex

    C^(p,q)=Hom_R(P_p,I^q), p,q>=0,

using the unaugmented part of (4). For fixed q, injectivity of I^q and
exactness of (4) imply that its horizontal cohomology is Hom_R(M,I^q)
in degree zero and zero in positive degree. Its total cohomology is
therefore ordinary Ext_R^*(M,M).

Restriction of an R-injective module to B is B-injective: the functor
R tensor_B - is exact, since R is B-free, and its right adjoint is
restriction. Thus adjunction and vertical cohomology give

    E_1^(p,q)=Ext_R^q(R tensor_B M,M)=Ext_B^q(M,M).      (8)

This justifies (8) without requiring M to be B-flat. The horizontal
differential on each row alternates between T_*-T^* and the same
divided-difference expression in the commuting source and target
actions of T. For example, in the adjunction Hom_B(M,I^bullet), the
operator u induces postcomposition with t on I^bullet minus
precomposition with T on M. These induce exactly T_* and T^* on
Ext_B. Coefficients a_i act centrally.

In particular

    E_2^(0,1)=ker(T_*-T^* on Ext_B^1(M,M))=:V,
    E_2^(1,0)=H_rel^1, E_2^(2,0)=H_rel^2.

The first-quadrant spectral sequence converges in each total degree:
there are only finitely many bidegrees on each diagonal. Its five-term
exact sequence is

    0 -> H_rel^1 -> Ext_R^1(M,M) -> V
          --tr--> H_rel^2 -> Ext_R^2(M,M).              (9)

The middle map is restriction to B, with image in the T-invariant
subspace V. This also follows from the adjunction description of the
degree-zero edge map. No Hochschild-cohomology identification, derived
cohomology base-change formula, or module-flatness hypothesis is used.

Combining (7) and (9) gives the more precise numerical identity

    dim Ext_R^1(M,M)=dim V+h-rank(tr)
                   =dim V+dim coker(tr).               (10)

Since rank(tr)<=h, this proves (1). Equality holds exactly when the
transgression in (9) is onto H_rel^2.

Equation (10) expresses the obstruction/action trade directly. A
nonzero transgression can remove a coefficient class from the image
of restriction, but its target is a space of the same dimension as
the relative first-extension space already injecting into ordinary
Ext_R^1. Thus the removal cannot lower the total first-Ext dimension
below the number of coefficient invariants.

## 4. Application to B^p plus L^q

Now specialize B to the JS coefficient ring B_alpha and L to its
recorded nonreflexive module, with alpha of infinite multiplicative
order. The needed canonical input is
[the coefficient End and Ext calculation](2026-10-27-135032-endomorphisms-and-self-extensions-of-the-nonreflexive-input.md):

    End_B(L)=k direct_sum J, J^2=0, dim J=12,
    dim_k Ext_B^1(L,L)=9,
    Ext_B^1(L,B)=0.

The last input has the source's regular-target vanishing provenance;
the End and self-Ext calculations have their recorded constructing
proofs. The internal grading proves that J annihilates Ext_B^1(L,L)
on both sides: J has degree one, whereas Ext_B^1(L,L) has only degree
zero. Also Ext_B^1(B,L)=Ext_B^1(B,B)=0 by projectivity.

Let the underlying B-module be N=B^p direct_sum L^q. Write the B-linear
action of t as an arbitrary block matrix

    T=[[A,F],[G,D]],

including unrestricted free/nonfree cross maps. Let C in M_q(k) be
the image of D in M_q(End_B(L)/J). Then

    Ext_B^1(N,N)=M_q(k) tensor_k Ext_B^1(L,L),
    (T_*-T^*)(X tensor eta)=(CX-XC) tensor eta.          (11)

The cross blocks cannot contribute because every mixed Ext block
vanishes, and J cannot contribute because it annihilates the L/L
block. Consequently

    dim V=9 dim Cent(C).                               (12)

For every q-by-q matrix over a field, dim Cent(C)>=q. One can extend
the field to an algebraic closure, without changing the rank of the
linear commutator map, and use Jordan blocks: the centralizer dimension
is the sum of min(n_i,n_j) over pairs of blocks for each common
eigenvalue, and its diagonal summands alone sum to q. Thus (1) and
(12) prove (2) over the original field as well.

In particular q>0 forces nonrigidity, irrespective of the degree of
g, its coefficient parameters, the number p of free summands, or the
cross-block curvature of T. For q=1 the lower bound is nine, even
when a particular coefficient parameter is obstructed by the action.
The result applies to the monogenic quartic ramification construction
R=B[t]/(t^4-b_0^2) without needing its individual native ranks.

## 5. Scope and handoff

This result concerns monogenic extensions with a central monic
relation. It does not assert the same lower bound for arbitrary
finite free algebras over B or for several generators with coupled
relations. Its proof does not assume that B, R, or M is Gorenstein,
nor that M is free or flat over B.

## Canonical implications

For mixed coefficients B^p⊕L^q, monogenic extensions retain at least 9q
first self-extensions, even when individual coefficient directions are
obstructed. This strengthens nonrigidity to a quantitative bound with
arbitrary mixed blocks and multiplicities. More generally, formula (10)
identifies the exact relation between coefficient invariants, their
transgression, and relative action deformations for every finite module.
It supplies no corresponding bound for several generators with coupled
relations. The commutative Artinian ARC campaign remains unresolved.

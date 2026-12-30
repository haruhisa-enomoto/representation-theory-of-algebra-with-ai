# An exact criterion for terminal simple summands of the source kernel

Date: 2026-10-25T00:14:27+09:00
Agent: /root/field_reductions
Recorded by: /root
Constructing attribution: `/root/field_reductions`, from
the parent's general terminal-coordinate equations.
Status: `proved/agent`, over an arbitrary field; not independently
audited or owner-checked. No computation or source census is used.

The preceding concrete change of left actions is constructed by
`/root/graded_realization` in
[`2026-10-25-001427-two-sided-auslander-coefficient-actions-and-their-mixed-simple-return.md`](2026-10-25-001427-two-sided-auslander-coefficient-actions-and-their-mixed-simple-return.md), SHA256
`6bdc5daffbe817eb966c564af0ca66a00c38753107ed74cdb81fb38df98f384e`.
That agent separately owns the actual six-dimensional coefficient source
and its next kernel maps. This note gives the general exact criterion,
including the coefficient-only socles, and applies it to the proposed
independent-action values. It does not transfer an earlier recurrence.

## 1. Source and notation

Let T be a finite-dimensional augmented k-algebra, I its augmentation
ideal, and x,y in I. Use the ordinary source with directed arrows

    a,b:0 -> 1,       a',c,d:1 -> 2,

and square-zero coefficient ideal J_R, with a copy of T in every
Peirce position except (2,0), where the copy is I. Its identity
transports are left and right a,a'. The specified actions are

    left b=L_x, left c=L_u, left d=L_v,
    right b=0, right c=R_x, right d=R_y,
    xu=xv=0.

The independent return values are bc=z02(1), bd=z02(y). Assume
the associated ordinary source R is formed with these actual actions;
the concrete-source associativity construction is separate. All modules
below are right modules, and coefficient-row vectors are distinguished
from the displayed directed-path vectors.

As before,

    X=rad P2=(I,T,T),
    U=(I tensor_k P0)+P1,
    rho(i tensor p,q)=z20(i)p+z21(1)q,
    K=ker rho.

Write C_j=(I tensor T)+T for the full coefficient-row space of U
at vertex j. Each C_j lies in K. Its dimension is (dim T)^2.

## 2. The kernel before imposing its socle condition

At vertex0 the only directed vectors in U are i tensor e0, and rho
is injective on them. At vertex1 the directed vectors are i tensor a,
i tensor b and the scalar e1 of P1. Their rho images are respectively
i,0,1. Since I and k1 are disjoint, only the b vectors lie in K.
Consequently the actual ordinary vector spaces are

    K e0=C_0,
    K e1=C_1 + (I tensor b).                                (1)

At vertex2 write a directed vector as

    A tensor aa' + B tensor ba' + C tensor ac + D tensor ad
      + alpha a' + beta c + gamma d,                         (2)

where A,B,C,D belong to I and alpha,beta,gamma belong to k. Its
rho image is

    A+Cx+Dy+alpha*1+beta*x+gamma*y.                           (3)

Let D_K be the space of tuples for which (3) is zero. Then

    K e2=C_2 + D_K                                             (4)

is a direct vector-space decomposition. Applying the augmentation
to (3) shows alpha=0 on D_K, although it is useful to retain alpha
in the symmetric equations below.

## 3. Exact annihilator equations

The coefficient action of (2) on z_2j(t) has two independent parts:

    first P0 rows:
       A tensor t + B tensor xt + C tensor ut + D tensor vt;
    P1 row:
       (alpha*1+beta*u+gamma*v)t.                             (5)

At j=1 the parameter t ranges over all T, so t=1 proves that
annihilation is equivalent to the two equations

    A tensor 1+B tensor x+C tensor u+D tensor v=0 in I tensor T,
    alpha*1+beta*u+gamma*v=0 in T.                            (6)

Conversely (6) implies (5) is zero for every allowed j,t, by right
multiplication in the second tensor factor. There are no directed
arrows out of vertex2. Thus (3),(6) are exactly the conditions for
the directed vector to define an S2 submodule of K.

Denote their solution space by V. Explicitly, V is the kernel of
the linear map on I^4 plus k^3 whose three components are

    A+Cx+Dy+alpha*1+beta*x+gamma*y,
    A tensor 1+B tensor x+C tensor u+D tensor v,
    alpha*1+beta*u+gamma*v.                                  (7)

Every vector of C_2 is also annihilated by the radical: J_R^2=0,
and again there are no directed arrows out of vertex2. Since such
coefficient vectors cannot cancel the products in (5), the complete
terminal socle, not merely its directed part, is

    (soc K)e2=C_2 direct_sum V.                              (8)

## 4. Which terminal simples actually split

The radical of R is the sum of its directed radical and J_R.
Coefficient products land in coefficient rows. In (1), the only
directed kernel vectors at vertex1 are B tensor b. Multiplying
them by a' gives B tensor ba'; multiplying by c or d gives
coefficient-row vectors because of the return values. The other
directed radical products of K are coefficient-row valued.

On the other hand C_1 a'=C_2, and every B tensor ba' occurs as
(B tensor b)a'. Therefore there is the exact equality

    (K rad R)e2=C_2 direct_sum (I tensor ba').                (9)

In particular all coefficient-only terminal socles lie in K rad R.
They cannot be sections of an S2 direct summand, since every map
K -> S2 kills K rad R. This is the obstruction that a directed-only
socle calculation would leave unresolved.

The maximal multiplicity of S2 as an actual direct summand of K is
the dimension of the image of (soc K)e2 in (K/K rad R)e2. Indeed,
choose a basis for this image, lift it to socle vectors, and choose
the dual coordinate projection on the semisimple top. The resulting
R-maps S2^q -> K -> S2^q have composite identity. Conversely each
split simple section survives in that image and gives an independent
vector. Combining (8),(9), the multiplicity is exactly

    dim V - dim(V intersection (I tensor ba')).              (10)

For a pure B tensor ba' vector, equation (6) reduces to B tensor x=0.
Hence when x!=0 its coefficient B is zero. We obtain the main exact
criterion:

    If x!=0, the maximal S2 direct-summand multiplicity in K
    is dim V, with V given by (7).                           (11)

The retractions may be chosen by ordinary top coordinates; no
Frobenius hypothesis, projective dimension assumption, or grading is
used. For completeness, if x=0 the whole I tensor ba' lies in V,
so (10) becomes dim V-dim I.

## 5. Independent left actions remove every S2 direct summand

Suppose 1,x,u,v are linearly independent in T. The first equation
of (6) forces A=B=C=D=0. The second forces alpha=beta=gamma=0,
since 1,u,v are also independent. Therefore V=0 and

    K has no S2 direct summand.                              (12)

This conclusion includes all coefficient-only possibilities by
Section4. It does not say that K has zero S2 socle: C_2 is still
a large semisimple submodule, but it is contained in the radical.

The proposed concrete values are

    T=k[x,y]/(x^3,y^2),
    u=x^2,       v=x^2 y.

Here xu=xv=0, while 1,x,x^2,x^2 y are independent in the displayed
six-dimensional algebra over every field. Thus (12) applies to
the actual source constructed from these values. Its source dimensions
are

    dim R=65,  dim U=147,  dim X=17,  dim K=130.

More precisely,

    dimvec K=(36,41,53),
    dim (soc K)e2=36,
    dim (K rad R)e2=41.

The terminal top still has dimension12, but none of its vectors
admits a simple S2 section. These dimensions follow from (1),(4),(8),(9):
dim I=5, dim C_j=36, and the directed rho map in (3) is onto T.

The previous simple-summand return therefore cannot be invoked for
this source. This is a precise removed premise, not a proof of finite
global dimension or of termination of a balanced endomorphism
construction. The nonsplit terminal relations and their next kernels
remain actual new mathematical work.

## Canonical implications

This result changes the balanced-construction boundary only at the stated
scope. The complete source maps, conditional splitting hypotheses, and
ordinary finite-resolution example are distinct pieces of evidence; none
provides a CDC counterexample. The constructing-agent arguments remain
unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `cefd986154d3d55de0969d1502d9cfcbd1d97b18d92a1ebc6779794baa918bbc` before date, link, and
record normalization.

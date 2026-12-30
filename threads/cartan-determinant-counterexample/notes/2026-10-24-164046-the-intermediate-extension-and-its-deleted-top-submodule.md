# The intermediate extension and its deleted-Z-top submodule

Date: 2026-10-24T16:40:46+09:00
Agent: /root/geometric_orientation
Status: proved/agent, every field, not independently audited or
owner-checked. No computation or further resolution search is used.

The exact extension and signs are the constructing input of
/root/field_reductions in 2026-10-24-164046-the-coefficient-pullback-has-one-new-defect-and-an-exact-kernel.md. /root proposed
identifying its old-R restriction through the three-vertex a,a'
chain. This note constructs that identification, proves the extension
nonsplit, and records the actual distinction between T' and an
inflated module. The later recurrence bypasses its full approximation,
so no right add(M13)-approximation beyond these completed maps
is claimed.

## 1. The actual Lambda-module model

All modules are right modules. Write

~~~
Rhat0=H_old(rad_R P_0),       W=H_old(Yc),
Yc=a'P_2+uP_0,                u=z_10(1),
Pi_i=H_old(P_i),              Pi_Z=H_old(Z).
~~~

The supplied W cover has kernel map

~~~
kappa_W:Rhat0→Pi_2⊕Pi_0,
x↦(-f(x),x),       f(x)=(a')^(-1)(u x).
~~~

The extension class is represented by the actual map

~~~
f_a:Rhat0→Pi_Z,
a↦b,       aa'↦ba',       b↦0,
all coefficient-row vectors ↦0.
~~~

With the supplied relation signs,

~~~
T=(Pi_Z⊕Pi_2⊕Pi_0)/
   {(f_a(x),-f(x),x):x∈Rhat0}.                    (1)
~~~

Its quotient to the simple S_Z takes the Pi_Z coordinate to
its top. This is well defined because f_a has image in
rad_Lambda Pi_Z. Therefore its actual kernel is

~~~
T'=(rad_Lambda Pi_Z⊕Pi_2⊕Pi_0)/
    {(f_a(x),-f(x),x):x∈Rhat0}.                   (2)
~~~

The pushout construction gives the exact sequences

~~~
0→Pi_Z→T→W→0,
0→rad_Lambda Pi_Z→T'→W→0,
0→T'→T→S_Z→0.                                    (3)
~~~

These are Lambda-module statements with the fixed signs, not
only old-component dimension identities.

## 2. The old-R restriction is a concrete nonsplit extension

Let e_old be the sum of the three old projective idempotents.
Restriction is exact, and S_Z e_old=0, so T e_old=T' e_old.
Denote this common right R-module by T_R.

Take p to be the e_2 generator of the P_2 summand, e the
e_0 generator of P_0, and zeta,zeta' the two Z basis vectors
b,ba'. The relations from (1) give

~~~
e a   =p z_21(1)−zeta,
e b   =0,
e aa' =p z_22(1)−zeta',
e ac  =p z_22(epsilon),
e ad  =p z_22(epsilon^2).                          (4)
~~~

The e-generated coefficient-row vectors are zero. The p part
has the usual P_2 action, and zeta a'=zeta', with c,d and the
coefficient ideal acting as zero on Z. For example the ac
relation in (4) follows by multiplying the a relation by c,
since right c multiplication on the coefficient row is epsilon.

The P_2 summand embeds in T_R. Indeed a relation in (1) with
zero P_0 coordinate has x=0 and hence is zero. Modding out
this P_2 leaves three vectors e,zeta,zeta', with
e a=−zeta and zeta a'=zeta'. All b,c,d and coefficient
actions vanish there. Thus there is an actual exact sequence

~~~
0→P_2→T_R→Y_a→0,                                (5)
~~~

where Y_a has one-dimensional spaces at vertices 0,1,2, a and
a' act as identities, and all other radical generators act as
zero. This differs from the older Y, whose nonzero first arrow
was b. The dimension vector of T_R is (3,4,5).

Sequence (5) is nonsplit. A section of Y_a would have to send
its vertex-0 generator to e+p r, where

~~~
r∈(P_2)e_0=span{z_20(epsilon),z_20(epsilon^2)}.
~~~

By (4), e ac=p z_22(epsilon). Adding p r changes that
product only by a multiple of p z_22(epsilon^2), because
right a transports the coefficient and right c multiplies it
by epsilon. It cannot cancel the nonzero epsilon coefficient.
But ac acts as zero on Y_a. This proves nonsplitting in
every characteristic.

## 3. Why this is not an identification of T' with H_old(T_R)

The deleted top is visible at the Z component, although it is
invisible on the old R restriction.

At Z, the three terms Pi_Z,Pi_2,Pi_0 in (1) have dimensions
one, one, one. The Z component of Rhat0 is the one-dimensional
epsilon-squared coefficient chain in rad P_0. Its f_a and f
images are zero, while its Pi_0 component is nonzero. Therefore
T has a two-dimensional Z component, with representatives the
Pi_Z identity and p i_2. The map to S_Z removes the first,
so

~~~
dim T' e_Z=1,       represented by p i_2.          (6)
~~~

On the other hand Hom_R(Z,T_R) has dimension two. A map is
determined by its vertex-1 vector. The Z summand supplies zeta,
and the P_2 coefficient row supplies z_21(epsilon^2). These
are independent. They are the only possibilities: annihilation
by c forces a coefficient-row vector into epsilon-squared
degree, while the zeta direction is free. Both have the required
a' image and are killed by the coefficient ideal.

Consequently

~~~
dim H_old(T_R)e_Z=2 ≠ dim T'e_Z.
~~~

Thus the old-R identification (5) must not be substituted for
the actual Lambda-module T'. In particular it does not make
the next Hom approximation an ordinary R-module cover.

## 4. A completed generation statement and the stopping point

Let f=1-e_Z in the original Lambda. The module T' is exactly
the trace of the nine retained Lambda-projectives in T:

~~~
T'=T f Lambda.                                   (7)
~~~

Every map from one of those projectives to T has zero composite
to S_Z, so its image lies in T'. At every non-Z component these
projectives generate the entire T component. At Z, the only
remaining vector in (6) is generated by the retained Pi_2 via
the actual map p followed by i_2. This proves equality in (7).

It follows that T' has an actual epimorphism from a finite sum
of those retained projectives. Equation (7) is a generation
statement; it does not prove that this epimorphism is a right
add(M13)-approximation, because M13 also contains D_1,D_2,W,S.
No lifting assertion for those sources is added here.

The completed structural information is (1)–(7). The later
coefficient-row recurrence supplied by the other constructing
agents makes a further T' resolution unnecessary for that
source verdict. No new module, quotient operation, or source
variation is proposed in this note.

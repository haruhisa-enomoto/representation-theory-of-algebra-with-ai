# Finite-corner regular Ext and the unmatched AR boundaries

Date: 2026-10-21T02:13:14+09:00
Agent: /root
Constructing agent: `/root/ar_boundary`; proof preserved without independent audit.

Status: `proved/agent`; not independently audited or owner-checked.
Counting remains open.

The exact defect equivalence and the universal functor-tail theorem are
inputs from the previous notes. The construction below retains ordinary
finite-algebra Ext groups; it does not pass to a singularity quotient.

## Setting

Retain the full Artin scope of the universal-tail note: E is a
Hom-finite Krull--Schmidt exact dualizing R-variety with finite exact
projective generator P and injective cogenerator I.

Choose a basic object G with add G=add(P direct-sum I), and put

    M=mod E,             Gamma=End_E(G)^op,
    H_G=Hom_E(-,G),      J_G=D Hom_E(G,-).

Let r:M -> mod Gamma be evaluation at G. It is exact and has left
and right sections L and R:

    L(N)=H_G tensor_Gamma N,
    R(N)(X)=Hom_Gamma(H_X(G),N).

The units/counits give rL=id and rR=id. Both L and R are fully
faithful, but L need not be exact and R need not be exact.

Use the known exact defect equivalence

    Theta:S_P -> S_I,
    S_P={F:F(P)=0},       S_I={F:F(I)=0},
    Theta F=D Ext_M^2(F,H_-).

On simples, Theta(S_X)=S_{tau X} for nonprojective X.
Write

    K=ker r=S_P intersect S_I.

## The common kernel has both homological bounds

For every F in K,

    pd_M F <=2,       id_M F <=2,
    Hom_M(F,H_X)=Ext_M^1(F,H_X)=0,
    Hom_M(D Hom_E(X,-),F)
       =Ext_M^1(D Hom_E(X,-),F)=0                         (1)

for all X in E. These are the defect and dual-defect statements:
membership in S_P supplies the first projective bound and grade
vanishings; membership in S_I supplies their duals.

The higher derived sections lie in this common kernel:

    L_i(N) in K,       R^i(N) in K       for every i>0.          (2)

Indeed L sends projective Gamma-modules to representables in
add H_G. Evaluate the induced complex of a projective resolution
of N at G; it is the original resolution. Since r is exact, all
positive derived objects vanish under r. The injective argument
for R is dual.

Thus both derived sections have errors inside one Serre category
whose objects have projective and injective dimensions at most
two. This does not assert that only finitely many of the errors
are nonzero.

## A regular-Ext comparison with finite-boundary corrections

**Proposition.** For every finite left Gamma-module N, there are
natural isomorphisms for n=0,1,2,

    Ext_M^n(LN,H_G) = Ext_Gamma^n(N,Gamma),                     (3)

and a natural long exact sequence whose terms for n>=3 have form

    Ext_M^n(LN,H_G)
      -> Ext_Gamma^n(N,Gamma)
      -> D (r Theta L_{n-2}(N))
      -> Ext_M^{n+1}(LN,H_G)
      -> Ext_Gamma^{n+1}(N,Gamma) -> ... .                    (4)

All terms in (4) are right Gamma-modules.

There is a dual comparison, again with isomorphisms for n=0,1,2,

    Ext_M^n(J_G,RN) = Ext_Gamma^n(D Gamma,N),                   (5)

and, for n>=3,

    Ext_M^n(J_G,RN)
      -> Ext_Gamma^n(D Gamma,N)
      -> r Theta^{-1} R^{n-2}(N)
      -> Ext_M^{n+1}(J_G,RN)
      -> Ext_Gamma^{n+1}(D Gamma,N) -> ... .                  (6)

The terms in (6) are left Gamma-modules.

**Proof of (3)--(4).** Take a projective Gamma-resolution of N,
and apply L termwise, obtaining a bounded-above complex C of
projectives in M. Its degree-zero cohomology is LN, and
H^{-i}(C)=L_i(N). Adjunction identifies

    RHom_M(C,H_G)=RHom_Gamma(N,Gamma).

Put C_-=tau^{<=-1}C. The hyper-Ext spectral sequence for
RHom_M(C_-,H_G) has terms

    Ext_M^p(L_i(N),H_G),       i>=1,

in total degree p+i. By (1)--(2), only p=2 can be nonzero.
Thus

    H^n RHom_M(C_-,H_G)
       = Ext_M^2(L_{n-2}(N),H_G)
       = D(r Theta L_{n-2}(N))       for n>=3,

and these cohomology groups vanish for n<=2.
This is a first-quadrant computation in p and i; each total degree
involves finitely many pairs, so it does not require a convergence
rule for an infinite alternating sum.

The truncation triangle

    C_- -> C -> LN -> C_-[1]

and the resulting long exact Hom sequence give (3)--(4).

For the dual statement, apply R to an injective Gamma-resolution.
The resulting complex C^+ consists of injectives in M, has H^0=RN,
and H^i=R^i(N). Adjunction computes

    RHom_M(J_G,C^+)=RHom_Gamma(D Gamma,N).

Truncate in positive degrees and use the dual vanishings in (1).
The sole surviving hyper-Ext term is

    Ext_M^2(J_G,R^i(N))=(Theta^{-1}R^i(N))(G).

This last identity is the inverse defect duality, equivalently the
Ext^2 construction in mod E^op followed by D. The long exact
sequence proves (5)--(6). QED.

Already, the corrections in (4) are supported only at the
projective-only vertices P\I of Gamma, while those in (6) are
supported only at the injective-only vertices I\P. Indeed Theta
lands in S_I and Theta^{-1} lands in S_P.

In particular, if add P is contained in add I, all corrections
in (4) vanish, so (3) holds in every degree. This applies to the
self-injective ambient realization, where the relative injective
cogenerator contains the ambient projectives. The dual conclusion
holds if add I is contained in add P.

## The corrections are supported on still smaller AR sets

Identify P and I here with their finite sets of indecomposable
isomorphism classes. Define the boundary matchings

    B={ J in I\P : tau J belongs to P\I }.

The map J -> tau J is a bijection from B onto the subset of
projective-only boundary objects whose AR predecessor is
injective-only. Remove these matched pairs and put

    U_P={ Q in P\I : tau^{-1}Q does not belong to I },
    U_I={ J in I\P : tau J does not belong to P }.              (7)

All translations in (7) exist: objects of P\I are noninjective,
and objects of I\P are nonprojective.

**Proposition.**

    r Theta(K) is supported on U_P,
    r Theta^{-1}(K) is supported on U_I.                       (8)

Every simple Gamma-module labelled by U_P occurs as r Theta(F)
for an appropriate simple F in K. The analogous assertion holds
for U_I. Consequently the correction terms in (4) and (6) are
supported on U_P and U_I respectively.

**Proof.** The Serre subcategory Theta(K) of S_I contains S_Q
exactly when Q is noninjective and its AR predecessor
tau^{-1}Q belongs to neither P nor I. That predecessor is
automatically nonprojective. Among the G-labelled objects, this
is exactly Q in U_P.

We use the following elementary support observation to pass from
simples to arbitrary objects. If a finitely presented functor F
has F(X) nonzero for an indecomposable X, a nonzero element gives
a nonzero map H_X -> F. Every proper subfunctor of H_X is
contained in rad_E(-,X): otherwise it contains a retraction into
X and hence contains id_X. Thus the image of that map has S_X
as a quotient, so S_X is a subquotient of F. A Serre subcategory
which does not contain S_X therefore consists of functors
vanishing at X.

Apply this observation to Theta(K). It proves the first support
claim. For Q in U_P, the simple S_{tau^{-1}Q} belongs to K and
maps to S_Q, proving the occurrence assertion. The inverse
argument gives the assertions for U_I. QED.

Choose the corresponding sums of primitive idempotents u_P,u_I
in Gamma and define finite Artin algebras

    Gamma_P^err=Gamma/Gamma(1-u_P)Gamma,
    Gamma_I^err=Gamma/Gamma(1-u_I)Gamma.                       (9)

The corrections in (4) are duals of modules over the first
algebra, and those in (6) are modules over the second.
The finite matching gives the exact numerical identity

    |P|-|I| = |U_P|-|U_I|
            = s(Gamma_P^err)-s(Gamma_I^err).                 (10)

This is a finite-algebra formulation of the remaining unmatched
boundary count. The idempotents are determined using the
finitely many AR translations adjacent to P and I. It is not a
claim that Gamma alone, without this AR input, determines them.
Neither an equivalence between the two error-module categories
nor equality of their simple counts has been established.

## A concrete limitation: homological bounds do not truncate errors

Take A=k[epsilon]/(epsilon^2), E=mod A, and P=I=G=A.
Then Gamma=A and K is generated, as a finite-length Serre
category, by the simple functor S_k at the nonprojective
indecomposable module k.

For the simple Gamma-module k and every i>=1,

    L_i(k)=S_k,       R^i(k)=S_k.                             (11)

For the first equality, evaluate the induced projective
resolution at A and k. At A the positive Tor groups vanish.
At k one has Hom_A(k,A)=k and

    Tor_i^A(k,k)=k

in every positive degree, using the periodic epsilon resolution.
Since E=add(A direct-sum k), these values identify the functor
with S_k. For the second equality, the right section is
R(N)(X)=Hom_A(X,N), so its derived functors are Ext_A^i(X,N);
the same two evaluations give the claim.

Nevertheless S_k has projective and injective dimension two in
M, and satisfies (1). Thus (1)--(2) do not make the derived
section errors terminate. Here Theta(S_k)=S_k and r(S_k)=0, so
the correction terms in both (4) and (6) vanish while the
underlying errors in (11) persist forever.

This example is consistent with the regular Ext comparison:
A is self-injective, so Ext_A^{>0}(k,A)=0 and
Ext_A^{>0}(DA,k)=0. It also has equal boundary counts.

At the other extreme, E=proj A with its split exact structure
has K=0 and r the usual equivalence mod E=mod A. Then both
comparisons are identities for an arbitrary Artin algebra A.
Hence the simultaneous tail/comparison statements do not
silently impose a Gorenstein condition on Gamma.

## Exact remaining gap

The comparison keeps the finite regular Gamma-modules N,
Gamma and D Gamma, and concentrates its derived corrections
on two explicit finite quotients of Gamma. It avoids subtracting
infinite Grothendieck ranks or summing infinite resolutions.

What is still missing is a relation between the two families of
correction modules strong enough to equate the two simple counts
in (10). The common kernel's two-dimensional homological bounds
do not provide such a relation, and the higher derived sections
need not terminate. No balancing or density statement is
asserted.

## Canonical implications

Claim 19's evidence now includes a regular-Ext comparison over the finite
algebra End_E(P⊕I)^op. Its correction terms have explicit unmatched AR
boundary support. Their simple-count difference is exactly the original
defect; equality of the two correction counts is not established.

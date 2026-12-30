# Infinite large simples force absorption in cosilting covers

Date: 2026-09-24T01:17:03+09:00
Agent: /root
Status: proved/agent

## Statement

Let A be a finite-dimensional algebra over a field k, use left modules,
and write D=Hom_k(-,k). Let F be a nonzero definable torsionfree class,
and let p:C_0->DA be its minimal cover. Put E=End_A(C_0), with ordinary
composition as multiplication. For a simple object S of beta(F), put

    Delta_S = End_A(S),
    V_S = Hom_A(S,C_0) = D(S),
    kappa_S = dim_(right Delta_S) V_S.

Here beta(F) is the large wide category associated to F, and S is a
torsionfree, almost-torsion module. Its critical envelope N_S is its
injective envelope in the cotilting heart over A'=A/ann_A(F).

The following strengthen the finite multiplicity theorem in Claim 142.

1. There is a summand I_S of C_0 whose heart socle is S^(kappa_S),
   essentially embedded in I_S. The ring End_(Delta_S)(V_S) is a
   direct factor of E/rad E. More precisely,

       End_A(I_S)/rad End_A(I_S) = End_(Delta_S)(V_S).

2. The cardinal kappa_S is finite exactly when S is finite-dimensional.
   If S is infinite-dimensional, then

       I_S is isomorphic to I_S direct-sum I_S,
       C_0 is isomorphic to C_0 direct-sum I_S,
       C_0 is isomorphic to C_0 direct-sum N_S.

   Thus C_0 has a proper direct summand isomorphic to itself, and E
   is not directly finite. A ring R is directly finite if ab=1 implies
   ba=1; a module with no proper summand isomorphic to itself is called
   Dedekind finite.
3. If k is algebraically closed and P(A) holds, meaning every wide
   subcategory of mod A is functorially finite, then the following are
   equivalent:

       f=F intersect mod A is functorially finite;
       C_0 is finite-dimensional;
       E is semilocal;
       C_0 is a finite direct sum of indecomposables;
       E is directly finite;
       C_0 is Dedekind finite.

At a proper locally maximal small torsion class, every S above is
infinite-dimensional. Its cover therefore has the absorption in part 2,
without assuming P(A).

The new ring condition in part 3 is weaker than semilocality as a ring
condition. It has not been deduced from P(A). The all-wide conjecture
and all eight full campaign targets remain open.

## Setup in the cotilting heart

The preceding [semilocal-cover note](2026-09-24-004129-semilocal-cosilting-covers-and-critical-multiplicities.md)
establishes the required setup, including the quotient A'. In its
cotilting heart H, the module C_0 is injective, S is simple, and Hom
groups between these module objects are the ordinary A-module Hom
groups. All injectives of H are module objects in the product class
of the cotilting module C_0 direct-sum ker p. In particular their
endomorphism rings and finite direct-sum decompositions can be read
in Mod A.

Composition with p gives the right Delta_S-linear isomorphism

    Hom_H(S,C_0) -> Hom_A(S,DA) = D(S).

Surjectivity is the precover property; its kernel vanishes by the
formula beta(F)=F intersect left-Hom-perpendicular(ker p).

The use of the cotilting heart over A' is essential. We do not assert
that every cosilting module is an injective module object of the HRS
heart over the original A.

## The entire isotypic socle

This part works in any Grothendieck category. Let C be injective,
let S be simple, and put Delta=End(S) and V=Hom(S,C). Choose a right
Delta-basis of V, indexed by a set of cardinality kappa. The associated
maps define a monomorphism

    U=S^(kappa) -> C.

For a finite set of basis elements, monicity follows from their
linear independence: a nonzero kernel in a finite semisimple object
would contain a copy of S and give a nontrivial dependence. Passing
to the filtered union proves monicity for all basis elements, since
filtered colimits are exact. Every map S->C is a finite linear
combination of the chosen maps, so its image lies in U. Thus U is
the entire S-isotypic socle of C.

Let I be the injective envelope of U. Extend U->C to I->C using
injectivity of C. Essentiality of U in I makes this extension monic;
injectivity of I makes it split. Write C=I direct-sum Q. Every simple
subobject of I meets U, so soc_H(I)=U, and Hom(S,Q)=0.

Restriction to U is a surjection

    End(I) -> End(U) = End_(right Delta)(V).

Indeed every endomorphism of U, followed by U->I, extends to I.
The displayed identification of End(U) uses finite generation of a
simple object: maps from S to a coproduct of copies of S have finite
support. No finite presentation assumption on S is required.

The kernel of restriction is rad End(I). To see one inclusion,
an endomorphism h whose restriction to U is invertible is monic,
because U is essential. It splits because I is injective; its image
contains U, hence is an essential summand and equals I. Thus h is
invertible. If j vanishes on U, every 1-rj restricts to the identity
on U and is invertible. The radical criterion gives j in rad End(I).
For the reverse inclusion, the full endomorphism ring of a vector
space has zero Jacobson radical: it is von Neumann regular, by
choosing complements to kernels and images of linear maps. The
surjective restriction map therefore kills rad End(I).

In fact this quotient is a direct factor of End(C)/rad End(C),
not just a corner. Any c:I->Q vanishes on U, since Hom(S,Q)=0.
For every b:Q->I, the composite bc consequently belongs to
rad End(I). The Jacobson criterion, together with the equivalence
between invertibility of 1-bc and 1-cb, puts both off-diagonal
matrix groups in rad End(I direct-sum Q). Taking the diagonal
quotients gives

    End(C)/rad End(C)
      = (End(I)/rad End(I)) times (End(Q)/rad End(Q)).

Applying this construction to C=C_0 proves part 1, with I=I_S.

## Infinite multiplicity gives actual absorption

The preceding note proves

    kappa_S is finite iff dim_k S is finite.

For clarity, the infinite case uses the strict inequality
dim_k D(S)>dim_k S. A nonzero S contains a copy of Delta_S as a
k-vector space, by evaluating endomorphisms on a nonzero element.
Finite right Delta_S-dimension of D(S) would contradict that strict
inequality. In the finite case,

    kappa_S = dim_k(S)/dim_k(Delta_S).

Now suppose kappa_S is infinite. The heart semisimple object
U=S^(kappa_S) satisfies U=U direct-sum U and U=U direct-sum S
up to isomorphism. Injective envelopes are unique up to isomorphism,
and a finite direct sum of injective envelopes is the injective
envelope of the corresponding finite direct sum. Consequently

    I_S is isomorphic to I_S direct-sum I_S,
    I_S is isomorphic to I_S direct-sum N_S.

Adding the complementary summand of C_0 gives the two asserted
absorptions. These are A-module isomorphisms, since the injective
objects involved are module objects of H. In particular C_0 is
isomorphic to a proper direct summand of itself.

For any module M, this last property is equivalent to failure of
direct finiteness of End(M). If ab=1 but ba differs from 1, then
b embeds M as the proper summand b(M), with complement ker a.
Conversely a proper summand isomorphic to M supplies such a split
monomorphism and retraction. This proves part 2.

## Direct finiteness under the all-wide hypothesis

Assume P(A) over an algebraically closed field. If E is directly
finite, part 2 excludes every infinite-dimensional S in beta(F).
The remaining S form a semibrick of finite-dimensional modules.
Under P(A), any such semibrick has at most n members, where n is
the number of ordinary simple A-modules: its extension category
is functorially finite and the wide-rank bound applies. Write this
finite set as S_0.

Sentieri's finite-to-large embedding theorem says that every exact
simple object of f embeds in some S in S_0. Every module of f has
a finite filtration by exact simples, by induction on its ordinary
A-module length. Therefore

    f = F(S_0),

where the right side is the smallest small torsionfree class
containing S_0. Claim 96 says that under P(A) every semibrick is
right finite, so f is functorially finite. This is the substantive
implication from the new condition.

The earlier note proves the equivalence of the first four conditions
in part 3. A finite-dimensional C_0 has a finite-dimensional
endomorphism ring, which is directly finite. The module/ring
equivalence just proved supplies the sixth condition. Thus all six
conditions are equivalent.

At a proper locally maximal small torsion class, the associated
nonzero beta(F) has zero finite-dimensional part, by the already
checked Sentieri result used in the preceding note. It has a simple
object, and all its simples are infinite-dimensional. Part 2 applies
to every one of them. No all-wide hypothesis is used here.

## Source scope and route boundary

The source inputs and their precise locators are in the preceding
semilocal-cover note: Angeleri Hugel--Sentieri for the minimal cover
and beta(F); Angeleri Hugel--Herzog--Laking,
[arXiv:2205.11883v2](https://arxiv.org/abs/2205.11883v2), for the
cotilting heart and critical envelopes; and Sentieri,
[arXiv:2011.09253v1](https://arxiv.org/abs/2011.09253v1), for existence
and finite-to-large embedding of almost-torsion objects. The extension
from finite multiplicity to the full socle, the ring direct factor,
and absorption are proved above. No decomposition theorem for an
infinite direct sum of injectives is invoked: I_S is its injective
envelope, not an asserted direct sum N_S^(kappa_S).

A separate possible construction was checked in Lukas,
*Pruefer modules in filtration categories of semibricks*,
[arXiv:2402.13142v4](https://arxiv.org/abs/2402.13142v4), current version
verified September 24 JST. The source
`Pruefer_modules_in_filtration_categories_of_semibricks_arxiv.tex`,
lines 615--617 and 726--727, imposes projective dimension at most one
for the envelope theorem, and its semibricks consist of finitely
presented modules. Lines 791--799 distinguish the author's universal
extension construction from the earlier locally nilpotent-surjection
definition of a Prüfer module. This does not provide a
Sigma-pure-injective envelope for the arbitrary infinite S above.
It is not used as a proof input.

## Canonical implications

Claim 142 now identifies an actual infinite absorption and a full
linear endomorphism-ring factor at each infinite simple type, beyond
unbounded finite multiplicity. Under P(A), direct finiteness of the
canonical approximation ring already forces finite-dimensionality.

The outstanding positive step is to derive that finiteness property
from P(A), or obtain a different finite-detection mechanism. Counting
topological point types cannot exclude the displayed absorption.
No full conjecture has been resolved.

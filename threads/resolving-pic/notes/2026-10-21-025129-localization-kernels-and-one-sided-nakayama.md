# Localization kernels and the one-sided Nakayama obstruction

Date: 2026-10-21T02:51:29+09:00
Agent: /root/ar_boundary; integrated by /root
Status: `proved/agent`; not independently audited or owner-checked.
Resolving PIC remains open.

The two explicit projective approximation steps below were proposed by
`/root` and developed here with the displayed module identifications.
That construction retains its joint provenance.

This note continues the exact singularity retractions constructed in
[split finite-corner singularity groups](2026-10-21-023331-split-finite-corner-singularity-groups.md). The universal tail theorem,
the defect equivalence and the bounds on the common evaluation kernel
are inputs, not independently audited here.

The omitted-injective consequence in the final part is a version of the
classical Auslander--Reiten self-orthogonal-generator construction. It
is not a new reduction to an assumed true generalized Nakayama
conjecture. The repository already records counterexamples to that
conjecture; the last section explains the provenance and limitation.

## The two retractions are Verdier localizations

Let E be a Hom-finite Krull--Schmidt dualizing exact R-variety over
a commutative Artin ring, with finite exact projective generator P
and injective cogenerator I. Keep the notation of the preceding note:

    M=mod E,       G basic with add G=add(P direct-sum I),
    Gamma=End_E(G)^op,       rF=F(G),       K=ker r.

Write H_X=Hom_E(-,X), J_X=D Hom_E(X,-), and let L and R be the
fully faithful left and right sections of r. Thus rL=id=rR.
Every object of K has projective and injective dimension at most two.
Put

    T=D^b_K(M)
      ={bounded complexes whose cohomology belongs to K},

    A=thick_{D^b(Gamma)}{N_X : X in E},
         N_X=rH_X=Hom_E(G,X),

    B=thick_{D^b(Gamma)}{M_X : X in E},
         M_X=rJ_X=D Hom_E(X,G).

Here thick includes closure under existing direct summands. In
particular A contains K^b(proj Gamma), and B contains
K^b(inj Gamma).

**Proposition.** Evaluation induces an equivalence

    D^b(M)/T = D^b(mod Gamma).                               (1)

Under this equivalence the subsequent projective and injective
quotients give

    D_sg(M)   = D^b(Gamma)/A,
    D_cosg(M) = D^b(Gamma)/B.                                (2)

Consequently the exact retractions

    Q_sg:D_sg(Gamma) -> D_sg(M),
    Q_co:D_cosg(Gamma) -> D_cosg(M)

are Verdier localization functors, with kernels

    ker Q_sg = A/K^b(proj Gamma),
    ker Q_co = B/K^b(inj Gamma),                             (3)

viewed as full subcategories of the respective source categories.

**Proof.** Apply L termwise to bounded complexes. If a Gamma-complex
is acyclic, its image under L has cohomology in K, because rL=id and
r is exact. Thus termwise L induces a functor

    D^b(Gamma) -> D^b(M)/T.

Evaluation induces the functor in the other direction. Their first
composite is the identity, since rL=id. For the second composite,
the counit LrF->F on bounded complexes has cone with cohomology in K.
It therefore becomes a natural isomorphism after quotienting by T.
This proves (1).

The category T is contained both in K^b(proj M) and in K^b(inj M):
finite truncation triangles build each of its objects from finitely
many shifts of K-objects, which have both finite homological
dimensions. The universal property of successive Verdier quotients
therefore applies.

The perfect category of M is generated as a thick subcategory by the
H_X. Under evaluation these become exactly the N_X. Thus the further
quotient kills exactly A and gives the first equivalence in (2).
Equivalently, an exact functor out of D^b(Gamma) kills every N_X if
and only if its composite with evaluation factors through D_sg(M).
This universal property identifies the quotient and its kernel.
The proof for B is dual.

Since the Gamma-projectives already belong to A, quotienting first
by them gives the first kernel in (3); the dual assertion is the same
argument. The inclusions of these quotient categories into the
ambient singularity categories are fully faithful: in a Verdier roof
between objects of A whose left cone is perfect, its middle object
again belongs to A. The argument for B uses injective complexes.
QED.

For a finite Gamma-module N this also gives the concrete tests

    N belongs to ker Q_sg  iff pd_M L(N)<infinity,
    N belongs to ker Q_co  iff id_M R(N)<infinity.             (4)

These statements concern the corresponding objects in the source
singularity categories. They follow because Q_sg(N)=L(N) and
Q_co(N)=R(N), and an object of an abelian category is perfect,
respectively injectively perfect, exactly when the indicated
homological dimension is finite.

Let J_sg,J_co be the previously constructed fully faithful tail
sections, and set

    E_sg=J_sg Q_sg,          E_co=J_co Q_co.

Then E_sg^2=E_sg and E_co^2=E_co naturally. Their kernels are (3), and
their images are the two tail images. This is an exact idempotent
endofunctor statement. No natural transformation from the identity
functor to E, or from E to the identity, has been constructed.
Consequently an adjunction or a triangle decomposing every object
into its kernel and image parts must not be inferred.

The two induced group decompositions still lie in different
quotients of G_0(Gamma): the projective and injective Cartan
cokernels. Their existence alone provides no common compatible
decomposition of the original simple-class lattice.

## A strengthened regular-Ext identity when P is contained in I

Assume henceforth

    add P contained in add I.

We may take G=I and Gamma=End_E(I)^op. The one-sided inclusion is
essential to the statements below.

**Proposition.** For every F in M and every n>=0, restriction gives
a natural isomorphism

    Ext_Gamma^n(rF,Gamma) = Ext_M^n(F,H_I).                   (5)

**Proof.** Recall the exact defect equivalence

    Theta:S_P -> S_I,      Theta F=D Ext_M^2(F,H_-).

For K_0 in K, the defect grade vanishings give

    Hom_M(K_0,H_I)=Ext_M^1(K_0,H_I)=0.

Moreover

    Ext_M^2(K_0,H_I)=D(Theta K_0)(I)=0,

since Theta K_0 belongs to S_I. Higher groups vanish by pd K_0<=2.
Thus Hom_{D^b(M)}(K_0,H_I[n])=0 in every integer degree, and finite
truncation triangles give the same vanishing for every object of T.

An object right orthogonal to the kernel of a Verdier quotient
retains all morphisms into it under localization. Indeed, for a roof
F<-F'->H_I[n] whose left cone lies in T, the triangle of the left
map makes Hom(F,H_I[n])->Hom(F',H_I[n]) an isomorphism. This both
represents the roof by a unique original morphism and preserves
equality of roofs.

Apply this observation to (1). Evaluation takes H_I to Gamma, and
(5) follows. QED.

In particular, every evaluated representable satisfies

    Ext_Gamma^{>0}(N_X,Gamma)=0,
    N_X=Hom_E(I,X).                                         (6)

The modules in (6) are called semi-Gorenstein-projective. This
vanishing is stronger than saying only that their classes belong
to the kernel of the singularity retraction.

## Reflexivity and the explicit opposite-Ext obstruction

For a left Gamma-module N write N*=Hom_Gamma(N,Gamma). In the present
setting there are natural identifications

    N_X*=Hom_E(X,I),             N_X**=N_X.                  (7)

Here is why both identifications are full faithfulness statements.
Since I contains P, Hom_E(I,-) is fully faithful on E. One can
restrict a proposed module map to its P-component and use the exact
Morita realization defined by P. The resulting map X->Y agrees on
the I-component as well: precomposition by all maps P->I detects
equality because P is a generator. Taking Y=I gives the first
isomorphism in (7).

The contravariant exact Morita realization Hom_E(-,I) is fully
faithful because I is an exact injective cogenerator. Applying that
full faithfulness to the first isomorphism gives the second. These
identifications are the natural evaluation maps, so N_X is reflexive.

There is a precise formula for the other regular-Ext groups:

    Ext_{Gamma^op}^n(N_X*,Gamma) = Ext_E^n(I,X)
             for every n>=0.                               (8)

To prove it, take an injective coresolution

    0 -> X -> I^0 -> I^1 -> ...

inside E. Applying Hom_E(-,I), which is exact on conflations, gives
a projective Gamma^op-resolution of N_X*. Applying
Hom_{Gamma^op}(-,Gamma) and using (7) identifies its terms and
differentials with Hom_E(I,I^bullet). Its cohomology is the right
side of (8).

Now let J be an indecomposable injective of E which is not projective.
Choose a projective deflation P_J->J and write Omega J for its kernel.
The conflation

    0 -> Omega J -> P_J -> J -> 0

does not split. Hence Ext_E^1(J,Omega J) is nonzero, and it is a
direct summand of Ext_E^1(I,Omega J). Formulas (6)--(8) show that

    N_{Omega J}=Hom_E(I,Omega J)

is a reflexive semi-Gorenstein-projective Gamma-module with

    Ext_{Gamma^op}^1(N_{Omega J}*,Gamma) nonzero.              (9)

It is therefore not Gorenstein-projective: the dual of a
Gorenstein-projective module is Gorenstein-projective on the opposite
side, as follows by dualizing a totally acyclic finite-projective
complex.

This gives a finite-algebra sufficient condition for counting.
If Gamma is left weakly Gorenstein, meaning that every module in
^perp Gamma is Gorenstein-projective, (9) rules out every such J.
More narrowly, it suffices that the finitely many modules
N_{Omega J}, for the nonprojective summands J of I, are
Gorenstein-projective.

Under P contained in I, the converse for this finite test also holds.
Equality of the counts makes add P=add I, so E is Frobenius.
Its projective resolutions and injective coresolutions splice to
totally acyclic complexes after applying Hom_E(I,-); thus every N_X
is Gorenstein-projective. Consequently the finite test is equivalent
to equality for this one-sided pair.

Weak Gorensteinness, or any stronger hypothesis implying it, is not
shown to follow automatically for Gamma. This is a conditional count
criterion and an explicit witness to its failure in a hypothetical
counterexample. In particular, virtual Gorensteinness of this corner
algebra has not been established.

## A one-way comparison of the two localization kernels

Let

    nu_Gamma=D RHom_Gamma(-,Gamma).

It is defined with bounded values on the thick subcategory A:
each generator N_X has derived dual concentrated in degree zero by
(6), and boundedness of the derived dual is preserved by finite
triangles and summands. Formulas (6)--(7) give

    nu_Gamma(N_X)=D Hom_E(X,I)=M_X.

Thus nu_Gamma restricts to an exact functor A->B. It sends perfect
Gamma-complexes to bounded injective complexes. By (3), it therefore
induces an exact functor

    Phi:ker Q_sg -> ker Q_co.                                (10)

The images of the objects N_X generate the target kernel. This
asserts generation by the images, not fullness, density, or an
equivalence.

There is a concrete obstruction to conservativity in (10). Choose
the sum e of the primitive idempotents corresponding to P and put

    Lambda=Gamma/Gamma e Gamma.

Choose a projective deflation p:P_I->I. Every map from an object of
add P to I factors through p. Therefore the image of
Hom_E(I,p) is exactly the ideal of endomorphisms of I which factor
through add P. This ideal is Gamma e Gamma, with the fixed opposite
ring convention. Consequently

    0 -> N_{Omega I} -> Hom_E(I,P_I)
        -> Gamma -> Lambda -> 0                             (11)

is exact. The two middle terms are projective Gamma-modules.
In particular Lambda belongs to A and is killed by Q_sg.

In fact

    Ext_Gamma^n(Lambda,Gamma)=0 for every n>=0.                (12)

For a direct proof let F be the defect of the projective deflation
p. It has the projective resolution in M

    0 -> H_{Omega I} -> H_{P_I} -> H_I -> F -> 0.

Applying Hom_M(-,H_I) identifies the relevant finite complex with

    Hom_E(I,I) -> Hom_E(P_I,I) -> Hom_E(Omega I,I).

The first map is injective because p is a deflation, and the
sequence is exact and surjective at the end because I is injective
in E. Hence all Ext_M^n(F,H_I), including degree zero, vanish.
Since rF=Lambda, (5) proves (12).

If Lambda is nonzero, it has infinite projective dimension. Indeed,
a nonzero finite module of finite projective dimension d has
Ext^d(-,Gamma) nonzero: for a minimal projective resolution, the dual
of the final radical differential cannot surject onto the dual of
the nonzero final projective, by Nakayama's lemma. The case d=0 is
immediate. This contradicts (12) if the dimension were finite.

Thus a strict inclusion P contained in I gives a nonzero object
Lambda of ker Q_sg which Phi sends to zero. Nonzeroness of Lambda
is equivalent to having a nonprojective summand of I: the identity
of such a summand cannot factor through add P.

There is an explicit version at each nonprojective injective summand
J. The following two-step refinement was proposed by /root and
developed by /root/ar_boundary. Let e_J be its primitive idempotent, and put

    T_J=image[Hom_E(I,P_J) -> Hom_E(I,J)]
       =Gamma e Gamma e_J.

The projective-cover conflation gives two exact sequences

    0 -> N_{Omega J} -> Hom_E(I,P_J) -> T_J -> 0,
    0 -> T_J -> Gamma e_J -> Lambda e_J -> 0.                 (13)

The first monomorphism is a left add Gamma approximation.
Indeed, applying Hom_Gamma(-,Gamma) to it gives the surjection

    Hom_E(P_J,I) -> Hom_E(Omega J,I),

which is surjective because I is exact-injective. This also shows
Ext_Gamma^1(T_J,Gamma)=0, and the remaining positive Ext groups of
T_J vanish by dimension shifting from N_{Omega J}. Thus T_J is
semi-Gorenstein-projective.

Dualizing the first sequence in (13) identifies

    T_J*=Hom_E(J,I),          T_J**=Hom_E(I,J)=Gamma e_J.

The natural evaluation map T_J->T_J** is precisely the second
monomorphism in (13). Hence T_J is torsionless but not reflexive,
since Lambda e_J is nonzero. Restriction along this second
monomorphism is an isomorphism on Hom_Gamma(-,Gamma), under the
displayed identifications. It too is a left add Gamma
approximation.

The two successive approximation cokernels are therefore the
torsionless nonreflexive semi-Gorenstein-projective module T_J and
the nonzero module Lambda e_J. The latter has zero Hom into Gamma
and zero positive regular Ext by (12), since it is a summand of
Lambda. It cannot embed into a finite projective Gamma-module.
This places the failure of further monomorphic approximation
after two explicit steps from the reflexive witness N_{Omega J}.
Minimality of these approximations is not needed or asserted.

This exhibits exactly why the one-sided regular-Ext vanishing does
not by itself turn (10) into an identification of the two kernels.
The candidate comparison can kill a nonzero singularity object.
In particular the two retraction splittings cannot be declared
compatible through nu_Gamma without an additional conservativity
argument.

The same issue appears at the group level. A functor on the kernel
categories acts on their own Grothendieck groups, whereas the kernel
subgroups of the ambient Cartan cokernels are their images. No
injectivity for those inclusion maps is proved here, and no
well-defined isomorphism of the two ambient kernel subgroups is
inferred from (10).

## Classical omitted-injective provenance and the remaining boundary

Equation (12) extends to every finite Lambda-module U:

    Ext_Gamma^n(U,Gamma)=0 for every n>=0.                    (14)

First Hom_Gamma(U,Gamma)=0 because U is a quotient of a finite
sum of copies of Lambda. Use a projective Lambda-resolution of U.
Every projective term is a summand of a finite sum of Lambda, so
(12) and the long exact Ext sequences dimension-shift any positive
Ext group down to a Hom group of a finite Lambda-syzygy, which is
zero. This proves (14).

In particular every simple Gamma-module labelled by I\P is absent
from the full minimal injective resolution of the regular module:
its multiplicities there are detected by these Ext groups. This
is the usual generalized Nakayama obstruction for a
nonprojective self-orthogonal generator.

The relevant classical precedent is Maurice Auslander and Idun
Reiten, "A generalized version of the Nakayama conjecture",
Theorem 1.1(b). The local derivative is

    references/derived/text/
      auslander-reiten-generalized-nakayama-1975.txt,
    lines 120--164.

It states that a nonprojective generator M with
Ext_A^{>0}(M,M)=0 makes End_A(M)^op fail generalized Nakayama.
The local text was consulted for method provenance; the construction
and every formula used in the present note are proved above. No
new literature-status or owner-checked claim is made.

The repository's homological-counterexample records already refute
unrestricted generalized and strong Nakayama assertions. Therefore
(12) and (14) do not permit an appeal to a generally valid Nakayama
principle. What is special here is the simultaneous finite-complete
pair origin, the exact singularity retractions, and the kernel
description (10)--(11). Those extra properties have not been shown
to exclude the classical obstruction.

Finally, (2) is an actual Verdier localization formulation. It is
not yet an ordinary finite-algebra homological epimorphism or a
recollement. At the level of bounded derived categories, its functor
kills the regular Gamma-module. A functor given by derived extension
along a unital algebra homomorphism Gamma->Gamma' sends that regular
module to Gamma', and so cannot realize this quotient with nonzero
Gamma'. A singularity-level realization by such a homomorphism would
require a different construction and additional hypotheses.

The result of this bounded attack is thus an identified kernel,
an exact one-way comparison of the two kernels in the one-sided
case, and a finite explicit module witnessing the missing opposite
duality or conservativity. It does not prove equality of the two
unmatched AR boundary counts.


## Literature corollary and the limit of a global corner hypothesis

The following source application and scope observation were added by
/root at integration; they do not constitute an independent audit of
the preceding constructing-agent proof.

Weiqing Li, *Virtually Gorenstein Artin algebras are weakly Gorenstein*,
[arXiv:2608.10049v3](https://arxiv.org/abs/2608.10049v3), proves the
stated implication for every Artin algebra. The exact local source is
`references/items/arxiv/2608.10049v3/source/2026-6.tex`, definitions at
lines 157--179 and theorem `thm101` with proof at lines 634--641. The
paper uses right modules first and explicitly obtains both sides by
passing to the opposite algebra. Thus its theorem supplies the left
weak Gorenstein property used above. This ingredient is
`proved/literature`; the resulting conditional corollary is:

    If add P is contained in add I and End_E(I)^op is virtually
    Gorenstein, then add P=add I.

Beligiannis--Krause, *Thick subcategories and virtually Gorenstein
algebras*, [arXiv:math/0608710v1](https://arxiv.org/abs/math/0608710v1),
Theorem 1, identifies virtual Gorensteinness with either one-sided
approximation finiteness of Thick(proj Gamma union inj Gamma) in
finite modules. The source is
`references/items/arxiv/math-0608710v1/source/arxiv-source.tex`,
lines 249--260. Here Thick is closure under summands and two out of
three in short exact sequences, not the derived thick closure A above.
This is an alternative sufficient approximation hypothesis, not one
established by the given complete pair.

In fact, neither weak nor virtual Gorensteinness of the entire corner
can follow from the exact-category hypotheses alone. For any Artin
algebra B, take E=proj B with its split exact structure and P=I=B.
This is a dualizing exact category and

    End_E(I)^op is isomorphic to B.

Thus the allowed corner algebras already include every Artin algebra,
while equality of the counts holds in all these split examples.
Algebras which are not left weakly Gorenstein are provided by
Ringel--Zhang, *Gorenstein-projective and semi-Gorenstein-projective
modules*, [arXiv:1808.01809v4](https://arxiv.org/abs/1808.01809v4),
Theorem 1.6: for q of infinite multiplicative order, their
six-dimensional Lambda(q) has a semi-Gorenstein-projective module
which is not torsionless. The source is
`references/items/arxiv/1808.01809v4/source/arxiv-source.tex`,
lines 386--402; the finite left-module convention is at lines 95--101.
Together with Li's theorem these also fail virtual Gorensteinness.

The useful remaining condition is therefore the specific finite
Gorenstein-projectivity test on the modules N_{Omega J}, or a
property of the particular localization kernel, rather than an
automatic global weak Gorenstein assertion for every allowed corner.

## Canonical implications

Claim 19 gains the explicit Verdier-localization kernels. Claim 28
records the one-sided reflexive semi-Gorenstein modules, the exact
opposite-Ext obstruction, and the two-step approximation cokernels.
The weak/virtual Gorenstein criterion is sufficient; it is not
necessary for counting and is false as an automatic global
consequence of the exact-category hypotheses. Neither counting nor
the common Frobenius assertion is resolved.

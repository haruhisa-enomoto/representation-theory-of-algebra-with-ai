# Coupled boundary obstructions and second-Ext detection

Date: 2026-10-25T17:24:15+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked.

The two ambient tilting obstructions in the canonical model vanish together.
In full rank, their common vanishing is detected by one second extension
group between the relative generator and cogenerator. This gives an exact
criterion; it does not establish its vanishing under U(A).

## 1. Statement

Use the hypotheses and notation of Claim 152, over any field. In particular,
A is basic and brick-infinite with n simple classes and only finitely many
unfaithful brick classes. Put

    T_0=T(D_k A),       T_1={}^perp A,       F_i=T_i^perp,
    H=T_1 intersect F_0.

Let T be the basic Ext-progenerator of T_1 and U the basic Ext-injective
cogenerator of F_0. They are classical tilting and cotilting A-modules.
Write

    K=t_0(T),          P=T/K,
    G=t_1(U),          L=U/G.

The relative modules P and G each have n indecomposable summands. The
following conditions are equivalent:

1. K=0, equivalently P=T.
2. L=0, equivalently G=U.
3. Ext_A^1(T,U)=0.
4. pd_A P<=1.
5. id_A G<=1.
6. Ext_A^2(P,G)=0.

They are also equivalent to each of the two finite brick tests from the
[earlier obstruction note](2026-10-25-161247-finite-tests-for-the-canonical-tilting-obstruction.md):

    Ext_A^1(P,B)=0 for every unfaithful brick B in T_0;
    Ext_A^1(B,G)=0 for every unfaithful brick B in F_1.

In particular failure occurs on both sides at once, and then

    pd_A P>=2,       id_A G>=2,       Ext_A^2(P,G)!=0,

where the dimensions may be infinite.

There is a more precise algebraic witness. Set

    Lambda=End_A(T)^op,       Gamma=End_A(P)^op,
    I=ker(Lambda -> Gamma),  N=Hom_A(P,G).

The ideal I is nilpotent. There is a natural injection

    Ext_Gamma^1(I/I^2,N) -> Ext_A^2(P,G),                 (1)

and its source is nonzero whenever I is nonzero.

The proof of the coupling only uses that T and U are classical tilting
and cotilting generators of the two endpoints. The second-Ext detection
also uses the cotilting model N and equality of ranks, which makes I
nilpotent. Thus it applies to the more general nested-endpoint construction
whenever T_1 and F_0 are faithful and the model has n simple classes.

## 2. Coupling the two sides

The classical tilting and cotilting descriptions give

    T_1=Fac T=T^{perp_1},
    F_0=Sub U={}^perp_1 U.

Consequently

    K=0 iff T in F_0 iff Ext_A^1(T,U)=0
        iff U in T_1 iff L=0.                           (2)

This proves the equivalence of the first three conditions. The previously
proved full-rank criterion identifies K=0 with pd_A P<=1 and L=0 with
id_A G<=1, and identifies both finite brick tests. If these conditions
hold, Ext_A^2(P,G)=0 follows immediately.

For additional information, the two boundary sequences identify the
same first-Ext space in two ways:

    Ext_A^1(T,U)=Ext_A^1(K,U)=Ext_A^1(T,L).              (3)

For the first equality use P in F_0, so Ext_A^1(P,U)=0, together with
id_A U<=1. For the second use G in T_1, so Ext_A^1(T,G)=0, together
with pd_A T<=1. These are natural identifications, with the actions
induced by endomorphisms of T and U.

## 3. Transporting the second extension to Lambda

Let F_T=Hom_A(T,-). On T_1 it is the usual exact fully faithful tilting
functor. It preserves the ambient Ext^1 groups on this class. It also
preserves Ext^2 between its objects. One can see the latter directly:
choose

    0 -> R -> T' -> X -> 0

with R in T_1 and T' in add T. For Y in T_1, both Ext_A^1(T',Y) and
Ext_A^2(T',Y) vanish. Thus Ext_A^2(X,Y)=Ext_A^1(R,Y). The exact image
of this sequence has projective middle term over Lambda, giving the
same dimension shift there. The Ext^1 comparison then gives the
Ext^2 comparison. The Ext^1 comparison itself follows either from
the tilting equivalence or from an add T-approximation and its kernel
in T_1.

Since Hom_A(K,P)=Hom_A(K,G)=0, precomposition with T -> P identifies

    F_T(P)=Gamma,             F_T(G)=N

as Lambda-modules, with their actions factoring through Gamma. Therefore

    Ext_Lambda^1(Gamma,N)=Ext_A^1(P,G)=0,
    Ext_Lambda^2(Gamma,N)=Ext_A^2(P,G).                  (4)

The first equality uses the relative Ext-projectivity of P in H.

The map Lambda -> Gamma is surjective by the original relative-generator
construction. Both algebras have n simple classes, so its kernel I is
contained in rad Lambda and is nilpotent. Also I=0 if and only if K=0:
its underlying vector space is Hom_A(T,K), and T generates every object
of T_1, including K.

## 4. The conormal module detects a nonzero ideal

Apply Hom_Lambda(-,N) to

    0 -> I -> Lambda -> Gamma -> 0.

The restriction Hom_Lambda(Lambda,N) -> Hom_Lambda(I,N) is zero,
because I annihilates N. Equation (4) therefore gives

    Hom_Lambda(I,N)=0,
    Ext_Lambda^1(I,N)=Ext_A^2(P,G).                     (5)

The module I^2 is a quotient of a finite direct sum of copies of the
left Lambda-module I: use right multiplication by a finite set of
generators of I as a vector space. Thus Hom_Lambda(I^2,N)=0 as well.
Applying Hom_Lambda(-,N) to 0 -> I^2 -> I -> I/I^2 -> 0 gives an
injection

    Ext_Lambda^1(I/I^2,N) -> Ext_Lambda^1(I,N).          (6)

Inflation of extensions gives another injection

    Ext_Gamma^1(I/I^2,N) -> Ext_Lambda^1(I/I^2,N).

Indeed a splitting map between Gamma-modules is Gamma-linear exactly
when it is Lambda-linear. Composing with (5) and (6) proves (1).

Now suppose I is nonzero. Nilpotence implies I/I^2 is nonzero, while
(5) implies

    Hom_Gamma(I/I^2,N)=0.

The module N is classical cotilting over Gamma. It detects nonzero
modules by Hom and Ext^1 together: if both vanish on M, apply
Hom_Gamma(M,-) to a cotilting resolution

    0 -> N_1 -> N_0 -> D_k Gamma -> 0,

with N_i in add N. It would follow that Hom_Gamma(M,D_k Gamma)=0,
hence M=0. Applying this to M=I/I^2 shows that the source of (1) is
nonzero. Thus I!=0 forces Ext_A^2(P,G)!=0. Together with (2)--(4)
this completes all the equivalences.

## 5. Consequence and remaining gap

There are no longer two independent ambient upgrade questions. Proving
either finite boundary test, or Ext_A^1(T,U)=0, or Ext_A^2(P,G)=0,
would prove both upgrades. Conversely a failed upgrade gives the explicit
nonzero module I/I^2 and a nonzero subspace (1) of Ext_A^2(P,G).

This group has different arguments from the groups
Ext_A^2(Z,K') in the
[mixed-brick criterion](2026-10-25-165458-mixed-bricks-and-second-extension-classes.md),
where Z is a tensor image and K' is a Tor image in F_1. Vanishing of
Ext_A^2(P,G) is not asserted to eliminate all mixed bricks. Even after
the ambient upgrades, a transfer of U or a separate construction of a
competing n-element semibrick would still be necessary.

The proof is a constructing-agent deduction from the earlier model and
rank theorem. Its classical tilting/cotilting conventions are those of
Adachi--Iyama--Reiten, *Tau-tilting theory*,
[arXiv:1210.1036v4](https://arxiv.org/abs/1210.1036v4),
`source/TAUTILTING5.tex`, lines 355--414. No independent audit of the
inherited inputs is part of this argument.

## Canonical implications

Strengthen Claim 152 by coupling the two finite tests and adding the
single second-Ext criterion. The common vanishing and the full
finite-size uniqueness conjecture remain unproved. No computation or
data file is an input to this theorem.

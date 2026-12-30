# The Hom pairing determines both exact Grothendieck ranks

Date: 2026-10-21T00:59:57+09:00
Agent: /root/tensor_goodness; integrated by /root

Status: proved/agent; not independently audited or owner-checked.
This is a new argument using the two presentations established jointly by
`/root/nakayama_extension` and `/root`, taken as input without an independent
audit. It determines the exact Grothendieck ranks, but does not prove resolving PIC.

## Setting and previously established input

Let R be a commutative artinian ring and A an Artin R-algebra. Write
D=Hom_R(-,E_R) for the usual finite-module Matlis duality, where E_R is the
direct sum of the injective envelopes of the simple R-modules. In
particular, D preserves R-length. All modules below are finite left
modules, unless a bimodule structure is indicated.

Let (C,V) be a complete hereditary cotorsion pair in mod A, with core
C intersect V=add T. Choose T basic and write T=T_1 direct-sum ... direct-sum
T_i. Put

    p=s(A),        i=|T|,        B=End_A(T)^op,
    K_C=K_0(C),    K_V=K_0(V),   U=K_C direct-sum K_V.

The Grothendieck groups use inherited exact structures. Let
P_1,...,P_p be representatives of the indecomposable projective A-modules,
S_a the top of P_a, and

    J_a=D Hom_A(P_a,A).

Let Q_j=Hom_A(T,T_j), the corresponding indecomposable projective
B-modules, and let L_j be the top of Q_j.

The canonical note
[Exact Grothendieck presentations and parity](2026-10-21-002432-cotorsion-grothendieck-groups-and-parity.md)
establishes two exact sequences

    Z^i --alpha--> U --q_A--> G_0(A)=Z^p -> 0,                  (1)
    Z^p --beta ---> U --q_B--> G_0(B)=Z^i -> 0.                 (2)

Here

    alpha(e_j)=([T_j],-[T_j]),
    beta(e_a)=([P_a],-[J_a]),
    q_A(c,v)=[c]_A+[v]_A,
    q_B(c,v)=[DT tensor_A c]_B+[Hom_A(T,v)]_B.

The last formula is interpreted by additivity on the respective exact
categories. The good-Wakamatsu correspondence makes DT tensor_A - exact
on C and Hom_A(T,-) exact on V. Their images are respectively the
coresolving and resolving members of the complete counter-pair over B.
Equations (1)--(2) also show that U, K_C and K_V are finitely generated.
Neither initial presentation assumes injectivity of alpha or beta.

Define positive integers

    d_a=length_R End_A(S_a),     e_j=length_R End_B(L_j),
    D_A=diag(d_1,...,d_p),       D_B=diag(e_1,...,e_i).

Use the simple-class bases to identify G_0(A) and G_0(B) with the
displayed free groups. Thus, for every finite A-module M,

    length_R Hom_A(P_a,M)=d_a [M:S_a],

and the corresponding formula holds for Q_j and L_j over B.

## The pairing and its two adjunction formulas

There is a bilinear pairing of abelian groups

    h : K_C x K_V -> Z,
    h([C],[V])=length_R Hom_A(C,V).                              (3)

Indeed, Hom_A(-,V) is exact on conflations in C, and Hom_A(C,-) is
exact on conflations in V: the only obstruction to either assertion is
an Ext_A^1(C,V) group, which vanishes. Therefore both exact
Grothendieck relations are respected.

Define an alternating form on U by

    omega((c,v),(c',v'))=h(c,v')-h(c',v).                         (4)

For x in Z^p, y in Z^i and u in U, one has

    omega(beta x,u)=x^t D_A q_A(u),                              (5)
    omega(alpha y,u)=y^t D_B q_B(u).                             (6)

These identities hold integrally, before any rationalization.

To prove (5), it suffices to consider a basis vector and an actual pair
(C,V). The left side is

    length_R Hom_A(P_a,V)+length_R Hom_A(C,J_a).

Projective Nakayama duality gives

    Hom_A(C,J_a) ~= D Hom_A(P_a,C).

Matlis duality preserves length, so the sum is

    d_a ([V:S_a]+[C:S_a]).

This is (5).

For (6), its left side on e_j and (C,V) is

    length_R Hom_A(T_j,V)+length_R Hom_A(C,T_j).                  (7)

The projective Q_j represents the T_j-coordinate of Hom_A(T,-):

    Hom_B(Q_j,Hom_A(T,V)) ~= Hom_A(T_j,V).

For the other summand, finite-module tensor--Hom duality gives

    Hom_B(Q_j,DT tensor_A C)
       ~= D(T_j) tensor_A C
       ~= D Hom_A(C,T_j).                                      (8)

More explicitly, if the idempotent of B corresponding to T_j is f_j,
then Q_j=B f_j and f_j DT=D(T_j). The second isomorphism in (8)
follows by applying D to the tensor--Hom adjunction

    D(D(T_j) tensor_A C) ~= Hom_A(C,D^2(T_j)).

The natural bidual isomorphism D^2(T_j)~=T_j applies to finite modules;
no projectivity of C or T_j is being assumed. Consequently (7) equals

    e_j ([Hom_A(T,V):L_j]+[DT tensor_A C:L_j]),

which proves (6).

## Integral injectivity and freeness

Both alpha and beta are injective.

If beta x=0, formula (5) says x^t D_A q_A(u)=0 for all u. Since q_A
is onto Z^p and every d_a is positive, this forces x=0. The same
argument using (6) and the surjectivity of q_B proves that alpha is
injective. Thus (1)--(2) improve to short exact sequences

    0 -> Z^i --alpha--> U --q_A--> Z^p -> 0,                     (9)
    0 -> Z^p --beta ---> U --q_B--> Z^i -> 0.                    (10)

In particular U is free abelian of rank p+i: (9) splits as an
abelian-group sequence because its quotient is free. Its direct
summands K_C and K_V are therefore free abelian as well.

Equivalently, torsion-freeness can be checked directly. A torsion u
maps to zero under q_A, hence is alpha y for some y in Z^i. If
n u=0, then alpha(n y)=0; injectivity of alpha implies y=0.
Finite generation then gives freeness.

## Rational nondegeneracy and the rank formula

The alternating form omega is nondegenerate after tensoring with Q.

Let u be in its radical in U_Q. Pairing with every beta x and using
(5) gives q_A(u)=0. By exactness of (9) over Q, u=alpha y for some
y in Q^i. Pairing with every element of U_Q and using (6) now gives

    y^t D_B q_B(-)=0.

Surjectivity of q_B over Q and invertibility of D_B force y=0.
Thus u=0.

Since omega has the block form

    [ 0    h ]
    [-h^t  0 ],

nondegeneracy says precisely that h_Q is a perfect pairing between
K_C tensor Q and K_V tensor Q. The two groups have the same rank,
and (9) gives their sum. Therefore

    rank K_0(C)=rank K_0(V)=(s(A)+|T|)/2.                        (11)

The conclusion is for each individual complete hereditary pair,
over every Artin algebra. In particular it recovers the parity
s(A)=|T| modulo two without using the Cartan-difference cokernel.

## An integral discriminant refinement

This refinement is not needed for (11), but follows from the same
adjunction formulas.

Let omega^flat:U->U^*=Hom_Z(U,Z) send u to omega(u,-). Dualizing
(9) gives a short exact sequence

    0 -> (Z^p)^* --q_A^*--> U^* --alpha^*--> (Z^i)^* -> 0.

Together with (10), equations (5)--(6) give a commutative diagram
between these two short exact sequences whose three vertical maps
are respectively

    D_A,       omega^flat,       -D_B.

The endpoint diagonal maps are injective. The snake lemma gives

    0 -> coker D_A -> coker omega^flat -> coker D_B -> 0.          (12)

It also reconfirms injectivity of omega^flat. In particular,

    |coker omega^flat|=(product_a d_a)(product_j e_j).

Choose any integral bases of K_C and K_V, whose common rank is
given by (11), and write H for the matrix of h. Then

    (det H)^2=(product_a d_a)(product_j e_j).                     (13)

Here the sign of det H is irrelevant. In particular the product
on the right is a perfect square.

For finite-dimensional split algebras A and B over a field k, use
dim_k Hom in place of R-length and d_a=e_j=1. Then (12) says that
omega is an integral unimodular alternating form, and (13) says
that h is a perfect integral pairing:

    K_0(C) ~= Hom_Z(K_0(V),Z),
    K_0(V) ~= Hom_Z(K_0(C),Z).

For general Artin algebras the rational perfectness is unconditional,
while the finite cokernel in (12) records the division-ring weights.
After inverting their product, both omega and h become perfect over
that localization of Z.

## The exact relation with resolving PIC

For a fixed pair, (11) gives the equivalences

    |T|=s(A)
       iff rank K_0(C)=s(A)
       iff rank K_0(V)=s(A).                                   (14)

It also gives the fixed-pair one-sided equivalence

    rank K_0(C)>=s(A) iff |T|>=s(A),                             (15)

and the same statement with V in place of C.

Consequently the following universal assertions, with all Artin
algebras allowed, are equivalent:

* Resolving PIC.
* Every contravariantly finite resolving C in mod A satisfies
  rank K_0(C)=s(A).
* Every contravariantly finite resolving C in mod A satisfies
  rank K_0(C)>=s(A).

The first two are equivalent directly by (14), using the established
finite complete-pair realization of every contravariantly finite
resolving category. The second implies the third.

For completeness, the third implies the first without silently
reversing the inequality. Apply the bound to C over A. By (11) this
gives i>=p. In the good counter-pair over B, its resolving member Y
is exact-equivalent to V, and its core has p summands. The same
universal bound applied to Y gives

    rank K_0(Y)=rank K_0(V)=(p+i)/2 >= s(B)=i,

so p>=i. Thus p=i.

The older rank probe established only the forward implication from
the universal lower bound to PIC and explicitly left the converse
unproved. Formula (11) now supplies that converse. The rank approach
has therefore become an equivalent formulation, not a proof of a
weaker missing lemma.

## Boundary of this result

Rational nondegeneracy of the Hom pairing does not imply that its
rank is s(A). Its actual rank is the average of the two counts.
No inequality between i and p is proved here.

The adjunction identities also explain why arbitrary symplectic
linear algebra cannot force those counts to agree: image(alpha)
and image(beta) are mutual orthogonal complements under omega,
but need not be isotropic subspaces or have the same dimension.
Their dimensions are i and p respectively. Their restricted
alternating forms are the corresponding weighted Cartan-difference
forms, up to the ordering and sign conventions already fixed in
the presentation note.

Thus a proposed argument that treats either image as Lagrangian
requires a new mathematical hypothesis. The Hom pairing alone
does not resolve counting, and no counterexample to the rank
assertion is supplied by this construction.

## Frobenius and Gorenstein-projective corollary

If C is Frobenius with its inherited exact structure, then its relative
projectives are precisely proj A. Indeed, C is resolving and contains
proj A, and an ambient projective cover of an object of C has kernel in
C; relative projectivity therefore forces that cover to split.
Frobeniusness makes the relative injectives the same class, so its core
has i=p. Formula (11) gives

    K_0(C) ~= Z^{s(A)},        K_0(C^perp) ~= Z^{s(A)}.

The isomorphisms here assert the abstract free-group ranks; no preferred
basis is being claimed. The Hom pairing between these groups is
rationally perfect, with the integral refinement above.

In particular, whenever Gproj A is contravariantly finite, its usual
inherited Frobenius exact structure and core proj A give

    rank K_0(Gproj A)=s(A).

No Gorenstein assumption on A, finiteness of its Cohen--Macaulay type,
or finite Gorenstein-projective dimension for all modules is needed.
Thus contravariantly finite Gorenstein-projective categories cannot
provide the counterexample sought in the earlier rank probe.

## Intrinsic exact-category consequence

The following formal corollary is recorded by `/root`, using the
constructing argument above and the exact Morita realization in
[claim 8](../CLAIMS.md). Let E be a skeletally small Hom-finite
idempotent-complete dualizing k-linear exact category over a field, with
finite exact projective generator P and injective cogenerator I. Its
contravariantly finite resolving realization identifies the two boundary
counts with s(A) and |T|, and preserves its exact Grothendieck group. Hence

    K_0(E) is free abelian of rank (|P|+|I|)/2.

In this setting, |P|=|I| is equivalent to rank K_0(E)=|P|.
No version under the weaker AR-conflation hypothesis alone is asserted.

## Canonical implications

Claim 22 now asserts injectivity of both core maps, integral freeness,
the exact rank formula, and the Hom-pairing refinement. The universal
exact-rank equality and lower bound are equivalent to resolving PIC.
The previous finite-generation bound remains valid but is strictly weaker.
Counting itself remains open.

# Mutation hearts and the unchanged Grothendieck lattice

Date: 2026-10-21T01:21:05+09:00
Agent: /root/ar_boundary; integrated by /root

Status: `proved/agent`; not independently audited or owner-checked.
The full self-injective counting problem remains open.

The mutation theorem and its iteration are inputs constructed by
`/root/nakayama_extension` in
[Good mutation and the deletion limit](2026-10-21-012105-good-mutation-and-deletion-limit.md).
The exact Grothendieck ranks and the Hom pairing are inputs constructed by
`/root/tensor_goodness`, with the presentation work attributed in the
[Hom-pairing note](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md).
The arguments below identify the heart operation and its effect on the
lattice; they do not independently audit either input.

## Setup

Let A be a finite-dimensional self-injective algebra over a field k.
Let C be contravariantly finite and resolving, with basic injective
cogenerator

    U = U' direct-sum W,

where W is indecomposable and nonprojective, and U' contains an ambient
projective generator. Let

    0 -> W --u--> U_0' -> K -> 0

be the minimal left add U' exchange. The input theorem gives a strictly
larger contravariantly finite resolving category

    C^+ = add(C * add K),

with basic injective cogenerator U' direct-sum K, with K indecomposable,
and with

    Omega(C^+) subset C.

Put S=stable mod A, with suspension [1]=Omega^{-1}. Let D and D^+
be the stable coaisles associated to C and C^+, and let H be the old
heart. Write J' for the stable image of U', and

    I_W=H^0(W),       I'=H^0(J'),       I_0'=H^0(U_0').

The established [finite-heart theorem](2026-10-21-004417-finite-heart-and-counting-defect.md) identifies add(W direct-sum J')
with the injectives of H. Let L be the simple heart object corresponding
to I_W. Thus I_W is its indecomposable injective envelope. Let F be
the Serre subcategory of H consisting of objects all of whose
composition factors are isomorphic to L.

## The mutation is the HRS tilt at this Serre subcategory

**Theorem.**

    D^+ = { X in D[1] : H^{-1}(X) belongs to F }.                (1)

Consequently the new heart is the HRS tilt

    H^+ = F[1] * T,
    T = { M in H : Hom_H(M,F)=0 }.                              (2)

In particular L[1] is the marked simple of the new heart corresponding
to the new injective representative K.

**Proof.** In the stable category the exchange is a triangle

    W -> U_0' -> K -> W[1].

Both W and U_0' belong to D. Since D[1] contains D and is extension
closed, K belongs to D[1]. Hence

    D subset D^+ subset D[1].

The cohomology sequence of the exchange gives

    F_W := H^{-1}(K) = ker(I_W -> I_0').                        (3)

The map I_W -> I_0' is a left add I'-approximation. Indeed a heart
map between these injectives lifts through full faithfulness of H^0
on the old stable relative injectives; a lift is represented by an
A-module map, and the left approximation u factors it. Passing back
to the heart gives the asserted factorization.

The object F_W belongs to F. To see this, any map F_W -> I' extends
to I_W because I' is injective. The extended map factors through
I_W -> I_0', so it is zero on F_W. Thus Hom_H(F_W,I')=0.
Hom into each indecomposable retained injective is exact and detects
the corresponding simple composition factor, so this is precisely
the required support condition.

Moreover F_W is an injective cogenerator for F. Every M in F embeds
into a finite sum I_W^a: its injective envelope has only the simple L
in its socle. Composing that embedding with I_W^a -> (I_0')^a is
zero because Hom_H(M,I')=0. Thus M embeds into F_W^a. Also F_W is
injective within F, since maps from an F-object into I_W land in F_W
and extend across monomorphisms between F-objects.

If X belongs to C * add K in the stable sense, its defining triangle
shows that H^{-1}(X) embeds into a finite sum of F_W. The same holds
for direct summands. This proves the inclusion from left to right
in (1).

For the converse, first use the truncation triangle of K:

    F_W[1] -> K -> tau^{>=0}K -> F_W[2].

Its rotation expresses F_W[1] as an extension of K by
(tau^{>=0}K)[-1]. Both terms belong to D^+, so F_W[1] belongs to D^+.
For M in F, embed M into F_W^a and put N=F_W^a/M. The rotated
heart triangle

    N -> M[1] -> F_W^a[1] -> N[1]

has both outside terms in D^+. Hence M[1] belongs to D^+.
Finally any X on the right side of (1) occurs in a triangle

    H^{-1}(X)[1] -> X -> tau^{>=0}X -> H^{-1}(X)[2],

whose outside terms are in D^+. Thus X belongs to D^+.

The usual description of a t-structure between D and D[1] now gives
(2). It can also be read directly from the two old cohomology
degrees: a new heart object has H^{-1} in F and H^0 in T.

For completeness, L[1] is simple in H^+. In a short exact sequence
of new heart objects with middle term L[1], the old cohomology
sequence has any degree-zero subobject term both in T and as a
quotient of an F-object. Since F is Serre and F intersect T=0, that
term vanishes. The remaining sequence is a subobject sequence of
the old simple L in F, so it is trivial.

Furthermore

    Hom_S(L[1],J')=0,
    Hom_S(L[1],K)=Hom_H(L,F_W) != 0.

The first equality follows from old t-orthogonality, and the second
from the truncation triangle of K. Thus L[1] corresponds to the
new injective K. QED.

Applying this construction repeatedly while retaining U' therefore
shifts the marked simple successively to L[1], L[2], and so on.
The strictness of the finite stages is an input from the mutation
construction; the heart description explains the marked-simple
behavior.

## Every finite mutation induces an isomorphism on exact K_0

This consequence has the full Artin-algebra scope of the mutation
theorem whenever its monomorphism hypothesis holds.

**Proposition.** Inclusion induces an isomorphism

    K_0(C) -> K_0(C^+).                                        (4)

**Proof.** For any X in C^+, choose an ambient projective presentation

    0 -> Omega X -> P_X -> X -> 0.

The mutation theorem gives Omega X in C, and P_X is in C. Therefore

    [X]=[P_X]-[Omega X]

belongs to the image of K_0(C). This proves surjectivity without
making an unjustified inference from summand closure of extension
products.

Both groups are free of rank (s(A)+|U|)/2, by the established exact
rank theorem and the preservation of the core count. A surjection
between finite free groups of the same rank is an isomorphism. QED.

Under these identifications the exchange relation reads

    [K]=[U_0']-[W].                                            (5)

Along the infinite chain with U' fixed, all exact Grothendieck
groups can therefore be identified with one lattice. Modulo the
subgroup generated by the classes of the fixed summands of U',
the exchanged class merely changes sign:

    [W_{n+1}]=-[W_n].

Thus strict categorical growth is compatible with an unchanged
lattice. The mutation itself does not lower the rank or produce an
independent new class.

There is also a precise statement at the union constructed by
`/root/nakayama_extension`:

    C_infinity = union_{n>=0} C_n,
    K_0(C_infinity) = colim_n K_0(C_n) = K_0(C_0).

Indeed every object of the union occurs at one finite stage, and
every conflation in the union has all three terms at one common
finite stage. The generators and defining relations of its exact
Grothendieck group therefore form the filtered colimit of those at
the finite stages. All transition maps are the isomorphisms just
proved, giving the final equality.

The mutation agent's union theorem gives relative injective
cogenerator U' for C_infinity, but also proves that C_infinity has
no finite extension generator and is not contravariantly finite
or dualizing. Thus the union retains the old finite-stage lattice
rank even though one injective class disappears at the limit. The
finite-complete-pair rank formula does not apply to this union.
This is not an odd-defect counterexample to resolving PIC.

## A natural heart-class map, and its undetected relations

There is a natural group homomorphism

    G_0(H) -> K_0(C) / <[P] : P projective over A>.              (6)

Choose a C-representative of a heart object in the stable category.
Two representatives become isomorphic after adding projectives, so
their classes agree in the indicated quotient. A short exact
sequence in H gives a triangle in S. Such a triangle is induced,
up to stable isomorphism and projective additions, by a short exact
sequence of modules. Its ends have representatives in C, so its
middle term is in C by extension closure. It follows that the
classes satisfy the required heart relation.

No injectivity of (6) is established. In particular, if the ambient
Cartan matrix has full rational rank p=s(A), the projective classes
span a rank-p subgroup of K_0(C), since their images in G_0(A) are
independent. If h=s(H)=|U|-p, the target of (6) then has rank h/2.
Consequently any hypothetical nonzero heart in this case forces

    rank ker((6) tensor Q) >= h/2.

This is a necessary collapse of heart classes, not a contradiction:
an unbounded, possibly degenerate t-structure does not supply the
missing injectivity.

The perfect ordinary-Hom pairing does not turn (6) into an
injective map by replacing ordinary Hom with stable Hom. There is
an explicit obstruction. Let J_e be any nonzero stable relative
injective, let I_e=H^0(J_e), and take X in C with
Hom_H(H^0X,I_e) nonzero. Then

    Hom_S(X,J_e) = Hom_H(H^0X,I_e) != 0,
    Hom_S(Omega X,J_e) = Ext_A^1(X,J_e) = 0,
    Hom_S(P_X,J_e)=0.

Thus stable-Hom dimension is not additive on the C-conflation
0 -> Omega X -> P_X -> X -> 0. Ordinary Hom is additive, but it
includes the space of maps factoring through projectives. The
dimension of that space has precisely the nonadditive defect
needed to cancel this heart contribution. Omitting that correction
invalidates a proposed lattice pairing with G_0(H).

## Why finite heart global dimension does not yet make deletion finite

The following is a concrete analysis of the iteration mechanism,
not a counterexample to a theorem asserting vanishing of finite
global-dimension hearts in this setting.

Assume first that the old heart is semisimple. For two distinct
indecomposable injectives I_W and a summand of I',

    Hom_S(W,J') = Hom_H(I_W,I') = 0.

The exchange map is therefore zero in the stable category, so its
cone is the sum of the stable image of U_0' and W[1]. Since K is
indecomposable and W[1] is nonzero, the stable image of U_0' must
vanish. Hence the first exchange is stably a triangle
W -> 0 -> W[1], and its new representative is K=W[1]. But the
next approximation is controlled by

    Hom_S(W[1],J')
       = Hom_H(H^1(W),I').                                    (7)

The finite-heart theorem gives the displayed equality. The object
W need not belong to the heart: only W in S^{>=0} has been proved.
Its positive t-cohomology is not bounded by semisimplicity, or by
finite global dimension, of H. Equation (7) therefore isolates
the first higher-tail correction invisible in the heart algebra
alone.

More generally the same representation gives

    Hom_S(W[n],J') = Hom_H(H^n(W),I').

Successive approximations of uncorrected shifts would require
control of these positive cohomology tails. After nonzero
corrections occur, the exchanged objects need not be literal shifts,
but they still depend on ambient truncation data beyond ordinary
extensions inside the initial heart.

Even in D^b(mod k^h), where the heart is semisimple and all
one-simple heart section functors have homological dimension zero,
the analogous tilt at one coordinate can be iterated strictly
forever: the marked simple is shifted to L[n]. This elementary
comparison does not satisfy the stable-module hypotheses of PIC.
It only shows that finite global dimension and finite dimensions
of the heart-level section functors do not, on their own, bound
the number of simple tilts.

In that derived comparison the limiting factor is admissible.
Transferring such a conclusion to stable mod A would require
ambient adjoints or an approximation argument controlling modules
with unbounded t-cohomology. The earlier [exact-functor theorem](2026-10-21-005957-bounded-targets-and-heart-realizations.md)
rules out a nonzero exact functor from stable mod A to a category
with a bounded t-structure, so a bounded heart-level localization
cannot simply be promoted to an ambient bounded localization.

Accordingly, neither finite global dimension of H nor finite
derived section dimensions of its one-simple quotient have been
shown to produce a finite deletion. The concrete missing input is
control of the ambient cohomology tails and the approximation
properties at the infinite tilt limit.

## Canonical implications

The good exchange is a one-simple HRS tilt in the finite-dimensional
self-injective case. It preserves exact K_0, as does the infinite union;
the finite-step K_0 assertion has full Artin scope whenever the exchange
is monomorphic. The union's smaller core does not satisfy the hypotheses
of the exact-rank theorem. Neither stable Hom nor finite global dimension
of the heart supplies the missing finite approximation at the limit.
These results refine the mutation mechanism and its boundary, without
settling either resolving PIC or the original AR-only counting question.

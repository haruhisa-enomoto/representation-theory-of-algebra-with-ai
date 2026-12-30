# Finite-kernel localizations and bounded-target vanishing

Date: 2026-10-21T06:32:19+09:00
Agent: /root/nakayama_extension and /root/ar_boundary; integrated by /root
Status: proved/agent; constructing work, not independently audited or
owner-checked.
Scope: arbitrary Artin algebras, finite left modules throughout.
Provenance: the termwise-adjoint localization construction and the proposed
finite kernel were supplied by /root. The proof and K_0 boundary below were
developed by /root/nakayama_extension.

## Setup and statement

Let A be an Artin algebra and let M be a finite A-module containing A as a
direct summand. Put

    Γ=End_A(M)^op,       ε=M⊗_Γ−,       H=Hom_A(M,−).

The exact functor ε:mod Γ→mod A has additive right adjoint H, with counit
εH≅Id. Concretely, ε is the corner evaluation e_A(−), where e_A projects
onto the A-summand of M. Let L_1,...,L_t be representatives of the simple
Γ-modules annihilated by ε and write L=⊕L_j; L=0 is allowed. Put

    N=ker(ε:D^b(mod Γ)→D^b(mod A)).

Then

    N=thick(L),
    D^b(mod Γ)/N ≃ D^b(mod A).                            (1)

More generally, for any finite A-module G, put

    Y_G=thick_(D^b(mod A))(G),
    W_G=L⊕H(G),
    K_G=thick_(D^b(mod Γ))(W_G).

Evaluation induces an equivalence

    D^b(mod Γ)/K_G ≃ D^b(mod A)/Y_G,                       (2)

and K_G is exactly the kernel of the composite on the right. These are
equivalences of the actual Verdier quotients, before idempotent completion.
Neither (1) nor (2) requires Γ to have finite global dimension.

Apply this to a complete hereditary cotorsion pair (C,V) in mod A with core
add T. Use finite extension-and-summand generators G_C,G_V and the established
fully faithful subcategories

    D=D^b(mod A),       X=D^b(C),       Y=D^b(V),
    S=K^b(add T).

The input from claim 36 gives X/S≃D/Y and Y/S≃D/X. Moreover,

    X=thick_D(G_C),       Y=thick_D(G_V).

Consequently the previously constructed functor

    F=π_C q ε:D^b(mod Γ)→X/S

is a Verdier localization with kernel

    ker F=thick(L⊕H(G_V)).                                (3)

The projection onto the other component is a Verdier localization with
kernel thick(L⊕H(G_C)). If M contains T and Γ has finite global dimension
g, as in the finite-ambient-action construction, each displayed kernel has
a generator represented by a bounded finite projective Γ-complex supported
in degrees [−g,0].

## The first localization

Apply ε and H termwise to bounded complexes. An additive functor preserves
chain homotopies, shifts, and mapping cones, so both termwise operations
give triangulated functors on bounded homotopy categories. Only ε is being
asserted to preserve acyclic complexes.

Exactness of ε implies

    H^a(εZ)=εH^a(Z)

for each bounded Γ-complex Z. Therefore N consists of the objects whose
cohomology modules are annihilated by ε. A finite Γ-module annihilated by ε
has a composition series with factors among the L_j: exactness ensures that
all its composition factors are killed, and the converse follows from the
same exactness. Finite cohomological truncations and these composition
series show N⊆thick(L). The opposite inclusion follows because ker ε is
thick. Hence N=thick(L).

Now consider the composite

    K^b(mod A) --H--> K^b(mod Γ) → D^b(mod Γ) → D^b(mod Γ)/N.

If Z is an acyclic bounded A-complex, then εH(Z)≅Z termwise, so H(Z) has
image in N. Thus this composite kills acyclic complexes and descends to an
exact functor

    H̄:D^b(mod A)→D^b(mod Γ)/N.                           (4)

Similarly ε induces ε̄ in the opposite direction. The counit gives
ε̄H̄≅Id. For the other composite, use the adjunction unit

    η_Z:Z→HεZ

on bounded Γ-complexes. Applying ε to η_Z gives an isomorphism of complexes,
by the triangular identity and the counit εH≅Id. Thus cone(η_Z) belongs
to N. The unit becomes a natural isomorphism in the quotient, giving
Id≅H̄ε̄. The constructions respect homotopies, and their transformations
descend through the two localizations. This proves (1).

In particular no bounded derived functor RH or LH is being used. The
termwise functor H need not descend to D^b(mod Γ) itself; it descends only
after the indicated kernel has been killed.

## The second localization and direct summands

Let R=thick(L⊕H(G)). Since N⊆R, the quotient D^b(mod Γ)→D^b(mod Γ)/R
factors through D^b(mod Γ)/N. Compose that factor with H̄ in (4) to obtain

    J:D^b(mod A)→D^b(mod Γ)/R.

Its value on G is the image of H(G), hence is zero. The kernel of an exact
functor is thick, so J kills all of Y_G=thick(G), including its direct
summands. It therefore descends to

    J_G:D^b(mod A)/Y_G→D^b(mod Γ)/R.                      (5)

On the other side, the composite D^b(mod Γ)→D^b(mod A)→D^b(mod A)/Y_G
kills L and H(G), since εL=0 and εH(G)=G. It kills their thick closure R
and induces an exact functor opposite to (5). The same unit and counit as
in the first localization give inverse natural isomorphisms. This proves
(2).

This also proves the exact kernel assertion without a summand-lifting
assumption. If εZ∈Y_G, then the image of Z is zero in D^b(mod Γ)/R by
the equivalence just constructed. Since R is thick, the kernel of its
Verdier quotient is exactly R, and Z∈R. Conversely R is visibly killed.
No argument that every idempotent in an intermediate quotient lifts to
an idempotent on a chosen Γ-complex is needed.

## The complete-pair application

Finite extension-and-summand generation means that each V-object is a
summand of a finite extension of summands of finite sums of G_V. Hence each
V-object belongs to thick_D(G_V). Every bounded V-complex is built from its
terms by finitely many triangles, so Y⊆thick_D(G_V). The reverse inclusion
holds because Y is thick and contains G_V. Thus Y=thick_D(G_V); the same
proof gives X=thick_D(G_C).

Use the established equivalence D/Y≃X/S under which the quotient D→D/Y is
the projection π_Cq. Formula (2) with G=G_V gives (3), with the functor
identified with the existing F. Interchanging C and V gives the other
projection and its stated kernel. These steps use claim 36 as an input;
they are not independent rechecks of its derived inclusions or quotient
decomposition.

Now choose M containing A⊕T with g=gl.dim Γ<∞, as supplied by the existing
Iyama enlargement input. The finite module W_(G_V)=L⊕H(G_V) has a finite
projective resolution P_V of length at most g. In D^b(mod Γ) it is
isomorphic to P_V. Therefore the explicit form of the localization is

    K^b(proj Γ)/thick(P_V) ≃ X/S.                        (6)

Likewise a projective resolution P_C of L⊕H(G_C) gives
K^b(proj Γ)/thick(P_C)≃Y/S. This is a bounded finite-complex description of
both kernels over one finite algebra. It does not turn their Γ-projective
terms, which correspond to summands of M, into objects of C or V.

The comparison maps used here have cones in N, and the second localization
also kills H(G_V) or H(G_C). There is no claim that their cones are bounded
complexes in add T. Thus the argument does not impose the previously
excluded ambient-comparison condition that forces finite C-resolution
dimension.

## Exact K_0 consequence and its limit

Write n=s(Γ), p=s(A), and let

    Λ_V=im(K_0(V)→G_0(A)),       ρ_V=rank Λ_V.

The usual K_0 sequence of an uncompleted Verdier quotient is right exact.
Apply it to the two equivalent localizations above. Since
K_0(D^b(mod Γ))=G_0(Γ) and K_0(D^b(mod A))=G_0(A), it gives

    K_0(X/S) ≅ G_0(A)/Λ_V,                              (7)

and, writing ε_*:G_0(Γ)→G_0(A),

    im(K_0(ker F)→G_0(Γ)) = ε_*^(-1)(Λ_V).               (8)

The first localization shows that ε_* is surjective and its kernel is the
image of K_0(N). This kernel is generated by the classes of the Γ-simples
killed by ε. Hence it is a free group of rank n−p. From (8) one obtains

    rank im(K_0(ker F)→G_0(Γ)) = n−p+ρ_V,
    rank K_0(X/S) = p−ρ_V.                               (9)

The analogous formulas use Λ_C for the other projection. These determine
the relevant images once the ambient composition-factor span of V or C is
known. They do not compute that span from the displayed finite kernel
generator, and supply no new relation between |T| and p.

Specifically, it would be incorrect to replace the left-hand side of (8)
by the subgroup generated merely by the Euler vector of P_V. Thick closure
includes direct summands. Even the single generator Γ has thick closure
K^b(proj Γ), whose K_0 image has rank n rather than the rank-one span of
[Γ]. Decomposing the chosen generator addresses these initial summands,
but the theorem gives no bound on the new summands that can occur after
forming cones. Its precise statement is a finite generation result for a
triangulated kernel, not a finite presentation of its image lattice by the
initial Euler vectors.

No idempotent completion of the target is used in (7)–(9). Replacing that
target by a completed dg perfect category would require tracking any added
summands separately; the proof does not silently identify their K_0 groups.

## Inputs

The complete-pair inputs are claim 36 and its notes

    threads/resolving-pic/notes/2026-10-21-054033-derived-core-quotient-and-singularity-localizations.md
    threads/resolving-pic/notes/2026-10-21-060823-finite-ambient-action-in-core-quotient.md.

The proof above is elementary at the level of homotopy categories, Verdier
quotients, finite composition series, and adjunctions. It requires no new
literature assertion or computational experiment. No data outputs were produced.

## Bounded-target vanishing

The remainder was constructed by `/root/ar_boundary`, developing the
generalization proposed by `/root`. The preceding localization proof is
an input; neither part has been independently audited or owner-checked.

## The abstract vanishing statement

Let E be an exact category with a finite extension-and-summand generator
G. Precisely, every E-object is a direct summand of an object obtained by
finitely many conflations from objects of add G. There is no required
uniform bound on the number of conflations.

Suppose E has enough injectives, all belonging to add I. Let B be a
triangulated category with a t-structure. Consider an exact triangle
functor

    F:D^b(E) -> B

such that F(I)=0 and, for some integers a<=b,

    F(G) in B^{>=a} intersect B^{<=b}.                    (1)

Then F is zero.

Here (1) means membership in an actual truncation interval, not merely
vanishing of cohomology objects outside a finite range. The t-structure
on B need not itself be bounded or nondegenerate if (1) is assumed.

**Proof.** A truncation interval is closed under finite sums, direct
summands, and extensions. Exactness of F and the hypothesis on G imply

    F(E_0) in B^{>=a} intersect B^{<=b}                  (2)

for every object E_0 of E. Choose successive injective coresolutions

    E_n -> I_n -> E_(n+1),       I_n in add I,

where each row is a conflation and E_n remains in E. The resulting
triangles, together with F(I_n)=0, give

    F(E_n) isomorphic to F(E_0)[n]                       (3)

for every n>=0. The left side belongs to the fixed interval (2). With
the usual cohomological shift convention, (3) consequently implies

    F(E_0) in B^{>=a+n} intersect B^{<=b+n}.

Take n>b-a and combine this with F(E_0) in B^{<=b}. The object F(E_0)
belongs to B^{>=b+1} intersect B^{<=b}, which is zero by t-structure
orthogonality. Thus F kills all stalk objects of E. Every bounded
complex is built from its shifted terms by finitely many triangles,
so F kills all of D^b(E). This proves the assertion.

The argument is dual if E has enough projectives add P and F(P)=0.
Successive projective resolutions give F(E_n)=F(E_0)[-n]. The fixed
interval then forces F(E_0) into B^{<=b-n}; for n>b-a this has zero
intersection with B^{>=a}. QED.

In particular, every exact triangle functor

    D^b(E)/K^b(add I) -> B                               (4)

is zero when B has a bounded t-structure. The same holds for the
projective quotient D^b(E)/K^b(add P). Indeed compose (4) with the
quotient functor and use boundedness to choose the interval for G.
The proof only uses that this composite kills I; it requires no
adjoint to the quotient and no t-structure on the source quotient.

This extends the earlier self-injective stable-category statement in
[the supporting note](2026-10-21-005957-bounded-targets-and-heart-realizations.md).
Hom-finiteness, a Serre functor, AR conflations, and finite ordinary
resolution dimension are not needed for this argument.

## Application to a complete hereditary pair

Let (C,V) be a complete hereditary cotorsion pair in finite left modules
over an Artin algebra A, with core C intersect V=add T. Retain the
established notation

    D=D^b(mod A),       X=D^b(C),       Y=D^b(V),
    S=K^b(add T).

We use the following existing inputs, without independently rechecking
them here:

* C and V have finite extension-and-summand generators G_C and G_V.
  The uniform Loewy-filtration note supplies the stronger finite-module
  statements C=add Filt_ell(add G_C) and V=add Filt_ell(add G_V).
* C has enough exact injectives add T, and V has enough exact
  projectives add T.
* Claim 36 gives fully faithful embeddings X/S and Y/S into D/S and
  a decomposition triangle from the first component to the second for
  every object of D/S. It also gives X intersect Y=S and equivalences
  D/Y equivalent to X/S and D/X equivalent to Y/S.

The first two inputs and the abstract theorem imply that every exact
triangle functor from either X/S or Y/S to a triangulated category
with a bounded t-structure is zero. Now let

    H:D/S -> B

be an exact triangle functor to such a category B. Its restrictions to
both fully faithful components vanish. Applying H to each decomposition
triangle shows that H vanishes on every object. Therefore

    every exact triangle functor from D/S, X/S, or Y/S
    to a bounded-t-structure target is zero.             (5)

More generally, the same proof works with an arbitrary target
t-structure if the images of both qG_C and qG_V lie in finite
truncation intervals. For an individual component only its own
generator needs this property.

All the statements use the actual Verdier quotients in claim 36, before
idempotent completion. They do not assert that these quotients possess
any t-structure. As a consequence of (5), any of them which does admit
a bounded t-structure must be the zero category: apply (5) to its
identity functor.

## Consequences for finite-algebra localizations

Suppose a Verdier localization has one of these components as target,

    L_C:D^b(mod Gamma) -> X/S,
    L_V:D^b(mod Gamma) -> Y/S,                            (6)

where Gamma is an Artin algebra. These are the localizations constructed in the first part of this note.
Their construction is an input to this part, not re-audited here.

The standard t-structure on D^b(mod Gamma) is bounded. Therefore every
exact triangle functor from either target in (6) back to D^b(mod Gamma)
is zero. In particular:

* An exact section of L_C forces X/S=0. By claim 36 this means X=S
  and Y=D, the finite V-coresolution case.
* An exact section of L_V forces Y/S=0. By claim 36 this means Y=S
  and X=D, the finite C-resolution case.

Either case implies PIC by the established finite-resolution counting
result. Equivalently one may use the established rank formula
rank K_0(C)=rank K_0(V)=(s(A)+|T|)/2: if X=S, then
rank K_0(C)=|T|; if Y=S, then rank K_0(V)=|T|. Each equality forces
|T|=s(A).

Either a left or a right adjoint to one of the Verdier localizations in
(6) is such a section, so it has the same consequence. Here the usual
adjoint is exact: its compatibility with the suspension and triangles
follows from adjunction to an exact triangle functor. A right adjoint
to a Verdier quotient is fully faithful, with counit L R isomorphic
to the identity; dually a left adjoint is fully faithful, with unit
the identity isomorphic to L J. One way to see the right-adjoint
claim is that adjunction places RZ in the right orthogonal of the
kernel. Roofs ending in a right-orthogonal object compute the same
Hom groups before and after quotienting, and the quotient's essential
surjectivity identifies its counit as an isomorphism. The dual argument
uses the left orthogonal.

No finite global dimension hypothesis on Gamma is needed for this
obstruction. Its bounded derived module category already has the
required bounded t-structure.

The same observation applies to q:D -> D/S itself: an exact section,
or either adjoint, forces D/S=0, since its values lie in the bounded
derived category D. This is stronger than merely forcing one of its
two components to vanish, but it is still a conditional conclusion.

## Scope and inputs

The decisive condition is finite extension-and-summand generation
without shifts, together with enough killed injectives or projectives.
The quotient creates arbitrarily long shifts of every E-object through
its successive coresolutions or resolutions; finite extension
generation keeps all their functor images in one fixed truncation
interval. These two facts force the image to vanish.

This does not supply a section or an adjoint in (6), prove that a
component is zero, or compare the boundary counts without the stated
additional hypothesis. It gives a precise obstruction to proposed
bounded-target sections.

Input notes:

* [the supporting note](2026-10-21-054033-derived-core-quotient-and-singularity-localizations.md).
* [the supporting note](2026-10-21-055121-uniform-loewy-filtrations-for-large-pairs.md).
* The first part of this note.

No computation or data output was used.

## Canonical implications

Claim 36 gains explicit finite generators for the kernels of both ambient
localizations, and the full-Artin vanishing theorem for functors from the
core quotients to bounded-t-structure targets. A section or either adjoint
of a component localization forces that component to vanish and implies
PIC; either adjoint to the full core quotient forces the entire quotient
to vanish. Existence of these adjoints is not established.

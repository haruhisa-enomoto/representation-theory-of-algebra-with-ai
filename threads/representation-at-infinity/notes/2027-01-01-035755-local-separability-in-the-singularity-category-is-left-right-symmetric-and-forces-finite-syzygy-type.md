# Local separability in the singularity category is left-right symmetric and forces finite syzygy type

Date: 2027-01-01T03:57:55+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Let A be a finite-dimensional algebra over k. Write T_A for
the ordinary singularity category on finite right modules.
Say an endomorphism ring is **locally separable** here if
each finite subset lies in a unital finite-dimensional
separable k-subalgebra. Allow the zero ring. All the endomorphism
rings in question have at most countable k-dimension by §2 of
the [comparison from endomorphisms](2027-01-01-035235-a-comparison-from-the-endomorphisms-of-the-sum-of-the-simples-in-the-ordinary-singularity-category.md),
so this is equivalent to the increasing union condition there.
Write underline for the category modulo projectives.

**Theorem.** The following are equivalent.

1. Every endomorphism ring in T_A is locally separable.
2. Every endomorphism ring in T_{Aᵒᵖ} is locally separable.
3. There are a finite right A-module G and integers b,c≥0 such
   that all b-th syzygies of finite right modules belong to
   add G, and the image of

       Ω^c : End_under(G) → End_under(Ω^c G)                           (1)

   lies in a unital finite-dimensional separable subalgebra
   of the target.
4. The left version of 3.

In particular **both** sides have finite syzygy type in high
degrees. There is a uniform bound for all finite projective
dimensions of finite modules. As explained in §5 this holds
also for arbitrary modules, and the bound on finiteness passes
to every algebra B which receives an ordinary k-linear triangle
functor T_A→T_B with thickly generating image, on the left
over B.

To see that condition 1 implies the hypotheses of the comparison,
every map in T_A has a generalized inverse by working in the
endomorphism algebra of the sum and taking corners. Hence
q_A J∈add q_A(A/J) for J=rad A by the last paragraph of §8
of the comparison. Conversely §8 there proves that those two
hypotheses imply condition 1.

## 2. A finite list of cokernels on the opposite side

If T_A=0, all simples have finite projective dimension, so
global dimension is finite on both sides by testing Tor with
the semisimple quotient. The claims are immediate in this case.
Assume 1 and T_A≠0. Apply the comparison to the identity of T_A. With
its notation the construction in §§4–7 uses one fixed arrow

    d^{−1}:P^{−1}→P⁰

between summands of copies of A⊗U in the additive idempotent
completion, U=q_A(A/J). The A-module W obtained in §7 belongs
to add K for a single finite left module K independent of
the finite left module X. Here and below syzygies are minimal.

Indeed the summands, their projective actions and the arrow
are given by finite matrices over R=End(U), with coefficients
in A for the projective maps. Choose a single finite separable
subalgebra C of R containing the entries. Thus these data
come from an arrow of finite projective A-C-bimodules

    u:D→E,

meaning summands of sums of A⊗C. The evaluation by the arrays
of §7 of the comparison is, for all sufficiently high n, exactly
u⊗_C H_n(U), after imposing also the finite multiplication
table of C. The cutoff is uniform in X. In particular the
cokernel, including after any change of basis on the source,
is a sum of modules

    coker u ⊗_C V

for V simple left C-modules, since H_n(U) is semisimple over
C. This gives the asserted finite list.

Equality of the top dimensions of all syzygies, as in the
comparison theorem, does not by itself identify W with a
syzygy of X. We will compare the modules after further
syzygies using naturality on a finite test category.

For each fixed finite right module G we have, for sufficiently
large n independent of X,

    Tor₁^A(G,W) ≅ Tor_{n+1}^A(G,X)                                    (2)

as modules for End_A(G), with W the cokernel at degree n.
Indeed compute Tor₁ on the left from the pair (4) in §4
of the comparison, evaluated in the arrays at n. Before
evaluation, tensor those three terms with G over A. Under
Hom(U,−) this gives the three terms of G⊗_A Q used for H^{−1}.
Their middle homology as right R-module is Hom(U,(q_A G)[−1])
by (2) of the comparison. Moreover all the images, kernels
and the homology are summands since the finite projectives
and the arrows descend to a finite semisimple stage. As
(q_A G)[−1] belongs to add U by §1 and composition series,
the identification with that object, and the action of
End_A(G) on homology, are given by finite diagrams of
summands, arrows and equations. Use bases for the action
and the decompositions of the terms by kernels and images.
These diagrams persist on a common tail of the arrays.
Tensoring with G here can be read on the explicit summands
of copies of A⊗U, replacing A by G, so it commutes with
the evaluation. The result is (2) since the evaluation of
(q_A G)[−1] is the indicated ordinary Tor on a tail.

## 3. High right syzygies

We recall two elementary descriptions. First, for finite
right modules X,Y the maps

    colim_j Hom_under(Ω^j X, Ω^j Y) → Hom_{T_A}(q_A X,q_A Y)           (3)

are isomorphisms, compatible with composition. Indeed the
denominators Y→Ω^j Y[j] compute the right-fraction colimit
by the same perfect-cone argument used in §2 of the comparison.
For injectivity, a map to Ω^j Y[j] becoming zero can be
killed by a further denominator, through which a sufficiently
late transition factors. The maps at stage j are Ext^j(X,Ω^j Y),
computed by maps from Ω^j X modulo maps extending over the
preceding projective. Passing to stable maps is a surjection,
and maps factoring through projectives die at the next Ext
stage by the connecting homomorphism. The transition is the
usual syzygy lift on stable maps, by pulling back the next
projective cover sequence. Equivalently the map from each
stable stage to T_A uses the identifications q_A X≅q_A Ω^j X[j]
and similarly for Y, showing composition compatibility.

Second, for a stable map f:D→E write K(f) for the stable
kernel of the surjection (f,p):D⊕P_E→E using a projective
cover p. This stable object is invariant under isomorphisms
of stable arrows, and additive on sums of arrows. Indeed
altering f by a map through a projective can be absorbed
by a change of the P_E coordinate. Adding projective summands
to D,E with zero arrow components does not affect the stable
kernel. Delete projective summands first, after which stable
isomorphisms lift to actual isomorphisms. This last fact
follows since endomorphisms factoring through projectives
are radical on a module without projective summands, by
Krull–Schmidt.

One has Ω K(f)≅K(Ω f) stably. To see this, for any surjection
g:L→E, take projectives mapping onto ker g and onto E. Their
sum surjects onto L by lifting the latter map. This induces
an exact sequence of the respective kernels, hence a
surjection representing Ω g with kernel stably Ω ker g.
For a surjection the kernel after adjoining the covering
projective is just the old kernel plus that projective, by
lifting the cover through the surjection. Apply this with
g=(f,p). Also, if

    0 → Y → M → X → 0

has class represented by f:Ω X→Y, then Ω M≅K(f) stably.
Indeed a projective covering X and a projective covering
Y together surject onto M and their kernel has the indicated
description, up to sign.

Now fix finite X,Y and consider all extensions of arbitrary
finite sums of X by arbitrary finite sums of Y. Their stable
maps are matrices over the space of stable arrows Ω X→Y.
Under 1, in End_{T_A}(q_A(Ω X⊕Y)) choose one finite separable
subalgebra C containing the two projections and the images
of a basis of this space. By (3) there is a fixed r such that
the inclusion of C lifts to a unital algebra map

    C → End_under(Ω^r(Ω X⊕Y))

carrying the projections to the indicated projections and
the chosen basis images to their r-th syzygies. This uses
only a finite multiplication table, equations and chosen
representatives at a common stage.

Over C all the arrow matrices between sums of the two
projectives given by the projections decompose as sums of
a fixed finite list of arrows. These are identities on
simples and zero arrows to or from a simple, by semisimplicity.
The algebra map sends this decomposition to the stable
module category, where idempotents split by Krull–Schmidt
and idempotent lifting modulo the radical. Thus Ω^r f for
our variable extension arrows is a sum of a fixed finite
list up to stable isomorphism. By the description via K,
their middle terms have (r+1)-st syzygies in the additive
closure of a fixed finite module, including A to account
for projectives.

Induct now on Loewy length, starting with the finitely many
simples. Present a module as an extension of its top by its
radical and take a common number of syzygies such that those
of the ends belong to the additive closure of a fixed finite
module, using the induction hypothesis. By horseshoe the
corresponding syzygy of the middle term is stably an extension
of those ends. The preceding argument applies also to ends
which are summands of sums, by adding split sequences. This
proves finite syzygy type on the right.

Choose G and b as in the first assertion of 3. Again by (3)
and the finite multiplication table argument, applied now
to End_under(G) mapping to End_{T_A}(q_A G), the second
assertion (1) holds for some c. This proves 1⇒3.
Conversely every object of T_A is a shift of a module,
and every finite set of endomorphisms can by (3) be represented
on one sufficiently late syzygy belonging to add G. Express
it as a summand of G^a. Apply c further syzygies and take
the corner of the matrix algebra over the separable algebra
in (1), using the idempotent which also comes from the
matrix algebra over End_under(G). The image of that corner
in T_A is separable since a quotient of a finite separable
algebra is separable. Thus 3⇒1.


## 4. The opposite side and its endomorphism rings

First apply (2) to the right module G from 3. Naturality
on add G follows by matrices and summands. By dimension
shifting in the first argument, for every finite right M
we have

    Tor_{b+1}^A(M,W) ≅ Tor_{b+n+1}^A(M,X)

naturally in M since Ω^b M belongs to add G. Therefore
Ω^b W≅Ω^{b+n} X stably by dimension shifting in the second
argument. Indeed for a finite left module Z use its transpose
Tr Z, the cokernel of P₀^*→P₁^* from a finite projective
presentation P₁→P₀→Z, where (−)^*=Hom_A(−,A). For every
finite left module L we have naturally

    Tor₁^A(Tr Z,L) ≅ Hom_under(Z,L).                                  (4)

The kernel after tensoring P₀^*→P₁^* with L gives Hom(Z,L),
and the image from a preceding projective in a resolution
of Tr Z is the image of Z^*⊗L, exactly the maps through
projectives. Maps of presentations give naturality under
maps of Z. Now apply Yoneda. Since W belongs to add K in §2
we get a single finite left module H with all sufficiently
late left syzygies in add H, adding A for projectives.

Finally fix a finite left module X and a finite set of stable
endomorphisms of X. We show that for every sufficiently
large j their j-th syzygies belong to a finite separable
subalgebra of End_under(Ω^j X). The same proof works for
all the endomorphisms of X at once by using a basis.

Put T=Tr H and choose a finite separable subalgebra C of
End_{T_A}(q_A T) containing the image of End_A(T). The
space

    L_j=Tor_{j+1}^A(T,X)

is a left C-module for all sufficiently large j by the finite
multiplication table in the arrays for the identity. The
action of C commutes with the chosen endomorphisms of X.
Indeed the roofs for C give maps of tensor homology using
ordinary naturality in the second argument, with denominators
invertible on a common tail. The C-action extends that from
End_A(T). Thus End_C(L_j) is a finite separable algebra
containing the actions of the chosen endomorphisms. By (4)
and dimension shifting,

    L_j ≅ Hom_under(H,Ω^j X).

The C-linear endomorphisms in particular commute with the
right action by End_under(H), since this action is induced
by transposed maps of T. Hence by Yoneda on add H they give
a subalgebra of End_under(Ω^j X), since Ω^j X belongs to
add H. The designated elements go to precisely the j-th
syzygies. Taking X=H gives the left version of (1) and
hence 1⇒4. If q_A T=0 the spaces L_j vanish on a common
tail, and (4) gives that all these syzygies are projective
so the same conclusion holds. This also covers the zero
category cases by taking H=A when appropriate.

Applying 1⇔3 to Aᵒᵖ gives 4⇔2, and symmetry finishes the proof.

## 5. The bound including arbitrary modules

Here is a direct categorical criterion useful also for functors
out of T_A. Under 1 the right syzygies in high degrees belong
to add G as in 3. Let G_i be the sum without repetition of
all indecomposable modules occurring in i-th syzygies of
finite right modules. For i≥b the lists are finite and
decrease, so they stabilize. For any sufficiently large i
we have add G_i=add Ω G_i by additivity of minimal syzygy.
More explicitly every summand at stage i+1 is a summand
of Ω of a module at stage i, and syzygies of summands are
summands of syzygies. Consequently Z=q_A G_i satisfies

    Z∈add Z[−1].

Moreover Z thickly generates T_A since add G_i contains
Ω^i(A/rad A).

Let F:T_A→T_B be ordinary k-linear exact with thickly
generating image. For any left B-module X, possibly infinite,
and a bounded lift of FZ, write V_n(X)=H_n(FZ⊗ᴸ_B X).
On a common high tail V_n(X) is a summand of a fixed finite
sum of V_{n+1}(X) by the displayed inclusion. Indeed the
same roofs and perfect-cone vanishing work for arbitrary
X. Thus if X has finite pd then V_n(X)=0 throughout this
fixed tail by descending induction. Since FZ thickly
generates, the vanishing transfers to Tor_n^B(B/rad B,X)
on a common tail by the finite triangles, shifts and summands
used to build q_B(B/rad B). Projective covers and minimal
resolutions exist also for arbitrary modules here. One
can take sums of indecomposable projectives lifting the
semisimple top and use nilpotence of the radical to see
surjectivity. Therefore pd X is bounded by an integer
independent of X. Taking identity functors on the two
sides gives the assertions for A.

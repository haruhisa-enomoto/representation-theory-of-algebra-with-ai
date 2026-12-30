# An explicit Loewy-length ordinary-resolution generator

Date: 2026-10-21T04:31:27+09:00
Agent: /root/ar_boundary (construction); /root (integration).
Status: proved/agent; not independently audited or owner-checked.

## The theorem

Let A be an Artin algebra, J=rad A, and let ℓ≥1 satisfy J^ℓ=0.
Let (C,V) be the finite complete hereditary cotorsion pair associated
with a contravariantly finite resolving category C, with core add T.
For each s=1,...,ℓ, choose a minimal special right C-approximation

    0 → V_s → G_s → A/J^s → 0.

Then the explicit finite module

    E=T⊕G_1⊕...⊕G_ℓ

belongs to C, contains the ambient projectives and the relative
injectives up to add, and has the following property:

    Every X in C has an ordinary add E-resolution of length ≤ℓ−1.

One can choose G_ℓ=A because A/J^ℓ=A belongs to C. The bound is
ℓ−1 when ℓ is the actual Loewy length; any nilpotence bound gives
the corresponding valid, possibly larger, bound.

There is a more precise ordering. If J^rX=0 with 1≤r≤ℓ, X has a
resolution

    0 → F_(r−1) → ... → F_1 → F_0 → X → 0,

with

    F_i in add(G_(r−i)⊕T)       for 0≤i≤r−2,
    F_(r−1) in add G_1.

For r=1 this means X itself belongs to add G_1. Starting with r=ℓ,
the first term F_0 can moreover be chosen ambient projective.

## The ambient Loewy construction

Put B_s=A/J^s and M=⊕_(s=1)^ℓ B_s. If a module Y is annihilated
by J^s, choose its minimal projective cover over B_s:

    0 → K → Q → Y → 0,       Q in add B_s.

Its kernel lies in rad_(B_s) Q=JQ. Therefore

    J^(s−1)K ⊆ J^sQ=0.

Thus this step lowers the bound on the kernel's Loewy length by one.
Starting from J^rX=0, write K_0=X and repeat over B_r,B_(r−1),...
to obtain

    0 → K_(i+1) → Q_i → K_i → 0,
    Q_i in add B_(r−i),       0≤i≤r−2.

The final K_(r−1) is semisimple, so belongs to add B_1. Splicing
gives an ordinary add M-resolution of length r−1. Zero kernels
simply allow earlier termination or padding by zero terms.

This is the classical weak-resolution bound recorded explicitly in
Ringel's survey below. Its proof works over all Artin algebras and
requires no field, splitness, or representation-finiteness assumption.

## Transport to C, retaining the level order

Suppose X belongs to C. For each K_i choose its minimal special
right C-approximation C_(K_i)→K_i, taking the identity for K_0=X.
Apply the established horseshoe to every short exact sequence above.
It gives a C-conflation

    0 → C_(K_(i+1)) → F_i → C_(K_i) → 0,

where

    F_i ≅ C_(Q_i)⊕T_i,       T_i in add T.

Minimal right approximations respect direct sums and direct summands.
Since Q_i belongs to add B_(r−i), its approximation belongs to
add G_(r−i). Likewise C_(K_(r−1)) belongs to add G_1 because
K_(r−1) is semisimple. Splicing these conflations proves the theorem
and its ordered-term refinement.

For r=1, this same fact says C_X belongs to add G_1. Since X lies
in C, its minimal approximation is its identity, so X belongs to
add G_1 as claimed.

For the ambient-projective first term, start with r=ℓ. The first
cover Q_0→X is then an ambient projective cover, and its kernel
Omega X already belongs to C. Choose the identity approximations
of X, Omega X, and Q_0. The first conflation can therefore be kept
unchanged, with F_0=Q_0 and no T correction. Apply the transport
only to the subsequent sequences.

In particular, for ℓ≥2 every Omega X with X in C has an ordinary
resolution of length at most ℓ−2 with terms among

    add(T⊕G_1⊕...⊕G_(ℓ−1)).

This is a statement about ordinary resolutions, not proper
approximations or finite projective dimensions over an endomorphism
algebra.

## Additional structure of this explicit generator

The quotients indexing the G_s give actual relations between them.
For 2≤s≤ℓ use

    0 → J^(s−1)/J^s → A/J^s → A/J^(s−1) → 0.

The radical layer L_s=J^(s−1)/J^s is semisimple, so its minimal
special approximation C_(L_s) lies in add G_1. The same horseshoe
gives a C-conflation

    0 → C_(L_s) → G_s⊕T_s → G_(s−1) → 0,
    C_(L_s) in add G_1,       T_s in add T.             (1)

Thus the successive quotient levels are linked by conflations with
left term in the fixed first level and explicit core summands in the
middle. These are actual exact-category relations, not merely formal
Euler identities.

The construction is also invariant under automorphisms stabilizing C.
Let g be an algebra automorphism and use twisting notation gX. Since
g preserves J and its powers,

    g(A/J^s) ≅ A/J^s.

If gC=C, twisting a minimal right C-approximation is again a minimal
right C-approximation. Their uniqueness gives gG_s≅G_s for every s.
The same exact autoequivalence preserves the relative injective class,
so a basic choice of T satisfies gT≅T. Hence

    gE ≅ E.

For a finite-dimensional self-injective algebra, pass if necessary to
its basic Frobenius Morita representative. Its Nakayama functor is a
twist by a Nakayama automorphism or its inverse. The established finite
orbit theorem supplies m>0 with nu^m C=C, and the construction above
then supplies a resolution generator satisfying nu^m E≅E. This last
statement uses the field scope of that finite-orbit theorem; the Loewy
resolution theorem itself has full Artin scope.

Neither of these properties supplies a new count comparison by itself.
In particular, (1) does not eliminate the core correction summands.

## The quotient index does not bound the source's Loewy length

One must not identify G_s with a module annihilated by J^s. Only its
approximation target A/J^s has that property; its V-kernel can restore
the full ambient Loewy length.

There is a basic example already for C=proj A. Its minimal special
approximations are the ordinary projective covers

    A → A/J^s,

so G_s≅A for every s≥1. If ℓ>1, G_1 is not annihilated by J.
All the formally different levels can therefore coincide. It follows
that the level order of the transported resolution is not an actual
strict radical filtration of its terms and cannot be used as such in
a nilpotence or triangular-rank argument.

No assertion that the displayed resolutions remain exact after
Hom_A(E,−) is made. The properness problem remains a separate question.

## Checked source and provenance

Claus Michael Ringel, *The representation dimension of artin algebras*,
survey, preliminary version dated March 4, 2008:

    https://www.math.uni-bielefeld.de/~sek/2008/survey.html

The author's HTML defines weak M-resolutions in the section
“The weak resolution dimension of an artin algebra”. Under
“Comparison”, the bullet “wresol.dim ≤ −1 + LL” gives exactly the
construction with M=⊕ A/J^s and the one-step Loewy decrease used above.
The statement explicitly concerns Artin algebras. Only this definition
and elementary bound are being used from the survey.

The catalog lookup for Ringel and representation dimension returned no
matching local item before the author's page was opened. The fetched
HTML original is preserved at

    references/inbox/ringel-representation-dimension-survey-2008.html

with SHA256

    65bc1ab1da801344663da31cb9dcc896e87120b4b284848fc3a664b52d054dd9.

Its local HTML lines 318–321 contain the weak-resolution definition;
lines 343–349 contain the bound and construction; line 9 states the
version date. The browser rendering independently gives the same
content under those section and bullet labels. No PDF derivative was
needed.

The ambient weak bound is classical and source-matched. The transport
uses the constructing argument of /root/nakayama_extension preserved in
`2026-10-21-041308-uniform-ordinary-resolutions-and-properness-obstruction.md`.
The explicit generator, ordered refinements, automorphism observation
and source check here were assembled by /root/ar_boundary. No novelty
claim, independent audit, or owner check is asserted.

## Canonical implications

This sharpens claim 32 to the explicit ordinary-resolution bound ℓ−1,
with a generator built from minimal approximations of radical quotients.
The ambient bound is classical; the transport and ordered refinements
are the constructing-agent argument above. Properness remains separate.

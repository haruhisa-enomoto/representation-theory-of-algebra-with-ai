# Fixed radicals and the entire extension obstruction from ordinary subspaces

Date: 2026-12-29T20:10:12+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use the [maximal negative row model](2026-12-29-184821-a-minimum-model-maximal-at-its-only-negative-row.md) A with negative
vertex e, J=rad A, and write P_j=Ae_j. Let

    D_e=P_e,       D_i=JP_i            for i≠e.

Use positive indices i≠e and arbitrary indices j. For g integral
near the separating ray let M_g be its presilting cokernel. Put

    m(g)=−g_e,     R_g=JM_g,          V_i(g)=Ext¹_A(S_i,R_g),
    U_i(g)=e_i(M_g/JM_g).

We choose a common open cone in the assertions below. In
particular the presentation is a projective resolution and has
the form

    P_e^{m(g)} → ⨁_i P_i^{g_i}.

By [the embedding into coinduction](2026-12-29-201012-positive-projective-quotients-for-a-maximal-negative-row.md), every
M_g has socle supported at e.

## A fixed category of radicals

There is a fixed module R=⊕ R_s with pairwise nonisomorphic
indecomposable summands and integral linear forms a_s, all positive
throughout the cone, such that

    R_g ≅ ⨁ R_s^{a_s(g)}.

Indeed choose an algebra A′ strictly between A and the full
endomorphisms of the negative row, allowing that full algebra
as the upper endpoint, with JA′⊆J. We need just one such
enlargement. The [rank-one construction](2026-12-29-175143-the-effect-of-one-rank-one-operator-on-the-negative-row.md)
applied to the already maximal row supplies it. In detail use
a two-sided socle line, the module Hom_{eAe}(eA,k) which lies in
t by the same local argument, and a simple submodule of its
quotient by the inverse image of A. The resulting A′=A+kz has
Jz⊆J, zJ=0. By the [extension dichotomy](2026-12-29-173736-which-finite-algebras-receive-the-whole-tail-of-labels.md)
the A′⊗_A M_g belong to a fixed finite additive closure with
linear multiplicities: the strict enlargement in the endomorphism
algebra cannot lie inside the simple target by row maximality.
Here the inputs to the dichotomy apply after the corner by
the minimum model, regular tests and labels there, with the
opposite orientation as in the rank-one construction.
Since J A′=J and M_g injects into A′⊗_A M_g by the one-dimensional
extension sequence there,

    R_g=J(A′⊗_A M_g)

on restriction. This proves the assertion by additivity.
In particular one has exact sequences

    0 → D_e^{m(g)} → ⨁_i D_i^{g_i} → R_g → 0.                  (1)

The injection here is the original presentation with codomain
restricted to the radical.

## The subspaces

The boundary of the ordinary top sequence identifies U_i(g)
with a subspace of V_i(g), since there is no S_i in the socle
of M_g. For g,h in the cone put

    Δ(g,h)=⨁_i Homₖ(U_i(g),V_i(h)/U_i(h)).

Then there is a natural exact sequence

    0 → Hom_A(M_g,M_h) → Hom_A(R_g,R_h)
      → Δ(g,h) → Ext¹_A(M_g,M_h) → 0.                          (2)

The middle arrow sends a radical map to pushout of the indicated
top classes followed by projection. In particular the units of
End_A R_g act on the product of Grassmannians of the subspaces
U_i(g)⊂V_i(g) with open orbit at the specified tuple, and
stabilizer algebra End_A M_g. These are ordinary subspaces, with
no quiver relations imposed among them.

To prove (2), a map of M's preserves the radical. Conversely
a map of R's lifts precisely if it sends the specified subspaces
into the corresponding subspaces, by the ordinary top extensions.
The lift is unique, since the difference would factor through
a semisimple module supported away from e. There is always an
injection

    coker[ Hom_A(R_g,R_h)→Δ(g,h) ] ↪ Ext¹_A(M_g,M_h).

Indeed with T_g=M_g/R_g, T_h=M_h/R_h, use successively the
map Ext¹_A(T_g,R_h)→Ext¹_A(T_g,M_h) and pullback along M_g→T_g.
The first kernel is the space of compositions with the boundary
of T_h, so the image is precisely the space Δ(g,h). An element
of that image killed by pullback comes from an A-map R_g→M_h.
The latter need not at first be a map to R_h. However its
composite R_g→T_h pushes out the top extension of M_g to zero
in Ext¹_A(T_g,T_h). Thus this composite extends to M_g→T_h,
whose restriction to R_g is zero. This gives the claimed
injection.

It remains to see that it is onto. The expression

    hom_A(R_g,R_h) − dim Δ(g,h)

is bilinear in g,h by the fixed additive decomposition and the
dimensions of the tops. For g,h in a single full chamber in our
cone, the mixed Ext¹ groups vanish. Thus this expression equals
hom_A(M_g,M_h), namely gᵀ C h for the Cartan matrix C. By
bilinearity this holds throughout the cone, since the integral
points of the intersection with one full chamber already span.
The projective resolution gives
hom_A(M_g,M_h)−ext¹_A(M_g,M_h)=gᵀ C h in general. Comparing
dimensions gives the required surjectivity. The open orbit
follows from tangent surjectivity at g=h.

## Uniformity of (1) against the radicals and all positive tests

Applying Hom_A(−,Y) to (1) gives a short exact sequence for
every Y∈add R and every Y∈t, simultaneously for all g in
the cone.

For the radicals, first take Y=R_h. There are no maps
S_i→Y, so

    hom_A(D_i,Y) = dim e_iY + dim V_i(h).

As [M_h]=[R_h]+Σ_i h_i[S_i], the bilinear identity above gives

    hom_A(R_g,R_h)
       = Σ_i g_i hom_A(D_i,R_h) − m(g) hom_A(D_e,R_h).

This proves the first assertion by passing to summands. For
Y∈t fixed, the identity

    hom_A(R_g,Y)=Σ_i g_i hom_A(D_i,Y)−m(g) hom_A(D_e,Y)

first holds when g is sufficiently near θ depending on Y.
Indeed Ext¹_A(M_g,Y)=0 there by the strict quotient signs, so
maps D_e^{m(g)}→Y extend even across the full original
presentation. The two sides are linear on our common cone.
Hence this identity also holds on the whole common cone,
with no dependence on Y, proving the assertion.

## Double centralizers on the radicals

Put Γ=End_A R. For a finite A-module Z write H(Z)=Hom_A(Z,R)
with its left Γ-action. Then H_j=H(D_j) has projective dimension
at most one and

    Hom_Γ(H_j,R) = D_j,                Ext¹_Γ(H_j,R)=0,

the first isomorphism being evaluation. In particular there are
exact sequences

    0 → D_j → W_j → V_j′ → 0                                    (3)

with W_j,V_j′ in add R, whose images under H are the minimal
projective resolutions of H_j. There is also full faithfulness
in the form Hom_Γ(H_j,H_l)=Hom_A(D_l,D_j) for every j,l.

For the proof apply H to (1), using the preceding uniformity:

    0 → H(R_g) → ⨁_i H_i^{g_i} → H_e^{m(g)} → 0.                (4)

The first term is projective. Hence after applying Ext² against
any fixed left Γ-module the other two terms have equal dimensions.
The independence of the g-coordinates gives vanishing of Ext²
for every H_j.

To prove evaluation is an isomorphism choose g in a full chamber.
Replacing R by R_g throughout does not affect the assertion, by
Morita equivalence. Write M=M_g, Ω=End_A R_g. There is an inclusion

    e_j M ↪ Hom_A(D_j,R_g)

given by restricting maps P_j→M. For j=e it is an isomorphism,
and otherwise its injectivity follows from the socle condition
on M. The Ω-span of its image is the whole target. Indeed for
j≠e the image contains all restrictions from maps P_j→R_g, and
modulo those restrictions the assertion says the Ω-span of
U_j(g)⊂V_j(g) is all of V_j(g). This follows from (2) at h=g,
since g_j>0 and the induced maps to the quotient by U_j(g)
are arbitrary.

A map from Hom_A(D_j,R_g) to R_g commuting with Ω therefore
gives, on this subspace, a map e_j M→M commuting with End_A M.
As in [the balanced row argument](2026-12-29-201012-balanced-evaluation-at-the-maximal-negative-row.md) the commutant of
the latter endomorphism algebra on the classical tilting module
M is A. Thus the map on e_j M acts by a unique element x∈A e_j.
When j≠e its image in R_g=JM forces x∈J e_j, since M has a
nonzero j-top. Hence x∈D_j in every case. Evaluation at x
gives the original map by the Ω-span. This proves the asserted
identification. For full faithfulness evaluate instead at each
element of D_l. The identifications and their uniqueness give
an A-linear map D_l→D_j, and conversely precomposition realizes
the required Γ-linear map.

For each j choose a minimal projective resolution of H_j with
terms H(V_j′)→H(W_j). Applying Hom_Γ(−,R) gives an exact sequence

    0 → D_j → W_j → V_j′ → Y_j → 0,     Y_j=Ext¹_Γ(H_j,R).

Here the evaluation isomorphisms on members of add R are immediate.
By (4) in the Grothendieck group of projectives of Γ one has,
back in the split group of add R,

    [R_g] = Σ_j g_j ([W_j]−[V_j′]).

Pass to ordinary composition classes and compare with (1).
This gives Σ_j g_j [Y_j]=0 throughout a full cone. Thus each
Y_j is zero. This proves (3), and applying H recovers the original
resolutions by evaluation.

As in the balanced row argument H_e is rigid, since it is a
summand of R as left Γ-module. The two terms W_e,V_e′ have no
common indecomposable. Writing w_js,v_js for the multiplicities
of R_s in W_j,V_j′, one again obtains

    a_s(g) = Σ_j w_js g_j − Σ_j v_js g_j,
    Σ_j w_js g_j ≥ 0,           −Σ_j v_js g_j ≥ 0

by taking the top and Tor₁ against simple right Γ-modules in (4).

## A consequence for the primitive corner

The two fixed categories of the two calculations are related
as follows. In fact
eR_g=eM_g, so the fixed L-modules appearing in the
primitive corner calculation are precisely the summands of
eR, with L=eAe. Furthermore every element of
End_L(eR_g) that preserves R_g inside Hom_L(eA,eR_g) is
an endomorphism of R_g. Thus the fixed-radical formulation
uses a subgroup of the changes of basis on eR_g from the
projective quotient formulation.

## The full domain of the approximation sequences

Let tr_R Y denote the sum of all images of R in a finite A-module
Y. The following conditions are equivalent.

1. eY⊆tr_R Y.
2. Applying Hom_A(−,Y) to every sequence (3) gives a short
   exact sequence.
3. Applying Hom_A(−,Y) to (1) at any one g in the cone gives
   a short exact sequence.
4. For all j there are natural isomorphisms given by composition

       Hom_A(R,Y) ⊗_Γ H_j  ≅  Hom_A(D_j,Y).

In (3) the test at every g is equivalent. These conditions hold
for all Y in t and every module Y over a sufficiently late
fixed genuine stage. In particular every map D_j→Y for such Y
factors through add R. This also holds for Y the regular
module of the simple target, by passage to the union.

Indeed under (1) in this list every P_e→Y factors through a sum
of R by projectivity. The established uniformity against add R
therefore gives exactness on the presentation of every R_g.
Conversely if the latter exactness holds at a single g, the
formula

    hom_A(R_g,Y) = Σ_j g_j hom_A(D_j,Y)

holds at that g. To make explicit why this alone suffices, the
left side minus the right side is nonnegative on the whole open
cone by the presentation, and is linear. Vanishing at one
interior point gives vanishing throughout. Comparing with the
split identity from (4) of the preceding section gives

    hom_A(D_j,Y) = hom_A(W_j,Y) − hom_A(V_j′,Y)

for each j. This gives the second condition, which implies the
first by taking j=e. The tensor formula is the same assertion
by the projective resolution of H_j. In fact even for arbitrary
Y the composition map in the fourth condition is injective
and the corresponding Tor₁ is zero, by the monomorphism
Hom_A(V_j′,Y)→Hom_A(W_j,Y).

For t the assertion follows from the preceding uniformity.
For a sufficiently late genuine stage, choose a fixed full
chamber weight g in the cone strictly above θ coordinatewise
after rescaling. All sufficiently long labels on either
side belong to its strict positive class, by the weight decay
and the quotient signs. Thus so do all modules over a sufficiently
late fixed genuine stage by their simple factors. Such modules
are generated over A by M_g. Since eM_g=eR_g this gives the
first condition, proving the remaining assertions. More generally
this proof applies to every module in the torsion class generated
by M_g at any full chamber in the cone.

## Description by subspaces over Γ

Set D=⊕D_j=J+Ae, a two-sided ideal, and H=Hom_A(D,R).
This H is a left Γ-module and a commuting left A-module,
the latter action by precomposition with right multiplication
on D. There is an A- and Γ-linear inclusion R⊂H by evaluation,
since R has socle supported at e. Its quotient is a sum of
simple A-modules, with multiplicity spaces Ext¹_A(S_i,R) as
Γ-modules.

For any finite Y in the preceding domain, also with socle at e,
put E(Y)=Hom_A(R,Y) as right Γ-module. Then Y embeds naturally as

    im(E(Y)⊗_Γ R → E(Y)⊗_Γ H)  ⊆  Y  ⊆  E(Y)⊗_Γ H.               (5)

The first term is tr_R Y. Thus the remaining data of Y are
ordinary subspaces at the positive vertices

    e_i(Y/tr_R Y) ⊆ E(Y) ⊗_Γ Ext¹_A(S_i,R).

A morphism between two such objects is precisely a Γ-map
E(Y)→E(Y′) preserving the displayed subspaces under tensoring.
Indeed the last term of (5) identifies with Hom_A(D,Y) by
composition, and the embedding takes y to d↦dy. This gives
(5) and identifies the first term as claimed. Conversely a
Γ-map respecting the subspaces gives an A-map by restriction.
On the images of every R→Y it gives exactly the assigned map
of E-spaces, proving the inverse assertion. There is no claim
that arbitrary choices of the right Γ-module and subspaces
are realized.

## The action on tops of the radicals

Put B_{ij}=e_i(J/J²)e_j. There are fixed Γ-linear maps, for i
positive,

    ⨁_{j≠e} B_{ij} ⊗ Ext¹_A(S_j,R) → e_i(R/JR).

On the amplification replacing R by R_g, the restriction to
the subspaces giving M_g is an isomorphism

    ⨁_{j≠e} B_{ij} ⊗ U_j(g) ≅ e_i(R_g/JR_g).                   (6)

In particular the fixed maps are surjective. Their definition
is the mixed multiplication pairing, applying the arrow to a
lift of the generator in an extension by R and taking its
image on the top of R. This is natural in R. In (6) it is the
ordinary top map on the middle term in (1). The kernel contributed
by the first term of (1) is supported at e, giving (6).
For the fixed maps one uses that R is a summand of R_g.

Finally consider the right Γ-module

    L_g=Hom_A(R,M_g)/Hom_A(R,R_g).

It satisfies

    L_g⊗_Γ H_e=Tor₁^Γ(L_g,H_e)=0.

For each positive i the space L_g⊗_Γ H_i identifies with the
image of the map

    Hom_A(JP_i,M_g) → Hom_A(JP_i,M_g/R_g).

In particular it measures exactly the simultaneous mixed products
from Ext¹_A(S_i,M_g) to the simple top spaces of M_g. To see
both assertions apply the tensor formula to R_g and M_g, using
the injectivity of Hom out of every D_j on the inclusion.
At j=e the two Hom spaces coincide. At i the restrictions from
P_i land in R_g, so the indicated map factors through the
extension space and is precisely the mixed product in all
outgoing arrow components.

Write K_i(g) for this image. For arbitrary g,h in the cone, the
image of Hom_A(R_h,M_g) inside Hom_A(R_h,M_g/R_g) is exactly

    ⨁_i K_i(g)^{h_i},

using (1) at h to identify the ambient space with the sum of the
corresponding Hom_A(D_i,M_g/R_g)^{h_i}. Indeed the top of M_g has
no e-part. Lift a tuple in the displayed sum to maps into M_g
on the middle term of (1). Their composite from D_e^{m(h)}
lands in R_g. By exactness against R_g subtract maps with target
R_g to make this composite zero. The lifts then descend to R_h.
In particular L_g vanishes if and only if every K_i(g) vanishes.

## A fixed description of the mixed maps

There is a single description of these K_i(g) by maps in the
tilted heart h=f[1]∗t. Use the derived Nakayama functor
ν=DA⊗_A^L−, allowing bounded-above complexes, with D here
denoting vector-space duality. Put Z_i=H⁰_h(νD_i). For an
arrow p∈e_j(J/J²)e_i between positive vertices take the map

    α_p:S_j → I_j=νP_j → Z_i

given by the ordinary socle inclusion and H⁰_h applied to
the map induced by a lift of p, regarded as P_j→D_i.
Since I_j,S_j∈t this makes sense in h. It is independent
of the lift by the calculation below.

For fixed p and all g in a sufficiently small cone one has

    rank μ_p on Ext¹_A(S_i,M_g) = g[im_h α_p].                  (7)

Indeed the dual of evaluation at p followed by projection to the
j-top,

    Hom_A(D_i,M_g) → e_j(M_g/JM_g),

is the map Hom(M_g,S_j)→Hom(M_g,νD_i) induced by the displayed
composite before tilted cohomology. This is the natural duality

    D Hom_A(Y,M_g) ≅ Hom_{derived}(M_g,νY)

for a perfect M_g. One can compute it by resolving Y by finite
projectives bounded above and representing M_g by its two
projective terms. Use first a full chamber g. Then M_g is
projective in the finite tilted heart h_g and the target Hom is
computed on H⁰_{h_g}(νD_i). For g on a face take any incident
full chamber, using M_g as a projective summand up to
multiplicity. For the fixed complexes and maps, the tilted
cohomology and their images agree with those in h in all
sufficiently near chambers. To see this take the finitely many
ordinary cohomology modules in the needed degrees and their
torsion decompositions. These decompositions persist by strict
signs. The tilted cohomologies then persist by the truncation
triangles, and kernels and images by using their short exact
sequences as well. The calculation for a basis suffices for
the maps. Independence of the lift follows also from this
description by choosing a fixed basis of JD_i and a full
chamber close enough, since projective generation there
detects the zero map.

To make the image assertion uniform when p varies, use the
single direct-sum map

    ⨁_{j≠e} S_j ⊗ B_{ji} → Z_i.

Its image is fixed in h. For individual p the numerical
identity (7) is asserted with neighborhood depending on p
unless the images are known to form a finite list. Uniform
survival of the nonzero α_p nevertheless follows from the
projective generation test on the entire linear space in
each sufficiently near full chamber. At a face the same
simultaneous numerical assertion always applies to the one
direct-sum map and computes the dimension of K_i(g). Indeed
its evaluation gives the dual of the full top map by the
preceding argument. The dimension formula on its image is
the projective Euler formula on h_g.

Consequently in every sufficiently near full chamber precisely
the arrows modulo ker(p↦α_p) survive as mixed products. These
fixed arrow spaces form an acyclic quiver whose path algebra is
a quotient of A by the [hereditary quotient test](2026-12-29-201012-hereditary-quotients-from-mixed-products.md)
applied to sufficiently large sums of M_g. Self-extensions
vanish, and every nonzero product has arbitrarily high rank
after such amplification. This last conclusion does not require
any uniform lower bound in (7) as g varies.

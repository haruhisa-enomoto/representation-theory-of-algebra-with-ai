# Hom-finiteness is right admissibility at infinity

Date: 2026-12-24T09:34:35+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [full formal puncture](2026-12-24-092737-the-full-formal-punctured-neighborhood-of-a-singularity-category.md) for a
finite-dimensional algebra A over k with separable semisimple
quotient. Keep the dg categories

    𝒟 = Dᵇ(A-mod),        𝒯 = 𝒟/per A,        𝒰 = 𝒟/Kᵇ(A-inj),

and write q,j for the quotients to 𝒯,𝒰 respectively. Use right
dg modules and derived functors. On derived module categories
write q*,j* for restriction and q_!,j_! for extension of scalars.
Right representables are denoted by h. Recall the exact sequence
with section

    𝒰 ─i→ ∂𝒯 ─p→ 𝒯,                   p y=1,

where ∂ is Efimov's Perf_top and y is Calkin Yoneda. The first
arrow includes the positive germs of locally finite complexes.
Set T=H⁰𝒯 and U=H⁰𝒰.

## 1. A converse to the product theorem

**Theorem.** The following are equivalent.

1. T is Hom-finite.
2. The displayed sequence is the product 𝒯×𝒰, with i the
   inclusion of the second summand and p the first projection.
3. The inclusion H⁰i has a right adjoint.
4. The functor

       L = j_! q* : D(𝒯) → D(𝒰)

   preserves compact objects.

In 4 one can test the single representable at qS for
S=A/rad A. In the equivalent cases L on compacts gives the
second quotient R of [the two quotient theorem](2026-12-24-090332-two-quotients-onto-the-other-side-and-the-domain-of-serre-duality.md),
and the right adjoint in 3 is also a left adjoint.

Thus the section y exists even when right admissibility fails.
In particular the two directions of the singularity categories
of an algebra need not have the same answer to the admissibility
question. Apply the theorem on the two sides of a Gorenstein
symmetry counterexample with separable semisimple quotient.

## 2. Resolution as a sequence of dg functors

Choose a resolution of A by finite projective bimodules. Write
B_m for its m-th syzygy with B₀=A. Each B_m is projective on
each side separately by splitting on that side. Let

    X_m = B_m⊗_A X [m],               δ_{m,b}:X_m→X_b       (b≥m)

with transitions the composites of the connecting maps.
These are functors and morphisms with a dg parameter X∈𝒟.
For example each short exact sequence of bimodules gives a
triangle of the tensor functors, since tensoring with X is
exact on it degree by degree and totalization is finite.
The maps qδ are invertible since the intermediate projective
bimodule tensored with a bounded finite complex gives a perfect
complex on the left.

In right 𝒟-modules,

    q* h_{qX} ≃ hocolim_m h_{X_m}.                                    (1)

Indeed maps from any fixed perfect complex into X_m in each
fixed degree vanish for large m, by the drift of the upper
cohomology bound to −∞. This uses projectivity of B_m as
a right module. Thus these transitions are cofinal for maps
into X in the singularity category. More explicitly given
X→X' of perfect cone, X→X_m factors through X' for m large,
uniquely then, by the vanishing from that cone and its shifts.
This proves the isomorphism by testing (1) on objects and all
shifts. The comparison in (1) is induced by q and the inverses
of qδ_{0,m}. These maps are defined in the derived category of
diagrams, where the latter maps are isomorphisms, so their
compatibility gives a map on the telescope by its triangle.
This proves (1) also with the dg parameter.

In particular in right 𝒰-modules with dg parameter X we have

    H(X) = L h_{qX} ≃ hocolim_m H_m(X),       H_m(X)=h_{j X_m}.         (2)

There is an alternative calculation:

    H(X)(Z) ≃ (∂𝒯)(i Z,y qX).                                          (3)

To prove this, first take Z=jY. Restrict Calkin diagrams along q
to 𝒟. By [the first puncture and the embedding](2026-12-24-092737-the-full-formal-punctured-neighborhood-of-a-singularity-category.md#3-passing-to-the-second-puncture),
the map complex on the right in (3) is that between the diagrams
h_Y and q* h_{qX} on 𝒟 after passage to Calkin values. For
fixed h_Y this map complex commutes with filtered homotopy
colimits in the second variable **before** taking Calkin values.
Indeed the middle term of
[the Calkin triangle](2026-12-24-092110-both-tails-in-the-calkin-category-and-the-dual-of-the-diagonal.md#2-maps-in-the-calkin-category)
commutes by representability and the first term does so because
𝒟 is smooth, i.e. its diagonal is perfect. This use of the
triangle itself imposes no degreewise finiteness, as is clear
from its bar proof. Substituting (1) gives the homotopy colimit
of 𝒰(jY,jX_m) by full faithfulness of i, exactly (2) evaluated at
jY. The comparison uses the maps h_{X_m}→q* h_{qX} and is natural
in Y and X. Full faithfulness of restriction along j gives (3).

It follows that 3 and 4 are equivalent. Indeed a representing
object on H⁰ for a right module as in (3) gives a representing
object for that dg module. Lift the representing element by
dg Yoneda and test on all shifts. Conversely representability
of (3) on y-images extends to all of ∂𝒯 by cones and summands:
the objects for which the restricted representable is compact
form a thick subcategory, containing the i-images too. These
two types generate by the exact sequence with section. Taking
the representing objects gives the right adjoint. Finally qS
generates 𝒯 by finite radical filtrations, giving the single
test. The implications 1⇒2⇒3 and the identification with R in
the theorem follow from the product formula and (3).

## 3. A single stage for a whole category of tests

Suppose 4 holds. Then H is compact as a diagram with parameter 𝒟,
that is in the derived category for both actions together.
Indeed the diagonal of 𝒟 is perfect. Tensor an expression of
it by finite cones, sums, shifts and summands of exterior
representables with H over 𝒟. The result expresses H by
covariant representables on 𝒟 times the individual compact
H(X), as required. The same argument applies to every H_a.

Let α_a:H_a→H be the structure maps in (2), and use δ also for
the induced maps on H_a. By compactness the identity of H
factors as α_m s for some s:H→H_m. Set g=s α_{m+1}. As
α_m g=α_{m+1}, compactness of H_{m+1} gives a single b≥m+1
with

    δ_{m+1,b} = δ_{m,b} g                                               (4)

in the derived category of diagrams. The index m and the
equality work for the whole dg parameter at once.

We need a second uniformity, in the cohomological degree after
application of RHom_A(S,−). Take the dg functor

    ℓ:𝒰→𝒢₊,          jY ↦ germ₊ RHom_A(S,Y),

where the coefficient category keeps maps modulo agreement
in high **positive** degrees of complexes of finite k-spaces.
This kills bounded complexes of injectives. Fix a resolution
P_S in nonpositive cochain degrees with finite projective
terms. Apply ℓ to (4) by derived tensor over 𝒰. Under
[the diagram calculation with the positive filter](2026-12-24-063017-duality-by-taking-tails-of-complexes-of-vector-spaces.md#1-a-general-formula),
the resulting diagrams are the complexes of finite right
projectives

    V_a = Hom_A(P_S,B_a)[a].

Indeed on bounded complexes X the values are given by V_a⊗_A X,
using the signed tensor isomorphism with Hom_A(P_S,X_a).
This is natural on that dg category, where it suffices to
check the comparison by full faithfulness of restriction from
its quotient by the acyclics. The transitions there are
represented by the corresponding connecting chain maps of
the V_a. To see this, the projective bimodule resolution
sequences split on the right. Applying Hom_A(P_S,−) gives
sequences split on graded right modules, since each individual
term uses a finite projective on the left of Hom. The
off-diagonal differential gives the connecting chain map, and
the same graded splittings tensored with X give the connecting
maps on the diagram. This is also the comparison with the
connecting roofs obtained by applying ℓ, by the cone formula.

Thus g after this test is represented by a map of complexes
on a high tail, and (4) gives a chain homotopy there, all over
the right algebra. Tensor with **any** finite left module X.
There is one p₀≥0, independent of X, such that in degrees
p≥p₀ we obtain the image inclusion

    im(Hᵖ(V_{m+1}⊗X) → Hᵖ(V_b⊗X))
        ⊆ im(Hᵖ(V_m⊗X) → Hᵖ(V_b⊗X)).                                 (5)

Simply take the cutoff beyond the finitely many positions
needed for the map and homotopy equations. Pointwise equalities
on the category of germs would not by themselves give this
uniform p₀.

## 4. No new singular maps after stage m

For p≥p₀ define E_a(X,p) in T(qS,qX[p]) to be the image of

    Ext^{p+a}_A(S,Ωᵃ X) → T(qS,qX[p])

using the connecting isomorphism in T. The image is independent
of the projective resolution of X. Comparison maps lifting 1_X
in both directions induce maps of the connecting triangles, so
each image is contained in the other. The images increase and
exhaust by (1). Computing with Ωᵃ X=B_a⊗X, the Ext space here
is Hᵖ(V_a⊗X). Therefore (5) gives

    E_{m+1}(X,p) = E_m(X,p).

For every a≥0 apply the very same assertion to Ωᵃ X at degree
p+a and transport along the connecting isomorphism. By splicing
resolutions and independence of the images this gives

    E_{m+1+a}(X,p) = E_{m+a}(X,p).

Thus E_m already exhausts. It is finite-dimensional. For p<p₀
replace X by Ω^{p₀−p} X and p by p₀ in the target. This proves
finiteness in all degrees. The finite modules generate the
target category and qS generates in the source, proving 1.

## Canonical implications

The section and the exact sequence describe a finiteness
obstruction. A right projection onto the positive germs exists
exactly when the syzygy stages of maps in the
singularity category stop adding new independent maps in the
above sense. Existence can be tested on one object via (2)–(3).
The proof needs neither a bound on the regular injective
dimensions nor Hom-finiteness of U.

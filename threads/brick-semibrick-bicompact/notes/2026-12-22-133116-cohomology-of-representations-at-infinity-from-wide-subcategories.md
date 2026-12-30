# Cohomology of representations at infinity from wide subcategories

Date: 2026-12-22T13:31:16+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over any field. Take W⊆V wide and compute
in a finite algebra model of V. Put d=r(V)−r(W) and write
S_X for the simple list of X. Take coefficients R=ℤ or any
field. Use the [space of module profiles](2026-12-21-232436-the-face-of-profiles-at-a-torsion-pair.md)
C(V), the pointwise closure of

    h_M(T)=dim Hom(T,M)/dim M,        0≠M∈V.

Use hᵒ_M(T) for the test with arguments reversed. The outgoing
tests are continuous affine on C(V). This space is compact
convex and can be nonmetrizable. Write C_b for the closed face
given by vanishing on input b and output b^⊥ for b∈tors V.

## The theorem

Let P_W ⊆ C(V) consist of the profiles h such that

* for every approximation h_M→h the endomorphism dimension
  of M is o((dim M)²),
* h(S)=hᵒ(S)=0 for each S∈S_W.

Here approximations can be nets. This is a compact space.
There are natural isomorphisms

    Ȟ^i_red(P_W,R) ≅ Tor_{d−1−i}^𝓑(R^V,R_W)                    (1)

for every i≥−1, taking negative Tor groups to be zero.
At degree −1 reduced Čech cohomology is R on the empty
space and zero otherwise. The category 𝓑 is the one of
[signed flags](2026-12-22-131300-signed-flags-inside-the-linear-category-of-wide-intervals.md). In particular for W=0
this computes the cohomology of the entire zero locus of
endomorphism density using only occurrences of wides
with functorially finite endpoints, by
[Claim 306](2026-12-22-131607-top-tor-detects-infinite-partners-of-a-prescribed-semibrick.md).

The compact quotient by connected components of P_W is
canonically the space of ends of the
[two graphs of Claim 309](2026-12-22-132745-ends-of-links-of-semibricks-and-the-penultimate-tor-group.md). The map sends
a profile to the end given by **any** completion of S_W
at which it lies on the face C_b. If no finite and infinite
brick can simultaneously be adjoined to S_W, each connected
component is just one C_b. In general the reduced cohomology
vanishes in degrees above d−3 for d≥2.

## The incidence relation

Write Z_X for the non-functorially finite part of the compact
completion space C(X,V). We use all X with W Serre in X.
Consider

    T_X = {(h,b) : b∈Z_X, h∈C_b}.

This is closed in C(V)×Z_X. The input tests have closed
conditions since membership in b is clopen. So do the output
tests since membership in b^⊥ is clopen as well, by finite
cogeneration of the generated torsion-free class in the
compactness criterion. More explicitly Y∈b^⊥ means
b⊆{}^⊥Y, a comparison with a functorially finite point.

The image on profiles for X=W is P_W. Moreover every T_X
is contained in P_W×Z_X. Indeed the subquadratic condition
is precisely membership in some C_b by
[Claim 223](2026-12-22-061715-subquadratic-endomorphisms-and-uniform-moving-hom-at-every-pair.md).
For any such h all the possible b form a wide interval

    J_h=[a_h,b_h],       V_h=b_h∩a_h^⊥,

with b_h the zero input list and a_h^⊥ the zero output list.
This interval contains no functorially finite point,
and at each of its points the small tilted simples in
both degrees belong to V_h up to shift, by
[Claim 224](2026-12-22-061811-finite-tilted-simples-and-invisibility-of-first-extensions.md).
Together with [wide restriction](2026-12-22-031710-wide-restriction-on-subquotients-of-a-tilted-heart.md)
this gives a precise fiber formula

    {b∈Z_X : h∈C_b} ≅ C(X,V_h)     for X⊆V_h,                   (2)

and the fiber is empty otherwise. In fact the interval
identification J_h≅tors V_h by intersection preserves and
reflects the positive simple test on S_X by exact inclusion
and closure under subobjects. It is a homeomorphism by
continuity of intersection and compactness. For X=W
the condition W⊆V_h is just the two zero tests on S_W,
and then completions exist, for instance by taking its
torsion class inside V_h. This proves the image assertions
and compactness. On the other side every b∈Z_X has nonempty
fiber C_b by [Claim 142](2026-12-21-232436-the-face-of-profiles-at-a-torsion-pair.md).

The identifications in (2) commute with nesting occurrences.
Indeed an occurrence of Y at b∈J_h has Y⊆V_h, and its
whole interval lies in J_h by the correspondence of wide
intervals, or by taking the occurrence inside V_h and
translating it, using uniqueness at a fixed upper endpoint.
Thus composing an occurrence with one inside Y keeps h
on the face. In particular if b changes to b′ by composition
then C_b⊆C_{b′}.

## The calculation on a closed set

For a closed subset D⊆P_W put

    Z_X(D)={b∈Z_X : C_b meets D}.

This is a closed subset of the compact space Z_X, which has
a clopen basis. For p≥0 define

    Qᵖ(D) = ⨁_{X : W Serre in X, r(X)−r(W)=p} C(Z_X(D),R),

where function values are discrete. Use the signed nesting
differential of [Claim 308](2026-12-22-132328-continuous-cochains-on-completions-and-the-complex-at-infinity.md). These groups
form a complex with restriction maps for smaller D. Indeed
composition respects the incidence as just proved. Every
function on Z_X(D) extends to the whole completion space
since it has a clopen basis. Thus finite support over X
and the square-zero assertion follow by restriction. In
particular Q(P_W) is exactly Q of Claim 308.

Here is the key local fact. Augment by one copy of R for
D nonempty in degree −1, sent to constant functions at W.
Use zero there for empty D. For D={h} this augmented complex
is exact: (2) identifies it with the **full** augmented
complex L of Claim 308 for (W,V_h). The category V_h is
itself E-finite. Exactness is local in the following precise
sense. Any augmented cocycle on D becomes a coboundary on
sufficiently small closed neighborhoods in D of each point h.
Choose a primitive on {h} and extend it to D by clopen
extension on the finitely many summands involved. In degree
−1 use just injectivity at the point. Any remaining error
is zero near h, since its nonzero locus projects to a compact
subset of D missing h by closed incidence and finite support.

## Comparing the two cohomologies

We give details to allow arbitrary ground fields and infinitely
many wide subcategories at a given rank.

Cover P_W by finitely many closed coordinate boxes in the
ambient profile product whose relative interiors cover it,
writing D_j for their traces. We use boxes on finitely many
coordinates, and require that interiors in the ambient product
already suffice. Such covers are cofinal for Čech cohomology.
Indeed one may allow all finite covers by sets whose interiors
cover, with nerve restriction under refinement. Open covers
are cofinal, and so are the indicated covers by compactness
and the product topology. A refinement choice induces the
usual map of nerves in the reverse direction, independent
on cohomology by contiguity.

Use the double complex in nonnegative degrees

    K^{p,q} = ∏_{j₀<⋯<j_q} Qᵖ(D_{j₀}∩⋯∩D_{j_q}).

Take the vertical differential of Q and the horizontal
alternating restrictions, with the usual total sign. We use
two augmentations.

**The horizontal augmentation from Q(P_W) is a quasi-isomorphism
to the total complex for each cover.** Fix X. At a point
b∈Z_X the augmented horizontal complex is the augmented
cochain complex of the nerve of the cover of C_b by its
intersections with the boxes, since C_b⊆P_W. These are
compact convex sets covering a nonempty compact convex set.

For clarity this nerve is contractible. Project to the
finitely many coordinates of the boxes, preserving the
nerve exactly. Slightly thicken the resulting nonempty
compact convex sets in the projected convex space to obtain
a relatively open convex cover with the same nerve. This is
possible by compactness and the finite number of empty
intersections. Map the space to the nerve by a subordinate
partition of unity, and on the barycentric subdivision map
the vertex of each face back to a point in the corresponding
intersection, extending affinely on chains. The composite
on the nerve and the identity are homotopic. Both send
each chain simplex into the closed star of its smallest
face, and those stars are contractible and nested on
subchains. Extend a homotopy over successive skeleta using
these stars. The other space is convex, proving the assertion.

This exactness gives horizontal exactness on continuous
functions too. A primitive at b extends as constant values
near b for each intersection containing it in the projection
Z_X(D_{j₀}∩⋯∩D_{j_q}). The other projections are closed and
can be avoided near b. Shrink to obtain equality with the
given cocycle there, and patch by a finite disjoint clopen
partition of Z_X. This works summand by summand and the cover
is finite, so direct sums cause no change. Exact rows give
the claimed quasi-isomorphism.

**The vertical augmentation from the nerve cochains gives
an isomorphism on cohomology after refinement.** Its cone
up to shift is the total complex with the degree −1 vertical
terms adjoined. Any cocycle of that augmented total complex
becomes a coboundary after refinement. Start with its smallest
horizontal degree q. All terms there are vertical cocycles.
On each intersection choose neighborhoods afforded by the
local fact. A sufficiently fine box refinement makes each
new intersection lie in such a neighborhood relative to its
assigned old intersection. Indeed use a finite open cover of
the whole space for each old intersection, by extending its
relative neighborhoods to opens and adding its complement.
Take one refinement subordinate to all these covers and to
the old cover. We may use open neighborhoods with closure
inside the sets on which primitives work. Repeated indices
give zero under alternating refinement. Subtract the total
boundary of the resulting primitives to eliminate this
degree. Continue in increasing q. The vertical degree is
bounded below by −1, so only finitely many refinements are
needed.

Both augmentations commute with refinement. Thus every
cohomology class of Q(P_W) comes from nerve cohomology on
some refinement, and any such nerve class going to zero
dies on refinement, by the cone sequence. This proves

    Ȟ^i(P_W,R) ≅ H^i(Q(P_W))              (i≥0).

Constants correspond, so the same holds in reduced degree,
including degree −1 with the convention above. Now apply
[Claim 308](2026-12-22-132328-continuous-cochains-on-completions-and-the-complex-at-infinity.md) to get (1). The vanishing bound
follows from the rank cost in
[Claim 184](2026-12-22-030824-finite-hom-conditions-on-bricks-and-completion-of-semibricks.md)
since Qᵖ can be nonzero only for p≤d−3.

## Components

A clopen coloring of P_W gives a continuous coloring on Z_W
by constancy on the convex sets C_b and closed incidence.
This coloring is constant along each edge in Z_W by nesting.
Conversely such colorings of Z_W are constant on the
fibers (2) at X=W. In fact these fibers are the completion
intervals obtained by intersecting J_h with C(W,V), and
constancy on intervals follows from edge constancy as in
[Claim 309](2026-12-22-132745-ends-of-links-of-semibricks-and-the-penultimate-tor-group.md). For the interval assertion
one can also use the minimum and maximum of C(W,V_h) in
J_h and convexity in the order between them. Thus the
color descends continuously by compactness. For compact
Hausdorff spaces clopen sets separate distinct components.
Indeed if the intersection of all clopen neighborhoods of
one point is disconnected, separate the two parts by disjoint
open sets and take a finite intersection of those neighborhoods
inside their union. Cutting that clopen set into the two parts
gives a contradiction. This proves the component statement
by the two-graph result. When intervals in Z_W are singletons
the components are precisely the individual C_b.

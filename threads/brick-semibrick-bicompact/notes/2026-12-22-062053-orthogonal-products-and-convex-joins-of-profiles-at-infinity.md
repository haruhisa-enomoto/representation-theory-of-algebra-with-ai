# Orthogonal products and convex joins of profiles at infinity

Date: 2026-12-22T06:20:53+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite dimensional and E-finite over any field k. Use
[the two normalized Hom tests](2026-12-22-061715-subquadratic-endomorphisms-and-uniform-moving-hom-at-every-pair.md)
and the [classification of Hasse components](2026-12-22-033932-hasse-components-of-all-torsion-classes-and-links-of-infinite-semibricks.md).
Write 𝔐 for the maximal intervals I=[u_I,s_I] in tors A avoiding
all functorially finite classes. Their finite intersections give
a simplicial complex, also described by a semibrick of simultaneous
infinite almost torsion representatives. More precisely a set
of vertices is a face iff the chosen representatives form a
semibrick. Any face is finite. Write

    F(t) = { I∈𝔐 : t∈I },                 W_I=s_I∩u_I^⊥,
    C_I  = ⋂_{v∈I} C_v
         = { h : h(s_I)=0=hᵒ(u_I^⊥) }.

Here C_v is the closed face of the compact convex profile space
C(A) cut out by the two tests at v. In particular C_I is nonempty
by [interpolation](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md),
and every member has **exactly** the indicated two zero classes.
Thus these compact convex sets are pairwise disjoint.

## Results

For each t with F(t) nonempty the face C_t is the **convex join**

    C_t = ∗_{I∈F(t)} C_I.                                         (1)

Here both coefficients and positively weighted entries in a convex
combination are unique. They are recovered by fixed additive functors
on modules. If F(t) is empty then C_t is empty. Thus the closed set
of profiles with subquadratic endomorphisms is exactly a union of
such joins over the infinite-brick complex. Every nonempty face
of the complex occurs. The assertion concerns affine decompositions
and does not assume the topology of the union is a weak simplicial
topology.

More precisely, suppose h=Σ λ_I h_I in (1), retaining just λ_I>0.

- The torsion pairs at which h satisfies the two zero tests form
  exactly ⋂_{λ_I>0} I. Extreme points of C_t are precisely the
  extreme points of the individual C_I in the join.
- Write 𝒵_h for the full subcategory of Mod A satisfying all the
  coherent tests of zero size at h, and 𝒟_h for the abelian
  category of coherent tests modulo those of zero size. There are
  canonical equivalences

      𝒵_h ≅ ∏ 𝒵_{h_I},              𝒟_h ≅ ∏ 𝒟_{h_I}.                (2)

  The first is realized by actual direct sums of A-modules. The
  different factors are orthogonal for ordinary Hom and Ext¹
  in both directions and in all degrees of pure extension.
- For every h_M→h the direct sum of the torsion radicals

      ⊕_{λ_I>0} τ_{R_I} M → M,           R_I={}^⊥W_I              (3)

  has kernel and cokernel of dimension o(|M|). Each summand has
  relative size tending to λ_I and normalized profile tending to h_I.
  For distinct I,J on a common face, moving approximations to C_I
  and C_J have uniformly subquadratic Hom and Ext¹ between them
  in both directions.

The proof first obtains ordinary extension vanishing. This is
needed because the [earlier core projections](2026-12-22-030253-common-cores-as-canonical-subquotients-of-ordinary-modules.md)
give only a faithful functor on the whole core of a torsion pair.

## Modules detecting exactly the zero tests

A coherent test is a finitely presented covariant additive functor
on finite modules, extended to all modules by filtered colimits.
Write h(G) for its continuous affine size, on h_M given by
dimₖ G(M)/|M|. For each h there is an A-module M(h) such that

    G(M(h))=0   iff   h(G)=0.                                      (4)

For details use the [matrix rank construction, representation-at-infinity:14](../../representation-at-infinity/notes/2026-12-20-154933-ring-epimorphisms-and-faces-of-matrix-ranks.md)
(proved/agent). Take an ultralimit of finite M_i realizing h,
and R the product of the Endₖ(M_i) modulo matrices with normalized
rank tending to zero along that ultrafilter. The action of A gives
M(h)=R with left A-action and right R-action. Finite matrices
over R have generalized inverses by taking them coordinatewise.
Images and kernels are therefore finite projectives with sizes
given by the ultralimits of the normalized ranks and nullities.
These sizes are faithful, since an idempotent of size zero is
zero in the quotient. Presenting representable tests by finite
systems of linear equations and coherent tests by cokernels now
gives (4) and size h(G). All these operations are evaluated on
the underlying A-module, with the commuting right action retained.
We need no sequentiality hypothesis.

We will use composition of a test G with τ_c for a functorially
finite torsion class c, or with a subquotient built by fixed sums,
kernels and images of these functors. These are still coherent
tests. Indeed τ_c is the image of evaluation from a fixed finite
generator, using finitely many copies of its Hom functor. Using
finite presentations and kernels and cokernels proves the assertion
for composites. The same formulas hold on arbitrary modules.

## Extending vanishing to Ind W

The ordinary common core D(I) consists of modules N with
Hom(s_I,N)=0=Hom(N,u_I^⊥) on finite tests. If a module N
has the two Hom and the two ordinary Ext¹ vanishings against
every finite member of W_I then it has all four vanishings
against **all** Y∈Ind W_I.

Indeed let E be a finite injective cogenerator of W_I. Since
W_I is equivalent to a finite module category, every Y in its
Ind-extension embeds in a product of E with quotient there.
The embedding is computed in Mod A and one can equally use
products there, by the finite localization description of Ind W_I.
This gives Hom(N,Y)=0, and then Ext¹(N,Y)=0 since extensions
into a product of E vanish. Dually, or by writing Y as a
directed union, Hom(Y,N)=0. An extension of Y by N splits on
each finite W_I-subobject, and these splittings are unique, so
it splits.

In particular these vanishings hold for every N∈𝒵_g for g∈C_I.
Indeed the [extension estimate at two zero tests](2026-12-22-061811-finite-tilted-simples-and-invisibility-of-first-extensions.md)
applies to all of W_I. On arbitrary modules the outgoing Hom and
Ext¹ vanishings with finite target Y are the vanishing of the
covariant tensor and first Tor with the finite right module DY,
where D is k-duality. This follows by duality of the tensor
complex. Both are coherent tests. Similarly N∈D(I).

## Splitting the projections

For t∈I put V_I'=tors W_I. Both V_I' and R_I are functorially
finite. Use the projection from the
[common core theorem](2026-12-22-030253-common-cores-as-canonical-subquotients-of-ordinary-modules.md)

    N_I M = im(τ_{R_I} M → M/τ_{V_I'} M).

If M∈D(t), defined by Hom(t,M)=0=Hom(M,t^⊥) on finite tests,
then N_I M∈D(I). There is a canonical filtration of M with factors
L, N_I M, T in this order, where L=τ_{V_I'} M and both L,T are
in Ind W_I. The simultaneous projections for I∈F(t) detect every
nonzero object of D(t). On D(I) the I-projection is the identity
and all the others are zero, since D(I)⊆Ind W_J for J≠I
through t.

Fix h∈C_t. For the moment use unnormalized sizes

    h[I](G)=h(G∘N_I),              λ_I=h[I](underlying space).

They lie in the closed cone on C(A) by applying N_I to the finite
approximations. Thus if λ_I=0 we have h[I]=0. If λ_I>0 then
h_I=h[I]/λ_I belongs to C_I. Indeed M(h) lies in D(t) by (4)
and N_I M(h)∈D(I), so the required tests vanish by (4) applied
to their composites. Also N_I M(h) lies in 𝒵_{h_I}. More
generally every M∈𝒵_h belongs to D(t) and has

    N_I M ∈ 𝒵_{h_I}  for λ_I>0,          N_I M=0 otherwise.

In the filtration just recalled, the middle factor N_I M has
the four vanishings against Ind W_I. Split M/L as N_I M⊕T and
lift N_I M back through M, using the two Ext¹ vanishings.
Both choices are unique by the Hom vanishings. The result is
a canonical splitting

    M ≅ N_I M ⊕ Y,          Y∈Ind W_I,

where Y is an extension of T by L. The I-summand is τ_{R_I} M:
the latter takes all of N_I M and none of Y by the cogenerator
test, or by the adjunction formula of the common core theorem.
All the other components lie inside Y. Splitting successively
and applying joint detection to the remaining direct summand
proves

    M = ⊕_{I∈F(t)} τ_{R_I} M,       τ_{R_I} M ≅ N_I M.               (5)

The maps in (5) are natural. In particular for M(h) they preserve
the right R-action, so taking sizes gives h=Σ h[I] and Σλ_I=1.

## Convex and categorical consequences

Conversely the convex combinations in (1) plainly lie in C_t.
On a member g of C_J the I-operation g↦g[I] gives g if I=J
and zero otherwise, by the projections and (4), retaining the
right R-action. This proves uniqueness. It gives an affine
homeomorphism of the compact join (in weighted coordinates)
onto C_t. The equality of intervals for a convex combination
follows by nonnegativity and exactness of the zero lists for each
summand. All component faces and their finite intersections here
are determined by [the Hasse component theorem](2026-12-22-033932-hasse-components-of-all-torsion-classes-and-links-of-infinite-semibricks.md).
Together with the subquadratic criterion this proves (1) and the
assertion about extreme points.

Each 𝒵_{h_I} is contained in 𝒵_h, and their finite direct sums
satisfy the same tests. Equation (5) gives the first equivalence
in (2) with the asserted orthogonality, using also the
[pure Ext comparison](2026-12-22-030253-common-cores-as-canonical-subquotients-of-ordinary-modules.md#orthogonality-in-all-pure-extension-degrees).
For tests take the product of the quotient maps 𝒟_h→𝒟_{h_I}.
Its inverse sends a family represented by G_I to

    ⊕_{λ_I>0} G_I∘τ_{R_I}.

This is defined on the indicated Serre quotients by evaluation
at M(h), (4) and (5). Precomposition is exact on the test
categories. The inclusion of each radical induces the natural
comparison maps. On M(h) their sum is an isomorphism by (5).
On M(h_J) all components other than J vanish and the J-map is
an isomorphism. This proves the second equivalence. Applying (4)
to the kernel and cokernel tests of the sum map in (5) gives
(3), and the profile assertion follows by composition.

## Uniform moving extension estimates across distinct indices

Let h_X tend to C_I and h_Y to C_J, with I≠J through t. We
can change Y by o(|Y|) into a module Y'∈W_I. In fact on the
rank module of every profile in C_J, the counit of the ordinary
right adjoint for W_I is an isomorphism, by D(J)⊆Ind W_I.
The right adjoint is coherent on underlying spaces: for a finite
projective generator P of W_I take Hom_A(P,−) and apply the
finite tensor functor realizing the inclusion. It preserves
filtered colimits. Thus the kernel and cokernel of this counit
are coherent tests with size zero throughout C_J. Take Y' to
be the image *of Y under the right adjoint followed by inclusion*,
using its comparison to Y. A map with kernel and cokernel of
total size r changes either first-extension dimension against X
by O_A(r|X|) by the long exact sequences through Ext².

Embed Y' into E^p with p=O_A,W(|Y'|) and embed its cokernel in
E^q with q of the same order, by finite-dimensionality of W_I.
Consequently

    ext¹(X,Y') ≤ q hom(X,E)+p ext¹(X,E) = o(|X||Y|).

The dual argument uses a projective generator. The analogous
Hom bounds follow at once. Compactness gives the assertions for
independent approaches to the indicated closed faces, including
varying cluster points.

This does not by itself give moving Ext¹ bounds between two
variable modules approaching the *same* C_I.

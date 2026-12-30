# Missing directions and finite-rank maps between infinite bricks

Date: 2026-11-18T12:06:45+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check

Use finite-dimensional algebras A over an algebraically closed field and
left modules. Suppose every wide subcategory of mod A is functorially
finite, a condition denoted P(A). Write Σ for the support of the two-term
silting fan. When all proper wide algebra models are brick-finite, as
in a least counterexample to the all-wide criterion, every nonisomorphism
of finite projectives has infinite kernel or cokernel on every infinite
brick. We use this [finite-defect theorem](2026-11-18-115627-infinite-bricks-and-projective-maps-with-finite-defects.md).

## Normalized dimension vectors

For a large module G let D∞(G) consist of weights that are nonpositive
on all limits of [N]/length(N) along finite submodules N of unbounded
length tending to infinity, and nonnegative on the corresponding limits
along finite quotients. Composition vectors are taken in the ordinary
simple basis. This is a closed convex cone containing the cone D(G)
defined by the weak signs on all actual finite submodules and quotients.
D∞ is unchanged along maps with finite-dimensional kernel and cokernel.
Indeed, mapping finite submodules into the target changes their vectors
by a bounded amount. Conversely, intersect a finite target submodule
with the image and take its inverse image in the source. Both errors
are bounded in length by the kernel and cokernel of the fixed map.
For finite quotients apply the submodule argument to vector-space
duality. Every finite submodule of the full dual is dual to a finite
quotient, by the evaluation pairing.

Under the least-counterexample hypotheses, every nonzero θ in D∞(G)
for an infinite brick G lies outside Σ. Suppose θ is in the relative
interior of a nonzero presilting face, with indecomposable summands
Uᵢ and coefficients λᵢ>0. Put Mᵢ=H⁰(Uᵢ), Nᵢ=H⁻¹(νUᵢ) and let M,N
be their respective direct sums. Presilting gives Hom(M,N)=0. For a
finite module Z the weight is

    θ[Z] = Σᵢ λᵢ (dim Hom(Mᵢ,Z) − dim Hom(Z,Nᵢ)).

If Hom(M,G) is infinite-dimensional, the sum of the images of M in
G has infinite dimension. Take finite sums Z of these images of
arbitrarily large dimension. Then Hom(Z,N)=0 and evaluation gives
dim Z≤(dim M) dim Hom(M,Z). Consequently θ[Z]/length(Z) is bounded
away from zero on the positive side. One may pass to a basic algebra
so dimension equals composition length. Compactness of the unit simplex
contradicts θ ∈ D∞(G).

Dually, if Hom(G,N) has infinite dimension, finite tuples of maps
G → N have images Z of unbounded dimension. Otherwise a tuple of
maximal image dimension would have common kernel contained in the
kernel of every map G → N, bounding the whole Hom space. For these
quotients Z one has Hom(M,Z)=0 and dim Z≤(dim N) dim Hom(Z,N), so
there is a strictly negative normalized limit on the quotient side.
Hence both Hom spaces are finite. By the two-term projective
adjunction the differential of U then has finite kernel and cokernel
on G, which contradicts the finite-defect theorem.

In rank three, D∞(G)=D(G) is the unique ray from the [separating weight
theorem](2026-11-18-115428-infinite-bricks-and-real-separating-weights.md).
The missing directions on the unit sphere are zero-dimensional, so
convexity excludes two linearly independent directions in D∞(G).
It also excludes the opposite of its known ray as follows. The socle
of an infinite module has infinite dimension. Otherwise the module
embeds into the finite-dimensional injective envelope of its essential
socle. Some simple S thus occurs with infinite multiplicity, making
[S]/length(S) an actual limit of normalized submodule classes. If
both θ and −θ belonged to D∞(G), then θ[S]=0. This makes S semistable,
whereas every missing rank-three direction has zero finite semistable
category by [Claim 4](../CLAIMS.md#4-rational-planes-with-a-nonnegative-direction-are-finitely-covered).

## Comparing two infinite bricks

Under P(A), let G₁,…,Gₛ be infinite bricks. Suppose, for each ordered
pair i,j, the ranks of the finite-rank maps Gᵢ → Gⱼ are bounded. Then
the cones D∞(Gᵢ) contain a common nonzero weight.

For each pair choose a finite-rank map f of maximal rank. For every
finite-rank h in the same Hom space, h(ker f) lies in im f. Otherwise
an (rk f+1)-minor of f+th is nonzero for some t in the infinite field,
as in the [pencil argument](2026-11-18-115627-infinite-bricks-and-projective-maps-with-finite-defects.md).
Choose a finite submodule of the source mapping onto im f and a
cofinite submodule of the target disjoint from im f. The latter exists
by extending an embedding of im f into a finite injective module.
Any finite-rank h killing the chosen source submodule and landing in
the chosen target submodule is zero. For f of rank zero there is
nothing to remove. Sum these finitely many source submodules inside
each Gᵢ to obtain Lᵢ, and intersect the target submodules inside each
Gⱼ to obtain G'ⱼ.

Every finite quotient of any Gᵢ/Lᵢ now has zero Hom to every finite
submodule of any G'ⱼ. The same is true of arbitrary finite selections
of external direct sums of these objects. The torsion class generated
by the selected quotient sum is functorially finite under P(A), and its
chamber weight strictly separates this sum and its nonzero summands from
the selected submodules, as in the [finite separation proof](2026-11-18-115428-infinite-bricks-and-real-separating-weights.md).
Normalize the chamber weights to the sphere. Compactness supplies a
single weight with all the weak quotient and submodule signs. Passing to
normalized limits and using invariance under the finite modifications
places it in every D∞(Gᵢ). The same conclusion holds for an arbitrary
family with the stated pairwise rank bounds, by applying compactness
on the unit sphere to the closed cones for its finite subfamilies.

Consequently, in a rank-three least counterexample, two infinite bricks
at distinct missing rays have finite-rank maps of arbitrarily large
rank in at least one direction. At the same ray, every finite-rank map
between them is zero. Indeed, its image is both a quotient of the source
and a submodule of the target, with all submodule weights nonpositive.
A nonzero image would be a finite semistable object at a missing ray.
This gives a condition on pairs of bricks beyond the restrictions on
an individual [irrational Kronecker brick](2026-11-18-120110-irrational-almost-torsion-bricks-for-the-three-arrow-kronecker-quiver.md).

## Torsion pairs in rank three

For every small torsion pair (t,f) under P(A) there is a nonzero weight
θ weakly positive on t and weakly negative on f. Use a chamber for the
torsion class generated by each finite selection from t and compactness
on the sphere, as above. Thus Tθ ⊆ t ⊆ bar Tθ. Here Tθ uses strict
positivity on nonzero quotients and bar Tθ allows zero. If θ lies in a
nonzero presilting face, this interval is the Jasso reduction interval
and its reduced algebra is a proper wide model. When that model is
brick-finite every class in the interval is functorially finite, by
[Jasso's torsion class correspondence](https://arxiv.org/abs/1302.2709v4).

It follows in rank three with brick-finite proper wide models that
the non-functorially-finite torsion classes are in bijection with the
missing unit directions, via θ ↦ Tθ. At a missing θ the semistable
category is zero, so Tθ=bar Tθ and t is uniquely determined. Conversely
the nonzero weak separators of any non-functorially-finite t all lie
outside the fan. Their cone is convex, so it contains no two linearly
independent rays. Opposite rays would vanish on both t and f and hence
on every ordinary simple. This proves the reverse uniqueness. The
[chamber-closure argument](2026-11-18-115428-infinite-bricks-and-real-separating-weights.md)
shows that Tθ cannot be functorially finite at a missing direction.

The bijection is a homeomorphism for the finite-observation topology
on torsion classes. Given a module, every nonzero quotient of its
torsion part has strictly positive θ-value and every nonzero submodule
of its torsion-free part has strictly negative θ-value. Only finitely
many dimension vectors occur, so these signs persist on a neighborhood
of θ. There the same short exact sequence is the torsion decomposition.
This is continuity for each finite observation. The missing set on the
sphere is compact and the finite-observation topology is Hausdorff.

If t ⊊ u are two such classes, a functorially finite class lies strictly
between them. Take their two distinct unit directions θ,η. They cannot
be antipodal since both are strictly positive on the nonzero objects
of t. Every positive interpolation ψ between them is positive on the
nonzero objects of t and negative on the nonzero objects of u-perp.
Hence t ⊆ Tψ ⊆ u. The normalized arc contains a point of Σ because
the missing set is zero-dimensional. At that point Tψ is functorially
finite, giving both strict inclusions. These restrictions still allow
a nonempty set of missing directions.

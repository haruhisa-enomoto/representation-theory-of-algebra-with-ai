# Cofinal relative simples and an arc of stability walls at a missing ray

Date: 2026-11-18T18:43:18+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be E-finite with three ordinary simples over an algebraically
closed field. Suppose t is a non-functorially finite torsion class,
and write f=t^⊥. Every proper wide algebra model is brick-finite
in this setting. Indeed its intrinsic simples give a semibrick in
mod A. A three-element semibrick is the set of ordinary simples, so
a proper model has at most two simple classes. An infinite common-vector
semibrick in the model would give one over A by full exact embedding,
so the model is E-finite and the rank-two theorem applies.
Consequently t has a unique nonzero weakly separating unit weight θ,
which is missing from the fan and strictly separates the nonzero
modules in t and f. Two distinct comparable non-functorially finite
torsion classes have a functorially finite class strictly between
them. [Rank-three interpolation and the parametrization by missing
rays](2026-11-18-120645-missing-directions-and-finite-rank-maps-between-infinite-bricks.md#torsion-pairs-in-rank-three),
[rank-two finiteness](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md).

## One chain determines the whole torsion pair

Take any infinite chain of proper embeddings Bᵢ→Bᵢ₊₁ of f-relative
simples, or any infinite chain of proper surjections Dᵢ₊₁→Dᵢ of
t-relative simples. Then

    t = {}^⊥{Bᵢ : i≥1},           f = {Dᵢ : i≥1}^⊥,

respectively. In particular the first chain generates f as a
torsion-free class and the second generates t as a torsion class.
For the first assertion let t′={}^⊥{Bᵢ}, which contains t.
If t′ properly contains t, there is a functorially finite S with
t⊆S⊆t′. Use t′ when it is functorially finite, or apply interpolation
when it is not. An integral chamber weight for S is strictly negative
on all Bᵢ, which belong to S^⊥. Each nonzero Bᵢ₊₁/Bᵢ belongs to
t⊆S by relative simplicity. The values of the chamber weight on the
Bᵢ would form an infinite strictly increasing sequence of negative
integers. This is impossible. The second assertion follows dually,
or by noting that the ordinary kernels of the surjections lie in f.
A chamber for a class between T({Dᵢ}) and t would give an infinite
strictly decreasing sequence of positive integers on the Dᵢ.

Take now the two simultaneous sequences in the [opposite relative-simple
construction](2026-11-18-184140-embeddings-and-surjections-across-a-three-simple-nonfinite-torsion-pair.md). Their strict bounds Lᵢ=t∩{}^⊥Dᵢ
and Rᵢ=t∨T(Bᵢ) satisfy

    ⋃ᵢ Lᵢ = t = ⋂ᵢ Rᵢ.

Indeed Dᵢ∈Lᵢ₊₁ and every Rᵢ₊₁ is contained in {}^⊥Bᵢ. Use the two
generation assertions. Since the bounds are nested, every finite list
of objects in t eventually belongs to Lᵢ. Dually every finite list in f
eventually belongs to Rᵢ^⊥: the increasing union of these torsion-free
classes contains all Bᵢ and is itself torsion-free. In particular a
single pair of sequences suffices simultaneously for all finite lists.

## An embedded arc ending at the missing direction

Write αᵢ for the unit fan ray stabilizing {Bᵢ,Dᵢ} and γᵢ for the ray
stabilizing {Bᵢ₊₁,Dᵢ}. Each pair is maximal and is the entire simple
set of its semistable category. Join the rays in order

    α₁, γ₁, α₂, γ₂, α₃, …

by the shorter great-circle arcs on the unit sphere of weights.
Consecutive rays share one stable brick, Dᵢ or Bᵢ₊₁, respectively.
That brick is nonsimple, so a proper nonzero submodule has strictly
negative weight at both endpoints. Consequently the endpoints are
not antipodal, and all positive interpolations still stabilize the
shared brick. Every point on each arc is covered, since the rank-three
missing directions have zero finite semistable category. Each compact
arc meets only finitely many fan cones by local finiteness at its
covered points. [Maximal-semibrick weights](../../brick-conjectures/notes/2026-09-29-052403-stability-certificates-for-maximal-semibricks.md),
[finite stars in rank three](2026-11-10-234944-rank-three-finite-stars-and-planar-incidence.md).

Nonconsecutive segments are disjoint. An intersection would stabilize
their two labels. Labels from the same side have a nonzero map along
the chosen embeddings or surjections. For opposite-side labels, the
two zero diagonals in the Hom theorem allow joint stability only on
adjacent segments. Adjacent segments have exactly their common endpoint
in common, since a pair of these labels has a unique unit stability ray.
All endpoints are distinct, by the same maximality assertion.

These arcs tend to θ. Indeed Lᵢ⊆T_{αᵢ} and T̄_{αᵢ}=Rᵢ, while
T_{γᵢ}=Lᵢ and T̄_{γᵢ}⊆Rᵢ. For the first inclusion use
Lᵢ⊆t⊆{}^⊥Bᵢ and Lᵢ⊆{}^⊥Dᵢ. The last inclusion follows
because Bᵢ₊₁ is an extension of its t-quotient by Bᵢ. The two
equalities use the maximal-semibrick interval. The nesting shows
that every sufficiently late endpoint lies in the strict sign region
of any finite lists in t and f. Both inequalities persist along the
whole arc between two such endpoints. Every unit accumulation point
therefore weakly separates t and f, and uniqueness makes it θ.
Adjoining θ makes this a continuous injective arc from a compact
interval to the sphere, hence an embedded closed arc. All its points
except this last endpoint are on stability walls in the fan.

## Direct limits from opposite sides

Choose the indicated embeddings and surjections, let G=colim Bᵢ
in left A-modules, and let H=colim Dᵢ* in right A-modules, with
*=Hom_k(−,k). For every finite module M the first equality of
perpendiculars above is Hom_A(M,G)=0 exactly for M∈t.
Dually Hom_{Aᵒᵖ}(M*,H)=0 exactly for M∈f. Finite modules are
finitely presented, and the direct-system maps in both cases are
monomorphisms. Furthermore H⊗_A G=0. Tensor commutes with both
filtered colimits, and the diagonal (i,i) is cofinal in their
product. The vector-space dual of Dᵢ*⊗_A Bᵢ is Hom_A(Bᵢ,Dᵢ)=0.
In particular Hom_A(G,H*)=0, although both sequences determine
the whole finite torsion pair. These direct limits do not by
themselves supply an equal-class pair of finite modules.

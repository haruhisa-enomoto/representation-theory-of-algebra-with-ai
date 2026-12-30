# All relations among wide simples as indices of a generic brick

Date: 2026-12-22T18:02:06+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field k.
For a finite torsion pair (t,f) suppose h=f[1]∗t is
noetherian. Fix a nonsimple atom η of h, with associated
generic Aᵒᵖ-brick G, and put Δ=End G. For the smallest open
↓η and the punctured open ↓η∖{η} let 𝒮 and 𝒮₀ be their
Serre subcategories, with respective ordinary wide categories
W and W₀. Use k-duality D and put V=D W, V₀=D W₀.

**Theorem.** There is an exact sequence

    Δˣ  ──div──▶  K₀(V₀)  ──incl──▶  K₀(V)  ──θ──▶  ℤ  → 0.        (1)

Here θ is negative on nonzero V-subobjects of G, V₀ is
the θ-semistable category in V, and V has finitely many
simple types. The free abelian group of relations, i.e.
the image of div, has rank max(ℵ₀,|k|). Every element of
Δ algebraic over k has zero divisor if nonzero.

The divisor is computed by two **ordinary module**
quotients. For each nonzero relation choose z∈Δˣ mapping
to it. For every prescribed finite part of G we can choose
a finite submodule E in V containing that part so that

    Eᵢ = E+zE+⋯+zⁱE

are bricks in a common monobrick. For all large i the
two quotients

    E_{i+1}/Eᵢ ≅ C₊,        E_{i+1}/zEᵢ ≅ C₋

are constant up to isomorphism, nonzero and in V₀, with

    div(z) = [C₊]−[C₋]   in K₀(V₀).                            (2)

The choice of E for a given z can be arbitrarily large.
For a family of z one uses a single monobrick for all
the chains. In particular **every** such Δ contains
a copy of k(x), with no restriction on k. The exactness
argument below is a direct filtration proof of the
low-degree localization sequence in this case.

## The finite submodules

Recall the [finite supports](2026-12-22-112050-finite-wide-supports-at-noetherian-tilts.md),
[atom order](2026-12-22-112212-wide-intervals-and-atom-order-at-noetherian-tilts.md)
and [the wide categories for one atom](2026-12-22-113515-semibricks-forced-by-each-generic-atom-in-a-noetherian-heart.md).
The quotient 𝒮/𝒮₀ has finite length on all objects and
one simple type. Its length ρ gives an integral function
on K₀(W) via the cohomology isomorphism, and θ on V
is its negative after duality. By the same results V₀
is the θ-semistable category and all nonzero finite
V-subobjects of G in Ind V have strictly negative θ.
Here V has finitely many simples and V₀ has max(ℵ₀,|k|)
simple types. For the lower bound one uses the stable
family in the bounded Loewy subcategory in the cited
proof, **before** lifting to shifted simples.

Call a nonzero X in 𝒮 critical if ρ(X)=1 and it has
no nonzero 𝒮₀-subobject. Such objects are exactly the
monoform representatives of η in 𝒮. Indeed every
nonzero subobject of a critical object has rank one and
its quotient belongs to 𝒮₀. This gives monoformness and
the atom. Conversely η is absent from all proper quotients
of a representative and present in every nonzero subobject.
The representative thus has no 𝒮₀-subobject and becomes
simple in the quotient, since subobjects lift.

We use positive representatives P, meaning critical
degree-zero modules in t with every proper ordinary
submodule in f. Every critical object contains one by
the finite supports result. Every nonzero ordinary map
R→P of positive representatives is an epimorphism with
kernel in f, and hence an inclusion in h with quotient
(ker(R→P))[1] in 𝒮₀. In fact its ordinary image is a
nonzero torsion submodule and R has no proper submodule
outside f. The module G is the directed union of copies of
D P for positive representatives. Every D P embeds in G
by the same directed union formula starting at P.

Let ℰ consist of the V-subobjects E of G of θ-value −1.
It is cofinal on finite subsets and directed since the
copies in the preceding union have that value. If E⊆F
in ℰ then F/E belongs to V₀. Indeed its weight is zero
and any V-subobject lifts to one of F containing E, of
weight at most −1. For E⊆D P as above, D E is a nonzero
heart subobject of P since the ordinary kernel of P→D E
is in f. Thus D E is uniform. By the
[uniform dimension formula](2026-12-22-105931-uniform-dimension-and-simple-objects-in-the-opposite-ind-category.md)
we have

    Hom(E,G) = Δ · (E↪G).

Indeed the copy of the simple G[1] contributes at least
one to the uniform dimension one of D E. Thus every
nonzero map E→G is injective. The members of ℰ form
a monobrick up to isomorphism and are negative labels
at the ordinary finite class {}^⊥G. The class ℰ is
invariant under Δˣ, since Ind V embeds fully in modules.
If E,F∈ℰ have nonzero intersection then E+F and E∩F
both belong to ℰ by strict negativity and additivity.

## The index

For E,F∈ℰ set

    i(E,F) = [M/E]−[M/F]   in K₀(V₀)

using any M∈ℰ containing both. This is independent of M
by enlargement. It adds on triples and is invariant under
simultaneous translation by Δˣ. Hence div(z)=i(E,zE)
is independent of E and is a homomorphism as in (1).
Its image lies in the kernel by the ordinary isomorphism
E≅zE.

Take 0≠x∈G and choose E also containing x and zx.
Then every Eᵢ belongs to ℰ by the nonzero overlaps.
We have

    div(z) = [E_{i+1}/Eᵢ]−[E_{i+1}/zEᵢ].

The transition maps on the two quotients, given
respectively by multiplication by z and by inclusion,
are surjective, so both sequences stabilize up to
isomorphism. For algebraic z the stages stabilize and
the divisor vanishes. For transcendental z the powers
applied to x are linearly independent, so the jumps
stay positive. The two quotient dimensions agree.

## All relations occur

Identify K₀(𝒮₀) with K₀(V₀) by sending [Y] to
[D H⁻¹Y]−[D H⁰Y], and similarly for 𝒮 and V, using
the [Serre correspondence](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md).
Write B for K₀(𝒮₀) modulo the image of div. If two
inclusions of positive representatives R↪P in the heart
are given, their two cokernels have the same class in B.
Indeed embed D R in G. The two copies of D P in D R
are translates by the one-dimensional Hom formula. Their
index is the difference of the claimed classes.

Fix a positive P₀. To each critical X assign in B

    v(X) = [X/R]−[P₀/R],

using a common positive subobject R in the heart. Such
a subobject exists since X and P₀ represent the same
atom and we can shrink to a positive representative.
For independence of choices, take two such subobjects,
intersect their images inside X and shrink the intersection
to a positive one. This is possible by uniformity.
Restricting both inclusions in each pair to a smaller
common subobject changes neither difference. For the
two remaining inclusions in P₀ use the assertion about
positive representatives above. In particular for every
nonzero subobject Y⊆X,

    v(X) = v(Y)+[X/Y].

Every object in 𝒮 has a finite filtration by critical
objects and members of 𝒮₀. Lift a composition series in
the quotient and remove from each factor its largest
𝒮₀-subobject, which exists by noetherianity. Sum v
on the critical factors and the ordinary class in B on
the others. This is independent of filtration by common
refinement, since a refinement of a critical factor
starts, after deleting zero factors, at a nonzero
subobject and the rest is in 𝒮₀. The common refinement
can be taken by intersections and sums in the abelian
category. Splicing gives an additive function on 𝒮.
It restricts to the projection onto B, proving exactness
at K₀(V₀). The same filtrations and common subobjects
give exactness at K₀(V), since modulo K₀(𝒮₀) all
critical classes coincide and have rank one.

The two simple counts now give the rank assertion.
In particular a nonzero divisor is available even
over a finite field or an imperfect field. Formula (2)
describes every integral relation, with common extra
constituents on the two sides allowed.

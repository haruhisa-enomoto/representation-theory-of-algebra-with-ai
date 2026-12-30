# Translation and higher extensions between components

Date: 2026-12-20T16:16:04+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Take a finite connected acyclic wild quiver over an algebraically
closed field k. For any nonempty finite set J of regular components
use the [category of bounded tests for J](./2026-12-20-160924-a-complete-algebra-for-any-finite-set-of-components.md)

    B_J = N / ⋂_{C∈J} ker ω_C ≃ finite-dimensional discrete Ω_J-modules.

Let L_i be its simple for component i. Draw an arrow i→j if
Ext¹(L_i,L_j)≠0, allowing loops. Use Yoneda extensions in B_J.

**Theorem.** The graph is strongly connected. For a singleton
there is a loop. Every nonzero Ext¹ is countably infinite-dimensional
over k. More precisely, after fixing identifications on the simples,
precomposition by τ gives a free k[t,t⁻¹]-module structure on
each Ext¹, with t acting by that translation.

For every directed walk i₀→i₁→⋯→i_m of positive length, the products
of the corresponding degree-one extensions span a countably
infinite-dimensional subspace of Ext^m(L_{i₀},L_{i_m}). In particular
B_J has infinite homological dimension. For a single component
this holds between its unique simple and itself in every degree.
As soon as |J|≥2, B_J contains a fully faithful exact copy of
the finite module category of every finite-dimensional k-algebra.

## 1. Generators of the radical as a topological vector space

Write Ω=Ω_J, R=rad Ω, e_i for the component idempotents and
S_{i,p}=τᵖS_i. We use [the grid and window description](./2026-12-20-160823-finite-windows-and-maps-between-regular-components.md)
of morphisms. For each pair of integers p,q and each basis element

    f ∈ rad(S_{i,p}, S_{j,q})

of the categorical radical in finite quiver representations,
choose compatible lifts for n large of the form

    X_i[−n,p] → X_j[q,n]                                              (1)

whose restriction and projection to the indicated quasi-simples
is f. To check existence let l=−n be smaller than both indices
and r=n larger than both. The rank of the restriction-projection
map to Hom(S_{i,p},S_{j,q}) is

    h(p,q) − h(p−1,q) − h(p,q+1) + h(p−1,q+1),

where h(x,y)=hom(X_i[l,x],X_j[y,r]). To see this, for p<r
the correction in h(p,q) from (3) of the window note is
the number of integers in [l,p]∩[q,r] when i=j. The correction
for hom(S_{i,p},X_j[q,r]) is exactly 1_{q≤p} when i=j, since
the right endpoint exceeds p. Subtraction therefore gives

    h(p,q) − h(p−1,q) = hom(S_{i,p},X_j[q,r]).

In particular restriction is always onto for these choices.
The same holds with q replaced by q+1. The rank formula above
now follows and gives hom(S_{i,p},S_{j,q})−1_{i=j,p=q}.
In the exceptional case the projection cannot give a unit, since
that would split the proper projection to S_{j,q}. This proves
existence at each finite stage.
Compatibility as n grows means restriction on the left and
projection on the right. All the conditions form a finitely
solvable system of linear equations by taking a common larger n,
so simultaneous lifts exist by linear extension.

Project the full source onto X_i[−n,p] and include X_j[q,n] in
the full target. This defines a compatible element

    u_f ∈ e_j R e_i.

Indeed finite matrices of this form give compatible values in
all windows, and each map between the full intervals is radical,
factoring through a shorter interval. A useful exact zero rule is

    u_g u_f = 0   if the target index q of f exceeds
                      the source index of g.                          (2)

It follows by projecting the included interval, using the grid.
Multiplication is computed on common surrounding intervals.

Together with the diagonal idempotents these elements give
coordinates on Ω as a topological vector space. To see this,
a window W_{ji}(a,d), a≤d, only sees the entries p≥a, q≤d.
There are finitely many by the uniform Hom bound. These entries
are independent. In a putative relation among the u_f take a
largest p occurring, then a smallest q for that p, and restrict
and project at p,q to recover the chosen coefficients. This
operation still makes sense for p>q by using a sufficiently large
surrounding interval. If i=j, the identity adds an independent
coordinate for all sufficiently large windows, since these control
a test nonzero at i, where a sum of radical maps cannot give
the identity. Dimension formula (2) of the window
note gives exactly the count of radical entries plus 1_{i=j}.
Thus on a cofinal sequence of windows these are bases. In
particular the u_f span a dense subspace of the radical.

## 2. Translation and the first extension spaces

For the finite images E_G of Ω the semisimple subalgebra is
split by the nonzero component idempotents. We may work cofinally
with all idempotents nonzero. Every finite diagram of discrete
modules factors through a common E_G. Yoneda extensions and
equalities between extensions therefore give

    Ext^m_{B_J} = colim_G Ext^m_{E_G}

on the fixed simples, since an equivalence of extensions uses
a finite chain of maps. There is a countable cofinal sequence
of ideals ker(Ω→E_G) by the two comparisons with windows.
All these extension spaces are at most countable-dimensional.

Writing (−)° for continuous dual to discrete k we have

    Ext¹(L_i,L_j) = (e_j R e_i / e_j closure(R²) e_i)°.                (3)

Indeed a length-two extension in an idempotent-compatible basis
has its radical action given by a linear functional killing
products. Conversely that rule defines the module. Splittings
of the underlying graded spaces do not change the functional,
and Baer sum adds them. In particular every nonzero class is
detected on some u_f. The graph is strongly connected because
all corners of Ω are nonzero, hence so are all corners of a
common finite image. In a finite-dimensional basic algebra the
radical is nilpotent, and modulo its next power every radical
power is spanned by products of lifts from the first radical
layer, with intermediate idempotents inserted. This gives paths
of arrows, which remain arrows by (3). For a singleton the corner
is infinite-dimensional, so a nontrivial finite image gives a loop.

Precomposition with ordinary τ induces an exact autoequivalence
of B_J preserving every simple by its multiplicities. As in the
[arrow category](./2026-12-20-153410-the-category-on-the-open-segment-is-a-category-of-arrows.md), τ and its inverse on regulars
are coherent functors on modules by the Ext descriptions. The
comparisons τ⁻τ→1 and 1→ττ⁻ from derived translation and
truncation are isomorphisms on regulars. Thus they give inverses
after passage to this quotient. Membership in N is preserved
by both shifts by the two endpoint formulas. After choosing
isomorphisms on the simples, write t for the induced action on
(3). No equivariant choice of the meshes is required.

For any λ in (3) there is a constant c_λ such that

    (t^h λ)(u_f)≠0   ⇒   |p+h|, |q+h| ≤ c_λ.                          (4)

Represent the middle object by G in N, with its regular
presentation from the [bounded test note](./2026-12-20-160705-bounded-tests-detect-finite-support-in-wild-type.md).
A nonzero coefficient requires that G after precomposition by
τ^h act nontrivially on (1) for large n. For p+h sufficiently
negative the first object gives zero since Hom(L,−) vanishes
on all its translated layers. For q+h sufficiently positive the
second gives zero by D_k Hom(−,τW). Finally q≥p−c uniformly on
the finite list by the Hom bound on S_{i,p},S_{j,q}. This gives
(4) independently of h.

Put D=k[t,t⁻¹]. The maps

    λ ↦ Σ_{h∈ℤ} (t^h λ)(u_f) t^(−h)

are D-linear with values in D by (4) and jointly injective by
density. A countably generated D-submodule of a product of
copies of D is free. Indeed intersect it successively with the
spans of its first n generators over the fraction field inside
the product of fraction fields. Each intersection embeds by
finitely many coordinate projections in a finite free module,
so is finite free over the PID D. Successive quotients are
torsion-free and finitely generated and hence free, so the
inclusions split. This proves the assertion on Ext¹, including
the dimension of every nonzero space.

## 3. Products

We recall the degree test used here. For successive classes
λ_s in (3) and radical elements u_s in the corresponding corners
with u_{s+1}u_s=0, evaluation on the ordered tuple gives on their
Yoneda product the value

    λ_m(u_m) ⋯ λ₁(u₁).                                                (5)

It is a linear functional on the extension group. In a common
finite quotient E write E=D₀⊕J₀ for the idempotent algebra
and the radical. Resolve L_{i₀} by the reduced relative bar
resolution with terms

    E ⊗_{D₀} J₀^{⊗_{D₀} s} ⊗_{D₀} L_{i₀}.

The differential multiplies neighboring entries with alternating
signs, the last radical action being zero. The terms are projective
by semisimplicity of D₀ and the usual contraction inserts 1 on
the left after projecting the first entry to its radical part.
After applying Hom into a simple, coboundaries vanish on the
indicated tuples by the zero products. Splicing is concatenation
of cochains, as is seen by lifting a degree-one cochain on the
rightmost radical factor to the remaining free terms, giving (5)
with the concatenation convention. The bar maps induced by
quotients apply the quotient to each entry and lift the identity
on the simple, so these evaluations are compatible in the colimit.

Choose a nonzero class along each edge of the walk. Translate
the classes independently so the strips of indices in (4) are
disjoint, with the first strip farthest to the right, the next
to its left and so on. For each choose a detecting u_f. Then
all neighboring products vanish by (2), and (5) detects the
product. Keeping the last m−1 choices fixed, move the first
strip farther right through infinitely many pairwise disjoint
positions. Its detecting elements vanish on all the other first
classes by (4). This gives infinitely many independent products.
The countable upper bound finishes the proof.

## 4. Embeddings

For any nonzero arrow, arbitrarily many independent functionals
in (3) give continuous quotients onto the algebra with those
parallel arrows and all length-two paths killed. Retain just
the indicated vertices and use the diagonal coordinates and
the chosen functionals. This is multiplicative since the
functionals kill R², and surjective by their independence.
For a single vertex this gives local algebras with arbitrary
radical dimension and radical square zero.

For at least two vertices, strong connectivity gives an arrow
between distinct vertices. Thus we obtain any number of parallel
arrows with no further relations. Restriction embeds the finite
representations of the corresponding Kronecker quiver fully
faithfully and exactly. A finite-dimensional k-algebra with r
generators embeds at the level of finite modules by taking two
copies of the underlying space and the r+1 arrows given by
the identity and the generators. This proves the last assertion.

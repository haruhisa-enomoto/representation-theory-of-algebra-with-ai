# Radical filtrations on irreducibles and reflection functors on defects

Date: 2026-12-16T11:33:51+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. What the integer cover is measuring

Let C be finite extriangulated with the hypotheses of
[the costable proof](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md). Let B be closed under both deflations
and inflations. Take an AR extriangle in B

    a ──l──→ M ──p──→ y ⇢ δ.

Write F and G for its contravariant and covariant defects in C,
and n = 1 + Loewy length of F. Use J for the radical of C. The
radical of B is the restriction of J, but its higher powers may
be smaller. On the space of irreducibles in B use the decreasing
filtration

    L^d Irr_B(x,y) = image of J^d(x,y) in Irr_B(x,y)     (d ≥ 1).

The following results describe the degrees in the restriction of
the graded matrix K = 1 − t A + t² U of C. Here A is the symmetrically
valued arrow matrix and U records translation pairs.

* Each arrow degree on a matched column or row is the degree of this
  filtration. More precisely (1) below gives every multiplicity.
* The AR pairing between Irr_B(a,x) and Irr_B(x,y) is a perfect
  filtered pairing with complementary degrees summing to n. This
  holds for the actual pairing supplied by the extriangle.
* Over a field with all residue division algebras equal to the field,
  the reflection calculation for a → y lifts to actual reflection
  functors. The representations at successive cuts consist of two
  adjacent radical layers of F with their irreducible maps. Every
  one is exceptional. A vertex passed over without reflection has
  zero space before and after, and the dimension facing it is an
  arrow multiplicity of the restricted mesh.

Thus both the degree in the integer cover and the reflection of a root
can be read directly from the very same functor. The AR pairing
assertion uses the actual extriangle. The arrow formula and the
reflection construction work also for the
[local second-translation hypotheses](2026-12-16-113047-a-local-second-translation-test-for-the-graded-theory.md), using the projective
category for C and the induced simple for F.

## 2. The filtration on the middle

Write c_x for the length over the base of the residue division ring
D_x, and S for the Schur complement retaining B. Then for x in B

    S_xy = δ_xy + δ_ax t^n
           − Σ_{d≥1} length(gr_L^d Irr_B(x,y)) t^d / √(c_x c_y).     (1)

The row at a has the dual formula. The block with unmatched row
*and* unmatched column is not part of this assertion.

In fact choose a minimal source u_x : x → θ⁻x of C, by lifting bases
of the irreducibles if necessary. There is an isomorphism

    F(θ⁻x) → Irr_B(x,y),           [v] ↦ [v u_x].                    (2)

Indeed F is the representable at y modulo maps factoring through B
with radical last map to y. Composing any such map with u_x gives
an element of rad_B². This proves well-definedness. Surjectivity
follows by factoring the first radical map. Moreover the image of
rad^{d−1} F(θ⁻x) is precisely L^d by factoring the first of d
radical maps.

To see injectivity and the degrees, multiply K by the eliminating
column h_y of [the defect theorem](2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md). Recall that its coordinate
at z in degree j is the length of the j-th radical layer of F at z
divided by √(c_z c_y). At x in B, the identity term contributes
δ_xy. The positive translation term contributes δ_ax t^n by the
row-column identity there. Indeed translating h_y back gives the
eliminating row at a, reversed in degree, whose only entry on B
is the unit at a. For the arrow term the weight from x to z is
the multiplicity of z in θ⁻x times √(c_z/c_x). Thus the coefficient
to subtract in degree d is

    length(gr^{d−1} F(θ⁻x)) / √(c_x c_y).

Summing these lengths gives the length of Irr_B(x,y) by the middle
multiplicity assertion of the defect theorem. This proves injectivity
in (2), hence (1). The argument only evaluates finite columns.
Dually there is the corresponding isomorphism from G(θ⁺x) onto
Irr_B(a,x), with θ⁺x → x the sink of C.

## 3. The actual AR pairing is filtered

For f in Irr_B(x,y) and g in Irr_B(a,x) write representatives
as p r and s l respectively. Their pairing is the class of s r
in D_x. This is well defined and perfect over D_x because r and s
identify the two spaces with the column and row of multiplicity
coordinates at x in M, by minimal almost splitness.

We claim

    ⟨L^e Irr_B(a,x), L^d Irr_B(x,y)⟩ = 0              if d+e > n.    (3)

We first record a property of the defects. If v : z → y belongs
to J^i and w : a → z′ belongs to J^j, then

    w_* v^* δ = 0                          if i+j ≥ n−1.             (4)

Indeed the contravariant defect of v^*δ is a subfunctor of rad^i F,
by the natural embedding of defects in the extension functors.
Under the exact defect duality Δ its covariant defect is the
corresponding quotient of G = ΔF. The kernel contains

    ker(G → Δ(rad^i F)) = Δ(F / rad^i F) = soc^i G,

where the last equality is the elementary exchange of radical
and socle by duality. The class of w in G(z′) belongs to rad^j G,
which is contained in soc^i G under the bound, since G has Loewy
length n−1. Its image in the other covariant defect is precisely
w_* v^*δ. This proves (4).

Now take f = v b and g = c w, where b : x → z and c : z′ → x are
radical, and v,w belong to J^{d−1}, J^{e−1}. Sums of these suffice.
Realize v^*δ by a → M′ → z with maps l′,p′, and let h : M′ → M
complete the pullback morphism of extriangles over v. There is a map
t : x → M′ with p′ t = b and h t = r. Indeed b^* v^* δ = 0 since
v b = p r. Lift b first and adjust along l′, using the weak kernel
property at M. By (4), w extends to a map w′ : M′ → z′. Hence
s h − c w′ vanishes on l′, so equals u p′ for some u. It follows
that

    s r = c w′ t + u b

is radical. This proves (3). By (1) and the reversed row-column
identity the successive quotients in degrees e,d with e+d = n have
equal dimensions over D_x. Together with perfection this proves
that the induced pairings in complementary degrees are perfect.
Equivalently the annihilator of L^d on the other side is L^{n+1−d}.

## 4. Two adjacent layers give a reflection functor

Assume now the split field hypothesis of §1. Put a at time 0 and
y at time n. Write

    H_i(z) = (rad^{n−i} F / rad^{n−i+1} F)(z)

for 2 ≤ i ≤ n and zero otherwise. In particular H₂ is one-dimensional
at σa = τ_C⁻¹ a and zero elsewhere, and H_n is one-dimensional at y.
These statements agree also when n = 2. Arrows z → v give maps
H_{i+1}(v) → H_i(z) by the radical action, independent of their lifts.

For x outside B and 1 ≤ i < n the following sequence is exact:

    0 → H_{i+2}(σx) → ⨁_{x→z} H_{i+1}(z) → H_i(x) → 0.             (5)

Use one copy per irreducible arrow and omit the first space if
σx is undefined. The maps come from the mesh of C starting at x,
or just the source map if x is injective. The second map is onto
by radical factorization. For the first map use the rigidity
rad^d F = soc^{n−1−d} F proved in [the defect theorem](2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md).
Indeed if an element in layer d at σx maps to zero in layer d+1
on each incoming irreducible, all incoming radical maps take a lift
into rad^{d+2} F. For d ≤ n−3 this places the lift in
soc^{n−2−d} F = rad^{d+1} F. At the last layer the only possible
nonzero space is at σa at time two, and i ≥ 1 prevents this case.
Thus the first map is injective. The composite is zero by the mesh
relation and dimensions add by (K h_y)_x = 0. This proves (5).

Here are the details of the quiver on which to read (5). In the
height lift, a colour is a chain of paired occurrences

    (x,j) → (σx,j+2) → ⋯

continued also backwards whenever possible. Take the finite set of
colours meeting [0,n] and the graph of
[the reflection representation, §2](2026-12-16-104941-what-the-reflections-remember-about-restriction.md#2-local-data-for-reflections)
on them. An edge consists of the parallel arrows of the corresponding
multiplicity. Every colour has a time parity. Adjacent colours have
opposite parities. Whenever they occur at consecutive heights, the
corresponding arrows occur there by mesh rotation. Choose bases in
the irreducible spaces compatibly along the lift. A basis on one
edge determines the dual basis on its next rotation via the AR
pairing. Such choices propagate without cyclic constraints because
rotation advances height. Equivalently one works with the arrow
spaces and their duals. Only the relations modulo the third radical
power are used on layers.

Just before height i, for 1 ≤ i ≤ n, orient all edges from the parity
of i+1 to that of i. On each colour use the spaces H_i and H_{i+1}
at its occurrences of those heights, using zero at an absent
occurrence. Each colour uses only one of these heights. Use the
arrow maps above. This is a representation of a bipartite quiver.
Its dimension vector is precisely the root in the transport formula
of [§3 of the comparison](2026-12-16-104941-what-the-reflections-remember-about-restriction.md#3-transport-through-the-eliminated-vertices):
a pair crossing the cut has its end at one of these two heights,
and the eliminating row coefficient at its start equals the h_y
coefficient there at its end.

At an occurrence x outside B at time i, the space H_i(x) is a sink
space. All its nonzero adjacent spaces are in the middle of (5).
Replacing H_i(x) by the kernel in (5), and reversing its arrows
by the components of the inclusion, is the positive reflection
functor of [Bernstein–Gelfand–Ponomarev](https://doi.org/10.1070/RM1973v028n02ABEH001526).
For the kernel convention see also
[Krause, *Representations of quivers via reflection functors*](https://arxiv.org/abs/0804.1428v2)
(source lines 675–780).
The result is exactly the new space H_{i+2}(σx) with its radical
action. All such reflections at a fixed height commute.

The remaining vertices of this parity have zero space on both sides
of the step. Indeed a nonzero H term requires a paired predecessor
by the endpoint identity. For a skipped occurrence in B strictly
between a and y, neither the occurrence nor one starting there
can contribute by the pinned column and row on B. Thus reorienting
the remaining edges only changes arrows incident with zero spaces.
At a skipped x in B, (2) shows that the sum of the adjacent dimensions
counted with multiplicity is exactly

    dim gr_L^{n−i} Irr_B(x,y).

This is the number of arrows detected at that height by minus twice the
inner product in the reflection calculation.

The representations start at the simple at the colour of a and end
at the simple at the colour of y. Each intermediate representation
has endomorphism ring k, since on the surjective sink maps the
kernel step has the inverse cokernel step. Reorienting at a zero
space has no effect on the endomorphism ring. The quadratic form

    Σ_v d_v² − Σ_{edges v,w} d_v d_w

of their dimension vectors is one, by (5) and the reflections.
The usual two-term computation for a quiver gives this form as
dim End minus dim Ext¹. Indeed a self-extension splits on vector
spaces and is given by one off-diagonal block per arrow modulo
changes of splitting at each vertex. Thus every intermediate
representation has zero self-extension as claimed.

## 5. One braid in type A₃, and unbounded degrees in type A

Take representations over a field of

    1 → 2 ← 3 ← ⋯ ← m,             m ≥ 3.

Write V_j for the interval [1,j] and S_i for the vertex simples.
The indecomposables are the intervals. For this orientation one can
see it by choosing a basis at 2 adapted to the flag of images from
the long arm and to the image from 1. Choose at each flag step a
basis of its intersection with this last subspace first and extend.
Lift the resulting bases successively along the long arm, taking
the lifts in each prescribed higher image and completing bases of
the kernels in the same way, and lift on the short arm. This splits
the diagram into intervals.

Let B be the modules supported on 1,2. Its AR sequence is

    S₂ → V₂ → S₁.

The ambient contravariant defect is one-dimensional exactly on

    V₃ → V₄ → ⋯ → V_m → S₁

with the displayed maps acting nontrivially. Indeed only intervals
starting at 1 can map nontrivially to S₁, and V_j for j ≥ 3 cannot
map nontrivially to V₂ because of the arrow 3 → 2. Between the V_j
for j ≥ 3 the nonzero maps are scalar inclusions in the displayed
order. Thus this defect is uniserial of Loewy length m−1. The
restricted column at S₁ is

    e_{S₁} − t^{m−1} e_{V₂} + t^m e_{S₂}.

The same small AR sequence in B can have arbitrarily large degree
in the ambient category.

For m = 3 use the following slice of the lift, where C,L,R are the
three colours.

    time     0         1           2        3
             S₂        V₂          V₃       S₁
             C         R           C        L
                       [2,3]                S₃
                       L                    R

The two vertices at time 1 map into V₃ and V₃ maps to both
vertices at time 3. The meshes end at V₃,S₁,S₃ with starts
S₂,[2,3],V₂ respectively, directly by the interval maps.
In the restriction, (5) first reflects at L and then at C.
The three slice representations are

    simple C  →  the dimension-(1,1) interval on C,L  →  simple L.

For the quotient-closed {V₂,S₁}, the bijection gives the
submodule-closed {S₂,V₂}. It moves the omission S₂ to S₁ and
leaves the omissions outside B in place. In the displayed interval
ending at S₁, ordering S₃ after it, the two words on the internal
omissions give exactly

    C L C = L C L.

The new AR translate, the two-layer defect and the braid are three
ways of seeing the same calculation.

## Canonical implications

For the matched part of the restricted mesh the entire grading is
intrinsic. In the split case each transported root is realized by an
exceptional representation of a slice quiver, and the changes of root
are the reflection functors on consecutive radical layers of the
induced simple. This explains both the integer lift and the Coxeter
calculation in terms of the categorical recursion.

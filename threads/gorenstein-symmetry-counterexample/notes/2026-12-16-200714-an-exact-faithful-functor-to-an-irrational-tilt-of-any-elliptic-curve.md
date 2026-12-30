# An exact faithful functor to an irrational tilt of any elliptic curve

Date: 2026-12-16T20:07:14+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

The hyperbolic lattice action in the counterexample is realized
by an actual functor to an elliptic curve. Its two elementary
matrices come from a spherical twist and tensoring with a line
bundle. The functor is faithful on the heart. On complexes it
detects zero objects and forgets higher extensions.

Use the [five-level construction](2026-12-12-gorenstein-symmetry-simplified-proof.md)
over an algebraically closed field k of any characteristic.
The ordinary embedding is F, the heart 𝓗 is the union under
F and Φ is the twist acting on stage zero by F. Write

    v(X) = (p(X), b(X)) = (source dimension, dimension off the source),
    v(F X) = g v(X),             g = [ 1    1  ],
                                     [ σ   1+σ ]
    λ + 1/λ = σ+2,        λ>1,             θ=1−1/λ.

Here σ is the total common multiplicity off the source.
Extend v to 𝓗 by g⁻¹. Let E be any smooth elliptic curve
over k. For this note E denotes the curve. Use the tilted
heart

    𝓐_θ(E) = ⟨ Coh_{<θ}(E)[1], Coh_{>θ}(E) ⟩

in Dᵇ(coh E), with the bounds on every slope factor and
torsion of slope ∞. Put

    S = (− ⊗ L⁻¹) T_O,             deg L=σ,

where T_O is the spherical twist around the structure sheaf.
One may prescribe L. Put N=4σ.

**Theorem.** There is a k-linear exact faithful functor

    B : 𝓗 → 𝓐_θ(E),           B Φ ≃ S B,                              (1)
    (rk,deg)(B X) = N (−p(X), b(X)).

The old simple S_p goes to Oᴺ[1]. Every other old simple goes
to the same sum of N distinct point sheaves. The points can
avoid any prescribed finite list of nonzero pairwise differences
as well as any prescribed finite set of points.

There is a conservative t-exact enhanced functor with this
action on hearts and the same equivariance on each of

* Dᵇ(𝓗),
* the triangulated union along any dg matrix lift f of F
  on the finite-total category of a smooth connective L₀
  with H⁰L₀=A,
* the triangulated union 𝓥 for the [tensor algebra construction](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md)
  with its sufficiently large shift d.

In the last case the Serre functor of 𝓥 goes to S[d].
The image thickly generates Dᵇ(coh E). In contrast, the
heart functor is not full and the higher functors can kill
nonzero morphisms. There is no assertion that B preserves
all semistables.

The positive rank ρ on 𝓗 becomes (deg−θ rk)/N. The other
coordinate w of the [stability charge](2026-12-16-111239-a-pseudo-anosov-serre-functor-and-harder-narasimhan-filtrations.md) becomes
(deg+(λ−1)rk)/N. The alternating form J=b p′−p b′ is

    J(X,Y)=χ_E(B X,B Y) / N²,                                         (2)

by Riemann–Roch. Over ℂ the recipient heart is equivalent
to holomorphic bundles on a noncommutative two-torus with
real multiplication. Thus the rank, the form and the dynamics
all have the same categorical explanation.

## 1. Two resolutions on the curve

The proof uses just a part of the [path prescriptions](2026-12-12-gorenstein-symmetry-simplified-proof.md#the-paths-needed-in-part-3).
It helps to start with the required geometry. Take distinct
points indexed by a set Ω of size N, also writing q for a
point. Put

    U=⊕_{j∈Ω} O,       T=⊕_{q∈Ω} k(q),       K=⊕_{t∈Ω} O(−t).

The letters T and K only denote sheaves in the proof. Write
a superscript minus for tensoring by L⁻¹. There will be
surjections

    φ_p:U ↠ T^σ,        φ:U ↠ T^σ ⊕ T

with kernels U⁻ and K⁻ respectively. Call their common
output positions y, using the same σ names as for F, and
the last output of φ the extra position.

For a matrix H:U→T the twist and tensor product give an
isomorphism of spaces

    τ : Hom(U,T) → Ext¹(U⁻,K⁻).                                      (3)

Indeed T_O(O)≃O and T_O(k(t))≃O(−t)[1] by the evaluation
triangles. Use the same identification for each copy of O.
In particular τ identifies corresponding matrix entries up to
a nonzero scalar depending only on the row. For each common
output y put

    R_y(H)=τ⁻¹ ∂(−ι_y H |_{U⁻}),                                      (4)

using the inclusion U⁻→U for φ_p, insertion into position
y and the connecting map for φ into Ext¹(U⁻,K⁻).

Select one common position b₀ and sixteen more positions D,
namely b_L and the set D of the path prescriptions. We will
construct φ_p,φ so that

    ∑_{y∈D} R_y(ker(1−R_{b₀})) = Hom(U,T).                            (5)

First we explain why this linear identity is the whole
compatibility needed.

## 2. From (5) to the action on objects and maps

For a tuple of paths h out of p to the other vertices
write h(X):X_p→X_off, with X_off=⊕_{i≠p}X_i. We seek a
single matrix of such paths d with coefficients in Hom(U,T)
and set

    B₀ X = cone( U⊗X_p ─d(X)→ T⊗X_off ).                              (6)

Here the source of the displayed arrow lies in degree −1
in the cone. Use the individual unit paths g_{y,i} and the
extra path E₀ (called E in the path prescriptions). Start
with the sum d₀ of the following tensors of matrices and paths.

* For old label p give g_{y,p} the coefficient at y of φ_p.
* For every old label i≠p give g_{y,i} the coefficient at y
  of φ. Give E₀ its extra coefficient.

In F X the source is X_p⊕X_off. The direct sum off the
source is σ copies of this sum together with X_off, using
the exchanged coordinates of the prescription. Thus d₀(F X)
is block diagonal with maps φ_p and φ on the two labels
p and off, tensored with X_p and X_off.

Write each coefficient of d₀ at a path h as ∑_{y∈D}R_y(H_y)
with H_y fixed by R_{b₀}, using (5). For each summand add
to d₀ the term H_y ℓ_{h,y}, choosing the path with

    F(ℓ_{h,y}) = ℓ_{h,y}[b₀] + h[y].                                  (7)

The brackets mean the single entry from old p into the
indicated common position on the old output label, summed
over the components of a tuple. This is the prescription
for l with scalar zero. It applies to all the h just used.
Call the resulting matrix d. Linearity suffices, without any
independence requirement on the ℓ.

Now d(F X) has the form

    [ φ_p⊗1     0   ]
    [   A_X    φ⊗1  ].

It is surjective. Its kernel is an extension of U⁻⊗X_p by
K⁻⊗X_off of class ∂(−A_X|_{U⁻⊗X_p}), by pullback of the
sequence of φ. Applying τ⁻¹ to the coefficient part sends
the term of (7) at y to R_y(H_y)h(X) and the term at b₀
to H_y ℓ_{h,y}(X). Thus this extension class is exactly
τ(d(X)), entry by entry.

On the other hand S of (6) is the cone of this class
U⁻⊗X_p→K⁻⊗X_off[1]. Hence B₀ F≃S B₀. This comparison
is natural and enhanced. In detail, (6) is a cone of maps
of kernels on the vertex evaluations. For the triangular
matrix the same elimination computes the cone by the two
diagonal cones and the map between them given by (4).
This follows also by rotating the pullback triangle for
φ. One can do it before evaluating, with the off-diagonal
entry a sum of fixed sheaf maps tensored with individual
paths. Equality in (3) is equality in degree-one cohomology
of the complexes of maps on the curve. Choose homotopies
for the finitely many coefficient equalities. Tensoring them
with the path actions identifies the two cone functors.
Thus the comparison does not use an object-dependent choice
of representatives of extensions.

## 3. The divisors and the linear algebra proving (5)

Use four groups indexed by (ℤ/2)² with independent translations
a,b of order two. Divide each group into two colors of sizes

    n₀=⌊σ/2⌋,                  n₁=σ−n₀.

Choose disjoint reduced divisors P_{i,e} of n_e points for
each group i and color e=0,1. For each color use one fixed
line bundle, the product of the two being L. Write G_i for
the union of the two colors in group i. All G_i are divisors
for L. For a point t in group i of color e put

    D_t=P_{i+a,e}+P_{i+b,1−e}.

This too is a divisor for L. It omits t. Each point q occurs
in exactly σ of the D_t, and q∈D_t iff t∈D_q.

All choices of points are possible over k. In any of these
linear systems of degree at least three, containing a fixed
point has codimension one and containing a fixed length-two
subscheme has codimension two by Riemann–Roch. Thus even
allowing a single parameter for a moving double point or
a moving pair of a prescribed nonzero difference leaves a
proper closed locus. Choose the eight divisors successively.
The construction uses σ≥8, far below the multiplicity in
the example.

On summand j of U use the quotient by the divisor G_i for
j in group i to define φ_p. Each point receives σ values,
which we identify with the common positions. Its kernel on
that summand is L⁻¹ included by a section s_i cutting out G_i,
the same section throughout that group. On summand t of U
use the quotient by D_t+t for φ. Send the value at t into
the extra position, and route the σ values at q coming from
t with q∈D_t through an arbitrary invertible scalar matrix
into the common positions at q. Write B^y_{tq} for the inverse
coefficients, sending the y value at q to the t summand,
zero for q outside D_t. This gives exactly K⁻ as kernel.

In row t and column j, j in group i, (4) now reads

    R_y(H)_{tj} = ∑_{q∈D_t} c_{tq} B^y_{tq} s_i(q) H_{qj},            (8)

in fixed trivializations, with all c_{tq} nonzero and independent
of j and y. Indeed tensor the extension sequence on summand t
by L. The connecting map from the q component to H¹(O(−t))
is nonzero. The latter space has dimension one. In the cokernel
of evaluation of sections of L on D_t+t the single q vector
survives, since a section vanishing on the other σ points
would belong to the degree-zero line bundle O(q−t), which
is nontrivial. This proves the claim, including the minus
sign and the row scalar in the choice of c_{tq}.

Match all points in pairs (q,q′) from distinct groups with
q′∈D_q as follows. In each block reserve m=⌊σ/4⌋ points
to match with the opposite color in the group translated by
b. Match the remaining points with their own color in the
group translated by a. These matches exist by equality of
the corresponding sizes. In every block at least m points
use each of the two possible neighboring groups.

Choose the b₀ column of the inverse at q supported just on
its matched point q′, with a nonzero scalar. The two scalars
of a pair can be chosen to give a fixed vector of the
two-by-two off-diagonal operator in (8) for a specified
group i disjoint from the pair. To make the required fixed
vectors for **all four groups**, we now specify this choice
more precisely.

For each two blocks matched in part, distribute their
matched pairs as evenly as possible between the two groups
missing from them. For a pair assigned to i choose the two
scalars so the two off-diagonal entries in (8) are both 1
in columns j of group i. This uses s_i(q),s_i(q′)≠0.
Then the column vector e_q+e_{q′} in any such column j
gives a matrix fixed by R_{b₀}.

Fix i. For one column of group i, apply the sixteen operators
R_y to these vectors, taking one column of results per pair
and y. Each entry at row t is an arbitrary scalar wherever
q or q′ lies in D_t. Indeed the variables B^y_{tq} there
have nonzero factors in (8). They are independent across
these output rows, pairs and positions before requiring
invertibility of the matrices at the points.

Every row sees at least 2⌊m/2⌋ pairs assigned to i. To check
this, write h for the group of t. The two blocks in D_t are
in groups h+a and h+b, which cannot match each other. If
neither group is i, each block has at least m points matched
to a group different from i, giving at least ⌊m/2⌋ assigned
pairs there. If one of the groups is i, the other is i+a+b.
Both of the latter block's possible partner groups differ
from i, so it alone supplies the two contributions.

A pair sees at most 2σ rows. Counting incidences shows that
every set of rows has at least its own size of neighboring
columns, since each pair gives sixteen columns and

    16 · 2⌊m/2⌋ ≥ 2σ                 (σ≥8).

The marriage theorem gives full row rank generically. The
four rank conditions and invertibility at every q hold
simultaneously. Each is a nonempty open condition on the
remaining inverse entries, and the b₀ column is already
nonzero at each q. This proves (5) over any algebraically
closed field. It also proves that the choices can be made
over a finite extension when the input curve and five levels
are over a finite field.

## 4. Descent to the union

On (rank,degree), S acts by

    [ 1    −1  ].
    [−σ    σ+1 ]

The fractional action on slopes fixes θ. The autoequivalence
therefore preserves the indicated tilted heart up to shift,
and the shift is zero since O[1] goes to L⁻¹[1] and both
belong to the heart. See the precise sources below.

The functor (6) carries every module to that heart. The kernel
of d(X) is a subsheaf of a trivial bundle so has upper slope
at most zero. Its cokernel is torsion. Short exact sequences
give triangles by the construction with cones. Hence the
functor on the heart is exact. Its class is as stated by
counting the two terms. It kills no nonzero object, and so
is faithful by taking images. Now use S^{−i}B₀ at stage i
and the enhanced comparison of §2. This gives (1) by the
colimit description of 𝓗 and Dᵇ(𝓗).

For a lift on L₀ use in (6) the vertex complexes and choose
closed degree-zero lifts of the paths. Two lifts of a path
differ by a boundary, giving a homotopy of natural maps between
these evaluations. This applies to the paths after matrix
substitution too. Thus every coefficient comparison in §2
still holds in the enhanced functor category. For the tensor
algebra first restrict to L₀, using U_res v≃f U_res in
[the tensor formula](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md) for the new embedding v. In
each case restriction to the finite-total category takes
values in Dᵇ(coh E). These functors are t-exact since they
preserve the bounded hearts and conservative since the heart
functors detect zero. The comparison once again defines the
functor on the union. Sequential compatibility uses only
the one comparison and its iterates. The Serre functor there
is the twist followed by [d].

By taking summands the image generates O and k(q) for at
least one q. The elementary modification sequences generate
all O(jq) for integral j. To see that these suffice, present
any coherent sheaf by two finite sums of these lines, using
large positive twists for generation. The cone of the map
between the sums splits into the cokernel and the shifted
kernel by heredity, so the sheaf is a summand. This proves
thick generation. The functor on the heart is not full since
distinct off-source simples have identical nonzero images.
Every object of the tilted heart is a direct sum of a sheaf
of slopes >θ and a shifted sheaf of slopes <θ, by heredity.
Their maps in degrees ≥2 all vanish, using Serre duality
to rule out Ext¹ from lower to higher slope in the degree-two
cross term. Thus already the [forced degree-two maps](2026-12-16-172023-backward-maps-are-forced-and-the-ordinary-diagonal-needs-at-least-four-steps.md)
of the degree-three lift disappear on the curve.

## Sources and scope

* For the spherical twist equivalence use [Seidel–Thomas](https://arxiv.org/abs/math/0001043v2),
  arxiv-source.tex lines 2815–2837 and 2904–2943. The curve
  has trivial canonical bundle and H⁰(O)=H¹(O)=k. See also
  [Burban–Schiffmann](https://arxiv.org/abs/math/0505148v2),
  arxiv-source.tex lines 395–442, for evaluation and the
  matrices in rank-degree order.
* For the tilt and the action on it see [Polishchuk](https://arxiv.org/abs/math/0212306v1),
  arxiv-source.tex lines 386–389, 604–631 and 667–700, in
  degree-rank order. For the complex noncommutative torus
  interpretation use [Polishchuk’s classification](https://arxiv.org/abs/math/0308136v1),
  arxiv-source.tex lines 213–227 and 785–803, building on
  [Polishchuk–Schwarz](https://arxiv.org/abs/math/0211262v2).
  We use the convention of the classification for the cut.
  Real multiplication here refers to quadratic irrationality
  and the corresponding nontrivial integral stabilizer.
* The new assertion is the construction of the functor
  intertwining this action with the **specific** expanding
  embedding, including the lifting equation (5). We make no
  claim of a canonical choice of the curve or the functor.
  Only scalar units and (7) were used for the heart assertion.
  The same proof works for other embeddings with those data.

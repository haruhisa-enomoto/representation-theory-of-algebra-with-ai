# The negative labels on a single interval of submodules

Date: 2026-12-29T15:08:02+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use [the distinguished simple factor](2026-12-29-150802-a-distinguished-factor-in-a-module-over-the-positive-wide-category.md) and the
[universal modules](2026-12-29-150802-two-universal-modules-and-the-extension-graph-of-the-positive-paths.md) on a tail of the upper-chain case.
The pushout also gives a sequence

    0 → J → X → B → 0,

where Hom(W,J)=Ext¹(W,J)=Hom(B,W)=Ext¹(B,W)=0. In this note
submodules of X are in W unless stated otherwise.

## The interval of negative labels

For every Y⊆X the ordinary map Y→B is monic or epic, and never
invertible. The possibilities are exactly as follows.

* If |Y|<|B| it is monic with cokernel in d, and θ[Y]<θ[B].
* If |Y|>|B| and θ[Y]<θ[B] it is epic with kernel a negative label
  I_j.
* If θ[Y]>θ[B] then |Y|>|B|, and it is epic with kernel in t.

Equalities at either threshold are impossible. The cases below
L and above R were proved in the distinguished factor note.
Indeed above R the kernel is the inverse image of Y/R in J:
this follows from R→B being epic with kernel Iᵢ₋₁. The strict
signs are immediate from the kernels and cokernels.

Define ℓ≤i−1 and u≥i by taking the largest consecutive interval
of steps [ℓ,u) containing i−1 such that

    Q_j belongs to {T_r} for every ℓ≤j<u.

Use the tail on which the positive paths and upper chain are
defined. There are no boundary issues for large i since the
minimum dimension of a member of the list tends to infinity.
Then the second case above is a full interval of submodules of
X, totally ordered as

    Y_ℓ ⊂ Y_(ℓ+1) ⊂ ⋯ ⊂ Y_u,        Y_(i−1)=R,   Y_i=L,

with kernel I_j at Y_j and successive factors Q_j.

For j≤i, the quotient I/I_j is filtered by members of W. Extend
the projection uniquely over L using the representation of
Hom(I,−). Its kernel is Y_j. For j≥i, I_j/I belongs to W, so
the inclusion I→J extends uniquely to I_j→J. In the tilt at e,
I_j[1] has exactly one J[1] among its simple factors and this
nonzero map onto J[1] is epic, with kernel in W. In ordinary
modules it is therefore monic with cokernel in W. The map
I_j/I→J/I has its image in W and defines Y_j by inverse image
in X. These choices are nested by uniqueness of both extensions.

To exclude further indices take any Y in the second case with
kernel I_j. In ordinary classes we have

    [I_j] = [Y]−[B] ≡ [I]        modulo the span of W.

For earlier k<i, Q_k either occurs in the list or lies in d.
Indeed it persists as a vertex and a map to a maximal positive
vertex forces equality. For later k≥i a Q_k outside the list
belongs to e^⊥, since a nonzero map from T_r would contradict
maximality at step k+1. In the basis consisting of [I] and
the [T_r], a nonzero d-object has strictly negative coefficient
on [I], using the tilt at d and the coefficient −1 of [B].
A nonzero object of e^⊥ has strictly positive coefficient on
[I], by the tilt at e and the coefficient 1 of [J]. Thus the
congruence forces every intervening Q_k to belong to the list,
using [I_(k+1)]−[I_k]=[Q_k]. Uniqueness by class finishes the
proof, including the fact that no further submodules lie in
the indicated interval.

## Submodules of powers

The full configuration category of pairs

    (H,Y),        Y⊆X⊗H in W,

with H a finite-dimensional vector space and morphisms linear
maps of H preserving the indicated submodules, embeds fully
faithfully in the tilt at d. Namely take the kernel V in that
tilt of

    J[1]⊗H → ((X⊗H)/Y)[1].

Here J∈d^⊥, being an extension of P by I. The map is epic in
the tilt because its ordinary cokernel before shifting is a
quotient of B⊗H, hence belongs to d. Equivalently use the
sequence in this tilt

    0 → B⊗H → J[1]⊗H → X[1]⊗H → 0.

Then V is the inverse image of Y[1]. Every map of two such
kernels extends uniquely to a map J[1]⊗H→J[1]⊗H′, using the
vanishings from W to J on their shifted copies. These maps
are scalar matrices by brickness of J, acting by the same
matrices on the last term of the displayed sequence. This proves
full faithfulness.

The ordinary cohomologies of V are the kernel and cokernel of
Y→B⊗H in degrees −1 and 0. In particular the construction gives
ordinary modules up to shift on each of the two subcategories
where that map is required to be respectively epic or monic.
Only the latter modules necessarily belong to d. When applying
an equal-class test to the former one must check membership in
𝒦, and the proof gives no such test in the whole tilted heart.

For each fixed bound on dim H, the required membership in 𝒦
in the epic case in fact holds uniformly on a tail. Write μ_i
for the coefficient of [Iᵢ] in the current basis. We have
μ_i(Z)>0 for nonzero Z∈e_i^⊥. For every fixed nonzero M∈f
one has μ_i(M)→∞. Indeed first take a negative label U. Fix
j large enough that U embeds in I_j, with cokernel in t.
Every fixed t-object eventually belongs to d_i. In addition

    μ_i(I_j) = 1 − Σ_(j≤k<i) μ_i(Q_k)

tends to infinity, since every summand is nonpositive and
arbitrarily many fixed ones eventually become strictly negative.
This gives the assertion for U and hence by a filtration for M.

Now take K=ker(Y→B⊗H) in the epic case. Then K⊆J⊗H belongs to
e_i^⊥, and μ_i(K)=dim H. Write 𝒦={}^⊥N with fixed N∈f. A nonzero
map K→N would have both kernel and image in e_i^⊥ and give a
nonzero submodule M of N with μ_i(M)≤dim H. This is impossible
on a tail since the finitely many possible classes of submodules
of N all have a fixed representative in f. Thus the ordinary
equal-class test applies in either pure case at bounded rank.

## A restriction at rank two

If dim H=2 and the configuration is a brick but gives a mixed
object V in the tilt at d, then its ordinary cohomologies have
the form

    K=I_j    (ℓ≤j≤i−2),           D=B/Y₀

for some W-submodule Y₀⊊R with Y₀ not contained in Y_j.
In particular at ℓ=i−1 every brick of rank two gives an
ordinary module up to shift.

To see this take the canonical sequence 0→K[1]→V→D→0 of the
tilt at d, with K,D both nonzero. The K[1] term has nonzero B
multiplicity because K⊆J⊗H and Hom(W,J)=0. The D term has
positive B multiplicity by its ordinary class, so both
multiplicities are one. All B factors of V occur in the subobject
B⊗H with quotient Y[1]. Hence K[1] intersects B⊗H in B⊗H₁ for
a line H₁⊂H. It maps to zero in J[1]⊗(H/H₁), since the map
kills this intersection and the remaining factors are in W[1].
Thus K[1] is the intersection of V with J[1]⊗H₁: the potential
difference would be a subobject of D filtered by W[1], which
is impossible. It follows that K[1] and D are given by rank-one
configurations, using the intersection of Y with X⊗H₁ and the
image of Y in X⊗(H/H₁), respectively.

Write Y₁ and Y₀ for their submodules of X. Then Y₁→B is epic
and Y₀→B is monic. Brickness gives Hom(D,K[1])=0, so Y₀ is
not contained in Y₁ by full faithfulness. Since Y₀⊆R, the
comparability at R,L forces Y₁⊊R. Above we proved that the
only such submodules giving epimorphisms are Y_j with
ℓ≤j≤i−2. Likewise Y₀ cannot equal R because R→B is epic.

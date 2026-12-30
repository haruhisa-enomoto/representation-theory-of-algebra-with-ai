# Coordinate projections and generic flags of large socle bricks

Date: 2026-11-18T13:33:18+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Work over an algebraically closed field k. Fix a finite-dimensional
algebra Γ, a finite Γ-module E and an endpoint J⊆E. For an admissible
brick K⊆E⊗V write r=dim V. Let P be the sum of its scalar contractions,
L the largest submodule with L⊗V⊆K, T=P/L and U=K/(L⊗V)⊆T⊗V.
Use the admissibility tests and the rank-one and rank-two constructions
in the [split-inclusion theorem](2026-11-18-133134-split-inclusions-in-socle-chambers-give-bricks-at-rank-one-or-two.md).

**Theorem.** Suppose there are admissible bricks of unbounded rank and
for a sequence with r tending to infinity there are scalar quotient
maps π:V→W for which

    dim ker((1⊗π)|U) + dim coker((1⊗π)|U) = o(r).                    (1)

Then there are infinitely many admissible bricks of one rank in {1,2}
and one submodule vector. The coefficient T may vary in the sequence.
In a socle chamber the constructed family has one ordinary dimension
vector over the original algebra.

In the absence of such a family there is a constant δ>0, depending
only on the fixed chamber, with the following property. For each
sufficiently large admissible brick, a generic scalar flag contains
two steps V_a⊂V_b with b−a≥δr and a proper nonzero Γ-submodule F⊂T
intrinsic to the brick and these indices. One has

    image(U∩(T⊗V_b) → T⊗(V_b/V_a)) = F⊗(V_b/V_a).                    (2)

In fact U∩(T⊗V_b)⊆F⊗V_b for generic V_b and the image of U in
T⊗(V/V_a) contains F⊗(V/V_a) for generic V_a.

## Lifting an identity through a projection

Write u=dim W, V₀=ker π, Y=(T⊗V)/U, and h for the left side of (1).
Both Γ-maps

    φ:U→T⊗W,                 ψ:T⊗V₀→Y

have kernel identified with U∩(T⊗V₀) and cokernel identified with
(T⊗V)/(U+T⊗V₀). For finite Γ-modules M,N both dim Hom(M,N) and
dim Ext¹(M,N) are bounded by C dim M dim N with C fixed: use the
free cover Γ⊗ₖM→M and its kernel for Ext¹. It follows from the two
short exact sequences for kernel, image and cokernel of a map of
defect h that substituting its target for its source in either
variable of Hom changes the dimension by at most 2Ch times the
dimension of the other variable, enlarging C to at least one. The
cokernel of the induced covariant or contravariant Hom map satisfies
the same bound. Since dim T≤dim E, application first to φ and then
to ψ gives, with a uniform implied constant and e=dim End_Γ(T),

    dim Hom_Γ(U,Y) = e u(r−u) + O(hr).

The map Endₖ(V)→Hom_Γ(U,Y) has kernel k, by brickness. Its image
has dimension r²−1. As e≤(dim E)², both u and r−u grow at least
linearly in r along (1). Moreover e≥4 eventually, since u(r−u)≤r²/4.

The image of Hom(T,U)→Hom(T,T⊗W) has codimension O(h), uniformly.
The subspace of scalar inclusions t↦t⊗w has dimension u, so for
large r a Γ-map f:T→U lifts a nonzero such inclusion. Similarly,
the image of Hom(Y,T)→Hom(T⊗V₀,T) has codimension O(h), and a
Γ-map Y→T lifts a nonzero scalar contraction on V₀. Composing with
the inclusion of U and the quotient onto Y respectively gives a
column f=(f_j) and a row g=(g_j) with entries in D=End_Γ(T). We have

    f(T)⊆U,     g(U)=0,     1∈spanₖ{f_j},     1∈spanₖ{g_j}.          (3)

Here 1 means the identity of T. These last two assertions follow by
evaluating a functional on w and by evaluating the contraction on
a vector of V₀.

## Recovering the family from the lifted maps

Assume rank one yields only finitely many admissible configurations.
The [interval and graph arguments](2026-11-18-133134-split-inclusions-in-socle-chambers-give-bricks-at-rank-one-or-two.md#moving-submodules-in-the-interval)
show that T is multiplicity-free. If J⊆P, put I=(J+L)/L≠0.
If L⊆J, put I′=(P∩J)/L⊊T. When both apply, I=I′. Any varying
irreducible family of actual submodules in T must either contain I
throughout, or be contained in I′ throughout, using applicable
tests only. Admissibility of U forbids a nonzero pure scalar copy
I⊗v in U, or a nonzero scalar contraction into I′ respectively.

If every element of D is scalar on I, the column in (3) maps I
onto I⊗v with v≠0. If every element of D is scalar modulo I′, the
row killing U induces a nonzero scalar contraction carrying U into I′.
The identity combinations ensure the scalars in each column or row
are not all zero. Thus neither applicable scalar-action condition
holds identically on D. If some d∈D has minimal polynomial of degree
at least three, its graph construction on a nonempty open of D now
gives the rank-two family, since e≥4.

For completeness suppose every element has degree at most two. The
moving-submodule arguments in the [small-degree case](2026-11-18-133134-split-inclusions-in-socle-chambers-give-bricks-at-rank-one-or-two.md#algebras-without-a-degree-three-element)
use only rank-one finiteness until their treatment of the split
idempotent. There are at most two indecomposable summands of T. With
two summands their endomorphism rings are both k, and nonzero Hom in
both directions is impossible by taking both families of graphs.
Hom-orthogonality would give e=2. For a one-way nonzero Hom space
H from T₁ to T₂, either I lies in T₁ and HI=0, or I′ contains T₁
and all H-images. The first makes every d scalar on I; the second
makes it scalar modulo I′, since the other diagonal endomorphism
ring is k. Both have just been excluded.

For indecomposable T, let R be the radical of D. Every s∈R has
s²=0. If R²≠0, the images of generic members vary: a fixed generic
image would contain every image and be killed by every member, by
linearity. The moving-image test then gives either RI=0 or RT⊆I′,
again an excluded scalar action. If R²=0, write f_j=a_j1+s_j and
g_j=c_j1+t_j in (3), with s_j,t_j∈R. The vector a and functional
c are both nonzero. For x=(x_j)∈U, the equality g(x)=0 gives
y=Σ c_j x_j=−Σ t_j x_j∈RT. Since R kills RT, f(y)=y⊗a lies in U.
Thus the rank-one scalar endomorphism ac of V preserves U, contrary
to brickness when r≥2. This proves the first assertion in every
characteristic. The proof in fact gives the family for any single
configuration satisfying (3), r≥2 and e≥4.

## Coefficients of a generic scalar flag

For a full flag V_i of V, form the submodule F_i⊆T obtained by
projecting U∩(T⊗V_i) to T⊗(V_i/V_{i−1}) and identifying the line
with k. The result is independent of the scalar used in this
identification. Put d_i=dim F_i. All the dimensions take constant
generic values on a common dense open of the flag variety. On this
open the F_i vary algebraically, by constant rank.

The generic d_i are weakly increasing and F_i⊆F_{i+1} for a
generic flag. Fix generic outer steps V_{i−1},V_{i+1} and let M be
the slice of U in the two-dimensional scalar quotient. For a generic
line ℓ in that quotient the fibre M∩(T⊗ℓ) gives F_i and the image
of M away from ℓ gives F_{i+1}. The image away from ℓ contains the
coefficient of the fibre at each distinct generic ℓ′. Specializing
ℓ′ to ℓ gives the containment of the coefficients, since the map
to their Grassmannian is regular on the constant-rank open and
containment is closed.

If d_i=d_{i+1}=d, then dim M=2d. Take three generic distinct lines.
The fibres at the first two sum directly to M. The d-dimensional
fibre at the third forces the intersection of their two coefficient
subspaces to have dimension at least d, so both are one submodule F
and M=F⊗k². This F is independent of the *whole* generic flag.
Indeed, F may be computed either as F_i or as F_{i+1}. Varying
any step other than V_i leaves at least one of these formulas
unchanged, since they use only the two indicated adjacent steps.
Varying V_i itself with its neighbors fixed leaves the pure slice
unchanged. For a precise genericity argument, pull the rational
Grassmannian-valued map back to GL(V) by its action on a reference
flag. It is invariant as a rational map under right multiplication
by every element of each subgroup preserving the reference flag
except at one step. These subgroups generate GL(V), since they
contain the upper triangular matrices and all adjacent permutations.
Right invariance under GL(V) makes the rational map constant.

Consider any plateau d_{a+1}=⋯=d_b of length at least two. Overlapping
pairs give the same intrinsic F throughout. For generic V_b and
generic hyperplanes in it, the image of U∩(T⊗V_b) away from each
hyperplane has coefficient F. The corresponding functionals span
V_b*, hence U∩(T⊗V_b)⊆F⊗V_b. For generic V_a and generic lines
in V/V_a, the fibre of the projected U at each line has coefficient F,
since its preimage is the intersection at the next flag step. These
lines span V/V_a, so the projected U contains F⊗(V/V_a). Finally,
the slice between V_a and V_b lies in F⊗(V_b/V_a) and has dimension
Σ_{a<i≤b} d_i=(b−a)dim F. This proves (2).

## A plateau of proportional length

If there is no family of the stated kind, the first assertion gives
ε>0 for which all scalar projections of all sufficiently large bricks
have defect at least εr; otherwise take a sequence with defect/r→0.
Put m=dim T and let s count the indices with 0<d_i<m. Here m>0
for a brick of rank at least two. Project away from the last step a
with d_a<m, taking a=0 if there is none. All subsequent increments
are m, so the map from U onto T⊗(V/V_a) is surjective. Its kernel
has dimension Σ_{i≤a}d_i≤ms. Consequently s≥εr/m. Weak increase
gives a plateau at a strictly intermediate dimension of length at
least s/(m−1); the bound on s already excludes m=1. The uniform
bound m≤dim E now gives a constant δ as claimed. In particular,
nonsplitting in a prospective counterexample entails a pure scalar
subquotient of proportional rank at a strictly smaller coefficient.
Lifting that pure subquotient to control the full brick remains open.

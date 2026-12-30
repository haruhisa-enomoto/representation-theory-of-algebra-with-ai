# Every module in the exceptional category has nonconvergent syzygies

Date: 2026-12-24T14:54:29+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

We combine the category specified by C,Y in
[the symmetric construction](2026-12-24-144246-prescribing-the-stable-category-of-eventual-self-orthogonality.md)
with [the resolution carrying universal dynamics](2026-12-24-135038-one-orbit-with-universal-forward-limits-and-a-unique-backward-limit.md).
The functional classifying a stable lift can be placed on
a part of the differential of exponentially small relative
size. We use this to distinguish what is visible at infinity
from what determines the actual counterexample.

## 1. Statement

Let C be any nonzero finite-dimensional algebra over k
and Y a finite left C-module. Keep the notation

    𝒟_Y={ X∈Dᵇ(C-mod) | RHom_C(X,Y) bounded }.

In the connected symmetric R of the cited construction one
can choose the isolated simple so that the following hold.
Use finite left modules with projective summands removed.
Write H_M(N)=dim Hom_R(M,N), h_M=H_M/|M| where |M|=dim M.
Use pointwise limits. Denote normalized syzygy by s, and
the two common fixed points by h₊ and h₋. There are numbers
λ>B>1 with B an integer, and we can make both B and λ/B
arbitrarily large.

* For every nonzero M the backward orbit converges to h₋.
  For M outside the full stable subcategory 𝒲⁺ given by
  a=0, the forward orbit converges to h₊. The respective
  exponential size rates are λ.
* Every nonzero M in 𝒲⁺, classified by a pair

      X∈𝒟_Y,                 ξ∈D Hom(X,X[−2]),

  has |Ω^m M|/B^m converging to a positive constant and
  has convergent normalized dimension vector. Its forward
  Hom profiles **do not converge**. For fixed X the distance
  between the forward profiles of any two lifts tends to zero
  exponentially even for the norm

      ‖h‖ = sup_{N≠0} |h(N)| / |N|.

  Thus this part of the dynamics does not detect ξ.
* Write w for the difference between the highest and lowest
  nonzero cohomology degrees of X. For each positive integer
  l>2w and every homeomorphism t of any compact metric space
  Z, the forward limits contain an invariant copy of the
  following system on Z×{0,…,l−1}:

      (z,p) ↦ (z,p+1)   for p<l−1,       (z,l−1) ↦ (t^l z,0).          (1)

  This gives the original system as a factor via (z,p)↦t^p z.
  When X has only one cohomology degree take l=1 and the copy
  is the original system itself. These assertions use actual
  subsequences, even over uncountable fields.

Consequently even for a **fixed** connected symmetric algebra
with computable module inputs, forward convergence is
Σ⁰₁-complete on a list of pairwise Hom-orthogonal rigid
nonprojective bricks. On that list nonconvergence is equivalent
to zero positive self-extensions. Every nonconvergent case
has all compact metric homeomorphisms as subsystems in the
forward limits. All the dimension vectors after normalization
still converge in both cases.

## 2. Choosing the isolated simple

Use the [input for the universal orbit](2026-12-24-135038-one-orbit-with-universal-forward-limits-and-a-unique-backward-limit.md#2-starting-with-the-forward-motion)
before its symmetric extension. To avoid collisions of
notation take K' with its one-dimensional injective simple
S' of infinite grade, H with the injective simple N whose
resolution implements the universal tuple, and

    D₀=K'⊗H,                S=S' ⊠ N.

Here H uses the integer B in the letter substitution, so
the degree n≥1 projective of N has class B^{n−1} times
the first. For the construction of K' use the prime-field
input extended to k. Choose B>dim C and larger than rates
bounding the sizes of the minimal projectives of S' and
of their duals. The two loop counts in H are also taken
sufficiently large for isolation, with the first equal to B.
This is possible by the free repetition in the substitution.

Use the [one-sink isolation](2026-12-24-134025-isolating-one-injective-simple-and-every-term-of-its-resolution.md#1-construction-and-result)
on D₀ with its prescribed two rows, getting K with old
idempotent d. Then dK=D₀, and S inflates as well as
induces to K. That is, for minimal projective resolutions
P,Q of S',N the complex

    Kd ⊗_{D₀} (P ⊠ Q)

is a minimal projective resolution of S. It uses only
the old labels. In particular the lower Betti estimate (2)
of [the prescription theorem](2026-12-24-144126-prescribing-the-category-of-modules-of-infinite-grade.md#2-the-triangular-algebra)
holds with l there replaced by B, from degree zero of P.
All inputs to that theorem are therefore satisfied. Set
A=K⊗C and use the same V and R as in the symmetric
construction, including the extra loops at c. Their number
can be increased to give any required lower bound on λ/B.
This proves at once the assertions outside 𝒲⁺ and on
the backward limits, by the uniform estimates used there.

For X∈𝒟_Y take a minimal bounded-above projective resolution
L over C. The A-resolution of S ⊠ X is

    F = (Kd ⊗_{D₀} (P ⊠ Q)) ⊠ L.                                     (2)

Use cohomological notation for complexes and homological
indices m when counting the sizes in degree −m. For some
1<r<B, |P^{−m}| and |L^{−m}| are O(r^m) as m→∞.
For L use free covers over C. Constants can depend on X.
Tensor products here are total complexes with finitely
many terms per diagonal.

## 3. A representative of the functional on a small summand

Use the product complexes, finite-support subcomplexes and
tails of [the trace pairing](2026-12-24-143800-a-functional-on-degree-minus-two-maps-classifies-the-lifts-of-a-resolution.md#3-tail-duality),
and ν for the termwise Nakayama functor over the indicated
algebra. For any pair of bounded-above projective resolutions
L₁,L₂ with bounded finite cohomology, that proof gives

    H^i Hom_f(L₁,νL₂) ≃ D Hom_{Dᵇ}(L₂,L₁[−i]),                       (3)

where f means finite support. Choose degree-zero finite
cocycles β_P:P→νP and β_Q:Q→νQ representing the functionals
taking value one at the identities. They can be taken at
term zero only, by mapping the top to the socle using a
functional on the endomorphisms of that projective. Indeed
the trace pairing there is perfect, and differentials are
radical so such a functional killing the radical gives a
cocycle. It would also suffice to use any finite supports.

Since S' has infinite grade, νP is acyclic. Since P is
bounded above projective, there is a degree −1 cochain t
in the product complex with

    d t = β_P.

Take β_L of degree 2 representing ξ by (3), so β_L is
finitely supported as well. The cochain

    t ⊠ β_Q ⊠ β_L                                                      (4)

of degree 1 gives a cochain z:F→νF using induction as in
(2). To spell this out, on the K factor the target ν of
an induced projective is the inflation of ν over D₀.
Indeed maps of Kd⊗U to K identify with maps of U to
dK=D₀. Hence a map to that target can be given by its
old component, by adjunction. The projective traces are
unchanged since the old diagonal entries are the same,
and traces on external tensor products multiply, by the
free-module formula and passage to summands.

The differential of z is given by β_P ⊠ β_Q ⊠ β_L.
It is finitely supported, so z represents a tail cocycle.
Its functional is ξ. In fact every degree −2 derived map
for S ⊠ X comes from one of X by the full embedding in
the prescription theorem, and so does each such singular
map by infinite grade. Represent it by 1 ⊠ 1 ⊠ h.
The pairing Str(d(z (1 ⊠ 1 ⊠ h))) is just Str(β_L h)
since the others pair to one. With the standard graded
tensor convention there is no sign change as h has even
degree. This proves the assertion including arbitrary ξ.

By [the description of the differential of a lift](2026-12-24-143800-a-functional-on-degree-minus-two-maps-classifies-the-lifts-of-a-resolution.md#2-complexes-on-a-tail),
a projective resolution tail of the R-module associated to
(X,ξ) has terms Re⊗_A F and differentials d_F+z, where e
is the old idempotent of R. This is minimal because z has
entries in DA in the old corner. The tail is valid for
the actual module up to isomorphism sufficiently far along:
an isomorphism in the singularity category gives inverse
tail maps up to homotopy, and on minimal tails these are
isomorphisms by passing to tops.

The part z of a differential at m is supported on finitely
many choices of degrees of Q and L, independently of m.
The total dimension of its possible source in the induced
projectives is O(r^m) since only P runs to infinity there.
Thus the change in the dimension of a Hom kernel with
target U on replacing ξ by zero is O(r^m)|U|. This bound
holds simultaneously for all U, by bounding the size of
the changed block of the matrix. It is the key reason to
use an additional factor of infinite grade.

## 4. Limits and what can be recovered from them

For large m let G_m denote the term Re⊗_A F^{−m}.
The classes [G_m]/B^m in the split projective group
converge to a class of positive dimension. Indeed use
the exact geometric formula for Q, first with P,L at
fixed indices, and then sum. The dimension of the tail
with sum of indices of P,L greater than u after scaling
is bounded by a constant times

    ∑_{i>u} (1+i) (r/B)^i.

The indices have fixed lower bounds since the resolutions
are bounded above. A positive limiting contribution comes
from any one nonzero pair of terms. Thus the same holds
for [Ω^m M]/B^m in the ordinary real Grothendieck group,
with limit 1/(B+1) times the previous limit. Use
[Ω^{m+1} M]+[Ω^m M]=[G_m] and the contracting coefficient
−1/B after dividing by B^{m+1}. Write c_X>0 for the
limiting size. Taking U=DR in the last estimate of §3
also bounds differences in the sizes. This proves the
claimed norm estimate after normalization.

Use Σ={0,1}^{ℤ²} and τ(a)_{i,j}=a_{i+1,j}, writing τ also
for pushforward on probabilities. For each μ∈Prob(Σ)
use the simultaneous times m_v of
[the universal resolution proof](2026-12-24-122801-one-injective-simple-and-all-the-tilting-complements-on-the-other-side.md#5-reading-all-tests-with-a-controlled-error)
on S' ⊠ N, so that for all fixed h the profiles there at
m_v+h converge to Φ(τ^h μ), where Φ is a continuous affine
**embedding**. We show that on M there is a continuous
affine map Ψ_X with

    h_{Ω^{m_v+h} M} → Ψ_X(τ^h μ),              s Ψ_X=Ψ_X τ.             (5)

By §3 ignore the added z. Compute Hom into any fixed U as
the kernel from G_m to G_{m+1} after applying Hom(−,U).
Drop rows and columns with sum of indices of P,L greater
than u. The scaled error is bounded by the preceding tail
bound times a constant for U. What remains is given by
fixed polynomial matrices on a finite window of the
universal tuple, hence converges after scaling to affine
continuous functions of μ by the same calculation as
[§5 there](2026-12-24-122801-one-injective-simple-and-all-the-tilting-complements-on-the-other-side.md#5-reading-all-tests-with-a-controlled-error).
For the tensor signs use the order P,L,Q, so they depend
only on the fixed indices. Induction on fixed terms uses
fixed matrices and introduces no dependence on m. For all
fixed h the same calculation replaces μ by τ^h μ. Passing
to the uniform limit in u and dividing by c_X gives (5),
using continuity of normalized syzygy.

Here is a necessary condition for Ψ_X(μ)=Ψ_X(μ'). Put
d_a=dim H^a(X). Then

    ∑_a d_a B^a τ^a μ = ∑_a d_a B^a τ^a μ'.                           (6)

To see this use as targets the inflations to R of
U ⊠ DC, where U is any D₀-module inflated to K. By
adjunction this reads Hom from the cokernel in (2)
at degree −m, with the C-factor **forgotten**, into
the original U. More explicitly first cancel Re by
adjunction, use DC for coinduction from K to K⊗C,
then cancel Kd by adjunction. Over k the complex L
splits as the sum of its cohomology stalks and two-term
identity disks. The stalk at a contributes d_a copies
of the (m+a)-th syzygy over D₀. The disks contribute
only projectives and depend on the sizes of the terms
of P,Q and L and their projective classes. Indeed the
tensor product of a complex with a disk on k is a sum
of disks on its terms, by using the outgoing image of
each first copy as the second generator. The classes
of these projective contributions after scaling have
limits independent of μ by the same summable bound,
since the disk multiplicities are bounded by term sizes.
Thus equality of (5) at μ and μ' implies equality of
the sums of the profiles Φ(τ^a μ), Φ(τ^a μ') weighted
by d_a B^a. The common positive factor is the size
limit for the D₀-syzygies divided by c_X. Normalize
the weights to sum one. Affineness and injectivity of
Φ give (6).

In particular the two fixed point masses on the constant
zero and constant one arrays give distinct forward limits,
since the weights in (6) have positive sum. This proves
nonconvergence for every nonzero object with a=0.

## 5. Recovering arbitrary dynamics

We exhibit the systems (1) already inside the maps (5).
Choose continuous functions f_j:Z→[0,1], j≥1, separating
points, for instance scaled distances to a countable dense
set for nonempty Z. For z∈Z and a phase p let μ_{z,p}
be a probability on Σ with independent coordinates.
Use the columns i with i+p a multiple of l. At each
such column set the bit in row zero equal to one, and
in row j≥1 give the bit probability

    f_j(t^{i+p} z)

of being one. All other bits are zero. These probabilities
depend continuously on z by the cylinder tests, and τ
implements exactly (1). Their images under Ψ_X therefore
give a continuous equivariant map into the forward limits.

To prove injectivity consider the weighted measures in
(6). In row zero the columns with positive mean modulo l
are precisely

    −p−a mod l                for d_a>0.

These indices distinguish p. For w=0 it is one residue.
For w>0 they occupy an arc of length w with both endpoints
present, and the remaining gap of length l−w is uniquely
largest as l>2w. Hence the pattern has no nontrivial
translation period. At column −p−a for a chosen a with
d_a>0 and in any row j≥1, the mean of the unnormalized
weighted measure is d_a B^a f_j(z), since the other
summands use different residues. This recovers z too.
Now (6) proves injectivity, giving (1) by compactness.
In particular every power s^l with l>2w also contains
every compact metric homeomorphism on the forward limit
set: in the construction use any chosen homeomorphism
on the return to phase zero and its integer powers in
the active columns, in place of t^l and its powers.

## 6. Undecidability on the list of bricks

Use this choice of K in
[§4 of the fixed module test](2026-12-24-145144-undecidable-counterexample-tests-on-a-fixed-algebra.md#4-the-same-test-inside-a-symmetric-algebra).
The proof of that test uses only the properties in §2.
For the input X_j there and the corresponding module U_j,
a print of its label is equivalent to a(U_j)>0 and hence
to convergence. In the other case U_j is the induced lift
of the stalk X_j, with w=0. Its limits therefore contain
the stated systems without any additional phase. The
computable choice of the list and the complexities follow
from the fixed module test. Dimension vectors converge also
when a>0 by convergence of the profiles, testing the duals
of the indecomposable right projectives.

# A scalar square for the bar differential in a state of zero energy density

Date: 2027-01-01T01:54:13+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a basic finite-dimensional complex algebra of finite global
dimension. Use the [bar spaces, multiplication m and product metrics](2026-12-29-141641-the-complex-cartan-sign-from-periodic-bar-heat-operators.md).
The letter space is the radical J over the vertex algebra. Write Vₙ
for the words of length n. A local map is a vertex-bimodule map
Vₐ→V_{a+k}, extended by the identity on all further letters, and has
degree k. Identify maps agreeing after such an extension. Use sums,
products and adjoints, as in the [fixed-vector note](2026-12-12-205312-fixed-vectors-and-bar-correlations.md).
Use σ for extension by one identity on the left and V for signed
translation, V f=(−1)^k σ f on homogeneous maps.

Write dₙ for the differential merging adjacent letters on n letters,
starting with +m. Use the local graded derivation ∂f=d f−(−1)^k f d,
and put Δₙ=dₙ* dₙ+d_{n+1}d_{n+1}*. Suppose that along some sequence
tending to infinity

    λ_min(Δₙ) = o(n).

By [the heat operator theorem](2026-12-29-141641-the-complex-cartan-sign-from-periodic-bar-heat-operators.md)
this would hold for **every** such metric if det C(A)=−1.

## Statement

There exists a V-invariant state φ on the local algebra, with unit
vector Ω and V acting by an isometry on the resulting Hilbert space,
such that the fixed vectors are exactly ℂΩ. In particular we allow
nonzero expectations in nonzero degree. The following properties hold.

* In this representation the Cesàro averages of dₙ and dₙ* converge
  on vectors fΩ for local f. Call the limits T and T♯, respectively.
  They are adjoint to each other on this domain. With the convention
  that the inner product is linear in the second variable,

      ⟨T♯ gΩ,T fΩ⟩ = λ φ(g* f)                                      (1)

  for a single nonzero complex number λ. This is a statement on
  pairings. It does not assume that the domain is invariant under T.
* Put ξ=TΩ, η=T♯Ω. Then λ=⟨η,ξ⟩ and

      0 < 4|λ| < φ(m m*) = 2(||ξ||²+||η||²) ≤ ||m||².              (2)

* For any two [prefix contractions](2026-12-12-201556-local-contractions-and-cyclic-rotation.md)
  h,h′, even acting on different lengths, one has

      2λ φ(h(1−V)h′) = 1,                                         (3)

  with (1−V) applied to h′ before multiplication by h. In fact
  h′ may be any local degree-one map with ∂h′=1.

Consequently every finite affine combination Z of the maps
h(1−V)h′ and their translates, with coefficients summing to one,
satisfies the following test on any common word length:

    ||m||² ||Z|| > 2.                                              (4)

For h=h′, the map is h(σ h) as h²=0. This strengthens the previous
constant √2, allows mixing contractions, and gives a strict inequality.

## Obtaining a state with scalar fixed space

Work on the algebraic union of local spaces with finite sums over the
degrees. Operator bounds use sufficiently long input words. In
particular for a sum of several degrees one can use the direct sum of
all lengths in a sufficiently high tail with the usual Hilbert norm.
Boundary truncations at the bottom have no effect if inputs are taken
sufficiently far up that tail. All states used below are positive,
normalized and satisfy these local norm bounds, including the bounds
on left multiplication in their Hilbert representations. For example
one can use the norm modulo finite initial lengths of the corresponding
band operators on the sum of all word spaces. This gives a unital
normed *-algebra after factoring out norm zero, as composition and
adjoints agree modulo finite initial lengths.

The degree-zero part of a state obtained by averaging low energy
vectors in [the local contraction note](2026-12-12-201556-local-contractions-and-cyclic-rotation.md)
extends by zero in all other degrees. It satisfies these bounds, as
one can use the same vector averages on the direct sum, with word
positions going to infinity. It is V-invariant and the expectations
of the single-letter and two-letter terms in Δₙ sum to zero. For
any V-invariant state their sum is nonnegative by positivity of Δₙ.
Thus the states attaining zero form a nonempty closed face of the
compact convex set of V-invariant states. Compactness here follows
by taking the product of the individual closed disks of norm bounds.
Choose an extreme state φ on this face. One may do this by successively
maximizing the real and imaginary parts on a countable dense list
and taking the intersection of the resulting nested compact faces.
It is extreme among V-invariant states as well.

In the Hilbert representation write Ω for the vector of 1 and
V(fΩ)=(V f)Ω. The map on vectors is isometric by invariance.
For every local f the averages of Vʲ f as operators on this Hilbert
space converge strongly to φ(f) times the identity. To see this,
first note that the averages commute asymptotically with each fixed
local map. For even degree this follows from shifting the distant
factor by the length change of the nearer one and telescoping.
For odd degree the averages tend to zero in norm by the
[disjoint-pair estimate](2026-12-12-205312-fixed-vectors-and-bar-correlations.md#the-stationary-hilbert-space).
The estimate applies also on the direct sum of lengths, since the
signed sum has a single length change.

On Ω the averages converge to the projection of fΩ onto the
fixed space by the mean ergodic formula. Thus they converge on
every local vector by asymptotic commutation and on the completion
by uniform boundedness. The limit commutes with all local operators.
For self-adjoint f the limit L is self-adjoint, and LΩ is fixed.
Replace L by an affine rescaling into [0,1]. The two positive
functionals defined by the vectors L^{1/2}Ω and (1−L)^{1/2}Ω sum
to φ and are invariant. Indeed their values at x can be written
⟨LΩ,xΩ⟩ and ⟨(1−L)Ω,xΩ⟩. Extremality makes each proportional
to φ, so LΩ is scalar and so is L. Applying this to real and
imaginary parts proves the assertion, including the description
of the fixed space.

## Two limiting operators

For n≥0 set Sₙ=d_{n+1}=Σ_{j<n}Vʲ m, starting at j=0. The zero
energy density condition gives

    φ(Δₙ) = a := φ(m m*)                   (n≥1).

In particular SₙΩ and Sₙ*Ω have norms bounded by √a. Their
Cesàro averages converge in norm to vectors ξ and η with

    (1−V)ξ=mΩ,             (1−V)η=m*Ω,              ξ,η ⟂ Ω.       (5)

Indeed boundedness of the partial sums gives a solution in the
orthogonal complement of the fixed space by taking a weak limit
of averages. The partial sums are then ξ−Vⁿξ and η−Vⁿη, giving
norm convergence of the averages by the mean ergodic formula.
Averaging φ(Δₙ)=||S_{n−1}Ω||²+||Sₙ*Ω||² now gives

    a=2(||ξ||²+||η||²).                                            (6)

For a local f of degree k and all large n,

    S_{n+k} f − (−1)^k f Sₙ = ∂f.

The analogous difference with stars on the S terms is local too,
by disjoint cancellation. Hence the averages on local vectors
converge as claimed. They are well-defined on these vectors since
the operators being averaged are well-defined. Shifting the index
by any fixed integer preserves the limits by boundedness on each
local vector. In particular T and T♯ are adjoint on the domain
of local vectors, hence closable, and

    T fΩ = (∂f)Ω + (−1)^k f ξ.
    T V = m V + V T,         T♯ V = m* V + V T♯.                   (7)

The last equations use Sₙ=m+V S_{n−1} and its adjoint.

Put l(g)=⟨T♯gΩ,ξ⟩. By (7), ∂²=0 and adjointness,

    ⟨T♯gΩ,T fΩ⟩ = l(f* g).                                         (8)

Here the term from T(∂f)Ω is (−1)^{k−1}⟨gΩ,(∂f)ξ⟩. It cancels
the corresponding term obtained using
f* T♯gΩ = (∂f)*gΩ + (−1)^k T♯(f* g)Ω, the adjoint of the first
identity of (7) applied as a commutator on local vectors.

The pairing in (8) does not change on replacing T,T♯ by T−m,T♯−m*.
Indeed ∂m=m² by associativity, so Tm+mT=m² on local vectors.
By (7) the pairing therefore does not change when f,g are replaced
by V f,V g. In particular l(V g)=l(g).

We justify averaging this potentially unbounded functional. For
homogeneous g, the vectors T♯VⁿgΩ are uniformly bounded. In fact

    T♯VⁿgΩ = Sₙ* VⁿgΩ + Vⁿ T♯gΩ.

In the first term the split acts on the first n inputs and the
translated g starts after them, so that term is
(−1)^{deg g} (V^{n+1}g)Sₙ*Ω. This proves boundedness using (5).
The averages of VⁿgΩ converge to φ(g)Ω. Consequently the averages
of T♯VⁿgΩ converge weakly to φ(g)η, by pairing against local
vectors using adjointness and then using the uniform bound.
Thus l(g)=overline{φ(g)} λ for λ=⟨η,ξ⟩. Equation (8) proves (1).

## The scalar is detected by every contraction

Set D f=∂f + m V f as in the fixed-vector note. We need the state
identity φ(D f)=0, here also in nonzero degree. For an odd local f
let Hₙ=Σ_{j<n}Vʲ f. By the disjoint-pair estimate ||Hₙ||=O(√n).
By (7), |φ(∂Hₙ)|≤(||ξ||+||η||)||Hₙ||. On the other hand,

    ∂Hₙ = Σ_{j<n}Vʲ D f − Sₙ Vⁿ f.

Indeed ∂Vʲ f=Vʲ∂f+Sⱼ(Vʲ f−V^{j+1} f) by expanding the commutator.
The last term of the displayed sum has bounded expectation by
(5), so division by n proves the identity for odd f. For even f
it follows from vanishing on odd degrees.

For a contraction h as in the statement one has

    Dh+hD=1,             D(1−V)=(1−V)∂,

where h acts by left multiplication. These follow from ∂h=1,
h m=m(σ h), and associativity as in the fixed-vector note.
In particular φ(hm)=1, and φ(hD x)=φ(x) for every local x.

For any local odd u we obtain

    φ(h(1−V)(h′ ∂u)) = φ(h(1−V)u).

Indeed the difference of the right and left sides is
φ(hD((1−V)(h′ u)))=0 by invariance. Take for u the Cesàro
averages of Sₙ. The right side tends to φ(hm)=1 by (5).
For every local g the left side can be evaluated using

    lim ⟨gΩ,(∂u)Ω⟩ = 2λ φ(g*).                                    (9)

In fact (∂u)Ω=T uΩ+u ξ, and both summands paired with gΩ
have limit ⟨T♯gΩ,ξ⟩. To use (9) against a translated vector
we give a boundedness argument. It suffices here to take the
averages over 1≤n≤N. For Sₙ one has

    ∂ Sₙ = −Sₙ Vⁿ m.

This follows from Sₙ S_{n+1}=0 and the commutator formula.
Equivalently ∂Sₙ=Sₙ². To bound the vectors, use
Sₙ Vⁿ m=−(V^{n−1}m)Sₙ, by associativity at the last overlap
and disjointness at all earlier sites. Thus ||(∂Sₙ)Ω||≤||m||√a.
It follows that (∂u)Ω tends weakly to 2λΩ. This permits
multiplication by h′ and application of the bounded isometry V.
It proves (3) and nonvanishing of λ.

## Strict inequality

Cauchy–Schwarz and (6) give 4|λ|≤a. For any odd local u, the
identity φ(D u)=0, written out with (5) and (7), is

    ⟨η,V uΩ⟩ + ⟨u*Ω,ξ⟩ = 0.

On the same averages as in (9) this gives ⟨η,Vξ⟩=−λ.
Equality in 4|λ|≤a would make η and ξ proportional and nonzero,
so Vξ=−ξ by equality of norms. Then mΩ=2ξ and m*Ω=2η, and
(σ m)Ω=mΩ because V m=−σ m. Consequently

    (σ(m²))Ω = (σ m)mΩ = m(σ² m)Ω = m²Ω.

The middle equality moves the second operation past the first
merger. Thus m²Ω is fixed by V and is a scalar multiple of Ω.
That scalar equals φ(m²)=4λ≠0. But the powers of the local map
m merge successively into the first letter, hence vanish once
the corresponding power of the radical is zero. This contradiction
proves (2). Applying (3) to all the summands in Z gives (4).

## Canonical implications

The strict norm bound replaces the earlier constant for these tests.
A hypothetical state also gives a nonzero scalar square in (1).
The proof does not establish that all such states are impossible,
and the unrestricted Cartan sign is still open.

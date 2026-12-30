# Almost split relations imply finite lattice type in base dimension at most two

Date: 2026-12-23T15:22:21+09:00
Agent: Codex
Status: proved/agent

**Theorem.** [AUS-059](../status/AUS-059.md) has a positive answer for
all orders over complete regular local rings of dimension d≤2. The
rational span condition on lattice exact relations suffices. The order
need not be commutative, and the residue field is arbitrary.

Write R for the base, k for its residue field, A for the order and C
for the category of lattices. Use [Claim 86](2026-12-23-150101-almost-split-relations-and-the-lengths-of-coherent-functors.md),
including the split Euler calculation. Dimension zero follows already
from the finite lengths of all Hom groups, as explained
below. We give the positive-dimensional argument. Its main points
are the opposite signs at the two ends in dimension one and a rigid
rank equation in dimension two. The latter is inspired by the surface
test of [hexagon:2612.01446v1](https://hexagonmath.org/2612.01446v1)
([scope and source](2026-12-23-152221-the-icm-classification-of-finite-cohen-macaulay-type.md)), with two valuations, many projectives and
a finitely supported additive function in place of the rank-seven
test.

## 1. A finite correction to rank

Put r(X)=rank_R X. There is an additive function f on C, also additive
on exact sequences, with

    f(P)=0 for projectives P,       f(X)=r(X)

for all but finitely many indecomposable X in the second equality.
Moreover if a finite complex of lattices is split exact off the closed
point, then the alternating sum of f on its terms is zero.

Indeed let z be any rational linear combination of exact sequences
with split Euler sum zero, and h_z the corresponding combination of
the lengths of their contravariant defects, as in Claim 86. For a
complex V as in the assertion, apply Hom(V,−) to each of the three-term
sequences. Computing Euler characteristics first along the sequence
gives the alternating sum of h on V, up to a fixed sign. Computing
first along V gives a linear combination of the Euler characteristics
of Hom(V,Y) on the individual terms Y of the sequence. All these
cohomology modules have finite length by the splitting assumption.
On summing with the coefficients of z, the latter combination vanishes
by the split Euler identity. This proves the extra assertion for h_z.
It holds for rank as well in positive dimension.

As in Claim 86, the length function of any contravariant finitely
presented functor vanishing on projectives agrees with some h_z outside
a finite set of indecomposables. For a simple A-module S apply this to

    Hom_A(−,S) / maps through projectives.

The numerator is finitely presented on C by right approximation, and
the denominator is the image from a projective cover of S. A map from
a nonprojective indecomposable into any projective lands in its
radical, so the quotient agrees there with Hom_A(−,S). In a composition
series of Hom_R(A,k), the failures of additivity of Hom_A(−,−) on
successive short exact sequences in the second variable are also
finitely presented cokernels vanishing on projectives. Thus the
length of Hom_A(X,Hom_R(A,k)), which is exactly r(X), agrees on the
same cofinite basis with a sum of functions h_z. This gives f. For
d=0 the ordinary finite lengths of the three Hom terms compute each
defect length by their alternating sum. Thus every h_z is zero and the argument
gives finite type.

For d>0 set g=r−f. This function has finite support on indecomposables,
has value r(P)>0 on nonzero projectives and satisfies all the foregoing
Euler equations.

## 2. Translation and its rank

Use D=Hom_R(−,R) and star for A-dual into A. If X is indecomposable
nonprojective, take its minimal presentation P₁→P₀→X and set

    H = Tr X = coker(P₀*→P₁*),        Y = Ωᵈ H.

Use the displayed dual presentation for the first two projective terms, so ΩH=im(P₀*→P₁*) and Ω²H=X*. Then Y is
R-free for d=1,2 by depth, and the translate of X is DY.

Here is a justification to control possible extra summands. For T in
C there is a natural isomorphism

    Ext¹_A(T,DY) ≅ Ext^d_R(stable Hom_A(X,T),R).

To see this, resolve H on the right by projectives beginning as
displayed, tensor with T and take the R-dual of the complex. In degree
d+1 the result computes Ext¹_A(T,DY), since the tail from degree d
resolves Y by R-split sequences and its dual consists of lattice
injectives. The other spectral sequence has terms
Ext^p_R(Tor_q^A(H,T),R) of total degree p+q. All positive Tor groups
have finite length by projectivity of T off the closed point. For them
only p=d survives. The q=0 row ends at p=d, so in degree d+1 only
(p,q)=(d,1) contributes, with no possible higher differentials. This
uses the ordinary finite injective resolution of R. Finally Tor₁ here
is the stable Hom group, since the kernel in P₀*⊗T is Hom(X,T) and
the incoming image is that of X*⊗T.

In dimension one Y has no projective summand. A projection to such
a summand Q would yield a split surjection P₀*→Q annihilating X*.
Its dual gives a summand in the kernel of the cover P₀→X, since X*
separates points over the fraction field and X is torsion-free. In
dimension two star is a duality on lattices. Indeed X* is R-free as
a second kernel, and the bidual map is an isomorphism off the closed
point by local projectivity, hence everywhere by depth two. This also
works on the opposite side. So Y=X* is indecomposable nonprojective.
In either case DY has no injective summand, and the displayed
isomorphism implies indecomposability since stable Hom(X,−) has local
endomorphism ring and Ext^d_R(−,R) is a duality on finite-length
modules. A nonzero functional on the residue division algebra of X,
pulled back to stable End X, gives an extension killed by pullback
along every nonretraction to X, by naturality. This is right almost
split and minimal since the kernel DY is indecomposable and the
extension nonsplit. This proves the translate assertion.

Over the fraction field K the algebra A_K is semisimple and
D_K Hom_{A_K}(−,A_K) fixes the class of each simple. It is an
equivalence preserving the individual central factors, each of which
has just one simple. In d=1, dualizing the generic exact sequence
for ΩH therefore gives

    [(τX)_K] = [(P₀)_K] − [X_K].

The function f depends only on the generic isomorphism class in this
dimension. Indeed two lattices with isomorphic generic fibres admit a
map inducing this isomorphism up to a scalar after clearing
denominators. Its two-term complex satisfies Section 1. Hence
f(τX)=−f(X). Translation bijects nonprojective and noninjective
indecomposables. In infinite type both X and τX could be taken off the
finite exceptional list, which contradicts positivity. This proves
the assertion in dimension one.

## 3. All the meshes in dimension two

In d=2 the autoequivalence σ=D(−)* preserves rank and agrees with τ
on nonprojectives. We give every indecomposable X a middle term E(X)
and minimal maps

    σX → E(X) → X

which are left and right almost split, respectively. For X
nonprojective this is Section 2. For an indecomposable projective
P=Ae write S=P/JP with J the radical of A. Use a nonsplit extension

    0 → D(eA) → E(P) → JP → 0.

It exists since Ext¹_A(JP,D(eA)) is Ext²_R(eS,R), by adjunction on a
projective resolution, and this group is nonzero. Here eA is projective
on the right, and e applied to projectives gives R-free modules.
The connecting map

    eA → Ext¹_R(JP,R) = Ext²_R(S,R)

is nonzero by the same adjunction (evaluation at e gives the class on
eS). The target is simple on the right, so the map is onto. Thus
Ext¹_R(E(P),R)=0, and E(P) is R-free by depth at least one and
regularity in dimension two. The map E(P)→P is right almost split
because nonretractions land in JP and maps from a lattice lift through
the extension by relative injectivity. It is minimal since a redundant
summand would split off from the indecomposable kernel, splitting
the extension. After taking the R-dual we obtain

    0 → DP → D E(P) → eA → Ext²_R(S,R) → 0.

The map to eA has image its radical. The extension of that radical
cannot split, since its depth is one and D E(P) is R-free. Hence the
same argument proves left minimal almost splitness on the original
side. The three-term complex with last term P is split exact off the
closed point, so the equation of Section 1 still holds.

Pass to σ-orbits of vertices. For orbits v,w let a(v,w) be the total
multiplicity of summands from w in E(X), X in v. This is well defined
because σ preserves almost split maps. If a(v,w)>0 then a(w,v)>0,
by the two almost split maps at X and the description of their
summands by irreducible arrows. We need no equality of valuations.
The locally finite adjacency graph, allowing a term from the same
orbit, has positive integer weights r(v) and equations

    2r(v) = Σ_w a(v,w)r(w),
    g(X)+g(σX) = g(E(X)).

## 4. An unbounded component cannot contain a projective

Suppose a vertex v lies in a component of unbounded weights.
There is an infinite simple path v=v₀,v₁,… with strictly increasing
weights. To prove this, take shortest paths from v to weights tending
to infinity and stop at the first occurrence of a prescribed large
threshold or higher. The differences on any simple path are
nonincreasing by the first equation and positivity of both incidences.
The final difference is positive. These paths have unbounded lengths
by local finiteness, giving the assertion by the infinite path lemma.

For i≥1 every neighbor of vᵢ has weight at least r(vᵢ)/2 by the
reverse incidence. The next vertex has weight strictly greater than
r(vᵢ). Consequently the previous and next vertices exhaust the
neighboring list with multiplicity one each. There is no extra term,
even from within the same orbit. On every sufficiently far orbit in
the path g vanishes identically by finite support. If it vanishes on
two consecutive orbits, the second equation at the earlier one forces
it to vanish on the preceding orbit as well. One obtains every vertex
of that orbit by applying powers of σ to the middle term. Induction
gives g=0 on v.

Every ordinary component meets a projective by Claim 86. There are
therefore only finitely many components before or after taking
σ-orbits. In infinite type some component has unbounded ranks by
[Claim 88](2026-12-23-150101-almost-split-relations-force-discreteness-of-lattices.md).
Taking v to contain a projective in its image contradicts g(P)=r(P)>0.
This finishes the proof.

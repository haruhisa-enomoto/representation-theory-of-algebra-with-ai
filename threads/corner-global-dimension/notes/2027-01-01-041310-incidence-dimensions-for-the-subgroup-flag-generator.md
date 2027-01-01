# The endomorphism algebra of the subgroup flag generator

Date: 2027-01-01T04:13:10+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let P be elementary abelian of rank r≥1, k a field of characteristic p,
R=kP, J the augmentation ideal, and V=P viewed as a vector space over
𝔽ₚ. Put c=p−1 and L=cr. Take the
[flag generator](2027-01-01-030809-a-quadratic-rank-bound-for-group-algebras-with-elementary-abelian-sylow-subgroup.md)
M and put E=End_R(M). This note gives two directed quotients of E
that describe the maps on tops and on socles, respectively.

* The image C of E on the top is an incidence algebra of global
  dimension at most r, independently of p. Within any one fixed
  Loewy length its vertex subalgebra has global dimension at most r−1.
* The image D on the socle satisfies

      gl.dim E ≤ 1 + gl.dim D.

  Its vertices are graded by Loewy length. All maps weakly increase
  this length, and each diagonal block is precisely the corresponding
  fixed-length incidence algebra above.

In particular the large chains of proper quotients of equal length
in the quadratic bound have homological dimension at most r−1.
The interaction between distinct lengths remains essential. We give
an explicit description of the off-diagonal maps below. No improved
uniform estimate on gl.dim E is inferred from the diagonal estimates
alone.

## Arbitrary flags

Let Q denote the poset of weakly increasing flags

    U₁ ⊆ U₂ ⊆ ⋯ ⊆ U_L ⊆ U_{L+1}=V,

ordered by componentwise inclusion. Write J_W for the augmentation
ideal of a subgroup W. Define

    I(U) = ∑_{j=1}^{L+1} J_{Uⱼ}ʲ R,         X(U)=R/I(U).

The distinct ideals form a poset A ordered by inclusion, with an
order-preserving surjection π:Q→A. The modules X(U), up to isomorphism,
are exactly the summands used in M. Indeed a flag with bounds mᵢ as
in the earlier construction prescribes J_{Fᵢ}^{mᵢ+1}=0, so one can
keep the largest subspace prescribed at each exponent and insert
repeated subspaces to obtain a weak flag. Conversely refine any weak
flag to a complete flag. At a subspace occurring several times retain
its least exponent, fill unused ranks with the bound from the next
prescribed rank, then cap each bound by the previous one plus c, starting
from zero. These changes preserve the permitted monomials in coordinates
adapted to the flag. The annihilator recovers I(U) from X(U).

For any subspace W and 1≤j≤L+1, one has

    J_Wʲ ⊆ I(U)   ⇔   c dim(W/(W∩Uᵢ)) ≤ j−i  for some 1≤i≤j.     (1)

Here and below ideals on the left can equivalently be extended to R.
Take a basis adapted simultaneously to the flag and W. Then the
maximum total degree attainable using variables from W is

    min { c dim W,  i−1 + c dim(W/(W∩Uᵢ)) : 1≤i≤L+1 }.

In fact, when processing successive subspaces of the flag, the
maximum permitted degree in the variables of W is obtained by adding
c times the increase in dim(W∩Uᵢ) and then capping by i−1.
This follows by taking all available exponents and deleting factors
if the new cap is exceeded. Iteration gives the displayed minimum,
whose first entry is redundant in view of i=1. This proves (1).

## Contracting the flags over an interval

For any B∈A the inverse image under π of any of the three posets

    {I:I≤B},       {I:A₀≤I≤B},       {I:A₀<I≤B}

has contractible order complex whenever nonempty. In the last
two cases A₀ is a specified element of A. Fix a flag Y with I(Y)=B.
We contract to Y one coordinate at a time, preserving the preceding
coordinates. The argument also works for the inverse image of a
singleton.

Suppose Uⱼ=Yⱼ for j<i. For j≥i call the entry Uⱼ redundant if

    c dim(Uⱼ/(Uⱼ∩Yₐ)) ≤ j−a  for some 1≤a<i.

Replace each Uⱼ with the largest nonredundant entry among Uᵢ,…,Uⱼ,
using Y_{i−1} if there is none and putting Y₀=0. This gives a smaller
flag U′ with I(U′)=I(U), since every discarded condition was already
implied by a preceding fixed entry by (1). This operation is order
preserving. Indeed if a subspace at a given position is nonredundant,
then every larger subspace at that position is nonredundant too.

Now enlarge each U′ⱼ with j≥i by adding Yᵢ. The result still maps
to an ideal contained in B. In fact each retained entry Uₕ with
h≥i satisfies (1) for W=Uₕ, j=h and target flag Y. Its witness a
must be at least i by nonredundancy. Adding Yᵢ preserves this witness
since Yᵢ⊆Yₐ. Repetition of this entry at a later position preserves
the inclusion as well. The default entry becomes Yᵢ itself.
At position i the resulting flag has exactly Yᵢ, since the only
possible witness for a retained Uᵢ is a=i, which means Uᵢ⊆Yᵢ.

The second operation is order preserving and enlarges the flag.
Throughout, the ideal still satisfies the lower bound on the interval,
strict or weak. The two comparisons with the identity and the enlarged
flag induce homotopies of order complexes by pointwise comparison
of order-preserving maps. Iterating through i=L contracts to Y.

## Homological dimension of the incidence algebras

We spell out the passage to algebras, regarding modules over a poset
as covariant diagrams of vector spaces. For a convex subposet A′ of A
put Q′=π⁻¹(A′). Pullback from A′ to Q′ is exact and has a left adjoint,
left Kan extension, carrying representable projectives to representable
projectives. For each simple diagram S_a of A′, its pullback has derived
left Kan extension equal to S_a in degree zero with no other homology.

Indeed, at b∈A′ the derived left Kan extension is calculated by chains
q₀<⋯<qₙ in Q′ with π(qₙ)≤b and coefficient S_a(π(q₀)). This follows
by applying ordinary left Kan extension to the usual bar resolution
of a diagram, whose terms are sums of representables at qₙ tensored
with the value at q₀. Exactness of that resolution follows on evaluation
at any vertex by the contraction appending that vertex. For a≤b the
result is the relative chain complex of the two order complexes on

    π⁻¹([a,b]),       π⁻¹((a,b]).

Convexity permits the preceding contraction. For a<b both complexes
are contractible, and for a=b the first is contractible and the second
empty. If a is not below b there are no chains. This proves the
assertion. Applying the adjoint to a shortest projective resolution
of each pulled-back simple now gives

    gl.dim kA′ ≤ gl.dim kQ′.                                      (2)

Here kA′ denotes the incidence algebra with either handedness.

For two flags X<Y in Q′ set Tᵢ=Yᵢ∩X_{i+1} for i≤L, with T_{L+1}=V.
If T<Y then the open interval (X,Y) is contractible. Indeed the map
W↦W∩T takes values strictly above X. At the last i with Wᵢ≠Xᵢ one
has Wᵢ⊆X_{i+1}, so the change at i survives. The map is below the
identity and takes values in a poset with maximum T. Convexity gives
the same interval in Q and Q′.

Thus any interval with nonzero reduced homology, including an empty
open interval, must satisfy Yᵢ⊆X_{i+1} for all i. Its height is at most

    ∑_{i=1}^L (dim Yᵢ−dim Xᵢ) ≤ r.

By the bar resolution, Extⁿ between distinct simple diagrams for n≥1
is the degree n−2 reduced cohomology of the corresponding open interval,
and positive self-extensions vanish. This proves gl.dim kQ′≤r. When
A′ consists of the ideals for length m+1, we can restrict Q to
flags with U_{m+1}=V. This is a convex restriction.
Apply the preceding contraction only to positions 1 through m,
leaving the final positions fixed at V. The map to A′ is still
surjective. For m≥1 all flags in this restricted inverse image have
U_m proper, since their length is at least m+1. In this case we can
replace the height bound by

    ∑_{i=1}^m (dim Yᵢ−dim Xᵢ) ≤ dim Y_m ≤ r−1,

using Yᵢ⊆X_{i+1} for i<m. For m=0 there is only one label. This
proves the two incidence bounds by (2).

## Maps on the top and socle

A map X→Y is determined by the image w of 1, an element killed by
the defining ideal of X. It survives on the top exactly when w is a
unit in Y. This occurs precisely for I_X⊆I_Y, and the quotient maps
compose by the order. Hence C is the claimed incidence algebra.

Write m(X)+1 for the Loewy length of X. The socle of Y is its last
radical layer, since every nonzero element w of radical order t has

    w J^{m(Y)−t} ≠ 0

by the restriction estimate in the earlier proof, with subgroup P.
It follows that a map X→Y surviving on socles has radical order
exactly m(Y)−m(X). Thus it weakly increases length. At equal length
it is precisely a map surviving on tops. For unequal lengths with
m(Y)>m(X), choose variables simultaneously adapted to the two flags.
The space of socle maps has basis those monomials of degree
m(Y)−m(X) in Y which are killed by I_X. This follows since both ideals
are monomial in these coordinates, and higher terms kill the socle.
Composition is multiplication of homogeneous symbols in the associated
graded algebra of R. In particular D is directed.

Finally the projective left D-module at X is the quotient of
Hom_R(X,M) by the maps vanishing on the socle. The latter maps
factor through X′=X/soc X, which is again a summand or zero by
closure under radical truncation. Consequently all D-projectives
have projective dimension at most one over E. All E-simples occur
as D-simples since the socle action preserves the identity at each
indecomposable and the quotient is directed with residue fields k.
Resolving them over D proves the global dimension comparison.

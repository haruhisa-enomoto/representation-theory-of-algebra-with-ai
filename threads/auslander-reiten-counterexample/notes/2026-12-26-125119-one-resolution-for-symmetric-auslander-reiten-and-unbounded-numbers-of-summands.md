# One resolution for symmetric Auslander–Reiten and unbounded numbers of summands

Date: 2026-12-26T12:51:19+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Consider [the one-arrow construction](../ONE-ARROW.md) with the
Kronecker point, or [its input over every field](2026-12-26-120908-two-adjoints-for-a-one-sided-sequence-give-the-symmetric-construction-over-every-field.md).
One sequence of ordinary projective modules has three uses.

* A high syzygy violates Auslander–Reiten (ARC).
* Inducing that syzygy to the symmetric trivial extension gives
  a nonprojective self-orthogonal module, with the same Betti numbers.
* Just by changing the internal degrees of the consecutive high
  syzygies, we get infinitely many mutually positive-Ext-orthogonal
  indecomposables over **one** ordinary algebra of finite global
  dimension. Every finite sum using more isomorphism classes than
  the number of simples violates finite-pd Boundedness.

We give the complete generator counts. The symmetric witness has
Betti numbers of order j² for the Kronecker input, with leading
term 8j², and of order j¹⁷ for the projective-line input used here.
The second exponent includes the price of making the tests in
both directions vanish and then making a single first extension.
Neither exponent is claimed to be optimal. Infinite families over
every field already exist, for instance by [a construction with
scalar bricks](../../self-orthogonal-pathologies/notes/2026-12-05-084442-infinite-brick-families-in-global-dimension-at-most-four-over-every-field.md).
Here we identify the family in the very resolution used for ARC.

Use finite left modules over a field k, and take opposites for
right modules. All internal results used here have status proved/agent.
An internal degree is called a weight, to distinguish it from
homological position. Write ⟨t⟩ to **increase** weights by t and
write [t] for cochain shift. The graded Betti series P_U(z,y)
counts indecomposable projective summands generated in weight w
in position j of a minimal resolution by zʲ yʷ. The algebras here
are split basic. Their positive-weight ideal is nilpotent and their
radical homogeneous. Graded minimal resolutions are minimal on
forgetting weights, and one can count the summands by Ext to the
simples. Write [U,V] for the cohomology of derived Hom.

## 1. From a circle to the three conclusions

Here is a sufficient graded input to go along with the
[hypotheses on a single module](2026-12-26-110646-deleting-both-ends-moves-the-reduced-self-extensions.md#5-supplying-the-two-inputs-from-one-module).
Let R be nonnegatively graded, in weights ≤a, with degree-zero part
of finite global dimension. Take M in weight zero with a line at a
scalar source, bounded [M,R], and

    [M,M]=k in degrees 0 and 1,        RHom_R(M,R) ⊗ᴸ_R M=0.

Assume both self-classes are of weight zero and, for some c≥2,

    0 ≤ j−w ≤ c      for all generators of M's resolution.              (1)

A tighter bound of one for M can be relaxed to two here.
Adjoin the sink by DM in weight zero. Let L be its injective, P its
simple projective, and form N=L⊠L⊠M. All the tensor products between
independent factors are over k. The following series are exact.

    P_L = P_M + z²,                P_N = (P_M + z²)² P_M.               (2)

Indeed the old simples inflated by zero at the new vertex test L
as they test M by adjunction. The new simple P gives just Ext²,
from the sequence 0→P→L→M⁰→0 and the first extension of M, in
weight zero. The second equality follows from external products of
minimal resolutions. Thus generators for N obey 0≤j−w≤3c.

Use notation from [the construction of Γ](2026-12-26-110646-deleting-both-ends-moves-the-reduced-self-extensions.md#3-an-ordinary-algebra-and-one-cone).
For clarity, on the first two factors delete the product sink and
then the product source. On the third use the pullback W along the
source quotient. Take Γ to be the arrow algebra for the product
functor F. Let U and V be induced from N at the target and source,
respectively. Each operation is graded. The off-diagonal bimodule
is nonnegative of weights at most 3a since deletions are subquotients
and the new terms for W use M or the source simple in weight zero.
The diagonal terms satisfy the same bound. The weight-zero algebra
has finite global dimension by triangular induction, first at the
sink and then at the arrow, using tensor products of split algebras
of finite global dimension in between.

The mixed generator of Ext³(U,V) is in weight zero. In fact the
line at degree four used before deletion is the product of the two
classes just used for P in (2). The exact sequences of the deletions
and the diagonal map into W(M) preserve weight. Form the corresponding
nonsplit graded extension

    0 → V → K → Ω²U → 0.                                              (3)

A lift of its class yields a horseshoe resolution with terms the
two induced resolutions, the U terms starting two steps in.
This resolution is minimal. Induction preserves degree and minimality
on each diagonal block, and every cross entry is radical because
the two families of projectives have different vertices. Hence

    P_K = P_N + z⁻²(P_N − [z⁰]P_N − z [z¹]P_N),
    −2 ≤ j−w ≤ 3c         on its resolution.                            (4)

Let β_U(j) count all projectives with multiplicity, summed over
weights. For any sufficiently large n put X=Ωⁿ K, T=Γ⋉DΓ, Y=T⊗_Γ X.
Then X and Y are the ARC witnesses. Moreover

    β_Y(j)=β_X(j)=β_N(j+n)+β_N(j+n+2).                                (5)

Indeed positive Tor of T with X is zero by the regular vanishing,
so induction gives a resolution. It is minimal since the radical
of Γ is contained in the radical of T, and the same simple types
remain. This proves (5) and accounts for every summand.

## 2. Why consecutive syzygies work

The calculation of singular maps in the one-arrow proof gives
k in degrees 0,−1 only, both in weight zero, for K. To check
the weight assertion, use first the derived cone of U[−3]→V.
The scalar is homogeneous. In the finite-support comparison the
remaining term comes from the source quotient in the deletion
sequence and the reduced first self-extension in W, both in
weight zero. The map to (3) has perfect cone and is graded of
weight zero by using the graded dimension shift. Consequently the
same calculation applies to K.

Take all sufficiently large consecutive n and set

    V_n = (Ωⁿ K)⟨3c−n⟩.

They lie in weights 0 through 3c+2+3a by (4). For details of the
interval argument see [the two tests on a graded object](2026-12-26-104633-one-graded-object-a-symmetric-algebra-and-an-infinite-family.md#1-two-tests-on-the-same-object)
and the earlier application to 35 layers.
Here we need no gaps between indices. After disregarding perfect
objects, Ωⁿ K is K[−n] by a map of weight zero. Thus all singular
maps of weight zero vanish between different V_n in all cohomological
degrees, and positive ones vanish at equality. One can compute
graded singular maps by taking the weight-zero part of the comparison
with finite-support maps. For example apply the comparison on tails
in the graded category, or take homogeneous parts in the direct limit
of stable maps of successive syzygies. Each stable Hom is a finite
sum over weights and the transition maps respect weights.

Positive Ext out of these high syzygies agrees with positive
singular Hom since positive Ext to Γ vanishes. In degree zero we
get stable Hom. These facts also follow from the comparison triangle
by replacing the regular dual by ordinary Hom. Each syzygy has no
projective summand. Indeed Extⁿ(K,Γ)=0 would extend the projection
onto such a summand to the preceding projective, contradicting
minimality. Its stable endomorphism algebra is k, so each V_n is
indecomposable. Two different ones cannot be isomorphic by the
vanishing of graded stable maps.

The interval algebra has blocks Γ_{t−s} from s to t in the displayed
interval, with multiplication from Γ. It has finite global dimension
by triangular induction. Its modules are graded modules supported
there with degree-preserving morphisms. A projective resolution
generated in nonnegative weights restricts to one on the interval
by cutting above its upper end. The cut projectives remain projective
or become zero and the Hom complex to any module of the interval
is unchanged. This proves the asserted infinite family.

One can alternatively start the interval construction **over the
symmetric algebra T itself**. Give DΓ the dual weights increased
by 3a+1, so T is nonnegative with T₀=Γ₀. The induced Y has the same
bound (4) on j−w up to a constant by (5) and its proof. Its total
singular self-maps are finite. Indeed T is symmetric, so as ungraded
right modules Hom_T(Y,T)=D Y and Tor_i^T(DY,Y)=D Extⁱ_T(Y,Y)=0 for
i>0. The comparison triangle leaves only degrees 0,−1. The stable
endomorphism algebra need not be assumed scalar. Here Y is
indecomposable since reduction along the nilpotent ideal DΓ gives
X and cannot kill a nonzero summand. Its syzygies remain indecomposable:
syzygy is an equivalence modulo projectives over a self-injective
algebra, and minimal syzygies have no projective summands. Hence
using an arithmetic progression of indices with step larger than
all absolute weight displacements of the singular maps, the same
interval proof applies. Over Γ the stronger consecutive assertion
is already available.

## 3. The initial source and the Kronecker input

In both applications a module M₀ over R₀ has a line at a vertex e
which survives in the top. Adjoin a source s with outgoing column
R₀e, keeping the weight of every element in that column, and take
M with the new arrow identifying k with eM₀ as in the one-arrow
proof. Then

    P_M=P_{M₀}.                                                         (6)

Indeed 0→jM₀→M→S_s→0 uses extension by zero j and the source
simple S_s. The kernel of the projective cover of S_s is j(R₀e).
The connecting map on Hom into the corresponding old simple is
onto since the line survives in the top. This removes that old
generator and replaces it by the new source generator in the same
degree. All higher Betti numbers are unchanged by the long exact
sequences. The weight-zero algebra remains of finite global
dimension when this holds for R₀.

For a field admitting a unit of infinite order use the Kronecker
point with arrows (1,1), with the twisted square-zero differential
in weight one, and take e to be the source of the Kronecker quiver.
The two-term resolution at each translated point has one generator
in each position. The free-differential sequences in
[§5 of the guide](../ONE-ARROW.md#5-why-the-kronecker-point-satisfies-4)
give

    P_M=(1+z)/(1−zy).                                                   (7)

For instance test those sequences into an inflated simple. The
ordinary projective resolution at each point supplies the two
terms and the r-th translate starts in weight and position r.
Different translates cannot cancel since their weights are different.
The self-maps come just from the initial point and have weight zero.
This verifies (1) with a=1 and c=2. The interval has 12 layers with
these bounds. In (5) take n=6 as in the one-arrow proof. The pole
of order three of P_N(z,1) at 1 has leading coefficient 8 in powers
of (1−z)⁻¹, and there are no other poles. Thus β_Y(j)=8j²+O(j).

## 4. How to grade a complex implementing an operation

Here is a general rule which also applies to growing orbits.
Take a finite-dimensional split basic algebra C of finite global
dimension. Suppose X_i for i≥0 are finite modules with pd≤h and
W is a bounded finite bimodule complex with

    W⊗ᴸ_C X_i ≃ X_{i+1}.

Write [l,r] for an interval of terms of W with l≤0, choose b
large enough that b>2(r−l) and d=b+l>0, and set w=d+1. Take
the [ordinary algebra A of a finite line](2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#1-a-rule-for-an-arbitrary-complex-of-bimodules)
in positions −b,…,0 with action of W[d]. Put X₀ at the bottom,
giving the A-module H. Give **every** operator of W[d] weight w,
and all C-actions and differential arrows weight zero. These weights
respect the differential relations. The weight-zero algebra is the
tensor product of C with a directed radical-square-zero line and
has finite global dimension. The only possible weights of A are
0 and w. Then

    P_H(z,y) = (1+z+⋯+zᵇ) Σ_{i≥0} (zy)^{wi} P_{X_i}(z,1).              (8)

In particular 0≤j−weight≤b+h on this resolution. Neither a returning
adjunction nor orthogonality is required for (8).

Indeed totalize to S=C⋉W[d]. A simple at layer t is an inflated
C-simple S₀ at that position. The comparison out of the bottom
identifies maps with the test from bar X₀[b] to bar S₀[−t].
It preserves weights by the same bottom-cycle comparison and
graded coinduced injectives, allowing weight shifts. The split
base-change formula along S→C has terms

    (W[d])ⁱ X₀[i] ≃ X_i[(d+1)i]      in weight (d+1)i.

This is the [split augmentation calculation](../../representation-at-infinity/notes/2026-12-26-104633-finite-windows-for-tensor-operations-and-their-cones.md#1-two-returns-through-a-square-zero-extension)
with a connective ideal. In each fixed degree the upper bound of
the shifted remainder tends to −∞, so the finite splittings give
the formula also for the whole sum. Thus Extʲ_C(X_i,S₀) contributes
in position wi+b+t+j and generator weight wi. Summing over the
b+1 layers proves (8). The same calculation with an inflated X₀
as target shows that if [X_i,X₀]=0 for i>0, all self-classes of
H have weight zero.

## 5. Generator counts for both Kronecker blocks

Use the [ordinary presentation by binary forms](2026-12-25-174132-multiplication-of-binary-forms-gives-the-ordinary-algebra-over-every-field.md#2-the-presentation)
of the algebra B and the modules L_i. In the order of the two
pencils and the two intermediate vertices, use the labels
C₊*, C₋*, E, H, D₋, D₊ from that presentation. The letters C,D,H
in this paragraph and the following table refer to its vertices.
We claim

    P_{L_i}(z,1) = (i+1) + (12i+8)z + (5i+3)z²,
    P_{D L_i}(z,1) = (i+1) + (8i+6)z + (3i+2)z².                       (9)

Here D L_i in (9) is vector-space duality and the second polynomial
uses the opposite algebra. That assertion was proved in
[§4 of the same calculation](2026-12-25-174132-multiplication-of-binary-forms-gives-the-ordinary-algebra-over-every-field.md#4-projective-multiplicities-on-the-opposite-side).
For the first one, use the three-term projective presentation
of §3 there. Mapping out of L_i to each simple gives the following
dimensions.

    target    vertex   arrow    relation        Hom     Ext¹     Ext²
    C₊*         i+1      0          0            i+1      0        0
    C₋*          i      2i+2        0             0      i+2       0
    E            1      6i+3        0             0      6i+2      0
    H            1       3          0             0       2        0
    D₋           i      7i+3       i+1            0      5i+2      0
    D₊          i+1     4i+2       8i+4           0       0       5i+3

The first pencil, p₀ and t give the required surjections onto the
second through fourth positions of the representation. At D₋ the
arrow w_r is invertible, by its geometric sum formula. At D₊ use
the two pencil arrows together for i>0 and q₁ at i=0. This gives
the Hom column.

For D₋ the coefficient seven of i in the arrow count comes from
w_r, the two w_s, the two inputs for w₀ and the 2i+1 dimensional
input for the last arrow w₁. There are also the arrows V,Z.
The only equation is the second component of s. Its w_s
variations already cover the relation space for i>0 because
X S_{i−1}+Y S_{i−1}=S_i. At zero use V. For D₊ keep just the
two pencil arrows, the two q's and the r relation. The latter
map onto S_i is surjective by w_r and the same spanning for
i>0, and by a q at zero. Its kernel has dimension i+1 and is
therefore filled by the vertex column. After eliminating it the
remaining 2i variables are the w₁ inputs from the minus space
of the doubled pencil. They map injectively by the formula for
∂₁ on the two pencils at 2i and 0. For clarity, the relation
dimension 8i+4 comes from i+1, i, 2i+1 and 2(2i+1) for the four
rows. This proves the table and (9) over any field.

## 6. Over every field

Apply §4 to C=B⊗Bᵒᵖ and X_i=L_i⊠D L_i with W the functor
in the [two-adjoint construction](2026-12-26-120908-two-adjoints-for-a-one-sided-sequence-give-the-symmetric-construction-over-every-field.md#1-the-criterion).
Take h=4. Formula (9) gives P_{X_i} by multiplication. Its constant
coefficient is (i+1)² and every coefficient is O((i+1)²).
Since b≥w−1, (8) gives

    β_H(j)=Θ((j+1)²).

For the lower bound take i=floor(j/w) and use the constant
coefficient. For the upper bound just a bounded number of i can
contribute at any position j.

Use the [two parallel arrows](2026-12-26-120908-two-adjoints-for-a-one-sided-sequence-give-the-symmetric-construction-over-every-field.md#3-supplying-exactly-one-first-extension)
to make M₀ with a single first extension. We recall the calculation
needed for its projectives. At both ends take N′=H⊠H over A⊗A,
with identity structure maps on the identity arrow and on the
arrow which evaluates the second factor at the chosen line,
moves the first factor to the second and inserts H at the first.
This is graded, uses an H of weight zero, and its bimodule has
weights between 0 and 2w. The weight-zero algebra of the diagram
again has finite global dimension. Induction from N′ at the source
maps onto M₀ with kernel N′ at the target, since the map on the
two copies of N′ is addition. As for (4), the cross entries
between induced projectives are radical. Thus

    P_M = P_{M₀} = (1+z) P_H².                                         (10)

For the first equality choose the vertex of H given by the two
top vertices in (9) at the bottom of the line, and the product
of these vertices at the source of the two arrows. There is a
line there surviving in the top, so (6) applies. All self-maps
in the two-arrow computation have weight zero since the two
copies of H have this property and the arrows are homogeneous.
In particular the first extension is of weight zero. The bounded
regular dual and the vanishing of the entire derived tensor are
those proved in the two-adjoint construction. Thus (1) holds with

    a=2w,        c=2(b+4)+1.

Equations (2), (4), (5) and (8)–(10) give the announced counts.
For the order of growth, convolving two nonnegative sequences of
orders (j+1)^p and (j+1)^q for p,q≥0 gives order (j+1)^{p+q+1}.
For a lower bound keep the middle third of the indices. Thus (10)
has order (j+1)⁵ and (2) has order (j+1)¹⁷. This applies to the
same fixed algebra and the same one-arrow construction as the
consecutive family in §2.

## Canonical implications

The one-arrow construction over every field simultaneously meets
the symmetric and graded interval tests. Its minimal projective
multiplicities and generator weights are given by (2), (4)–(10)
for the indicated choices of input and line.

# Counting quotient maps by the number of extensions in a denominator

Date: 2026-12-24T00:53:43+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let C be the stable category of finite modules over a finite-dimensional
self-injective algebra A, and W=thick(L) with a single finite L. Write
q:C→T=C/W. In this setting each failure of approximation requires
countably many maps, by [the counting theorem](2026-12-24-002031-counting-approximations-in-a-verdier-quotient.md).
We distinguish failures with that same cardinality.

Write ⟨L⟩₁ for summands of finite sums of arbitrary shifts, ⟨L⟩_a for
summands of a-fold extensions thereof, and ⟨L⟩₀={0}. Filter by

    F_a(X,Y) = {fractions X→N←Y | cone(Y→N) belongs to ⟨L⟩_a}

inside Hom_T(qX,qY). The index counts extension layers, allowing
arbitrary finite multiplicities in each. We prove the following.

* Each F_a is finite-dimensional and grows at most exponentially if
  L is periodic. In the [20-dimensional symmetric example](2026-12-24-005218-a-failure-of-approximation-invisible-to-all-normalized-hom-profiles.md)
  the growth of F_a(P,P) is exponential.
* Under the [two support hypotheses](2026-12-24-003514-where-an-approximation-fails-and-how-many-maps-it-needs.md) all F_a are
  finite-dimensional with a polynomial bound, even for nonperiodic L.
  The degree is at most dim(V(X)∩V(Y)) when this is nonempty.
* When V(L) is a single hypersurface V(f) in the support space,
  with positive homogeneous f of degree d, put

      D = dim ((V(X)∩V(Y)) ∖ V(f)).

  If the difference is nonempty then
  Σ_{0≤j<d} dim F_a(X,Y[j]) has order a^D above and below.
  For the [exterior algebra](2026-12-24-004146-an-affine-chart-for-ungraded-exterior-modules.md) on n+1 generators with
  the hyperplane at infinity removed, dim F_a(k,k) has order a^n.

We give no finiteness assertion for a general nonperiodic generator
without the support hypotheses.

## 1. The filtration

The sets F_a are subspaces. For addition, in triangles U_i→Y→N_i
for two denominators take the cone of U₁⊕U₂→Y. This gives a common
denominator of the same level. The spaces increase and exhaust Hom
by the definition of thick generation. Composition satisfies

    F_b(Y,Z) F_a(X,Y) ⊆ F_{a+b}(X,Z).

Indeed push out Y→N along the numerator Y→N' of the second fraction
by a homotopy pushout. The new denominator out of N' has the same
cone as the one out of Y, and composing with Z→N' adds the levels
by the octahedron. We use the standard extension calculus here.
Associativity of extensions follows by the octahedron, and taking
summands commutes with forming the summand closure of extensions by
adding complementary split terms to the triangle.

If L' also thickly generates W, some level c for L contains L',
so the filtration for L' at a is contained in that for L at ca.
The converse holds with another constant. Thus bounds by powers
and bounds between two exponentials of bases greater than one are
unchanged by the chosen generator. The same definition using left
fractions gives the same spaces by completing the square in a
triangle with the same cone.

## 2. Periodic generators and exponential growth

Suppose there are only finitely many shifts of L up to isomorphism.
Let J be their sum and start with Y₀=Y. At each step form

    J_i → Y_i → Y_{i+1} → J_i[1],

using a sum of copies of J mapping by a basis of Hom_C(J,Y_i).
The transition kills all maps from all shifts of L. Consequently
the composite Y→Y_a kills every map from ⟨L⟩_a. Indeed on an extension
first kill the map from the first term and factor through the second,
then continue. The cone of the composite itself has level at most a.
Every denominator Y→N of level at most a therefore admits N→Y_a
making the two arrows from Y agree. Hence

    F_a(X,Y) = image of Hom_C(X,Y_a) in Hom_T(qX,qY).

With b_i=dim Hom_C(J,Y_i) the triangle gives
b_{i+1}≤b_i dim Hom_C(J,J[1]) by surjectivity at Y_i.
For X the analogous bound is
dim Hom_C(X,Y_{i+1})≤dim Hom_C(X,Y_i)+b_i dim Hom_C(X,J[1]).
This proves the upper bound without counting maps lost at later stages.

In the symmetric example use L=L₁⊕L₂. In End_T(qP) the maps x₁,x₂
belong to F₁(P,P), since each is an ordinary map followed by the
inverse of the first denominator a. The 2^m words of length m belong
to F_m and are independent. Precompose or postcompose as appropriate
with the reverse word in the y_i. The relations select its coefficient
times the nonzero identity. This proves exponential growth, intrinsic
up to linear rescaling of the index.

## 3. A polynomial upper bound

Use R, the central action, and V of the support note. If W=0 the
filtration is constant, and if W=C it is zero. Otherwise take a
finite list of positive homogeneous elements f₁,…,f_r defining V(L).
There is an integer b≥1 such that f_i^b kills L for all i by
nilpotence on the vanishing set. Thus f_i^{ba} kills every object of
⟨L⟩_a by the triangle argument for central operators.

Fix a≥1. Starting with K₀=Y, take the iterated fibres

    K_i → K_{i−1} → K_{i−1}[ba deg f_i] → K_i[1]

of these powers. Then V(K_r)⊆V(L), so K_r belongs to W.
Write N_a for the cone of the composite K_r→Y. Every map U→Y
from ⟨L⟩_a lifts successively through each K_i, since the displayed
powers kill U and act naturally. Thus Y→N_a refines all denominators
of level a. We only need containment of F_a in the image from N_a.

The octahedron expresses N_a by a bounded number of extensions of
shifts of Y. Indeed the cone of K_i→K_{i−1} is K_{i−1}[ba deg f_i],
and K_{i−1} is built from Y by at most 2^{i−1} factors whose shifts
are sums of earlier ba deg f_j−1. These shifts are nonnegative and
O(a). Finite generation gives

    dim Hom_C(X,Y[m]) = O((1+m)^e),      e=dim(V(X)∩V(Y)),     m≥0.

This is the Hilbert function bound for the finite graded R-module
E(X,Y) with the support of (2) of the support note. For clarity, the
cumulative dimensions of a finite graded module of positive Krull
dimension e+1 have order m^{e+1}, and single terms are O(m^e).
One can use a homogeneous system of parameters on the ring modulo
the annihilator. It is finite over the resulting weighted polynomial
subring, and the module has positive rank there. Homogeneous parameters
exist over finite fields by homogeneous prime avoidance as in the
[generic length argument](2026-12-24-003807-how-a-closed-point-detects-all-its-generalizations.md). Bounding by a finite
sum of shifts of the polynomial ring and below by an embedded shifted free
copy gives the cumulative
bounds by counting monomials. Counting a single weight fixes the last
exponent after choosing the others. If the intersection is empty,
there are no maps by orthogonality. Applying the triangle inequalities
to N_a proves the upper bound.

## 4. Exact degree for a hypersurface

Suppose V(L)=V(f) inside the support space. Put

    G = E(X,Y) / {elements killed by some power of f}.

For 0≤j<d the fractions with denominator f_Y^m shifted by j have
space of dimension dim G_{j+md}. Indeed the denominators are cofinal
by Section 3, and a numerator becomes zero precisely when killed by
a power of f. Here a fraction of level a is represented at m=ba,
since f^{ba} kills the fibre of its denominator. Conversely the cone
of f_Y has some finite level c≥1 by the support hypothesis. The
octahedron bounds the cone of its m-th power by cm, uniformly on
shifts. Thus the block sums of the Hilbert function of G at
m=⌊a/c⌋ and m=ba bound the requested sum below and above.

If the difference of supports is empty, orthogonality in the quotient
gives zero. Otherwise G has Krull dimension D+1. Its localization at
f agrees with that of E(X,Y), and f is regular on G, so no minimal
component of its support lies inside V(f). The block sums
Σ_{0≤j<d} dim G_{j+md} are nondecreasing by injectivity of f.
Their partial sums have order m^{D+1}. A nondecreasing sequence with
these partial sums has order m^D, by using the average up to m for
a lower bound and the sum up to 2m divided by m for an upper bound.

In the exterior case take f=u₀² and X=Y=k. One can see the individual
lower bound in degree zero directly. The classes represented with
denominator u₀^m give all polynomials of total degree at most m in
k[t₁,…,t_n] by (2) of the chart note. The cone of this power has
level at most m for L=cone(u₀). This gives at least binomial(n+m,n)
independent maps. The general polynomial upper bound gives the
matching order, including n=0.

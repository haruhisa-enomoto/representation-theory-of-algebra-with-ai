# Polynomial growth excludes cluster tilting over every field

Date: 2027-01-01T04:47:53+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Theorem

Let Λ be n-representation infinite with n≥2 over any field.
Suppose its higher preprojective algebra A has polynomially
bounded graded pieces. Then **mod Λ admits no n-cluster
tilting subcategory**.

Here is a stronger estimate underlying the proof. Suppose A
is graded coherent on both sides and

    dim Aₘ ≍ (m+1)ᵈ,                      d≥2.

For any X in qgr A with no nonzero subobject having bounded
positive sections,

    dim Hom(O,X(−m)) = O(m^(d−2))                  as m→∞.     (1)

In particular we do not need prime, Goldie or noetherian
hypotheses. We compare the left and right actions on the
same matrices of multiplication by high-degree elements.
The proof first establishes (1) for X of linear growth. A
second argument extracts a linear subobject whenever (1)
fails.

## Notation and inputs

Use left modules and the setup of the
[polynomial growth note](2027-01-01-043254-polynomial-growth-and-the-cluster-tilting-obstruction.md).
Write O for the image of A in qgr A and put

    Uₜ(X)=Hom(O,X(t)),          Hⁱ(X(t))=Hom(O,X(t)[i]).

The latter Hom is in the derived category. Write hⁱ for
its dimension and D for k-duality. Thus Uₜ=H⁰(X(t)),
and the sections U form a graded left A-module over all
integer degrees. A cut at t means the vector space Uₜ.

Under two-sided graded coherence the positive tails of the
following modules are finitely presented on the indicated sides,

    Uₜ(X)      on the left,      D U_{−t}(X)      on the right.

For the second use the computation by a projective complex
and Serre duality from the polynomial growth note. The same
finite presentation property holds starting at any fixed cut,
since finite-dimensional graded modules are finitely presented.
All cyclic modules used below are therefore finitely presented
by graded coherence. Their Hilbert functions are eventually
quasi-polynomial of degree at most d for a common period p.
These inputs need only graded coherence and polynomial growth.

The degree of such a function means the maximum over the p
residues. For any nonzero sheaf its positive section degree
occurs on every residue. This follows from generation by A₁
on the tail, since a lower bound on growth degree at one
residue forces the same lower bound at the preceding one.
The same holds for any cyclic module of nonzero tail.
Moreover a positive leading coefficient of degree e is at
least 1/(e! pᵉ), by finite differences. In particular, if
a cyclic module has degree at least e≥0, then in degree m+c
its dimension is at least a fixed positive multiple of mᵉ
for all sufficiently large m. That multiple can be chosen
independently of the module and the integer c, with the
threshold depending on both.

Call a sheaf bounded if its **positive** section dimensions
are bounded, and linear if they are O(m). A sheaf is called
pure in this note if it has no nonzero bounded subobject.
Every sheaf X has a largest bounded subobject bX. Indeed by
the first section of the
[low-growth note](2027-01-01-044215-low-growth-sheaves-and-the-prime-goldie-obstruction.md)
every bounded subobject T has the sum of its eventual
dimensions over the p residues bounded by

    ∑_{i=0}^{p−1} dim Uᵢ(X).

This integer strictly increases under proper inclusions of
bounded objects. Taking finite sums proves the assertion,
and X/bX is pure. The proof there used only two-sided
coherence and polynomial growth for this bound.

Finally a nonzero section u∈Uₜ(X) generates, in the sheaf
category, the image of the corresponding O(−t)→X. Its high
sections are exactly Aₘu in degrees t+m. This follows by
applying high twists to the kernel and image sequences,
using vanishing of higher cohomology in sufficiently positive
degrees. In particular u cannot be killed by all of Aₘ
for any m≥0 since A is generated in degrees zero and one.


## A multiplication estimate

For every integer t set

    Lₜ(X) = {λ∈D Uₜ(X) | dim λ Aₘ = O(m^(d−2))}.

These are subspaces and together form a graded right
submodule with the dual grading. We only use the indicated
growth bound for **each fixed finite list** of their elements.
No finite generation of this submodule is required.

Fix a map f:X→Z with Z pure. Take t∈ℤ, l≥0 and z∈Aₗ.
Suppose the composite action

    Uₜ(X) → U_{t+l}(Z),                  v ↦ f(zv),

has some row outside Lₜ(X), meaning a functional on the
output whose composite is outside that space. Let a be an
upper bound on the rank of this map, for instance
dim U_{t+l}(X).

We claim that there is a linear subobject N⊂Z such that for
every sufficiently large m one can choose a subspace

    Fₘ ⊂ A_{m−l} z Aₘ ⊂ A_{2m}

whose action after f from U_{t−m}(X) into U_{t+m}(Z)
lands in U_{t+m}(N) and spans a space of maps of dimension

    ≥ c mᵈ / a.                                               (2)

Here c>0 depends only on d and p. Products of subspaces
always mean spans of products.

To prove this, for all i,j≥0 consider the action of Aᵢ z Aⱼ
from U_{t−j}(X) into U_{t+l+i}(Z) after f, as tensors
projected to

    U_{t+l+i}(Z) ⊗ (D U_{t−j}(X) / L_{t−j}(X)).

The resulting spaces are stable under left and right
multiplication, with indices increasing on the respective
side. Their initial space is nonzero by the assumption.
Choose a tensor of smallest positive rank r among all these
spaces, at some i,j. We have r≤a. Write it as

    ∑_{b=1}^r u_b ⊗ [w_b]

with independent lists on each side. Let E be the span
of the u_b and choose a representative h∈Aᵢ z Aⱼ for the
tensor. The actual action of h is

    ∑_{b=1}^r u_b ⊗ w_b + ∑_s v_s ⊗ λ_s,

where λ_s∈L_{t−j}(X) for a fixed finite list.

For any homogeneous element x of A its action either
annihilates E or is injective on E. Otherwise multiplication
on the left gives a nonzero tensor of strictly smaller rank.
Hence for each q≥0 all nonzero u∈E have the same value of
dim A_q u, since their evaluation maps on A_q have identical
kernels.

Take m large and put

    Bₘ = {x∈A_{m−j} | λ_s x=0 for all s}.

Its codimension is O(m^(d−2)). Since w₁ is outside
L_{t−j}(X), dim w₁ Bₘ is at least c₁ m^(d−1) for all m
sufficiently large with c₁>0 depending only on d,p.
Thus h Bₘ acts from U_{t−m}(X) into E after f, and the
dimension of the resulting space of maps is at least this
large, by projection onto the first coordinate of E.

Choose successively maps in this last space and vectors
of U_{t−m}(X), each new map vanishing on all the previous
vectors and nonzero on its own vector. Each imposed
vanishing costs at most r dimensions. We can therefore
make at least c₁ m^(d−1)/r choices, reducing c₁ if needed.
Multiply on the left by A_{m−l−i}. Each chosen map now
contributes at least dim A_{m−l−i}u₁ independent maps.
Indeed this is the dimension of its evaluations on its own
vector after multiplication. Lift a basis of these
evaluations and test linear independence in the order of
the chosen vectors.

As Z is pure, the nonzero section u₁ generates an object
of positive degree at least one. This gives (2) with

    Fₘ = A_{m−l−i} h Bₘ.

If u₁ generated an object of degree at least two, the same
argument would instead give growth at least m^(d+1),
contradicting dim A_{2m}=O(mᵈ). Hence every u_b generates
a linear object, by equality of their action dimensions.
Their sum N is linear and contains the images required
in (2). This proves the claim.


## The linear case of (1)

For a linear sheaf Y write its eventual positive dimensions
on each residue r as αᵣ m+βᵣ and put

    s(Y)=∑ᵣ αᵣ,             β(Y)=∑ᵣ βᵣ.

Both are additive, s takes discrete nonnegative values and

    β(Y(t)) = β(Y) + t s(Y).

For each fixed linear Y, the values β(T) for subobjects T⊂Y
are bounded above. Use induction on s(Y). Bounded subobjects
are controlled by the largest bounded subobject. Subobjects
of the full value of s have β(T)≤β(Y) by taking the bounded
quotient. If there exists a subobject Y′ of strictly
intermediate s, fix one. Every T is an extension of a
subobject of Y/Y′ by one of Y′, so the inductive upper
bounds add. Consequently for any fixed linear Y and any
pure linear X,

    Hom(Y,X(t))=0                        for t≪0.              (3)

Indeed a nonzero image T has s(T) bounded below by a fixed
positive constant. As a quotient of Y it has β(T) bounded
below. But T(−t) is a subobject of X, so β(T) is bounded
above by a fixed constant plus t s(T), impossible.

Now suppose pure linear X violates (1). Abbreviate Uₜ=Uₜ(X)
and Lₜ=Lₜ(X). For every sufficiently negative t, Lₜ is
proper in D Uₜ. Indeed the high tail of the right module
of dual sections is generated from any sufficiently late
cut, and the entire tail would have growth O(m^(d−2))
if all the generators at that cut belonged to Lₜ.

We select as many different negative cuts t as desired.
At each step take J to be the graded left ideal of elements
annihilating all U_s at the previously chosen cuts s. It
is finitely generated and the image Y of A/J in qgr A
is linear. Indeed use bases of the finitely many U_s to
map A into the sum of their shifted section modules. In
nonnegative degrees the targets are finitely presented
and the kernel is J. The growth bound for A/J follows by
its embedding into that sum. For an empty list take J=A.

By (3), for t sufficiently negative no nonzero u∈Uₜ is
annihilated by J. Otherwise the induced map of sheaves
O→X(t) factors through Y. Choose such a t, below all the
previous ones, with Lₜ proper and −t at least all degrees
of a finite list of homogeneous left generators of J.
Take a nonzero u∈Uₜ annihilated by Lₜ. Some generator of
J acts nontrivially on u, and by multiplication on the
left we obtain

    z∈J_{−t}                 with zu≠0 in U₀.

Thus the map by z from Uₜ to U₀ has some row outside Lₜ.

Apply the multiplication estimate with f the identity,
l=−t and a=dim U₀, independent of the choice of t.
The subspace Fₘ at this step acts by zero from U_{s−m}
to U_{s+m} for every earlier s. Indeed its elements
belong to A_{m+t} z Aₘ and z kills U_s. On the new cut
it contributes at least c mᵈ/a independent maps. For
any fixed finite list of our choices take m sufficiently
large for the entire list. Testing first at the earliest
cut, then the second and so on, shows

    dim A_{2m} ≥ (number of cuts) c mᵈ/a.

This contradicts the common upper bound for arbitrarily
many cuts. Thus every pure linear X satisfies (1).

## Extracting a linear subobject

Let X be any pure sheaf violating (1). We shall obtain
another contradiction of the same growth bound, this time
using an ascending sequence of subobjects, always testing
the action from U_{−m}(X) to Uₘ(X).

Start with T=0 and maintain T⊂X linear with X/T pure.
By the linear case just proved, T itself satisfies (1).
The map

    U₀(X) → U₀(X/T)

has some row outside L₀(X). Indeed if every row belonged
to L₀(X), the subspace of U_{−m}(X) carried by Aₘ into
U₀(T) would have codimension O(m^(d−2)), using a fixed
basis of rows. This subspace is exactly U_{−m}(T).
One way to see the inclusion in that space is to pass to
X/T, where a section killed by Aₘ must vanish. This
would give (1) for X.

Apply the multiplication estimate with f:X→X/T, t=l=0,
z=1 and a=dim U₀(X). Obtain a linear N⊂X/T and spaces
Fₘ whose images modulo T lie in N and contribute at least
c mᵈ/a dimensions of independent maps. Enlarge T first
to the preimage of N, then further by the largest bounded
subobject of the new quotient. The result T′ is still
linear with X/T′ pure. Before projection, all the maps
provided by Fₘ have images in Uₘ(T′), since sections are
left exact.

Repeat. Each step contributes at least c mᵈ/a dimensions
independently of all earlier steps, whose maps have zero
projection to the current quotient. Again the threshold
on m may depend on a fixed finite number of steps, but
the constant is independent of them. Arbitrarily many
steps contradict the growth bound on A_{2m}. This proves
(1) in full generality.


## Cohomology of bounded sheaves

We need a second semicontinuity bound. For any bounded
sheaf B there is a constant C such that

    h⁰(B(i)) − h¹(B(i)) ≤ C                  for every i∈ℤ.   (4)

In the HIO–Minamoto equivalence the sufficiently positive
translates B(j) are Λ-modules of bounded dimensions, say
at most C. Choose one point for each in the finite union
of affine varieties of Λ-module structures of the relevant
dimensions. The descending chain of Zariski closures of
tails stabilizes. Thus a fixed sufficiently late B(j)
belongs to the closure of every later tail.

For every fixed m≥0 the function on this union given by

    Y ↦ dim H⁰(Φ^(−m)Y) − dim H¹(Φ^(−m)Y)

is lower semicontinuous, where the cohomology is taken
in the module heart and Φ=(1). Indeed Φ^(−m) is the
m-fold derived tensor power of DΛ[−n] acting by derived
tensor. Use a finite complex of bimodules representing
that power, projective on the right, in nonnegative
cohomological degrees. For example use the bar resolution
of DΛ as a right module, with its commuting left action,
cut at the n-th syzygy which is projective on the right.
Shift by −n and take ordinary tensor powers. All terms
are finite and remain right projective upon taking
tensor powers. The resulting complex after tensoring
with varying Y is locally a complex of vector bundles,
since each right projective is a summand of a finite
free module. For a complex C⁰→C¹→C²→… the displayed
difference is

    dim C⁰ − dim C¹ + rank(C¹→C²).

This proves the semicontinuity. For fixed m the function
is at most C on a late tail of the chosen modules, since
there the output is an earlier positive translate. The
same bound holds at B(j) by closure. Now vary m to cover
all i≤j. The positive bound covers larger i. This proves
(4).

## Conclusion for cluster tilting

Suppose C is n-cluster tilting. Then A is graded coherent
on both sides by the
[coherence note](2027-01-01-025245-representation-dimension-from-one-sided-graded-coherence.md).
The cases d≤1 are excluded in the low-growth note.
For d≥2 the transpose argument in the polynomial growth
note gives a regular R in C with positive section degree
at least d−1. By regularity its dimensions are given by
one quasi-polynomial on all integers, so its negative
section degree is also at least d−1.

Put B=bR and X=R/B. As H¹(R(i))=0 for all integers i,
the long exact sequence gives

    h⁰(R(i)) = h⁰(X(i)) + h⁰(B(i)) − h¹(B(i)).

But X is pure, so (1) and (4) give h⁰(R(−m))=O(m^(d−2)).
This contradiction proves the theorem.

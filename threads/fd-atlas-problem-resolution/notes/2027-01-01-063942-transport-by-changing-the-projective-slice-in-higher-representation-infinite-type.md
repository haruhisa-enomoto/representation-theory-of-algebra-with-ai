# Transporting cluster tilting by changing the projective slice in higher representation infinite type

Date: 2027-01-01T06:39:42+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## The transport theorem

Let Λ, Γ be n-representation infinite over a field k, n≥2.
Use finite left modules, the bounded derived category D of each
module category, and Φ=νₙ⁻¹ where νₙ is Serre followed by [−n].
Suppose that a k-linear triangle equivalence

    E : D(Γ) → D(Λ)

satisfies the following two conditions,

    Φ_Λ^m EΓ ∈ mod Λ,         Φ_Γ^m E⁻¹Λ ∈ mod Γ         (m≫0).       (1)

Use 𝒫, ℐ, ℛ for the n-preprojectives, n-preinjectives and
n-regulars, respectively. For example ℛ consists of the modules
all of whose Φ-twists are modules.

**Theorem.** E identifies ℛ_Γ with ℛ_Λ, preserving exact sequences.
The assignment

    C ↦ C′ = add(𝒫_Γ ∪ ℐ_Γ ∪ E⁻¹(C∩ℛ_Λ))

is a bijection between the n-cluster tilting subcategories of
the two module categories. It already bijects subcategories
equal to each of their two perpendiculars in Ext degrees
1 through n−1. On these subcategories it preserves and reflects
contravariant finiteness and covariant finiteness individually.

In particular:

* For tensor products of representation-infinite path algebras,
  changing orientations by source or sink reflections on any of
  the factors preserves existence of n-cluster tilting. In a
  tree factor every orientation is allowed. Consequently the
  nonexistence theorems for the
  [periodic trees](2027-01-01-052329-periodic-regular-modules-exclude-cluster-tilting-for-products-of-two-wild-trees.md)
  and [squares of wild stars](2027-01-01-054539-periodic-configurations-for-the-square-of-every-wild-star-in-characteristic-zero.md)
  extend to every orientation with the same field hypotheses.
* In a tensor product of higher representation infinite algebras
  of total higher dimension n, each independent twist on the
  factors permutes the n-cluster tilting subcategories by acting
  on the regular parts and restoring the two transjective parts.

The proof uses no separate coherence hypothesis. Condition (1)
is essential to the argument. We do not assert invariance under
an unrestricted derived equivalence.

## Regular objects and perpendiculars

The equivalence commutes with Serre functors and hence with Φ.
By (1) we have also

    Φ_Λ^(−m) E DΓ ∈ mod Λ,     Φ_Γ^(−m) E⁻¹ DΛ ∈ mod Γ        (m≫0).   (2)

Here D applied to an algebra denotes k-duality. Indeed the k-dual
of cohomology in degree i of Φ_Λ^(−m) E DΓ is

    Hom_Γ(DΓ, Φ_Γ^m E⁻¹ DΛ[−i])
      ≅ Hom_Γ(Γ, Φ_Γ^m E⁻¹ Λ[−i]),

using Serre on both objects. The assertion follows from (1),
and likewise in the opposite direction.

Take X∈ℛ_Λ. The degree-i cohomology of Φ_Γ^t E⁻¹ X is

    Hom_Λ(EΓ,Φ_Λ^t X[i]).

Twist both entries by Φ_Λ^m for m≫0 to see vanishing for i<0
by (1). Its dual is

    Hom_Λ(Φ_Λ^t X,E DΓ[−i]).

Twist both entries by Φ_Λ^(−m) and apply (2) to get vanishing
for i>0. This proves regularity, and the other direction is the
same. Exactness follows from the triangles on modules.

Recall the [perpendicular argument](2027-01-01-025245-representation-dimension-from-one-sided-graded-coherence.md#consequence-for-cluster-tilting)
and the cited trichotomy of
[Herschend–Iyama–Oppermann](https://arxiv.org/abs/1205.1272v1),
arxiv-source.tex lines 864–922 and 1020–1031.
A subcategory C as in the perpendicular assertion contains 𝒫
and ℐ and its remaining indecomposables are regular. Its regular
part is Φ-stable in both directions. The two transjective parts
together are orthogonal in the stated degrees to themselves and
to the regulars in both orders. An indecomposable orthogonal to
the two transjective parts in both orders is transjective or
regular.

Thus C′ is orthogonal in these degrees. Its two perpendiculars
coincide, since νₙ takes the nonprojective indecomposables in
C′ bijectively to the noninjective ones in C′, and

    D Extⁱ(Y,Z) ≅ Extⁿ⁻ⁱ(Z,νₙ Y)            (1≤i<n)

for such nonprojective Y, by Serre duality. Any indecomposable
in this perpendicular outside the transjective parts is regular.
It therefore goes to the perpendicular of C by the equivalence
and the trichotomy, proving membership in C′. This proves the
bijection for perpendiculars.

## Approximations in the derived category

For a subcategory C as above put

    T = add{C[an] : a∈ℤ} ⊂ D(Λ).

This is the additive closure of the regular part with these
shifts, together with

    W_t[an],          W_t=Φ_Λ^t Λ,           t,a∈ℤ.

Indeed W_t for t<0 is a preinjective shifted by [−n].
We will prove transport of right approximations. The left
argument is dual.

The subcategory T is orthogonal to itself in degrees 1,…,n−1
by global dimension and the corresponding vanishing for C.
It equals its right perpendicular in these degrees. Indeed
testing with Λ[an] forces cohomology in degrees divisible by n
only. Such complexes split into their shifted cohomology modules,
by truncation since the connecting maps use Ext in degrees at
least n+1. The remaining tests put all these modules in C.

If C is contravariantly finite in mod Λ, T is contravariantly
finite in D(Λ). For clarity, for each X in D(Λ) and each shift
the functor Hom(−,X[an]) on C is finitely generated. Represent
X[an] by a bounded injective complex. The functor on C is
a quotient of Hom(−,Z) on C where Z is the module of cycles
in degree zero, so a right C-approximation of Z supplies the
assertion. Only finitely many shifts give nonzero functors,
proving the derived approximation property. Conversely a
right T-approximation of a module restricts to a right
C-approximation by taking just its unshifted summands. Any
composite from a module through a module with a nonzero
shift to a module vanishes.

For any X∈D(Λ) a right T-approximation T₀→X can therefore be
completed to a triangle

    T₀ → X → Y → T₀[1]

in which Y is an iterated extension of objects in

    T[1], T[2], …, T[n−1].                                    (3)

Indeed repeatedly take a right T-approximation and replace its
target by the cone shifted by [−1]. At each step the vanishing
of Hom(T,−[i]) starts at i=1 by approximation and increases
by one degree by the long exact sequence. After n−1 steps
we have an object of T by the right perpendicular assertion.
The triangles give (3).

## Comparing the two projective orbits

Write T′ for the corresponding subcategory on the Γ side,
and W′_s=Φ_Γ^s Γ. We compare them via E. For fixed t,

    Hom_Λ(E W′_s,W_t[i])
       = Hⁱ(Φ_Γ^(t−s) E⁻¹ Λ).

For t−s≫0 this is concentrated in i=0 by (1). For s−t≫0
it is concentrated in i=n by (2), since Λ=Φ_Λ DΛ[−n].
Hence it vanishes for i not divisible by n, uniformly in i,
when |s−t| is sufficiently large. The analogous vanishing
against the common regular summands with their n-fold shifts
holds for all s by regularity. Consequently,

    Hom_Λ(E W′_s[an],Y)=0

for the Y in (3) except at finitely many pairs (s,a).
For the finitely many possible s, only finitely many a need
be considered by boundedness. Also Hom_Λ(E R[an],Y)=0 for
R∈C′∩ℛ_Γ.

We need one more fact. **Every object of T has a right
E T′-approximation.** Only the W_t have to be treated.
On the Γ side put W=E⁻¹ W_t. Choose l large so that
M=Φ_Γ^l W is a module. The subcategory T′ is stable under
Φ_Γ in both directions, so it suffices to approximate M.
Choose a projective epimorphism P→M. The map

    P → M

lifts all maps from modules shifted by [−n], by global dimension
at most n. Here P belongs to T′. For other shifts only unshifted
source modules have to be considered.

There are no maps from the regulars to M. For R regular twist
both R and M by a high negative power of Φ_Γ. The source remains
a module and the target becomes a module shifted by [−n],
by (2) and the formula for Λ above. There are maps from only
finitely many possible preprojective and preinjective indices:
for W′_s with s≫0 this follows by taking degree-zero cohomology
of Φ_Γ^(−s)M, and for W′_s[n] with −s≫0 by taking degree −n
of Φ_Γ^(−s)M. These vanish by (2) and (1), respectively. Add
maps from a basis of each of the remaining finite-dimensional
Hom spaces. This proves the required relative approximation.

Finally every map from E T′ to X factors through T₀→X except
possibly on the indicated finitely many W′_s[an], by the
triangle and (3). Use a right E T′-approximation of T₀
and supplement the composite to X by bases of these remaining
Hom spaces. This gives contravariant finiteness of T′ and
therefore of C′. The reverse follows by E⁻¹. For left
approximations apply the result to the opposite algebras and
the equivalence conjugated by vector-space dualities. Duality
exchanges Φ with Φ⁻¹ and the projectives with the injectives,
so (2) gives exactly (1) on the opposite side. This proves
the theorem.

## Reflections and independent twists

For the tensor-product applications use the
[independent twist formulas](2027-01-01-050319-a-polynomial-factor-excludes-cluster-tilting-in-tensor-products.md),
assuming as there that the tensor product has global dimension
at most the sum of the higher dimensions. Each independent
power of Φ on a factor satisfies (1) together with its inverse,
since all indices eventually become nonnegative. The same
test works for a tensor product of equivalences implemented by
derived bimodule tensor products and each satisfying (1).

For a source or sink reflection of an acyclic path algebra
one can also see the test directly. At a sink i the derived
reflection replaces the complex at i by the cone of

    ⊕_{a:j→i} X_j → X_i

shifted by [−1], reversing the arrows using the maps to the
summands. Its inverse at the new source uses the unshifted
cone of the outgoing map. These constructions on diagrams
of complexes preserve quasi-isomorphisms and give inverse
equivalences by the cone triangles, choosing matching signs
on the reversed arrows. The constructions work unchanged
with coefficients in modules over the other tensor factors.
They commute with exterior tensor products in those factors.

The vertex projectives away from i go to the corresponding
projectives, since for them the displayed map at the sink
is an isomorphism by the last arrow of a path. The projective
at i goes to the new simple injective at i shifted by [−1],
that is Φ⁻¹ of the new projective at i in the hereditary
factor. Thus the inverse reflection sends the new projective
at i to Φ of the old projective. Both directions satisfy (1)
after tensoring as well. This establishes the reflection
assertion. For a tree any two orientations are connected
by these operations: induct after removing a leaf,
reflecting that leaf if needed before each reflection of
its neighbor, and adjust the leaf at the end.

## One-sided coherence and all local cohomological dimensions

There is an additional consequence of (1), also for n=1.
The higher preprojective algebras Π_Λ and Π_Γ are graded
left coherent simultaneously, and graded right coherent
simultaneously. In the left coherent case E identifies
the HIO–Minamoto hearts and takes each qgr_l Π_Γ onto
qgr_l Π_Λ. These are the subcategories defined by the
local cohomological dimension bound l+1 before passage
to the quotient.

Indeed consider the two derived subcategories defined by
requiring all high positive Φ-powers to have cohomology
in degrees at most zero, respectively at least zero.
By Minamoto's criterion as recalled in HIO,
arxiv-source.tex lines 2295–2336, these give a t-structure
exactly in the graded left coherent case. Its heart is
qgr Π, with Φ acting by (1), the grading shift.

The equivalence identifies these two subcategories before
assuming coherence. To see the at-least-zero condition for
E⁻¹ X, test

    Hom_Λ(EΓ, Φ_Λ^m X[i])                         for i<0.

Twist both sides by the same fixed positive power making
EΓ a module. For m≫0 the tests vanish by the corresponding
condition on X. For the at-most-zero condition dualize
the test for i>0 to

    Hom_Λ(Φ_Λ^m X, E DΓ[−i]).

Twist by a fixed negative power making E DΓ a module,
using (2), and again use the condition on X. The reverse
assertions follow in the same way. Thus the criterion
applies, and the opposite algebras give the right-handed
assertion as above.

Finally, by HIO, arxiv-source.tex lines 2376–2444,
X in the heart belongs to qgr_l Π precisely when
Φ^m X has module cohomology in degrees at most l
for **all** integers m. The second test above for i>l,
now with all m allowed, proves the assertion for this
filtration.

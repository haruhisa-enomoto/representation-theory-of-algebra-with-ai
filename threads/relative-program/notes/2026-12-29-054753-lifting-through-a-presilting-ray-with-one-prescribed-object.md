# Lifting through a presilting ray with one prescribed object

Date: 2026-12-29T05:47:53+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use a finite-dimensional algebra A over a field k and a sincere
finite contravariant module W on its projectives. Write D for
the two-term complexes X of projectives with Hom(X,W)=0, using
derived Hom to modules and degrees −1,0. Use triangles with
all terms in D. A splitting list means a list such that every
triangle in question with middle in its additive closure splits.

Let P in D be indecomposable presilting, p=[P], J=J(p) the
p-semistable category and W_p the largest p-tight submodule of W.
Use the convention of weight zero with nonpositive submodule
weights. Identify J with mod Λ for a finite-dimensional algebra.
Suppose W_p is sincere there, as is automatic for an extreme ray
of the submodule inequalities by
[the covered-ray argument](2026-12-28-222303-lifting-a-missing-weight-from-a-semistable-category.md).

We give a reduction for constructing a finite or infinite list
in D **including P** with additive closure closed under sources of
inflations. It starts with a splitting list in the two-term category
for Λ,W_p and leaves a test with only **one** possible vertex in
degree zero of a radical representative. This can be combined with
the [reduction on the radical of the target](2026-12-29-054753-lifting-a-list-through-the-radical-of-the-target-category.md).

## 1. Restricting to J

The inclusion of J into mod A defines a functor

    ρ: Kᵇ(proj A) → Kᵇ(proj Λ).

Indeed each projective evaluation restricts to an exact functor
on mod Λ, hence is represented by a finite projective. One can
see this by evaluating on the regular module and using finite
free presentations and flatness, then taking the projective dual.
Maps are given by Yoneda. Applying this functor termwise gives
the indicated triangle functor. For X in D the restriction ρX
passes the W_p test since W_p is a submodule of W. We have ρP=0.

Use the large completion T of P with torsion class

    V = {M : Hom(P,M[1])=0} = {M : every quotient has weight ≥0}.

Here we use the two-term correspondence and the
[completion hearts](../../brick-semibrick-bicompact/notes/2026-11-28-190530-almost-split-sequences-and-the-two-bricks-of-a-silting-ray.md)
as in the covered-ray argument, over arbitrary fields. In particular
for T the heart V^⊥[1] ∗ V is equivalent by Hom(T,−) to modules
on add T. In this heart the Serre subcategory killed by the P
evaluation is J, in degree zero. Thus ρ induces the quotient
add T/[P] on T, identifying this quotient with proj Λ in degree
zero. This follows also by applying Yoneda to the restricted
projective evaluations. The positive and negative cohomology of
their derived evaluations on J vanish since J is in the heart.

Let Z be the two-term complexes X with

    Hom(P,X[1])=0=Hom(X,P[1]).

Then X belongs to D exactly when ρX passes the W_p test. Indeed
H⁰X belongs to V, by the two-term cokernel formula. The quotient
W/W_p lies in V^⊥ by strict negativity on nonzero submodules.
This gives the assertion by applying Hom(H⁰X,−).

We include the needed form of the correspondence on objects.
The indecomposables of Z other than P correspond bijectively by ρ
to indecomposable two-term complexes on Λ.
For X in Z take a minimal right add T-approximation T₀→X.
Complete it to

    T₁ → T₀ → X → T₁[1].                                            (1)

The approximation surjects on H⁰ since V=Fac H⁰T and module maps
lift between projective presentations. Hence T₁ is two-term, by
splitting off the last projective term in the shifted cone.
We have Hom(T,T₁[1])=0 by the approximation. Also
Hom(T₁,T[1])=0 by (1) and degrees, giving Hom(T₁,T₁[1])=0 by
applying Hom(−,T₁[1]) to (1). Independence of two-term presilting
classes and the full rank of T give T₁ in add T. The map T₁→T₀
is radical by minimality and all maps T₁→P factor through it by
Hom(X,P[1])=0. Thus T₁ has no P summand. Deleting P from both
terms gives a minimal complex for ρX.

Conversely lift a radical differential in add T/[P] to T₁→T₀
without P copies and append the minimal number of P target
components making every map T₁→P factor. Its cone X has terms
a priori in degrees −2 to 0. To see that it is two-term we show

    Hom(T₀,M[1]) → Hom(T₁,M[1])

is onto for every module M. Replacing M by its V-free quotient
does not change these groups by the Hom sequence. For M in V^⊥
the object M[1] belongs to the completion heart and has no nonzero
map to J by the degrees. Hence its module in the heart is
generated on P, since the quotient by this trace is supported
away from P. It follows that all maps T₁→M[1] factor through
sums of P, as required. Thus Hom(X,M[2])=0 for every M, excluding
a negative second term in a radical complex. By (1) we have
Hom(P,X[1])=0 and the added components give Hom(X,P[1])=0.

The lift is unique up to isomorphism and extra P summands of X.
In fact isomorphisms downstairs lift on T terms without P and
the remaining differences in the differential factor through P.
The augmented maps then factor through one another for a fixed
identification of the source. Their left minimal parts agree
by the projective cover of the image on covariant representables.
The non-P target components are already minimal downstairs.
Redundant P components give just P summands in X. This description
is additive and (1) uses a right minimal approximation since the
first map is radical and Hom(T,T₁[1])=0. This proves the claimed
correspondence.

## 2. The new test

Take pairwise distinct indecomposables Fᵢ forming a splitting list
for Λ,W_p. Write Rᵢ for their indecomposable lifts in Z ∩ D and put

    U = add(P,Rᵢ),     D₁ = {X in D : Hom(X,P[1])=0}.

An arbitrary object X of D has a triangle

    P_X → X' → X → P_X[1],       P_X in add P,    X' in D₁,          (2)

using a left add(P[1])-approximation for the last map. Indeed P
is presilting. Also ρX'=ρX. This uses only finite sums even for
an infinite list.

In D₁ the subcategory U is closed under deflations. In fact if
Y→F→Z' is a triangle there with F in U, then Hom(P,Z'[1])=0 by
the same vanishing on F and the two-term degrees. Restriction by
ρ gives a split triangle. The correspondence in §1 puts Z' in U.
In particular a deflation in D₁ from U to Rᵢ splits. Its reduction
is split epic. Some component from Rᵢ induces a unit by locality
and Krull–Schmidt, hence is a unit since a nonunit endomorphism
would be nilpotent.

A map between objects of U is a deflation in D₁ exactly when
it evaluates injectively on the contravariant module

    W' = Dₖ H⁰(−) ⊕ Hom(−,W[1])    on U,

where Dₖ denotes vector-space duality. Indeed surjectivity on H⁰
gives a two-term first term and the other test puts it in D.
It belongs automatically to D₁ by the Hom sequence and the
two-term degrees. The socle of W' contains every Rᵢ simple by
the split epimorphism assertion. One can test on each finite
list by the map of generators of the radical into Rᵢ. Also
W'(P) is nonzero since W is sincere if H⁰P=0, when P must be
a shifted projective. Thus the restriction to P has full socle
support.

## 3. Back to the original problem

Suppose the two-term category on U for W' has a splitting list
containing P[1] and additional nonisomorphic indecomposables
dⱼ. Each radical dⱼ is a deflation

    R → P',         R in U,         P' in add P

in D₁, with first term Lⱼ there. The shift P[1] gives P itself.
Then **P together with all Lⱼ is closed under sources of
inflations in D**, and the additional indecomposables Lⱼ are
pairwise distinct and different from P.

First work in D₁. Composition of an inflation into a sum of
the first terms with their presentation inflations gives two
deflations on U by §2. The triangle of composable maps in the
homotopy category of U splits. Thus its first term as a complex
is a sum of the indicated list up to contractible complexes, so
the given inflation has source in add(P,Lⱼ). In fact the triangle
in D₁ splits too, by the section calculation in
[the target reduction, §4](2026-12-29-054753-lifting-a-list-through-the-radical-of-the-target-category.md). Since dⱼ is radical
and indecomposable, a decomposition of Lⱼ into nonzero summands
would give such a factorization with both complexes nonzero, an
impossibility. The first map Lⱼ→R is a left U-approximation
by Hom(P',U[1])=0, and left minimal by radicality of dⱼ and
the Hom sequence. Hence Lⱼ determines its inflation and dⱼ up
to isomorphism, giving distinctness.

Finally take a triangle Y→F→X in D with F in the stated list
up to sums. Then Y belongs to D₁ by the Hom sequence and the
degrees. Apply (2) to X. Pulling back to F splits since F is
in D₁. The common-target construction gives a triangle
Y→F ⊕ P_X→X' in D₁. This proves the asserted closure in D.

One may always restrict to just finitely many indices, since
the deflation argument applies on the corresponding list of
Rᵢ and W' restricts as stated. In particular any one Fᵢ gives
at least one Lⱼ by the
[one-shift result](2026-12-28-234037-adjoining-a-splitting-complex-to-prescribed-projective-shifts.md).
The number of labels obtainable with P is a separate issue.

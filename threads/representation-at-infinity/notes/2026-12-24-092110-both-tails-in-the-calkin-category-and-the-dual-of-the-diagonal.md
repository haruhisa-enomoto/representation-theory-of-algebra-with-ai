# Both tails in the Calkin category and the dual of the diagonal

Date: 2026-12-24T09:21:10+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional over a field k, and use the dg
categories on finite modules

    𝒯 = 𝒮_A,              𝒰 = 𝒮_{Aᵒᵖ}ᵒᵖ,

with H⁰ denoted by T and U. Use cochain grading, k-duality D,
right dg modules (contravariant functors) and derived operations.
A dg module is **locally finite** here if its cohomology is
finite-dimensional in each degree at each object. There is no
total bound. Use the diagonal Δ(B,C)=𝒯(B,C), with bimodules
contravariant in B and covariant in C. A subscript on RHom
can specify the dg category of modules, so RHom_{𝒯ᵉ} denotes
derived maps of bimodules.

## 1. Statements

Write 𝓛 for the dg category of locally finite right 𝒯-modules.
Use homotopically projective models. There is a functor

    ∂:𝓛→𝒰

given by keeping the **positive** tail of the cochain complexes.
The other tail remembers the full module. More precisely:

**Theorem.** For M,N in 𝓛 there is a natural identification

    RHom_{𝒯ᵉ}(Δ, N ⊠ D M) ≃ 𝒰(∂M,∂N)[−1],                            (1)

where the coefficient at B,C is N(B)⊗ₖD M(C). In particular
the natural map from the left side to RHom_𝒯(M,N) by evaluation
is zero in the derived category. The derived maps of diagrams
obtained by taking M,N to the Calkin category of k are

    RHom_𝒯(M,N) ⊕ 𝒰(∂M,∂N),                                           (2)

with componentwise composition. Ordinary derived maps go to
the graph of ∂. This holds **without** a Hom-finiteness or
separability assumption on A or its singularity categories.

Now assume T Hom-finite. Let F,R:𝒯→𝒰 be the dg lifts in the
[two quotient theorem](2026-12-24-090332-two-quotients-onto-the-other-side-and-the-domain-of-serre-duality.md). With
h_Y=𝒯(−,Y) and h^X=𝒯(X,−), we have

    ∂h_Y ≃ R Y,                   ∂D h^X ≃ F X[1].                    (3)

Two consequences describe the categorical geometry and the
duality of the quotient.

* The perfect hull of [Efimov's category at infinity](https://arxiv.org/abs/1711.00756v1)
  of 𝒯 is 𝒯×𝒰, with the Yoneda functor given by (1_T,R).
  For 𝒯ᵒᵖ the answer is 𝒯ᵒᵖ×𝒰ᵒᵖ, using F with a fixed shift.
  This concerns the hull of the Yoneda image, called the
  **algebraizable** part in the smooth case.
* The dual of the diagonal has the bimodule formula

      Θ_𝒯(X,Y) ≃ 𝒰(F X,R Y)[−2].                                    (4)

  More explicitly, we use

      Θ_𝒯(X,Y) = RHom_{𝒯ᵉ}(Δ, h_Y ⊠ h^X).

  Thus pointwise finite cohomology in every degree of Θ_𝒯
  is equivalent to Hom-finiteness of U. It is also equivalent
  to Θ_𝒯 being representable in the first variable for every
  second argument, or corepresentable in the second for every
  first argument. In that case both hold, and

      Θ_𝒯(X,Y) ≃ 𝒯(S X,Y)[−1],                                       (5)

  for a dg lift S of the Serre autoequivalence. In particular
  a bimodule (d−1)-Calabi–Yau **Serre pairing** then gives
  Θ_𝒯≃Δ[−d]. The shift in this conclusion is one higher.
  For smooth 𝒯, Θ_𝒯 is the usual inverse dualizing bimodule.

For example in the large-shift counterexamples to Gorenstein
symmetry the positive component of the Calkin construction has
infinite-dimensional Hom spaces, even though every fixed degree
of the input has only finite-dimensional maps. Section 6 identifies
both functors in that setting.

## 2. Maps in the Calkin category

Use [Efimov, arXiv:1711.00756v1](https://arxiv.org/abs/1711.00756v1),
arxiv-source.tex lines 510–520, 923–935 and 950–961, for the
Calkin category, the distinction between the two categories
of perfect complexes at infinity and the Hochschild cochain
model. We recall the argument for the maps used here.

For complexes V,W set

    Calk(V,W) = Homₖ(V,W) / (W⊗ₖ D V).

The subcomplex consists of maps of finite **total** rank. In
each homogeneous degree these are the maps of finite rank
supported on finitely many source degrees. Write 𝒢₋ and 𝒢₊
for the two dg categories of germs, with Hom complexes using
all homogeneous maps modulo those zero far enough in the
negative and positive directions respectively. Use termwise
finite complexes, or allow all complexes with finite cohomology
in each degree. The inclusions of the smaller dg categories
are quasi-equivalences since a complex of vector spaces splits
as its cohomology plus a contractible part. The same observation
holds for the corresponding full subcategories of Calk.

On this full subcategory of Calk taking both germs gives a
quasi-equivalence to 𝒢₋×𝒢₊. For graded spaces finite in every
degree the map on each Hom complex is an isomorphism: combine
any two graded maps by using each on its own half, and the
joint kernel consists exactly of finite-rank maps. The same
calculation gives essential surjectivity by combining objects.
Splitting off the contractible parts proves the assertion
on all the indicated objects. Graded duality D exchanges 𝒢₋
and 𝒢₊ and reverses diagrams. For complexes with finite
cohomology in each degree the map to the double dual is a
homotopy equivalence, so one can also use this duality before
choosing any splittings.

For strict dg diagrams M,N on 𝒯ᵒᵖ with values in complexes,
the short exact sequence of coefficients for the Calkin
category gives a triangle

    RHom_{𝒯ᵉ}(Δ, N ⊠ D M) → RHom_𝒯(M,N)
        → Maps_Calk(M,N) → .                                          (6)

In the middle and last terms the coefficient bimodules before
taking maps out of Δ are

    Homₖ(M(C),N(B)),           Calk(M(C),N(B)).

Here Maps means the derived maps between the diagrams after
postcomposition, with values in right modules over Calk via
Yoneda. To see the formula take a two-sided bar resolution of
the diagonal. Equivalently resolve the source diagram by its
bar resolution with a representable at each evaluation. The
map complex into the second diagram then has terms indexed
by strings of arrows in 𝒯, with output a map between the
evaluations at the ends of the string. Yoneda on the target
gives the displayed coefficients. The differentials agree
by the two compositions and the internal differentials.
The same proof applies with a germ category as target.
All Hom totalizations in this calculation are products, as
in the ordinary bar formula for derived Hom. It also proves
compatibility with extra dg variables. One can work in a
larger universe throughout.

## 3. Why the negative half retains all maps

Taking k-duals identifies the opposite of 𝓛 with the dg
category of covariant locally finite diagrams on 𝒯. Each is
the same as a quasi-functor to the dg category of termwise
finite complexes of vector spaces, up to quasi-equivalence.
Indeed evaluate in all complexes and use the full inclusion
of the termwise finite ones. Dually for diagrams with values
in the germ categories one can reverse arrows and change sign
of the tail. This statement about derived maps follows either
by reversing the order of the bar strings and dualizing the
output maps with the graded signs, or by the bar formula for
the coefficient bimodule after exchanging its two variables.
In particular this duality applies also to the full subcategories
of diagrams under consideration with strictly defined values on
all complexes.

By the [dg diagram calculation](2026-12-24-063017-duality-by-taking-tails-of-complexes-of-vector-spaces.md#1-a-general-formula)
with the trivial filter, the covariant locally finite diagrams
are modeled by acyclic complexes Q of finite right projectives.
The corresponding functor on bounded complexes is Q⊗_A−. The
same calculation for either tail applies to the operations of
taking germs.

For the **positive** cochain tail, taking germs of acyclic Q
is a quasi-equivalence onto the category of complexes exact in
that tail, with maps of germs. Indeed an exact right-hand end
of a complex can be completed by a projective resolution of
the first kernel. A chain map in high degrees between acyclic
complexes extends downwards by projectivity and exactness of
the target. At the next step the required image is in the
kernel of the following differential by the chain equation
already known. A homotopy in high degrees extends by the same
argument: after subtracting its commutator with the differential,
a map zero in high degrees is null-homotopic by descending
induction. Apply this to all shifts for the quasi-isomorphism
on maps.

For the **negative** cochain tail of Q the answer is 𝒮_{Aᵒᵖ}
by the cited calculation. It keeps the singular image of the
degree-zero cokernel for a full acyclic complex. Thus for the
original contravariant diagrams the negative germ retains all
maps, and the positive germ is the functor ∂ to 𝒰 defined by
dualizing, taking the negative germ and viewing the result
in the opposite category.

This proves (2), including the map into it from ordinary
derived maps. In (6) the second arrow is the graph of a map
with identity first component, up to the identified natural
equivalences. Its fibre is the other component shifted by −1,
giving (1) naturally even for dg families of the two variables.

## 4. The perfect hull and the dualizing bimodule

Suppose T is Hom-finite. All h_Y and D h^X belong to 𝓛.
The diagrams used to define R and F in the two quotient theorem
are precisely D h_Y and h^X, with E' J X=F X[1] in U. Thus
the description of ∂ gives (3). By (2), for the full subcategory
on the h_Y after passage to Calk the complexes of maps are

    𝒯(X,Y) ⊕ 𝒰(R X,R Y).

The image of every object decomposes into its two components
in the product category. After taking the perfect hull we get
all of 𝒯×𝒰, because every object of U is a summand of an R-image
and both categories are pretriangulated with idempotent complete
H⁰. More explicitly one may take the full dg subcategory on the
pairs in the product after the germ identification, then its
closure under cones, shifts and summands. Quasi-fully faithful
functors inducing such generation give quasi-equivalences on
the perfect hulls by Yoneda. On 𝒯ᵒᵖ the same argument uses
h^X and the two projections in the opposite order, giving
the object (X,F X[1]) viewed in the opposite product. This proves
the two assertions about the algebraizable parts. No identification
of the possibly larger category Perf_top is needed here.

Take M=D h^X and N=h_Y in (1). Evaluation into the double
dual is now a quasi-isomorphism. Substitution of (3) gives

    Θ_𝒯(X,Y) ≃ 𝒰(F X[1],R Y)[−1] ≃ 𝒰(F X,R Y)[−2],

as bimodules. Both F and R have images covering U by summands,
proving the criterion for finite cohomology. Representability
in either variable implies this finiteness since T is Hom-finite.
If U is also Hom-finite, both F and R are equivalences, by
[the two-sided criterion](2026-12-24-090332-two-quotients-onto-the-other-side-and-the-domain-of-serre-duality.md#7-recovering-b-and-the-two-sided-finiteness-test)
and the formulas on B=T. This works on dg categories by the
shifted map comparison. Take S=R⁻¹F[1]. Indeed ∂ is then a
quasi-equivalence by Section 3 and [equivalence of evaluation](2026-12-24-084024-looking-backwards-and-forwards-along-syzygy.md#4-a-criterion-on-one-side-for-hom-finiteness-on-both).
Hence R S X≃F X[1] identifies h_{S X} and D h^X naturally
as right modules, giving Serre duality including the bimodule
identification. Substitute F X≃R S X[−1] into (4) to obtain (5).

## 5. With a perfect diagonal

When A/rad A is separable, 𝒯 is smooth. Indeed the [exterior
product formula](../../gorenstein-symmetry-counterexample/notes/2026-12-16-185839-recovering-the-inverse-dualizing-bimodule-from-the-ordinary-dual.md#1-a-bimodule-equivalence)
for the bounded dg category gives a perfect diagonal there
(proved/agent). The dg quotient carries that diagonal to its
own by extending scalars in both variables, since restriction
is fully faithful on derived modules, as in the [quotient
calculation](2026-12-24-063017-duality-by-taking-tails-of-complexes-of-vector-spaces.md#4-restriction-to-quotients-and-change-of-filter).
Extension of scalars preserves perfect bimodules.

Suppose now 𝒯 smooth and T Hom-finite. Denote the k-dual
bimodule by DΔ(X,Y)=D𝒯(Y,X). In the next formulas juxtaposition
means derived contraction in the middle variable, in written
order, e.g. (K L)(X,Y) is the derived coend of K(X,Z)⊗L(Z,Y).
We have

    (DΔ Θ_𝒯)(X,Y)      ≃ 𝒰(R X,R Y)[−1],
    (Θ_𝒯 DΔ)(X,Y)      ≃ 𝒰(F X,F Y)[−1],
    (DΔ Θ_𝒯 DΔ)(X,Y)   ≃ 𝒰(R X,F Y).

Use (1) with (M,N) respectively

    (h_X,h_Y),          (D h^X,D h^Y),         (h_X,D h^Y).

Indeed the perfect diagonal allows derived maps out of Δ to
commute with the coends expressing general coefficients by
representables. Equivalently check the tensor formula on
exterior representables and extend by finite cones and summands
in the resolved diagonal. This gives exactly the three products,
with the coend orders fixed by the expression for Θ in Section 1.

For a dg lift of the Serre autoequivalence with its bimodule
pairing, DΔ is invertible. In particular, under the two-sided
Hom-finiteness criterion, Θ_𝒯[1] and DΔ are inverse bimodules.
In the one-sided case the first two products give the two
localizations. For precision, the bimodules 𝒰(R−,R−) and
𝒰(F−,F−) act as idempotent localizations on derived modules,
and we have

    Θ_𝒯 DΔ Θ_𝒯 ≃ Θ_𝒯[−1].                                              (7)

Here is a direct dg verification of the localization issue.
Let H be R or F. The restricted right representable
𝒰(H−,Z) is, on H⁰, a filtered colimit of representables on
T by the formula in the [first quotient](2026-12-24-085811-recovering-the-opposite-singularity-category-by-an-ideal-of-arrows.md#3-computing-maps-to-the-other-side)
when H=F. Use its left-module version from the [second quotient](2026-12-24-090332-two-quotients-onto-the-other-side-and-the-domain-of-serre-duality.md#3-a-formula-using-cosyzygies)
when H=R. The formula for all shifts follows by varying the
argument. In either case it also gives a sequential homotopy
colimit in derived modules, since the transition maps lift to
maps of representables, the maps to the restricted representable
agree on successive terms, and hence extend from the homotopy
colimit by its telescope triangle. The resulting map induces
the given colimit isomorphism on all cohomology groups.

For F, extension back to 𝒰 sends this telescope to the one with
terms represented by F Z_n and maps to Z given by p_n. They are
eventually split epic and each sufficiently long transition
factors through p_n, by [the factorization proof](2026-12-24-085811-recovering-the-opposite-singularity-category-by-an-ideal-of-arrows.md#4-split-fractions).
Hence this exhibits the representable at Z as the homotopy
colimit, by testing on all objects and shifts. For R use the
left representables with the split monomorphisms p_n and
[the dual factorization](2026-12-24-090332-two-quotients-onto-the-other-side-and-the-domain-of-serre-duality.md#4-fractions-with-split-denominators).
This proves the counit is invertible on representables, hence
on all modules by preservation of sums and triangles. The
criterion is the derived multiplication isomorphism

    𝒰(−,H−) ⊗ᴸ_𝒯 𝒰(H−,−) ≃ 𝒰(−,−),

so either orientation gives it for both. Thus extension and
restriction give the indicated localizations. Applying the
identity for H=F to Θ_𝒯 DΔ and (4) proves (7).

## 6. Identity and Nakayama on one side

Assume g=id(_A A)<∞. Then T is Hom-finite. Identify 𝒰 by D
with the enhanced quotient of 𝒟=Dᵇ(A-mod) by bounded injectives.
Write q:𝒟→𝒯 and j:𝒟→𝒰. The derived Nakayama functor
N=DA⊗ᴸ_A− preserves bounded finite complexes. We have

    R q ≃ j,                       F q ≃ j N[−2],                       (8)
    Θ_𝒯(qX,qY) ≃ 𝒰(j N X,j Y).

In particular the first functor of the [two quotients](2026-12-24-090332-two-quotients-onto-the-other-side-and-the-domain-of-serre-duality.md),
F, is the one induced by Nakayama, up to the shift. The other
one, R, is the quotient by the image of the injectives. This
identifies the stable powers of the two ideals in that note
on **arrows**. It is compatible with the prior results about the
[two object kernels](../../gorenstein-symmetry-counterexample/notes/2026-12-16-105550-the-two-directions-of-vanishing-in-a-singularity-category.md)
and [the two localizations for large shift](../../gorenstein-symmetry-counterexample/notes/2026-12-16-115823-two-complementary-quotients-and-nakayama-on-the-bounded-category.md)
(both proved/agent).

Indeed use the evaluation triangle of Section 1 of the object
kernel note, writing X*=RHom_A(X,A),

    X*⊗ᴸ_A Y → RHom_A(X,Y) → 𝒯(qX,qY) → .

Here X* is bounded finite and D X*≃N X. This triangle is natural
in the two dg variables, by the bar complex of factorizations
through A. In the negative cochain tail the middle term vanishes.
Thus the diagram in Y for the last term has the same tail as
X*[1]⊗ᴸ_A Y. By the [tensor description on tails](2026-12-24-063017-duality-by-taking-tails-of-complexes-of-vector-spaces.md)
this gives the right singular image of X*[1]. Applying D, it
is j N X[−1], which gives the assertion for F by (3).

In the positive cochain tail the first term vanishes. Thus
the negative tail after dualizing the last term, now taken on
the variable X, agrees with the negative tail of

    D RHom_A(X,Y) ≃ D Y ⊗ᴸ_A X.

These formulas use bounded representatives and a bounded-above
projective resolution in each derived Hom source. They give
isomorphisms of the tail diagrams since their comparisons are
isomorphisms at each bounded test in the germ category. This
gives the right singular image of D Y, hence R qY=j Y in 𝒰.
Substitution in (4) proves (8).

In the [asymmetric family](../../gorenstein-symmetry-counterexample/LEDGER.md)
the right little finitistic dimension is infinite, so U is not
Hom-finite by the [family comparison](2026-12-24-063337-families-in-a-singularity-category-and-the-two-finitistic-dimensions.md).
In the [CM-free range](../../gorenstein-symmetry-counterexample/notes/2026-12-16-144210-a-contraction-for-complete-resolutions-and-cm-free-counterexamples.md)
(proved/agent) **no nonzero object** of U has finite-dimensional
maps to every object or from every object. Indeed every acyclic
complex of finite left projectives is then contractible: its
cycles have zero positive Ext into A by shifting g times through
predecessors, giving total acyclicity, and hence the cycles
are projective. Thus B in the two quotient theorem is zero.

## 7. Representability one variable at a time

More generally let just T be Hom-finite. Let B⊆T consist of
objects representable by unshifted modules in every shift.
The precise domains in (4) are

    Θ_𝒯(X,−) locally finite  ⇔  F X∈R B,
    Θ_𝒯(−,Y) locally finite  ⇔  R Y∈F B.

Each condition is equivalent to representability in the
corresponding variance, also on the dg level. Indeed use
(4), the summand property and the [pointwise finite objects
of U](2026-12-24-090332-two-quotients-onto-the-other-side-and-the-domain-of-serre-duality.md#6-pointwise-finite-functors-in-both-variances).
For instance if F X≅R Z, Z∈B, then

    Θ_𝒯(X,−) ≃ 𝒰(R Z,R−)[−2] ≃ 𝒯(Z,−)[−2].

The last map is induced by R in the reverse direction, and
is a quasi-isomorphism by the comparison on H⁰ in all shifts.
The argument with F gives the other variance. In particular in
the CM-free family of Section 6 local finiteness in these tests
already implies the corresponding dg module is zero.

## Canonical implications

The one-sided phenomenon can be read either in the two tails
of Yoneda modulo finite rank or directly in the perfect dual
of the diagonal when the singularity category is smooth. The
result on Calkin diagrams is independent of the choice of a
smooth proper compactification and does not compute the entire
category of perfect almost modules.

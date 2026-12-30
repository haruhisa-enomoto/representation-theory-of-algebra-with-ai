# A smaller category on which to impose closure under the stable reflection

Date: 2026-12-27T09:36:06+09:00
Agent: Codex /root/winding
Status: proved/agent. No independent audit or owner check.

## Statement

Use a split complex complete hereditary pair (C,V) over basic A with
core T, B=End_A(T)^op and counterpart (Y,Z). Write Λ=A⋉DA and
Γ=B⋉DB with duals in grade one. Here D is vector space duality.
The prior proved/agent inputs are the graded stable Morita-type
equivalence F:Λ→Γ with biadjoint G and the stalk and preenvelope
formulas in [2026-12-12-065537-exact-approximation-functors-and-morita-type.md](2026-12-12-065537-exact-approximation-functors-and-morita-type.md),
the stable reflector W:mod A→C in
[2026-12-20-104312-stable-reflection-and-torsionless-right-relations.md](2026-12-20-104312-stable-reflection-and-torsionless-right-relations.md),
the graded quotient reflection and exponent criterion in
[2026-12-26-110638-quotients-at-a-grading-cut.md](2026-12-26-110638-quotients-at-a-grading-cut.md), and the discrepancy
formula of [2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md](2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md).
Use the latter normalization or any oriented pair to which the
corresponding nonzero Cartan-polynomial comparison applies.

For an A-module M take a minimal projective cover P→M and put

    K(M)=ker(Λ⊗_A P → Λ⊗_A M).

Use only the **degree-zero** maps between these modules. Consider any
finite list D' of indecomposable nonprojective A-modules. Put

    L=Λ ⊕ ⨁_{M∈D'} K(M),          R=End^0_Λ(L)^op.

There are two separate enlargement operations.

* D' can always be enlarged finitely to make R have finite global dimension.
* D' can always be enlarged finitely so that the nonprojective summands
  of W M belong to D' for every M∈D'.

If one finite list satisfies both conditions, the graded exponent comparison
gives equal counts. In particular, under unequal counts in the indicated
normal form, every reflection-closed D' gives infinite global dimension
of the explicit R above. It suffices instead that R have finite global
dimension and each M∈D' either belongs to C or satisfies
Hom_A(M,C)=0 modulo projectives.

The first condition involves no endomorphism ring of additional
stalks, and does not require closure under any operation on stalks.
The two separate existence statements do not give simultaneous existence.

## The modules and the first enlargement

Write νP=DA⊗_A P. The module K(M) has grade zero Ω_A M inside P,
and grade one im(ν Ω_A M→νP). It is generated at zero and cogenerated
at one, the latter meaning it embeds into a sum of Λ-projectives
generated at zero. Conversely every module with these two properties
has this form up to Λ-projectives. Indeed, in such an embedding into
Λ⊗P the image at degree zero is a submodule L₀⊆P, which by generation
determines the image in degree one as im(ν L₀→νP). Taking M=P/L₀
gives the formula, except that the epimorphism P→M can have redundant
projective summands, yielding extra Λ-projectives.

In degree-zero stable Hom one has

    Hom_(Λ,st)(K(M),K(N)) ≅ Hom_(A,st)(M,N).

Indeed K is syzygy after induction along A⊆Λ. Syzygy is an equivalence
on the graded stable category of Λ. Degree-zero maps between induced
modules are precisely the original A-maps. Among the projectives,
only those generated at zero can contribute to factorizations of such
maps. The cover in K is minimal, so K has no projective summands
(by injectivity of graded projectives and minimality). Thus indecomposable
nonprojectives correspond, with no repetitions.

The two properties are simultaneously closed under images of maps of
degree zero, since a quotient of a generated module is generated and
a submodule of a cogenerated module is cogenerated. Finite sums of
images within one such module are again such images. Consequently the
usual successive radical image construction works entirely in this
category. For precision, start with M₀=L and form M_{a+1} as the sum
of the images of all elements of the radical of End^0(M_a). It is
a quotient of a finite sum of copies of M_a. The chain of submodules
terminates at zero, since at each nonzero step the radical is nilpotent.
Take the basic sum of the union.

Here is the finite-global-dimension argument, the standard radical-image
argument of Iyama, also referenced in the internal-proper-generators note.
In the additive category from stage a onward, for each indecomposable X
in stage a absent from all later stages every radical map into X factors
through the submodule X' given by the sum of the images of all radical
maps M_a→X. This is a summand of M_{a+1}, by projecting the radical
onto a summand X of M_a. Each later summand is a quotient of copies
of M_a, so the factorization follows by precomposing with this epimorphism
and then using containment of images. The inclusion X'→X is proper,
as otherwise X would still occur at the next stage. Thus each such X
has its contravariant simple resolved in one step by the two
representables of X' and X. Descending induction gives finite global
dimension. Indeed restrict a simple at a later label to the following
category, take a finite representable resolution there and use the
same maps and representables in the larger category. The augmentation
extends by Yoneda. All homology defects are supported on the omitted
simples and hence have finite projective dimension by the one-step
calculation. This suffices by successive exact sequences in the finite
augmented complex.

## Adding stalks without losing finite global dimension

For any L with R of finite global dimension, choose a basic finite sum
S of A-modules containing in its additive closure every degree-one
part of a label in L. Include any further desired finite set of
A-modules. Enlarge S so E=End_A(S)^op has finite global dimension
by the same radical-image construction. View S as stalks at zero.

Then U=L⊕S has finite-global-dimension full endomorphism algebra
D₀₁=End_Λ(U)^op. First, the degree-zero subalgebra D₀ is triangular
with blocks R,E because maps from stalks into the cogenerated labels
vanish. Thus it has finite global dimension. Explicitly, for columns
of left modules in order L,S the simples supported at L are resolved
by R-projectives, and the projectives at S surject onto the extended
E-projectives with kernels supported at L. This gives the assertion
by the E-resolutions.

Only degrees 0 and 1 occur in D₀₁ by generation and support. Write I
for degree one. For each target X, the I-column is the D₀-representable
at the stalk X₁, or zero when X is a stalk. Indeed a degree-one map
into X is exactly an A-map on the source's degree-zero part into X₁.
Since I has no columns at stalks, these D₀-projectives are already
D₀₁-projectives with zero I-action. Thus I is projective as a left
D₀₁-module. The quotient D₀ has projective dimension at most one, so
all simples have finite projective dimension. This also shows that the
Cartan of U has determinant of order zero.

## Identifying the reflection in this category

Use Q₁ on Γ-modules to kill the submodule generated below grade one.
For any Λ-module X generated at zero, F X is supported in grades
0,1,2 and generated in 0,1 by right exactness applied to a projective
epimorphism onto X. The stable class of G Q₁ F X has a representative
generated at zero. In fact Q₁ F X is supported from grade one onward,
so its G-image is supported from zero onward. It is left orthogonal
modulo projectives to Λ-modules supported from grade one onward.
Indeed F of such modules is supported from one onward, so adjunction
and the stable quotient reflection identify this Hom with stable Hom
out of X to the given Λ-module, which vanishes. To see generation,
remove projective summands. The quotient killing grade zero must
then be projective, since the quotient map is stably zero and applying
the same quotient reflection to it gives the identity. A projective
quotient splits and must vanish.

For X generated at zero choose an injective embedding X₁→νP for
a projective P and write M=X₀. The Λ-action ν M→X₁ followed by this
embedding is νj for a unique map j:M→P. This follows by identifying
Hom_A(DA⊗M,DA⊗P) with Hom_A(M,P). With the exact preenvelope
0→Id→E→H→0 the degree-zero part of F X is Hom_A(T,E M).
It is B-projective exactly for M in C, by the counterpart equivalence
and kernel closure applied to E M→H M.

The action DB⊗(F X)₀→(F X)₁ is monic exactly when
DT⊗j:DT⊗M→DT⊗P is monic. Indeed the source identifies with DT⊗E M.
By the graded cokernel formula for F, its kernel is the image under
the monomorphism DT⊗M→DT⊗E M of the kernel of the map
DT⊗M→Hom_A(T,E X₁). This latter map factors through Hom_A(T,X₁)
and postcomposition with X₁→νP gives precisely DT⊗j under
Hom_A(T,νP)≅DT⊗P. Both the inclusion into E X₁ and the inclusion
into νP are monomorphisms.

It follows that F X is supported in degrees ≥1 up to projective
summands exactly when M∈C and DT⊗j is monic. Indeed in that case
the projective induced from (F X)₀ embeds by the action and splits.
The converse follows from the same two properties for projectives.
When these conditions hold, every map M→T lifts along j in the
sense of factoring through j, by duality. Since M embeds in a sum
of copies of T, the map j is monic. Hence X is the kernel in the
first section with cokernel N=P/M, up to projective summands. Also
N belongs to C. In fact Ext¹(N,T)=0 by the factorization, and for
each V₀∈V there is a short exact sequence 0→V₁→T₀→V₀→0 with
V₁∈V, T₀ in add T. Thus Ext¹(N,V₀)=0 by Ext²(N,V₁)=Ext¹(M,V₁)=0.
Conversely for K(N) with N∈C the conditions follow by syzygy closure
and Ext¹(N,T)=0.

Consequently in the stable category

    G Q₁ F K(M) ≅ K(W M).

Indeed the left side is of the form K(N) with N∈C by the preceding
paragraphs. Its stable maps into K(C₀), C₀∈C, are precisely stable maps
K(M)→K(C₀), by the reflection and adjunction. By the stable Hom
identification this is the defining universal property of W M modulo
projectives.

## Conclusion

For a list satisfying the two conditions, take the preceding U and
transport its nonprojectives by F with projective parts removed.
Include Γ-projectives. Both lists are now closed, up to translation
and summands, under all quotients at grading cuts. For U this is
generation in zero. For its transport only Q₁ on F K(M) needs
consideration since stalks map to modules generated at zero and
the possible generators on the remaining labels are in degrees zero
and one. The stable identification above gives exactly the required
closure, since projectives were included. Thus the grading-cut
criterion applies. Closure of D' by itself is always a finite
enlargement, because W M belongs to C, and W acts on C by adding
projective summands. If M has zero stable maps to all of C its
W-image is projective, giving the asserted alternative.

This leaves the joint closure and smoothness question open.


## Comparison to the original A-objects

In fact R has finite global dimension if and only if
R'=End_A(A⊕⨁ M)^op does. In the homotopy category of bounded
complexes on add L with degree-zero maps, use the stalk complexes of
Λ-projectives and the two-term complexes

    [ K(M) → Λ⊗P(M) ]    in degrees −1,0,

where the map is inclusion. These generate the bounded homotopy
category because they recover the omitted K(M) by cones. There are
no maps between the generators in any nonzero shift. For shift −1
use the injectivity of the target differential and for shift +1 use
extension of every map K(M)→Λ⊗P' to Λ⊗P(M), by graded injectivity.
Maps of complexes modulo homotopy in degree zero are precisely maps
of their cokernels Λ⊗M, or Λ⊗P for a projective stalk. Indeed every
map of cokernels lifts by projectivity in degree zero, and a lift
inducing zero on cokernels factors there through the target inclusion,
giving the null-homotopy. Degree-zero maps of induced modules are the
ordinary A-maps. Thus this is a tilting complex with opposite endomorphism
algebra R'. The equivalence of the bounded homotopy categories of
projectives here can also be seen using the dg endomorphism algebra
of this complex, which is quasi-isomorphic to R' up to opposite by
truncating to nonpositive degrees and then taking H⁰.

For clarity, finite global dimension is preserved under this tilting
operation. For either algebra a finite global dimension bound is
equivalent to a uniform bound on the number of successive cones needed
to build every bounded projective complex out of sums, shifts and
summands of the regular module. In the finite case map sums of shifted
projectives representing generators of all cohomology modules into
the complex and iterate on the cone. The cohomology of each new cone
is the corresponding shifted syzygy. In the converse direction a
complex built in m steps admits no nonzero composite of m maps starting
there which are all zero on cohomology, by exactness on triangles and
the property for shifts of projectives. These maps may have targets in
the derived category. If a simple has infinite projective dimension,
take the finite projective truncation through homological degree m of
its minimal resolution. Its map to the simple followed by the m
successive connecting morphisms to its syzygies is nonzero, by the
nonsplitting of the syzygy short exact sequence at the last step.
Explicitly it is the quotient map from term m onto syzygy m, which
cannot factor through the differential to term m−1. The composite
has m cohomologically zero maps after the augmentation, a contradiction.
A uniform generation bound transfers across the equivalence since the
image of the regular module is itself a bounded projective complex.

So the unresolved existence of a simultaneous enlargement amounts to
a W-closed ordinary generator with finite-global-dimension endomorphism
algebra. In the direction p>i this already contradicts the one-sided
ordinary Hom corank criterion in the stable reflection note. The graded
construction explains the closure required for that smaller list and
the relation between the two tests.

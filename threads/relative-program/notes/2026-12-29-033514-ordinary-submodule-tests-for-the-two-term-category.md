# Ordinary submodule tests for the two-term category

Date: 2026-12-29T03:35:14+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be an Artin algebra over a local commutative Artinian ring,
W a sincere finite right module, and V,F the torsion pair

    V = {}^⊥W,          F = Filt Sub W.

Use the two-term category D of projective complexes f in degrees
−1,0 for which M_f=H⁰f belongs to V. Use triangles in D, as in the
[adjoining theorem](2026-12-29-030646-one-extra-vertex-over-a-compact-perpendicular.md).
Write ν for the Nakayama equivalence from projectives to injectives.
For f put

    Y_f = H⁻¹(νf).

The following description tests inflation closure using ordinary
module embeddings, even when the ambient category in the counting
problem is extriangulated.

## 1. The submodule description

Consider the full additive subcategory X of mod A of modules Y whose
minimal injective copresentation

    0 → Y → I⁰ ─d→ I¹

has Hom(W,d) surjective. Then f ↦ Y_f gives an additive bijection
on isoclasses from D to X preserving and reflecting indecomposables.
Moreover

    there is an inflation g → f in D
       iff there is a module embedding Y_g → Y_f.                    (1)

Indeed Hom(W,νf) is dual to the evaluation of f on W. A radical
representative of f gives a minimal injective copresentation of
Y_f. The kernel of the differential contains the socle of its
source since it is radical. A redundant injective in the target
would give a projective direct summand of M_f, impossible by
sincerity of W. Conversely apply the inverse Nakayama equivalence
to the minimal copresentation. The assertion follows by uniqueness
and additivity of minimal copresentations.

An inflation gives a monomorphism on the negative cohomology of
the injective complexes by the cohomology sequence. Conversely lift
an embedding to a map of copresentations by injectivity. The cone
on the injective side is three-term, with its first differential
monic since the two kernels are related by the given embedding.
This monomorphism splits because its source is injective. After
cancellation and applying inverse Nakayama we have a two-term cone h
in the triangle g → f → h → g[1]. Its M_h is a quotient of M_f
and belongs to V. This proves (1). In particular no choice of an
exact structure on X is needed to test inflation-closed families.
Precisely the ordinary submodules in X of sums must be included.

The category X is extension-closed. Use the injective horseshoe
construction on an extension. Its copresentation has block triangular
differential, hence is surjective on Hom from W. Removing contractible
parts and redundant target terms retains this property.

## 2. Removing the projectives

For any T in F and Y in X, we have Ext¹(T,Y)=0. Indeed the
injectivity of the projective differential on W persists on all
submodules of W, and on their extensions. Dualizing gives
surjectivity of Hom(T,d). Also

    D Hom_K(f,g[1]) ≅ Hom_A(M_g,Y_f),                              (2)

where D on the left denotes Artin duality and K is the bounded
homotopy category of projectives. This follows by dualizing the
cokernel of Hom(f⁰,M_g) → Hom(f⁻¹,M_g). Thus the projectives of
the two-term category correspond exactly to X ∩ F. Here every
member of V is some M_g by projective presentation. In particular
there are at most as many projective types as the rank of A by
[the independence argument, §2](2026-12-29-030646-one-extra-vertex-over-a-compact-perpendicular.md#2-a-finite-list-with-no-positive-self-maps).
Their additive closure is inflation-closed by (1) since F is
closed under submodules.

Write t for the V-radical. Passage Y ↦ tY is full on X. Indeed any
map tY → tZ gives a map to Z, and extends to Y since Y/tY belongs
to F. It follows that the nonprojective indecomposables of the
two-term category correspond bijectively to the nonzero
indecomposables among the modules tY, Y in X. Local endomorphism
rings stay local when their images are nonzero. An isomorphism
between two nonzero images of indecomposables reflects an
isomorphism, since one can lift it and its inverse and the two
composites are units by locality. The image is closed under summands
by the same facts and Krull–Schmidt.

In particular, if E is an additive family in tX closed under
submodules belonging to tX, the family

    {f in D : tY_f in E}

is inflation-closed. Its size is exactly the size of E plus the
number of projective types of D. Indeed t preserves monomorphisms.
This supplies a sufficient test on the smaller list of modules.
For example a family of pairwise nonisomorphic bricks in tX,
stable at one weight nonnegative on all of tX, has this property
for every additive subfamily. A submodule in tX of a sum has
weight zero by the signs, hence is a subobject in the semistable
category of a semisimple object.

## 3. A stronger conclusion for exact input categories

Suppose A as a right module belongs to F. Then every νf for f
in D has surjective differential by testing the projective
differential against A. In this case

    X = {Y : injdim Y ≤ 1 and Ext¹(F,Y)=0}.

The converse follows from the short injective resolution and
W in F. Thus X contains the injectives and is closed under
extensions and cokernels of monomorphisms by the long exact
sequence. It is hereditary for the induced exact structure.
For two spliced extensions lift the first extension across the
middle inclusion of the second by ambient Ext² vanishing.
The lifted middle stays in X by extension closure, so the Yoneda
product vanishes internally.

In fact f ↦ Y_f is then an exact equivalence from the two-term
category to X with that exact structure. The injective complexes
are resolutions shifted by one, so their homotopy maps compute
ordinary module maps. Triangles correspond to short exact sequences
by cohomology and the derived realization of extensions.

This extra assumption on A holds for any finite deflation-closed
family T in a Hom-finite idempotent-complete exact category with
enough projectives, using the algebra of T and the test
W=D C(p,−)|T from
[the projective criterion](2026-12-29-025632-projectives-in-a-hull-and-unrestricted-deflation-presentations.md).
Indeed every presentation of a member of V is by a deflation
in T. This is an epimorphism, so its evaluation against each
projective module on T is injective. Consequently V has no maps
to the regular module.

## 4. The underlying objects of the exact hull

In the exact input situation let B=H(T). There is a faithful
essentially surjective exact functor

    π:X → B,         Y_f ↦ ker(f:a → b in T).

Here X is identified with the two-term category. Chain maps
induce maps on kernels and homotopies give zero. Conversely a square
inducing zero has source component factoring through the deflation
f. This gives the required homotopy since f is epic. Every object
of B is a kernel of the indicated form by B=S(T). For exactness
use a triangular differential with diagonal blocks f,g and
off-diagonal entry u from the source of g to the target of f.
The kernel sequence is the pullback of f along the negative of u
restricted to the kernel of g. Indeed this pullback has the same
ordinary kernel universal property. It is a conflation in B, proving
exactness.

More precisely X can be described by pairs (K,J), where K is in B
and J is a subfunctor of C(K,−)|T of the form

    im(C(a,−)|T → C(K,−)|T)

for an inflation K → a into T. The morphisms (K,J) → (K′,J′) are
the maps K → K′ pulling J′ into J. To see this, a map of kernels
extends to a square exactly when the composite to the other middle
term extends across the first inflation. This says precisely that
the map respects J′, since the latter is generated by that second
inflation. The cokernel property supplies the other component and
faithfulness gives uniqueness in the homotopy category. Every such
pair occurs by completing the inflation and using deflation closure.
The module Y_f itself is D J by the kernel sequence on representables.

The pairs with J=C(K,−)|T all occur by appending a left
T-approximation. They define a fully faithful left adjoint to π.
If every member of T is injective in B, these are the only pairs
and π is an exact equivalence. Indeed any conflation in B gives
a short exact sequence on the displayed dual Hom modules by
injectivity. In this case B is itself hereditary.

## Counting application

For a finite deflation-closed input under the AR hypotheses, take
the algebra on T/[Q(0)] and the sincere test of claim 117. Every
finite family closed under the submodule test in §1 gives an
inflation-closed family in H(T) of size at most its own size plus
the forced size, by
[the finite lifting argument](2026-12-29-030646-reversing-an-enlargement-over-a-functorially-finite-smaller-hull.md#1-lifting-a-finite-inflation-closed-family-of-complexes).
The upper bound alone does not give an injection on families.
In the exact situation of the last paragraph of §4 there is no
loss in size and the test recovers all inflation-closed families
inside the hull.

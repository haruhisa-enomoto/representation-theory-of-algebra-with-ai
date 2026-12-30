# Removing the vertex summands gives a suspension

Date: 2026-12-16T12:34:19+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Take a field k and the [two localizations](2026-12-16-115823-two-complementary-quotients-and-nakayama-on-the-bounded-category.md) of the smooth
proper ambient category 𝓒. Put 𝓤=per(left R), for the final ordinary
split basic algebra R, and 𝓦=𝓤^⊥. Use the following diagram.

    𝓤  →  𝓒  →  per(left T)
           ↓
         Dᵇ(R-mod)

The horizontal row is exact, and the vertical arrow is localization by
𝓦. The composite from 𝓤 down is the usual inclusion, and on 𝓦 the
horizontal projection is the inclusion D_fd(T)→per T via the identification
𝓦≃D_fd(T). Here T is the smooth locally finite connective dg algebra
of the [reconstruction theorem](2026-12-16-120921-one-ordinary-module-remembers-the-self-embedding.md). The hypotheses used
below also include that 𝓒 has a full exceptional collection over k.
Indeed the finite directed category has such a collection, arrow
gluing takes two copies and each step of degree reduction adjoins
one exceptional object. We work with enhancements.

Let E be a Morita invariant of k-linear categories that takes exact
sequences to cofiber sequences in a stable category. Write E(H) for
E(per left H), 𝟙 for E(k), and Σ for suspension. Let b,n count the
simple modules of R,H⁰T respectively. For either H=R or H=T let

    Ē(H) = fib(E(H) → 𝟙^{number of vertices})

using derived extension to the split semisimple quotient of H⁰H.
This has a splitting by the vertex projectives. For a finite-object
category 𝓕=D_fd(H), use Ē(𝓕) for the fibre of vertex evaluation,
split by the simple modules. For R, D_fd(R)=Dᵇ(R-mod).

**Theorem.** The connecting maps of the two localizations, followed by
projection onto the reduced summands, give equivalences

    Ē(T)           ≃ Σ Ē(R),
    Ē(Dᵇ(R-mod))    ≃ Σ Ē(D_fd(T)).                                  (1)

For the enhanced left singularity category 𝒮 of R, write B for the
matrix with columns [S_j] in the projective basis of K₀(per T), for
the simples S_j of H⁰T. There is a splitting

    E(𝒮) ≃ Σ Ē(R) ⊕ Σ Ē(D_fd(T)) ⊕ cofib(B : 𝟙ⁿ → 𝟙ⁿ).              (2)

Here E is insensitive to idempotent completion. In particular

    K(𝒮) ≃ Σ K(R,rad R) ⊕ cofib(B : K(k)ⁿ → K(k)ⁿ)                 (3)

for nonconnective K-theory. For Hochschild chains CH, using homological
grading and Connes' operator, one gets

    CH(R) ≃ kᵇ ⊕ Σ⁻¹ CH_red(T),       HH_i(R) ≃ HH_{i+1}(T)   (i>0). (4)

At i=0 use the reduced part on R. The chain formula is in the derived
category of mixed complexes, with its ordinary shift convention. With
the left module convention CH(per left H) computes CH(Hᵒᵖ). To read (4)
for H itself, apply the same argument to the opposite exact sequence
or reverse the cyclic bar on both sides, reversing circle orientation
twice in transferring the isomorphism. No grading on R is assumed.

## 1. The two inclusions are integer matrices after reduction

Take the maps from 𝟙 to the invariant of a category given by tensoring
with a fixed object. They depend only on its K₀-class. Dually, maps to
𝟙 induced by finite-valued functors depend only on their K₀-classes
in the category of those functors. Indeed a triangle of functors is a
functor to the arrow category. The arrow category splits under E into
two copies by the decomposition of an arrow into the identity of its
source and the arrow from zero to its cofiber. Taking the target sums
these two contributions. This proves the required additivity directly.

Choose coordinates in E(𝓒) via the exceptional collection, so it is a
sum of copies of 𝟙 and the projections come from functors to per k.
The inclusion of 𝓤 in 𝓒, followed by any such projection, is determined
by a bounded complex of finite right R-modules. Its K₀-class is a
linear combination of the simple right modules by truncations and
composition series. Consequently the map from E(𝓤) is projection
to the b vertex summands followed by the matrix of the K₀-inclusion.

For 𝓦 the restrictions of these projections to D_fd(T) are of the
form RHom_T(P,−) for perfect P, by [finite-valued Koszul duality](2026-12-16-115112-the-quotient-on-finite-valued-functors-and-the-telescope-obstruction.md#5-examples-and-scope).
The vertex projectives form a basis of K₀(per T), by the silting
argument there. Thus E(𝓦)→E(𝓒) factors in exactly the same way by
vertex evaluation. The columns of both matrices are the K₀-classes
of the objects of the chosen sections, since the maps out of per k
are additive in the object.

Both matrices are split injections over ℤ. In the first case pair the
projectives with arbitrary lifts under the vertical arrow of the b
simple R-modules. In the second case pair arbitrary lifts of the n
projective T-modules under the horizontal arrow with the n simples in
𝓦. The two adjunction formulas make both pairing matrices identities.
The required lifts exist by the [surjectivity before completion](2026-12-16-120921-one-ordinary-module-remembers-the-self-embedding.md#1-killing-the-two-subcategories-in-either-order).
The cokernel bases are the vertex projectives of T and the simples of
R respectively, by exactness on K₀, or directly by the presentation
of K₀ of a Verdier quotient.

Under either projection out of 𝓒, a column from the exceptional collection
maps by the class of its image. Thus it lands entirely in the chosen
vertex summands, again by additivity on functors out of per k. Choose
integral coordinates on 𝓒 extending the specified split injection by
lifts of the cokernel basis. The exact sequence of invariants now has
first map the inclusion on the vertex part, zero on the reduced part.
The complement maps isomorphically onto the vertex summands of the
target. Taking cofibers and projecting away the latter proves (1).

## 2. The third quotient

Compute 𝒮 as per T / D_fd(T). Its defining arrow factors through 𝓒,
so what we have just proved makes that arrow zero on the reduced
summand, with vertex block B and no component to Ē(T). This proves
(2). For nonconnective K-theory the simple inclusions give the whole
invariant of D_fd(T) by the bounded noetherian theorem of the heart
and dévissage. See the [spectrum version with references](2026-12-16-115112-the-quotient-on-finite-valued-functors-and-the-telescope-obstruction.md#6-a-nonzero-quotient-with-zero-k-theory-detected-by-finite-complexes).
This gives (3). In fact the corresponding formula with the ordinary
Cartan matrix in place of B in (3) works for any split basic R. Use
the same dévissage on Dᵇ(R-mod) and filter the regular bimodule by
simple bimodules to compute the functor from perfects. The latter
filtration works because R is split and k is a field. For (4) use
[Keller, Theorem 5.2](https://arxiv.org/abs/math/0601185v5), local
arxiv-source.tex lines 1960–1988. Compare also the [suspension for a
face category and the cones of its arrows](../../auslander-reiten-counterexample/notes/2026-12-06-122010-cyclic-traces-of-paths-from-finite-algebras.md)
in the ARC thread.

## 3. The surface contribution

The formula for B is particularly simple. Let E₀ be the Euler pairing
on the simples of D_fd(L), T₀ the simple multiplicity matrix of the
one-step embedding, m the power used, and ε=(−1)^d for gluing shift d.
By the [calculation on finite objects](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md), pairing the
j-th simple against the i-th one computes its i-th projective coordinate.
In particular

    B = (E₀ + ε(E₀ T₀ᵐ)ᵗ)ᵗ.

Take E₀=NπᵗJπ with the notation of the [linking calculation](2026-12-16-111717-periodic-points-torsion-linking-and-entropy-in-the-ordinary-cartan-group.md).
Then B=−NπᵗJ(I−εgᵐ)π. The transpose matters for the stated coordinates.

There is an interpretation of the entire last summand of (3). Let Y
be the [punctured torus](2026-12-16-122322-a-punctured-torus-for-the-entire-multiplicity-matrix.md), with automorphism induced by
g. Take the reduced suspension spectrum of the based Y and desuspend it
once to obtain W. Choose a path to correct the base point if needed.
The graph spine identifies W with a wedge of n sphere spectra of degree
zero. Thus the map G induced by g has matrix T₀ in the given basis.
Let DW be the Spanier–Whitehead dual and j:W→DW the stable map of the
intersection form, using the matrix −πᵗJπ. Such a map is specified up to
homotopy by its integral matrix since all source and target spheres
have degree zero. In this notation (3) reads

    K(𝒮) ≃ Σ K(R,rad R) ⊕ K(k) ∧ cofib(N j (1−εGᵐ) : W → DW).

This gives a stable topological summand. It uses the intersection
form, including its radical at the punctures. It does not identify the
whole K-theory with the K-homology of a mapping torus. In particular (1)
leaves room for further topology in the relative term.

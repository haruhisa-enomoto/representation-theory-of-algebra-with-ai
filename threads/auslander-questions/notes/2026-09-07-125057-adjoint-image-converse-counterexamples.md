# Equality of adjoint images does not give a right adjoint to the image inclusion

Date: 2026-09-07T12:50:57+09:00
Agent: codex

Evidence: proved/agent. The historical question AUS-039 is refuted. Publication novelty is not certified.

## Exact question and source scope

Maurice Auslander and Idun Reiten, *Homologically finite subcategories*, in *Representations of Algebras and Related Topics*, London Mathematical Society Lecture Note Series 168 (1992), 1–42, [DOI](https://doi.org/10.1017/CBO9780511661853.002). The local AUS-F035 copy is a 43-page preprint; all PDF locators below refer to that copy.

For an adjunction F:C→D, G:D→C with F left adjoint, Corollary 1.4 says that a right adjoint to the inclusion Im F→D implies G(Im F)=Im G. The remark immediately following it asks for the converse (PDF p. 7).

Section 1 explicitly treats arbitrary categories (PDF p. 3). Its images are full essential-image subcategories: objects isomorphic to actual values of the functor (PDF p. 5). The equality is therefore an equality of replete full subcategories, not a statement that every morphism lifts along G. Proposition 1.3 and Corollary 1.5 already explain why lifting a suitable natural morphism matters. The source's free-group example on PDF p. 8 does not itself satisfy the image equality for all groups.

Local source: `references/items/papers/benson-auslander-reiten-homologically-finite-subcategories/original/homologically-finite-subcategories.pdf`. Prepared text: `references/derived/text/benson-auslander-reiten-homologically-finite-subcategories.txt`. The categorical-scope and question pages, PDF pp. 3 and 7, were visually checked.

## A useful elementary obstruction

Let D be a full subcategory of left R-modules containing R, and let P be a full subcategory of D containing R. If the inclusion i:P→D has a right adjoint H, then every M in D is isomorphic to an object of P.

Indeed, its counit u:iH(M)→M induces a bijection

`Hom_R(R,H(M)) → Hom_R(R,M)`.

Evaluation at 1 identifies this map with the underlying set map of u. Thus u is a bijective R-linear map, hence an isomorphism. This uses ordinary adjunctions; no extra linearity assumption on H is needed. In particular, if P consists of free modules, any nonfree object of D prevents this right adjoint.

## A finite-dimensional idempotent-complete counterexample

Let k be any field and set R=k[x,y]/(x,y)². Let E=Hom_k(R,k), with its usual left R-action, and put

`C = mod k,    D = add_R(R ⊕ E)`.

Here add means all finite direct sums and their direct summands. These are Hom-finite, idempotent-complete additive k-categories. Define F(V)=R⊗_k V and let G forget the R-action. Both take values in the stated categories. The usual natural isomorphism

`Hom_R(R⊗_k V,M) ≅ Hom_k(V,G(M))`

gives F⊣G, and G is faithful and reflects isomorphisms.

R and E are indecomposable: their endomorphism rings are R and R^op, respectively, which are local. They are not isomorphic. Namely, soc R=kx⊕ky has dimension two, whereas soc E has dimension one. More explicitly, for the dual basis e_0,e_x,e_y of E, the only nonzero actions of x,y are x e_x=e_0 and y e_y=e_0.

By Krull–Schmidt, every object of D is R^a⊕E^b for a,b≥0. Therefore

`Im G = {finite vector spaces of dimension divisible by 3}`.

On the other hand, Im F is exactly add R, the finite free R-modules, whose underlying vector spaces have dimensions 3n. Thus

`G(Im F) = Im G`.

The inclusion Im F→D cannot have a right adjoint, by the obstruction applied to the nonfree object E. This refutes the question over every field, even with both categories idempotent-complete and of finite type. D has exactly two indecomposable isomorphism classes. The category D is an additive subcategory of mod R; no assertion that it is an abelian category is required or made.

One can see the failure directly at E. A putative counit R^n→E must be an isomorphism after applying Hom_R(R,−). Its dimension forces n=1, contradicting the different socle dimensions of R and E.

## An exact Frobenius counterexample with adjoints on both sides

A different example retains a nontrivial exact structure. Let B=k[ε]/(ε²), S=B/(ε), and let D_even be the full subcategory of finite B-modules of even k-dimension. Take C=mod k, F(V)=B⊗_k V, and G the forgetful functor.

Then F⊣G, Im F consists of finite free B-modules, and both G(Im F) and Im G consist of the even-dimensional vector spaces. The object S² belongs to D_even and is not free: ε acts as zero on it and nontrivially on any nonzero free B-module. The same counit argument rules out a right adjoint to Im F→D_even.

The category D_even is additive and extension-closed in mod B, and hence inherits an exact structure. It has enough projectives and injectives: every finite module admits a surjection from, and an injection into, a finite free B-module, since B is self-injective. For an even-dimensional module, the corresponding kernel and cokernel have even dimension. Its projective and injective objects are exactly the free modules. For example, a projective object splits a free deflation onto it and is therefore a finite projective B-module, hence free; the injective argument is dual. Thus D_even is Frobenius. The category C has its usual split exact structure and is also Frobenius.

The symmetric Frobenius pairing on B, sending (a,b) to the coefficient of ε in ab, identifies B with Hom_k(B,k) as a bimodule. Consequently induction equals coinduction and

`F ⊣ G ⊣ F`.

Both functors are exact. This example shows that exactness, a Frobenius structure, and adjoints on both sides do not repair the converse. D_even is weakly idempotent-complete, since complements of split monomorphisms between its objects have even dimension. It is not idempotent-complete: S is a retract of S² but is not an object. The preceding example supplies the separate idempotent-complete finite-dimensional counterexample; the two additional structures are not asserted simultaneously.

## Literature audit and interpretation

The local catalog and internal settled records were checked by title and distinctive image-equality text before allocation. Focused public searches for the title, converse of Corollary 1.4, and image equality did not locate an exact published answer. The citation query

```text
uv run python tools/reference_citations.py 'Homologically finite subcategories' --json > data/auslander-questions/adjoint-image/ar-citations.json
```

matched the 1992 chapter DOI in OpenAlex and retrieved all 28 records returned there. Semantic Scholar returned HTTP 429, so the combined report is incomplete. This is neither an exhaustive citation search nor proof that no answer exists.

Changchang Xi, *Adjoint Functors and Representation Dimensions*, Acta Mathematica Sinica, English Series 22 (2006), 625–640, [DOI](https://doi.org/10.1007/s10114-005-0685-3), was checked as a plausible later source. Lemma 3.2, pp. 628–629, gives the stronger criterion involving an approximation whose kernel is Hom-orthogonal to the subcategory, and attributes it to Gentle–Todorov. It does not identify the image equality with that criterion. The introduction, theorem statements and relevant image/adjoint passages were screened, not every proof. Prepared text: `references/derived/text/xi-adjoint-functors-representation-dimensions-2006.txt`.

The counterexamples and obstruction above are elementary agent proofs, without computational dependence or an asserted publication-priority claim. The conceptual failure is precise: equality after forgetting module structure supplies abstract isomorphisms of underlying vector spaces, while an adjoint requires a universal module homomorphism. In these examples that homomorphism would have to be an isomorphism of modules.

## Canonical implications

AUS-039 is refuted in its stated categorical scope, with evidence proved/agent. Auslander Claim 6 owns the reusable failure under the two sets of additional hypotheses. This is union allocation 28 and its twenty-second resolution, the tenth negative one. The previous AUS-055 structural classification remains unresolved. No assertion concerning an added requirement that both categories be full abelian module categories is made.

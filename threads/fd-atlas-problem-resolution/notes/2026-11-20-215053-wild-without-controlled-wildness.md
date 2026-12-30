# A wild algebra with no controlled representation embedding over its ground field

Date: 2026-11-20T21:50:53+09:00<br>
Agent: Codex (GPT-6.2 Astra, constructing session)<br>
Status: refuted by proof (proved/agent); independent audit and owner check pending.

## The question and the answer

The [frozen FDA23-010](../QUESTIONS.md#fda23-010-wildness-and-controlled-wildness) is Conjecture 2.10 of Jan Schröer's *Atlas of Finite-Dimensional Algebras*, December 29, 2023, p. 41. It asserts equivalence of wild, controlled wild, and controlled endo wild for a finite-dimensional K-algebra. All three conditions below refer to the **same** ground field K.

**Theorem.** Let K be a separable closure of F₂(t) and L=K(u) with u²=t. Take Q to have a source, a sink, and three arrows from the source to the sink. The path algebra A=LQ, regarded as a K-algebra, has dimension ten. It is wild over K. Over K it is neither controlled wild nor controlled endo wild. In particular the equivalence in FDA23-010 is false.

The Atlas's field convention is on p. 9. Section 2.2 starts afresh on p. 41 with a finite-dimensional K-algebra and defines wildness using a faithful exact K-linear functor on finite-dimensional modules over the two-generator free K-algebra which preserves indecomposables and reflects isomorphism classes. The control summand consists of maps factoring through a fixed additive subcategory and lies in the categorical radical. Controlled endo wildness requires realization of every finite-dimensional K-algebra as an endomorphism algebra modulo a nilpotent ideal, as K-algebras. Section 2.1.5's algebraically closed hypothesis concerns derived tameness; Theorem 2.13, on p. 42, separately assumes algebraic closedness. The algebraically closed version of the wild-to-controlled implication is outside the conclusion of this theorem.

## The field and the algebra

The t-adic valuation proves that t has no square root in F₂(t). A square root is purely inseparable of degree two there, so cannot belong to its separable closure K. Thus L/K is a proper purely inseparable quadratic extension. In particular there is no K-algebra map L → K. K is infinite and separably closed. Every irreducible polynomial over K has a single distinct root in an algebraic closure: write it as g(T^(2^a)) with g irreducible and g' nonzero, so g is linear.

Explicitly A has the triangular multiplication

    (a,v,b)(a',v',b') = (aa', av'+vb', bb')     (a,b in L; v in L³).

The two diagonal idempotents and three off-diagonal arrow vectors give a basis over L. Scalar diagonals (z,0,z) give a central copy of L. A finite-dimensional left A-module is a pair of L-spaces (source and sink) with three L-linear maps from source to sink. In fact the diagonal idempotents give the spaces and the arrows give the maps; conversely these data act by the formula above. An A-map is a pair of L-linear maps intertwining the three arrows, even when the algebra and the modules are considered over K.

## 1. Wildness over K

Put R=K⟨x,y⟩. For a finite-dimensional left R-module given by its vector space V and the actions X,Y, set W=L⊗_K V and define

    F(V,X,Y) = (W → W; identity, 1⊗X, 1⊗Y).

On a morphism g use 1⊗g at both vertices. Extension of scalars along a field extension is faithful and exact, and sequences of quiver representations are exact vertexwise. Hence F is faithful, exact and K-linear. The identity arrow forces the two components of every morphism between images to agree; the other arrows impose precisely the two intertwining equations. These are linear equations over K, so for all V,V' we have a composition-compatible identification

    Hom_A(FV,FV') = L ⊗_K Hom_R(V,V').

If a tensor description is preferred, at each vertex of the defining A–R-bimodule take L⊗_K R with right multiplication by R. The three arrows are the identity and left multiplication by x and y on the R factor. The resulting bimodule is free of rank four on the right over R.

**Preservation of indecomposability.** Let V be indecomposable with n>0 and E=End_R(V) inside M_n(K). For each h in E, the primary decomposition for its minimal polynomial is an R-module decomposition, because X and Y commute with h. Thus the minimal polynomial has just one irreducible factor. By separable closedness h has just one eigenvalue λ over an algebraic closure; (h−λI)^n=0. Choose 2^r≥n once for this n. Then h^(2^r)=λ^(2^r) I. In particular its off-diagonal entries vanish and all diagonal entries agree.

Take a K-basis h_1,…,h_s of E, and apply those entry identities to h=Σ a_i h_i. They are polynomial identities in the a_i, and they hold everywhere in K^s. Since K is infinite, their coefficients vanish. They consequently hold on L⊗E inside M_n(L). If e is an idempotent in L⊗E, then e=e^(2^r) is a scalar idempotent and is either 0 or 1. By the Hom identification this is the endomorphism algebra of FV, so FV is indecomposable. The uniform exponent and polynomial-identity argument are essential: scalar extension along a purely inseparable extension, by itself, has not been assumed to preserve arbitrary indecomposables.

**Reflection of isomorphisms.** An isomorphism FV → FV' gives an invertible common intertwiner of the two extended pairs. The dimensions n agree. Write its matrix as G+uH in K-coordinates. Comparing coefficients of 1,u shows that G and H are each K-intertwiners. The polynomial det(G+sH) has a nonzero value at s=u. Since K is infinite it has a nonzero value at some s in K, giving an R-isomorphism V ≅ V'. The zero-dimensional case is immediate. This proves all the stipulated wildness conditions.

## 2. The obstruction to *every* possible control functor

For every nonzero A-module N, scalar multiplication gives a unital K-algebra map L → Z(End_A(N)). In any nonzero unital quotient of End_A(N) the induced map from the field L remains injective: each nonzero scalar still has its inverse. Hence no quotient of any End_A(N) is isomorphic to K as a K-algebra. Indeed the image of u in such a quotient would give a square root of t in K. The zero module has no such quotient either. Taking the requested target algebra B=K immediately disproves controlled endo wildness, even if arbitrary proper two-sided ideals were allowed.

Now suppose G were a controlled embedding as in the Atlas. Apply it to the one-dimensional R-module S with x=y=0. Faithfulness gives GS≠0. Write J for the endomorphisms of GS factoring through the control subcategory. This is a two-sided ideal (sums factor through direct sums, and factoring survives pre- and postcomposition). The required decomposition and K-linearity give

    End_A(GS) = K·id_(GS) ⊕ J.

The quotient is K as a unital K-algebra, contradicting the preceding paragraph. This rules out every choice of G and control subcategory, independently of the particular functor F used for wildness. The argument against (ii) does not even require J to lie in the radical.

## Source, provenance and audit handoff

The November 20 mandate was to continue autonomously until a full FD Atlas problem was resolved. The unrestricted field case of FDA23-010 had a partial dossier, no recorded solution, and no competing allocation in the FD Atlas ledger. The other session's FDA23-061 allocation and the more specialized ongoing Ringel investigation are separate. The earlier [FDA23-008 argument](../../homological-implications/notes/2026-09-27-225326-non-wild-does-not-imply-generically-tame.md) uses a central **separable** finite-field extension to obtain a non-wild algebra. Here the field and the direction of the representation-embedding argument are different. No result from that proof is assumed.

- Primary statement: [Schröer's dated FD Atlas](https://www.math.uni-bonn.de/~schroer/fd-atlas-files/FD_Atlas.pdf), pp. 9, 39, 41–42, local catalog `book:schroer-fd-atlas-2023`. The frozen PDF SHA-256 is `d2d23a244ca50ac47cc527cff8b34df7f4f8a80842d04af6854b1d56094a067d`. Check the scope and definitions in `references/derived/text/schroer-fd-atlas-2023.txt` lines 590–596 and 2130–2181.
- Han, *Controlled wild algebras*, Proc. London Math. Soc. 83 (2001), 279–298, §1.1, specifies an algebraically closed ground field. Simson, [*On Corner type Endo-Wild algebras*](https://doi.org/10.1016/j.jpaa.2005.01.012), p. 131, Problem 4.3 and Question 4.4, distinguishes related field-sensitive notions and poses the wild-to-controlled question. These comparisons concern the definitions; the proof above is self-contained.
- Gregory–Prest, [*Representation embeddings, interpretation functors and controlled wild algebras*](https://doi.org/10.1112/jlms/jdw055), §4, local arXiv:1411.3221v2 source lines 310–317 and 380, give the radical-control condition and report their then-current knowledge of examples. The November 20 forward-citation check of their paper returned 16 distinct items from two fully paginated providers. The Atlas itself had no exact title match in either provider. For Simson's paper OpenAlex returned 32 items and Semantic Scholar rate-limited the query. Targeted searches for the implications, purely inseparable Kronecker examples, and prior counterexamples found no matching resolution. This is a bounded literature check, not a claim of publication priority.

For an independent audit, the three load-bearing checks are (a) the field scope and K-linearity on the cited Atlas pages, (b) the transfer of the scalar-power identities from E to L⊗E for **every** indecomposable input, and (c) the unital quotient forced by **any** proposed control functor. Once (a)–(c) are checked, a single algebra with truth values (true,false,false) settles the full universal equivalence. The [explicit matrix certificate and reproduction command](../../../results/fd-atlas-problem-resolution/inseparable-kronecker-wildness.md) check the triangular presentation and illustrate the inseparable base change, over rational function fields. The all-module and all-functor assertions are proved in §§1–2 above. No independent reviewer or owner has signed off.

## Canonical implications

FDA23-010 is refuted in its stated field scope, at constructing-agent evidence level. This adds one exact resolution to the Atlas index. There is no implication here for the algebraically closed restriction, or for FDA23-011.

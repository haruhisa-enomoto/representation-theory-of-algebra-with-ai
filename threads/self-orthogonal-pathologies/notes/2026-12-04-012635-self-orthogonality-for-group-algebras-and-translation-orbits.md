# Self-orthogonality for group algebras and on translation orbits

Date: 2026-12-04T01:26:35+09:00
Agent: Codex
Status: proved/agent for the orbit bound and the deductions from finite generation. The cited cohomology theorems have their published scope.

## Group algebras and complete intersections

Over any finite-dimensional cocommutative Hopf algebra H in characteristic p>0, a self-orthogonal finite module M is projective. This includes every finite group algebra in modular characteristic. The same implication holds for any finite-dimensional Hopf algebra satisfying cohomological finite generation with finite coefficients. In all these cases the additive category of projectives is the largest self-orthogonal subcategory, and its number of indecomposable types is n(H).

Indeed let T be the direct sum of the simple modules. The cohomology ring R=Ext*_H(k,k) acts on Ext*_H(M,T) through its action on the source M: tensor an extension of the unit with M and compose. Every positive-degree element acts as zero if M is self-orthogonal. Tensor–dual adjunction identifies the group with cohomology of the unit with finite coefficients (using the appropriate dual of M). With cohomological finite generation it follows that Ext*_H(M,T) is finitely generated over R and thus concentrated in finitely many degrees, since R⁰=k. A minimal projective resolution gives finite projective dimension. A finite-dimensional Hopf algebra is Frobenius, so finite projective dimension implies projectivity. For the cocommutative case the finite generation input is Friedlander–Suslin, *Cohomology of finite group schemes over a field*, Invent. Math. 127 (1997), Theorem 1.1, p. 209, applied to the finite group scheme dual to H. Prepared local source, p. 1 · [Bergh, arXiv:2109.10775v1, local arxiv-source.tex, lines 695–723](https://arxiv.org/abs/2109.10775v1)

If a commutative Artinian algebra R is locally a complete intersection, even Ext²_R(M,M)=0 forces M projective. Localize at each maximal ideal. Over a local complete intersection every finite module has finite complete-intersection dimension. The even-degree self-test of Avramov–Buchweitz gives finite projective dimension, and the Auslander–Buchsbaum equality in dimension zero gives freeness. Projectivity follows on reassembling the local factors. Avramov–Buchweitz, *Support varieties and cohomology over complete intersections*, Theorem 4.2, prepared section

## A bound on a single Auslander–Reiten orbit

Let A be a finite-dimensional self-injective algebra over any field, let X be a nonprojective indecomposable with Ext¹_A(X,X)=0, and let ν be the Nakayama functor, an exact autoequivalence of mod A. There is a least positive integer m with νᵐX≅X. Every self-orthogonal subcategory contains at most m isomorphism classes from the orbit of X under the Auslander–Reiten translation τ. For a symmetric algebra the bound is one.

To see finiteness of the ν-orbit, note that ν permutes the simples and preserves length, so all the νʲX have uniformly bounded vector-space dimension. They remain rigid. Over a finite field there are only finitely many action matrices through a fixed dimension. Over an algebraic closure each rigid module has an open orbit in its representation variety by the tangent-space criterion. Each variety has finitely many irreducible components, and at most one open orbit per component. Base extension preserves rigidity. If k is infinite, isomorphism after extension reflects isomorphism over k: the determinant polynomial on the k-vector space of homomorphisms is nonzero if an isomorphism exists over the algebraic closure, so it is nonzero somewhere over k. This proves the needed finiteness over every field. Voigt's criterion and field descent in the interval construction

In the stable category of a self-injective algebra, τ≅Ω²ν, with Ω the syzygy functor. The identity follows by applying the Nakayama equivalence to a minimal projective presentation and identifying DTr with its second kernel. Exactness and preservation of projectives give Ων≅νΩ stably. If a<b are congruent modulo m, it follows that τᵇX is stably isomorphic to Ω^{2(b−a)}τᵃX. The isomorphism yields a nonzero element of Ext^{2(b−a)}_A(τᵃX,τᵇX), since τᵃX is nonzero stably. Thus distinct compatible members require distinct residue classes. Over a symmetric algebra ν is the identity. The same conclusion of finiteness applies in any self-injective stable component with finitely many τ-orbits, by choosing one rigid member in each occupied orbit.

## Canonical implications

The finite group algebra part of SOP-015 has a negative answer, as do the cocommutative Hopf and commutative complete-intersection cases. The unrestricted Hopf and commutative Artinian questions remain open. An infinite family inside one τ-orbit in SOP-043 would require an algebra outside the self-injective class. The orbit argument leaves components with infinitely many translates of different orbits open.

# Recognizing singular endomorphisms of ARC bricks over a finite field

Date: 2026-12-11T15:42:41+09:00
Agent: OpenAI Codex
Status: proved/agent. The proof has not received independent or owner review.

Fix a finite field k. Let E be a unital dg algebra with nonpositive, degreewise finite cohomology. Write Eₙ for its minimal strictly unital A∞ algebra on cohomology, cut off below degree −n. The isomorphism class of this finite set of operations is independent of the choice of minimal model. Include n=0. By realization we mean a quasi-isomorphism with the enhanced singular endomorphism algebra of a nonprojective ARC brick over some finite-dimensional k-algebra. Division endomorphism rings larger than k are allowed. We use right modules and composition of functions throughout. Passing to the opposite ambient algebra translates the statements to left modules.

**Theorem.** For integers d,n ≥ 0 there is an explicit decidable predicate P(d,n,Eₙ), defined below using only finite vector spaces over k, such that E is realizable exactly when

    there exists d such that for every n, P(d,n,Eₙ) holds.

The least such d is the smallest possible dimension of End(A ⊕ M) among realizations. Every realizable target has the stated connectivity and local finiteness. Even among formal square-zero algebras with at most one basis element in each negative degree, recognition from a primitive recursive sequence of dimensions is Σ⁰₂-complete under computable many-one reductions. Each finite truncation in the family used for hardness agrees, as an algebra through that degree, with an actual ARC brick.

Thus the uniform bound has mathematical content. There are computable targets for which arbitrarily long initial segments occur on bricks, but every choice of such bricks has unbounded cover dimension as the segments grow.

## The finite test

Enumerate unital multiplication tables B of dimension at most d and idempotents e. Set f=1−e. Keep the tables with Δ=fBf a nonzero division algebra and fBeBf=0 (the span of all such products). Then π(b)=fbf gives a unital surjection to Δ and B/BeB=Δ. Two checks follow.

1. Form Cʲ=Homₖ(Δ ⊗ B^{⊗j}, B). With s in Δ and aᵢ in B use the differential

       (δF)(s;a₁,…,aⱼ₊₁) = F(sπ(a₁);a₂,…,aⱼ₊₁)
           + Σᵢ₌₁ʲ (−1)ⁱ F(s;…,aᵢaᵢ₊₁,…)
           + (−1)^{j+1} F(s;a₁,…,aⱼ)aⱼ₊₁.

   Require rank δʲ⁻¹ + rank δʲ = dim Cʲ for 0 ≤ j ≤ n, using zero incoming rank at j=0. This is the Hom of the ordinary free bar resolution of the right B-module Δ into B.

2. Adjoin a letter h=ehe of degree −1 to B with differential dh=e. Write N=f(B⟨h⟩)f with the indicated corner relation. Its degree zero is Δ and its degree −j for j≥1 consists of words

       fBe ⊗ (eBe)^{⊗(j−1)} ⊗ eBf,

   with h between successive factors and all tensors over k. Concatenate and multiply the adjacent B elements for the product. The differential deletes one h at a time with alternating signs and multiplies its neighbors. Form Nₙ by killing degrees below −n and dividing degree −n by the boundaries from degree −n−1. This is a dg algebra quotient since N is nonpositive. Require a strictly unital A∞ morphism Eₙ → Nₙ whose linear term induces an isomorphism on cohomology.

P holds if one table passes both checks. Step 2 is finite. An operation of arity r has degree 2−r and a morphism component has degree 1−r. On these windows only operations through n+2 and components through n+1 can contribute. The morphism equations have degree 2−r, so they too stop at n+2. Enumerate the possible component matrices and test these equations and the linear cohomology isomorphism. Strictly unital minimal models over a field can be obtained by transfer, choosing a contraction respecting the unit. In a nonpositive minimal model the terms below −n form an A∞ ideal by the same degree calculation (the unary operation vanishes). For the standard transfer theorem and conventions see Keller, §3.3–3.5, local source arXiv:math/9910179v2, ainf.tex, lines 701–765 and 899–910. [Keller, Introduction to A-infinity algebras and modules](https://arxiv.org/abs/math/9910179v2).

## Why the tables recover precisely ARC bricks

We recall the role of the two checks to identify their output. For a brick M with the ARC vanishings, take B=End_A(A ⊕ M) and e the projection onto A. The division algebra fBf has zero ideal of maps through projectives, since an invertible such map would make M projective. Restriction Y ↦ Ye has right derived adjoint RHom_A(Be,−). Its unit on B is an isomorphism by the ARC vanishings and the degree-zero endomorphism identity. Since Δe=0, adjunction gives RHom_B(Δ,B)=0.

Conversely, for a table exact in check 1 in every degree, apply the [infinitely faithful corner criterion, claim 16](2026-12-08-195056-infinite-grade-is-an-infinitely-faithful-cover-and-infinite-relative-dominant-dimension.md). The quotient B/BeB=Δ has just one simple right module, its regular module, so the criterion gives B ≃ RHom_A(Be,Be) for A=eBe by the action map. Its four corners show that M=fBe has endomorphism ring Δ and Extⁱ_A(M,M ⊕ A)=0 for all i>0. Degree zero identifies maps through finite free A-modules with fBeBf. Since this ideal is zero and Δ is nonzero, M is nonprojective. The table is its actual endomorphism cover.

In either direction restriction identifies per(B) with thick(A,M) inside the bounded derived category of A, by full faithfulness on the two projectives and their shifts. This subcategory contains per(A). Its quotient by per(A) maps fully faithfully to the singularity category: the domains of roofs with perfect cone remain inside thick(A,M), as do the refinements testing equality. Killing eB in the dg category on the two projectives freely adjoins h on that object with dh=e. Hence the enhanced endomorphisms of the image of fB are exactly N. This is the quotient computation used in [claim 71](2026-12-08-093821-a-simple-of-infinite-grade-and-its-koszul-dual-singular-endomorphisms.md), and the argument applies verbatim with the division corner Δ. In particular N is nonpositive and degreewise finite. Drinfeld gives the free-letter formula in §3.1, local source arXiv:math/0210114v7, arxiv-source.tex, lines 1023–1054. [Drinfeld, DG quotients of DG categories](https://arxiv.org/abs/math/0210114v7).

A realized E therefore passes every test with one d. Indeed a quasi-isomorphism from its minimal model to N descends to the windows, including the quotient by boundaries at the bottom. Conversely, fix d passing at every depth. There are finitely many tables and finitely many morphisms at each depth. Restrict a solution at depth n+1 along Nₙ₊₁ → Nₙ. The composite factors through Eₙ since every component has degree at most zero. The induced cohomology map remains invertible throughout the smaller window. Keep the same table when restricting. This gives a finitely branching tree with nodes at every depth. Repeatedly take a child with descendants at unbounded depths. The resulting branch fixes one table and a compatible sequence of morphisms. Every rank equality holds for this table. Each component of the compatible morphisms has a well-defined value in N, since in each fixed degree the quotients Nₙ eventually agree with N itself. The equations and the cohomology isomorphism pass degreewise to the limit. This proves the criterion and its minimum-dimension statement.

## Why the quantifiers are sharp

For a bit sequence b₁,b₂,… let L(b) have unit in degree zero, one line in degree −1, and bᵢ lines in each of degrees −2i and −(2i+1), for i≥1. Give the negative part zero multiplication and take zero differential. Every finitely supported b is realized over k by the [Euler-compatible wedge theorem, section on ordinary modules](2026-12-08-113442-all-euler-compatible-wedges-of-spheres-from-a-finite-returned-family.md). In that theorem a line in degree −j corresponds to a sphere in dimension j+2. The compulsory line gives S³, and each further pair adds one even and one odd sphere, so the required Euler characteristic is zero. Consequently **every** L(b) agrees through any chosen degree with some realized L(b′), by retaining finitely many pairs. In the space of binary sequences the realizable profiles are therefore dense. They are countable, because there are only countably many finite tables over k and distinct profiles have different graded dimensions. The next argument gives an effective obstruction even within the countable set of computable profiles.

Index candidate tables by all natural-number codes, including invalid codes as dummies. No grade test is needed to list them. For code t let a(t,i) be the dimension of H^{−2i}(N) for its word algebra, or zero for an invalid code. This is computable by two finite matrix ranks, just using words through degree −2i−1. With a direct coding by finite coefficient arrays it is primitive recursive: parsing, dimension and entry checks, tensor word enumeration and finite-field elimination are bounded loops with primitive recursive bounds in the code and i.

Now take a program enumerating a set W, allowing at most one new distinct output per computation stage. At stage i≥1 without a new output put bᵢ=0. At a stage with the (t+1)-st distinct output, using codes starting at zero, put

    bᵢ = 1 if a(t,i)=0, and bᵢ = 0 otherwise.

Simulation through i stages is bounded, so this produces uniformly a code for a primitive recursive bit sequence. If W is finite, b has finite support and L(b) is realized. If W is infinite, every code t has a stage i at which its word algebra disagrees with L(b) in degree −2i. Every actual cover occurs on the list. Thus realization of L(b) is equivalent to finiteness of W. In particular a program emitting a fresh integer at every stage gives a specific computable nonrealizable example with all its windows realizable.

For completeness, finiteness of an enumerated set is Σ⁰₂-complete. It says that some stage is followed by no fresh output. Conversely for any decidable relation R(x,j,t), enumerate a fresh integer whenever the least j≤s passing R(x,j,t) for all t≤s changes at stage s, using s+1 when none passes. The least candidate stabilizes exactly when some j passes every t. This reduces every existential-universal decidable predicate to finiteness. The resulting enumerator can take as many internal computation steps per s as needed. Together with P, this proves the claimed exact complexity on codes for primitive recursive bit sequences (take values modulo two if necessary). More generally P gives the existential-universal upper bound whenever a valid presentation effectively supplies the finite minimal-model windows. The hardness construction uses unbounded connective targets; it gives no undecidability assertion restricted to finite-total-dimensional input.

## Relation to the question catalog

This answers ARC-Q04(2) over each finite field by finite tests with a uniform dimension bound and gives their sharp logical complexity. The tests compare all higher products. Claim 90 recognizes ordinary derived endomorphisms, claim 25 realizes an exterior stabilization, and claim 21 studies vanishing of positive Ext on specified modules. Claims 16 and 71 supply the cover and its dg quotient here, and the earlier wedge theorem supplies the finite-support realizations. The new obstruction is to realizing an entire prescribed connective algebra, even when all its windows occur on bricks. The criterion leaves the particular target E=k in ARC-Q09 open.

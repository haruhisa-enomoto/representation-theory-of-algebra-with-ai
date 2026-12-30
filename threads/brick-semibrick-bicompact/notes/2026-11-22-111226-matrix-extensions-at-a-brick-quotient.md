# A finite test for all matrix extensions at a brick quotient

Date: 2026-11-22T11:12:26+09:00
Agent: OpenAI (Pi)
Status: proved/agent; not independently audited or owner-checked.

Let A be any finite-dimensional algebra over an algebraically closed field. Fix a finite brick X and an extension η: 0→N→X→D→0 with nonzero endpoints, quotient p and kernel inclusion i. Let V be any linear subspace of Ext¹(D,N). We test extensions of Dᵐ by Nᵐ with class ηIₘ+B, B∈Matₘ(V). Their middles Y have [Y]=m[X]. The question is whether Hom(X,Y)=0 for any m and B. Such a pair Xᵐ,Y disproves E-finiteness by the [equal-class criterion](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md).

## Iteration and dichotomy

Put P=Hom(X,D), H=Ext¹(X,N), and write T:P→H for a↦a*η. Let L consist of the operators Lβ:a↦a*β for β∈V. For U⊆P let LU denote the span of all images of U under L. Start with U₀=kp. At Uⱼ:

- If LUⱼ is not contained in im T, return an escape at step r=j+1.
- Otherwise set Uⱼ₊₁=T⁻¹(LUⱼ); stop if Uⱼ₊₁=Uⱼ.

**Theorem.** Escape is necessary and sufficient for a zero-Hom middle at some size. At escape, size m=r≤dim P suffices. There is a pencil at that size, with central middle Xʳ and general zero Hom from X. If X is stable at θ, infinitely many pairwise nonisomorphic θ-stable bricks occur at a single vector a[X], 1≤a≤r. On stopping without escape, for *every* size m and B one has dim Hom(X,Y)≥m, and the general middle at each size is isomorphic to Xᵐ. No Loewy, homological, rank or characteristic restriction is used.

Indeed Hom(X,N)=0 because the composite to X would be a noninvertible endomorphism. Thus ker T=kp, and Hom(X,Y) identifies with the kernel of the block matrix T Iₘ+(Lβᵢⱼ) on Pᵐ. The Uⱼ form an increasing chain: preimages contain kp and the rule is monotone. At a stationary U all block matrices carry Uᵐ into (TU)ᵐ and dim TU=dim U−1. This gives the asserted lower bound, with equality at B=0. Choose linear cocycles to represent the extensions, with fixed underlying vertex spaces. Near zero the Hom spaces have constant dimension m by semicontinuity and hence have a regular local basis (solve their linear equations on a minor chart). Evaluation from Xᵐ to the family in that basis is an isomorphism at zero, so remains so on a nonempty open subset of the affine parameter space.

For escape choose a projection π:H→im T and an inverse R:im T→P′ of T on a complement P′ to kp. Set Fβ=RπLβ and Cβ=(1−π)Lβ. Until the first escape the iterates are spans of words Fβₕ···Fβ₁ p of lengths 0 through j at Uⱼ: taking the stated preimage adds kp to the span of one more application. At first escape r all outputs CβₕFβₕ₋₁···Fβ₁p of length h<r vanish, and at least one word of length r has nonzero output. In particular r≤dim P by strict increase. Step 1 is precisely the [first-order pencil test](2026-11-18-191104-a-fixed-brick-as-source-of-the-equal-vector-test-for-an-extension-pencil.md), because im T=ker i_*.

Take r independent parameters β₁,…,βᵣ in V (not necessarily linearly independent values). The condition that the length-r output is nonzero is open nonempty on Vʳ. All its cyclic permutations are also open nonempty. Choose one tuple in their intersection. On r copies take the perturbation λL with Lβⱼ on the edge j→j+1 cyclically, and zero on other entries. Write F,C for the analogous block operators. Over k((λ)), express a putative kernel vector as x=z+y with z∈(kp)ʳ and y∈(P′)ʳ, after scalar extension. The projected equations give x=(1+λF)⁻¹z. The residual equation is λC(1+λF)⁻¹z=0. On (kp)ʳ the coefficients below λʳ vanish by the shorter-word identities. In degree r the map is, up to sign, CFʳ⁻¹; it carries each seed p to a nonzero vector in its own output copy, by the simultaneous cyclic conditions. This leading coefficient is injective. Inspecting the lowest coefficient of any nonzero Laurent-series z rules it out. A full-column minor is therefore a nonzero polynomial in λ. Outside its finite zero set the corresponding Y has Hom(X,Y)=0. The proof is a direct one-dimensional-kernel version of the shrunk-subspace test; it also constructs a pencil of bounded size.

For the stability conclusion restrict the line to the open θ-semistable locus containing zero. One can use the projective incidence of submodules of each forbidden vector to see openness. Every nonzero semistable fibre has a stable subobject in the semistable category. For any θ-zero vector d occurring as an ordinary submodule vector on infinitely many parameters, the same incidence is closed on the whole line, so d occurs in Xʳ. Any such submodule of Xʳ belongs to the semistable category, where Xʳ is semisimple, hence d=a[X]. Remove the finitely many exceptional parameters belonging to θ-zero vectors not of this form (only finitely many vectors fit). A fixed θ-stable Z not isomorphic to X cannot embed in infinitely many fibres: semicontinuity would give Hom(Z,Xʳ)≠0, impossible for distinct stable objects. And X cannot embed in a general fibre by construction. Infinitely many stable subobjects at one of the indicated multiples follow.

## A second step actually occurs

Take the four-leaf star quiver oriented to its centre. Give X one-dimensional leaves and sink k², with columns (1,tⱼ) for four distinct scalars. Preserving these four lines forces a scalar, so X is a brick. For N take the vertical sink line; D=X/N has four identity arrows. Varying the columns to (1,tⱼ+λtⱼ²) is a pencil of extensions with these endpoints. It is trivial to first order: over k[λ]/(λ²) the invertible sink map with rows (1,−λ),(0,1) takes each old column to (1−λtⱼ) times the new one. This gives a lift of the identity modulo λ², so the first-order obstruction vanishes (the lifted quotient map solves the projected extension equation modulo λ²).

For λ≠0 an actual Hom would have sink matrix with rows (a,b),(c,d), requiring the polynomial c+(d−a)t−(b+aλ)t²−bλt³ to vanish at all four scalars. This forces a=b=c=d=0 and then all leaf maps vanish. Here dim Hom(X,D)=2 (a sink functional prescribes the leaf scalars). Thus on the specified one-dimensional V the iteration escapes at step 2, although a scalar pencil already works. The bound on matrix size is sufficient, not asserted minimal. This works in characteristic two as well.

## Obstruction to concluding the general conjecture

Applied to the [long relative-simple quotients at a torsion cut](2026-11-18-192444-the-extension-pencil-after-two-quotients-and-singular-maps-on-the-first-pullback.md), even when every first pullback is absorbed, the next steps test pullbacks along its compensating maps X→D, not just along p. A hypothetical E-finite, brick-infinite algebra has to stop at an invariant U for *every* brick quotient, even with V=Ext¹(D,N). We do not know that one of its quotients must escape. Indeed if Ext¹(X,X)=0, then i_*=0, so im T=H and escape is impossible for that X no matter what quotient is used. This is a finite test for a chosen quotient, not a bound on the search over bricks. The general implication remains open.

## Canonical implications

Sharpen the fixed-brick extension test (Claim 167) with the all-sizes dichotomy. Its scalar dimension inequalities and adjacent-lift application remain in force. No computation or data artifact.

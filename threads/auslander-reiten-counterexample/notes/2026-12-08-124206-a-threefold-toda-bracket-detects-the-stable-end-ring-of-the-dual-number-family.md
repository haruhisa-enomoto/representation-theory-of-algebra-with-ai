# A threefold Toda bracket detects the stable end ring of the dual-number family

Date: 2026-12-08T12:42:06+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent for the criterion. The criterion applies to both values of the bracket.

Let E be a finite-dimensional symmetric k-algebra, S a one-dimensional simple and X a nonsplit extension of S by itself with zero positive self-Ext. Assume X is nonprojective. Its quotient q:E→R=k[δ]/δ² is homological, its ordinary end ring is R, and S is nonperiodic with Ext*_E(S,S)=k[x₁], as in the [two-dimensional family](2026-12-08-121706-the-two-dimensional-module-is-the-universal-deformation-of-its-simple.md). Write Σ for the stable suspension. Let x:S→ΣS be the extension class and choose a nonzero b:ΣS→S, which exists and is unique up to scalar by the symmetric stable Serre pairing with End_st(S)=k. Both bx and xb vanish. Indeed a nonzero degree-zero composite would be an invertible scalar; the indecomposable objects S,ΣS would then be isomorphic, contradicting nonperiodicity.

The three maps S→ΣS→S→ΣS consequently give a threefold Toda bracket in End(ΣS)=k. It has no indeterminacy. Up to the orientation convention and the choice of generators denote its value by μ. Then

    μ=0    ⇔   End_st,E(X)=k[δ]/δ²     ⇔   q(ann_E(ker q))=0,
    μ≠0    ⇔   End_st,E(X)=k          ⇔   q(ann_E(ker q))=kδ.

Thus this particular stable-brick question has a one-scalar obstruction. The graded Tate algebra of S supplies the inputs to the test; its threefold composition with null-homotopies supplies the value. If its dg Tate end algebra is formal, the bracket is zero: the two adjacent products can both be represented by literally zero products in its cohomology algebra. In the normalized all-field construction, the trace-annihilator calculation and the [formality of the graded example](2026-12-08-112025-laurent-principal-parts-and-the-periodic-quotient-of-the-symmetric-example.md) both give μ=0. A nonzero μ would require a different enhancement with the same positive polynomial ring. A grading can also decide the test when the three input weights sum to a nonzero weight of the grading group and the identity has weight zero.

## Direct calculation in the stable category

Write i:S→X and p:X→S for the inclusion and quotient. With the standard triangle the cone of x is ΣX. Up to the overall sign for rotating a triangle its maps are

    S —x→ ΣS —Σi→ ΣX —Σp→ ΣS.

Both i and p are nonzero stable maps: if either were zero the triangle would split in the corresponding direction, making x a split monomorphism or epimorphism between two indecomposables, hence invertible. As bx=0, exactness gives a map b′:ΣX→S with b′(Σi)=b. Now xb′ kills Σi since xb=0. Thus xb′=μ(Σp), with μ unique since Σp is nonzero. Changing b′ adds a multiple of b(Σp), which is killed by x. Changing the orientation of the triangle changes only the overall sign. These are exactly the lifts defining the Toda bracket.

Its nonvanishing is equivalent to the vanishing of the radical endomorphism ip of X in the stable category. If μ≠0, then p factors through the shifted x:Σ⁻¹S→S, whose composite with i is zero. Conversely if ip=0, apply Hom(X,−) to the triangle Σ⁻¹S→S→X→S. One gets a factorization Σp=xf for some f:ΣX→S. The restriction f(Σi) cannot vanish: otherwise f factors through Σp and so xf is zero, as every map ΣS→S is a multiple of b. Hence f(Σi) is a nonzero multiple of b, giving a choice of b′ with μ nonzero.

Finally the end ring of X before stabilization is R, and ip is a nonzero multiple of δ there. Its projective-factor ideal is exactly q(J), J=ann_E(ker q): a map X=R→E is given by the image of 1 in J (the left and right annihilators agree by symmetry), and composing into R gives a multiple of q(J). Since X is nonprojective this ideal cannot contain a unit. This proves both equivalences. In the [symmetric corner construction](2026-12-08-122632-the-symmetric-quotient-its-corner-and-quillens-balanced-square.md) the stable end of Ee over eEe is the same R/q(J), so the identical scalar measures that corner as well.

# A one-dimensional simple singular presilting object over F₁₃

Date: 2026-12-05T10:06:44+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent.

Let k=F₁₃. There is an ordinary finite-dimensional k-algebra A and a one-dimensional simple A-module X with the following properties.

* X has infinite projective dimension and Extⁱ_A(X,X)=0 for every i>0.
* In D_sg(A)=Dᵇ(mod A)/per A the image of X has endomorphism field k, and Hom(X,X[i])=0 there for every i outside {0,−5}. In particular it is a nonzero singular presilting object.

The construction applies to an infinite totally orthogonal forward orbit E_n=FⁿE in the perfect category of an ordinary finite-dimensional algebra B of finite global dimension. Here F is induced by a finite perfect bimodule. For the stated degree bound use the [F₁₃ orbit](2026-12-05-090515-one-finite-functor-translates-orthogonal-presilting-complexes-over-f13.md), whose diagonal self-Hom is k in degrees 0 and −5 only. No adjunction comparison on the marks is needed in this argument. The [terminal tree calculation](2026-12-05-115214-a-terminal-only-test-for-the-degree-minus-five-orbit.md) subsequently showed positive Ext from X to A in arbitrarily high degrees.

## Marking the orbit

Use left-module diagrams for the scalar one-point extension C of B by E, shifting E to be connective. A C-module is a triple (v,Y;v⊗E→Y). Put X=(k,0), iY=(0,Y) and π(v,Y,α)=cofib(α). The functor π is left adjoint to i. In particular πi=id and πX=E[1]. The category C is smooth and proper, since B is smooth and proper and E is B-perfect. Thus X and the individual iE_n are C-perfect. The two-term arrow mapping fiber gives RHom_C(X,iE_n)=RHom_B(E,E_n)[−1], RHom_C(iE_n,X)=0 and RHom_C(X,X)=k.

Let L=i F π[t] with t sufficiently large that its proper bimodule J is connective. Use a nonpositive model for the square-zero extension Q=C⋉J, with X and all C-modules below inflated along Q→C. As above LⁿX=iE_n[1+nt] for n≥1. For every inflated Y there is a triangle in D(Q)

    LY → Q⊗_C^L Y → Y → (LY)[1].

It comes from the triangle of right C-modules with compatible left Q-action defined by J→Q→C. Its middle term is Q-perfect whenever Y is C-perfect. The successive connecting maps give denominators X→Y_n=(LⁿX)[n] with perfect cones. Because L is given by a connective bimodule and X lies in the heart, Y_n is concentrated in cohomological degrees at most −n. Consequently for each Q-perfect P and fixed shift j, Hom_Q(P,Y_n[j]) vanishes for all sufficiently large n. This follows first for the shifts of Q, and then for their finite cones and retracts. Every Y_n is in D_fd(Q).

Here is the localization calculation explicitly. In D_fd(Q)/per Q the denominators X→Y_n are isomorphisms. Given a right roof with target X[j], its outgoing denominator X[j]→Z has perfect cone. For all large n the morphism X[j]→Y_n[j] factors through Z by the Hom-vanishing for that cone (and its shifts); two resulting choices agree at sufficiently large n by the same argument. Conversely any morphism into Y_n[j] representing zero in the Verdier quotient can be killed by a further denominator from Y_n[j]; its perfect cone gives the same factorization after advancing the sequence. This is the usual right-fraction calculus and proves

    Hom_sg(Q)(X,X[j]) = colim_n Hom_Q(X,Y_n[j]).

## The bar calculation

For an inflated target Z, the split relative bar resolution computes RHom_Q(X,Z) as the product over m≥0 of RHom_C(LᵐX,Z)[−m]. The differentials between neighboring bar lengths vanish for an inflated target: the augmentation ideal is square-zero and its action on both endpoints is zero. This calculation can be made with derived tensor powers of a cofibrant C-bimodule representative and the relative augmentation contraction. Taking Z=X gives RHom_Q(X,X)=k by the vertex orientation. Taking Z=(LⁿX)[n+j] with n≥1 gives

    Hom_Q(X,Y_n[j]) = Hom_B(E_n,E_n[j]).

Indeed m=0 uses RHom_B(E,E_n)=0; for m≥1 the two endpoint shifts differ by (n−m)t+n+j−m, and total orthogonality eliminates every m≠n. At m=n only j remains. The direct limit therefore vanishes in every degree not in {0,−5}, and its degree zero has dimension at most one. Nonperfection gives a nonzero identity in degree zero. To see nonperfection, derived extension of X from Q to C is the direct sum of (LᵐX)[m] with no differential between its length terms. There are infinitely many nonzero terms. A perfect Q-object would extend to a perfect C-object, necessarily of finite total cohomology. Hence the singular endomorphism ring of X is k. This proof does not need a determination of the transition maps in degree −5.

## An ordinary finite algebra with the same simple

Use the [scalar-vertex shortening](2026-12-05-030726-ordinary-arc-witnesses-from-connective-dg-algebras.md). At one step the embedding X↦(X,0) is fully faithful on the derived categories and preserves perfect objects. Its left adjoint sends a diagram (Z,v;v⊗D Q→Z) to its cofiber. This functor preserves objects of finite total cohomology because v is k-proper and Q is proper. It sends the two projective vertices to Q and zero, so also preserves perfect objects. Both functors descend to the singular quotients, where they remain adjoint and the composite on the old side is the identity. Thus the embedding is fully faithful also on singularity categories. The new compact generator and the fully faithful embedding take the scalar simple to a one-dimensional heart object at every step, as in the shortening proof, and reduce the negative depth until the algebra is ordinary. Both the derived self-Hom and singular self-Hom above carry over. In the ordinary algebra a one-dimensional heart object is simple, and its nonzero singular image proves infinite projective dimension.

Xi and Zhang's [arXiv:2608.29044v1](https://arxiv.org/abs/2608.29044v1) constructs a singular presilting object using a transcendental parameter. Their source `8-xz-6-xi3.tex`, introduction through the main theorem (lines 89–95 and 145–156), specifies that parameter and gives K=F_p(t) as its positive-characteristic example. The finite-field conclusion here uses a finite functor moving complexes of unbounded size. Neither the singular quotient nor the calculation with the inflated target X controls the bar differential for the regular Q-target.

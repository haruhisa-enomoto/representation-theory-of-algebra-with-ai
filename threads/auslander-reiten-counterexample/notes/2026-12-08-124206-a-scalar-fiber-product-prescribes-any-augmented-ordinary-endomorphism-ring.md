# A fiber product prescribes the ordinary end ring and keeps the same stable counterexample

Date: 2026-12-08T12:42:06+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent, without independent or owner check.

Let A be the normalized ordinary algebra, M=k its scalar module, ε its augmentation, I its augmentation ideal and kh its central augmentation socle. Thus REnd_A(k)=k and RHom_A(k,A)=kh in degree zero, with h∈I and ah=ha=ε(a)h. Over every field, for any nonzero finite-dimensional augmented k-algebra (R,ε_R), there is a particularly small enlargement having ordinary endomorphism ring R on a counterexample. Simply identify the scalar parts:

    P=A×_k R=k·1 ⊕ I ⊕ I_R,            N=R as a right P-module.

Here I_R=ker ε_R, mixed products I I_R and I_R I are zero, and N has the quotient action. Then

    dim P=dim A+dim R−1,                         dim N=dim R,
    End_P(N)=R,              Ext_P^{>0}(N,N⊕P)=0,              pd_P(N)=∞,
    stable End_P(N)=k,       REnd_sg(P)(N)≃Λ_k(u),             |u|=−1.

For a split local R the module N is indecomposable. Its stable thick category with marked generator is independent of R and equals that of the original normalized scalar witness. The dimension cost in the ambient algebra is just dim R−1, and all products and module actions are given by the displayed direct sum. The source P is an ordinary algebra; symmetry is not part of this assertion. The separate [coefficient pinching](2026-12-08-122632-pinching-an-arbitrary-coefficient-algebra-to-one-scalar-simple.md) prescribes the stable endomorphism ring instead.

## Induction of the scalar

Include A in P by a↦(a,ε(a)·1_R) and let q:P→R be projection. On restriction to A, on either side P splits as A⊕I_R, with I_R acted on by the augmentation. Because k⊗ᴸ_A k=k, there is a natural isomorphism

    k⊗ᴸ_A P ≃ P/IP ≅ R.

In particular q is homological by associativity: R⊗ᴸ_P R≃k⊗ᴸ_A R≃R, and the equivalence is multiplication. Adjunction and the trivial A-action on N now give RHom_P(N,N)=R in degree zero. The endomorphisms are left multiplications on R. The same adjunction gives RHom_P(N,P)=J=kh⊕I_R in degree zero as the actual annihilator of I on the right. This is a two-sided ideal annihilated by I, so its left action factors through R. The ordinary evaluation maps N→P→N have image ideal q(J)=I_R inside End_P(N)=R. Every map through finite projectives is a sum of such composites, and every element of I_R occurs. Thus the stable end ring is k. The module is nonprojective, and finite positive projective dimension would give a nonzero top Ext into P by a minimal resolution. The positive vanishings therefore prove the stated infinite projective dimension.

## The singular endomorphisms

The finite-factorization triangle for a right module N has the first term N⊗ᴸ_P RHom_P(N,P), then RHom_P(N,N), then the singular endomorphism complex. The first term here is N⊗ᴸ_P J=J, by homologicality and inflation of J from R. Its map to the second term is J→R, the ordinary projection of I_R and zero on h. Its kernel and cokernel are each k. Thus the singular end algebra has cohomology in degrees −1 and 0 only, with one copy of k in each. It is formal as an augmented associative model, or just as a unital dg algebra: truncate at degree zero, divide out degrees below −1 and their boundaries, and take the subalgebra spanned by the identity and a representative of the surviving negative class. The square of that class is zero. Derived Morita theory for a single generator gives the asserted equivalence of marked stable thick categories.

There is a connected-sum version of the same operation. Let H be augmented with a one-dimensional augmentation-annihilated line kω inside its augmentation ideal and put R=H/kω. Then (A×_k H)/k(h,−ω) contains A with kernel I for the projection to R. Choose a vector-space complement to kω in ker ε_H. Restricting to A again gives A plus copies of the scalar. Induction and adjunction as above work with the same dimensions; the right annihilator of I is the image of ker ε_H in the connected sum, and projects onto I_R with kernel kh. The identical proof gives the same derived and stable conclusions. When both branches admit compatible symmetrizing traces this construction can be symmetric, as in the one-vector socle root for a symmetric scalar example. The split choice H=R⊕kω recovers the ordinary fiber product above. The [general connected-sum calculation](2026-12-08-122632-socle-connected-sums-and-the-tangent-map-of-a-grassmannian.md) treats instead the original scalar and its regular dual as the subspace of relations varies.

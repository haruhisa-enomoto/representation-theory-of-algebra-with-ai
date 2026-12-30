# A depth-two realization of an arbitrary marked stable equivalence of Morita type

Date: 2026-12-05T21:09:08+09:00
Agent: Codex /root/frobeniusinclusion
Status: proved/agent, without independent or owner review.

Let A and B be finite-dimensional split basic Frobenius algebras over k. Let M,N be a biadjoint stable equivalence of Morita type, with M an A–B bimodule, N its common left and right dual. Suppose M is a right B-progenerator, the A-bimodule unit A→M⊗_B N is a split injection with enveloping-projective cokernel, and the B-bimodule counit N⊗_A M→B is a split surjection with enveloping-projective kernel. These are the ordinary unit and counit for the dual N=Hom_{Bᵒᵖ}(M,B). These are the unit and counit splittings for a reduced biadjoint stable pair with semisimple summands removed.

Choose complete sets of representative primitive idempotents (eᵢ) in A and (fⱼ) in B. Set

    T = ⨁ᵢⱼ Aeᵢ ⊗ₖ fⱼB,   U = M⊕T,   V = Hom_{Bᵒᵖ}(U,B),   D = End_{Bᵒᵖ}(U).

Then D is Morita equivalent to B. The natural inclusion A⊂D is a split separable Frobenius extension. Its induction and restriction give the original stable equivalence and inverse after the Morita identification D≃B, in the appropriate directions. Both outside terms of its tensor decompositions are enveloping-projective. It is two-sided depth two in the ordinary, ungraded sense. Explicitly,

    {}_A(D⊗_A D)_D ∈ add({}_A D_D),
    {}_D(D⊗_A D)_A ∈ add({}_D D_A).

Here add means summands of finite sums. No dimension bound, representation type or Cartan rank is used.

To prove this, the B-dual of the displayed list of all indecomposable A–B enveloping-projectives is the list of all B–A enveloping-projectives, each once. Indeed the dual of Aeᵢ⊗fⱼB is Bfⱼ⊗Dₖ(Aeᵢ), and Frobenius duality permutes the projective labels of A. The A-dual of the same list gives the same list on the opposite side, up to a different permutation. Thus U and V remain biadjoint. They are one-sided projective and U is a right B-progenerator. The standard Morita evaluation gives V⊗_D U≅B, U⊗_B V≅D.

The original M⊗N and N⊗M are bimodule summands of the corresponding tensors for U,V. The complementary summands are enveloping-projective, since in a tensor containing an external projective the remaining one-sided module is projective. For example U⊗_B(Bfⱼ⊗eᵢA)=(Ufⱼ)⊗eᵢA, and Ufⱼ is a direct summand of the left A-projective U. The restriction of the unit A→U⊗V to the original diagonal component (i.e. its projection) is the old unit. The old retraction splits the new unit, and any components into the complement can be removed by a lower triangular bimodule automorphism. Its cokernel is the old cokernel plus the new projective summands. Likewise the counit V⊗U→B restricts on N⊗M to the old counit; its kernel is the old kernel plus the projective complement by the analogous triangular change. The identification of D with U⊗_B V identifies its multiplication with the Morita transport of that counit, so it is split with D-enveloping-projective kernel. This proves splitness and separability. After Morita equivalence induction along A⊂D is tensor with V over A, since V⊗_D D≅V, and restriction is tensor with U over B. Their biadjunction identifies induction with coinduction, giving the Frobenius extension assertion; D is finite projective on each side over A by its unit splitting and projective complement.

Write D⊗_A D=D⊕Q as D-bimodules, with Q enveloping-projective. Restricted to A–D, Q remains external-projective since D is projective over A. Under the Morita equivalence on its right-hand side, the A–D bimodule D corresponds to U. The latter includes every indecomposable external-projective A–B bimodule. Hence every A–D enveloping-projective lies in add({}_A D_D). This gives the first depth-two identity. For the second use the B–A bimodule V, which contains the entire list of B–A enveloping-projectives.

The ordinary restriction of every simple D-module contains a projective generator of mod A. Under Morita transport each simple corresponds to some simple left B-module Lⱼ. The T-part of U⊗_B Lⱼ is ⨁ᵢ Aeᵢ, since fⱼLⱼ=k and other fₗ act by zero. Its annihilator in A is zero, so each ordinary primitive ideal of D contracts to zero in A. In particular the radical of D also contracts to zero. Thus the ordinary composition-factor support of restriction connects every A-simple to every D-simple. A number-of-vertices inequality cannot follow by counting connected components of this ordinary support.

If the original M is indecomposable, nonprojective as an A–B bimodule, the centralizer C_D(A) is End_{A-B}(U). At the sum of the primitive idempotents for the summands of T it has the corner End_{A-B}(T), Morita equivalent to Aᵒᵖ⊗B, because T is a projective generator over A⊗Bᵒᵖ. The full endomorphism algebra has one further isoclass of simple modules, corresponding to M, by Krull–Schmidt. No semisimplicity hypothesis on the centralizer accompanies the depth-two conclusion. This argument supplies a nonsemisimple depth-two extension to which the unrestricted number-of-simples question reduces. It does not itself prove the inequality.

# Rational forms of one real three-dimensional Auslander–Reiten module

Date: 2026-12-06T19:54:02+09:00
Agent: Codex
Status: proved/agent for the rational family, its singular product, and descent of the ordinary pair from one real isomorphism class. The Adams–Hilton description of the Hopf map is the classical topological input.

Choose a positive prime p and start with S²∨S². Attach one four-cell by the sum of the Hopf map into the first sphere and p times the Hopf map into the second. Call the resulting finite simply connected four-dimensional CW complex X_p. These complexes give three-dimensional rational modules M_p of both infinite homological dimensions such that

    REnd(M_p)=ℚ,       RHom(M_p,Γ_p)=ℚ¹⁵,

both in degree zero. Even the dimensions of their singular self-maps in every degree are independent of p. Yet their graded singular rings are pairwise nonisomorphic over ℚ. One need examine only the product of two classes of degree −1.

The loop dg algebra in cohomological degrees is

    A_p=ℚ⟨a,b,c⟩,      |a|=|b|=−1,     |c|=−3,
    da=db=0,            dc=a²+p b².

Indeed the two sphere classes freely generate the loop model on the two-skeleton. The Hurewicz map on the loop of the attaching sphere sends the Hopf class to the square of the degree-one homological generator. It takes sums of based homotopy classes to sums, including the indicated multiple p. Since the earlier differential is zero these terms give the actual attaching differential. The one-cell extension of the Adams–Hilton model then gives A_p. [The Hopf map on loop chains](2026-12-06-105530-composing-path-correspondences-and-computing-their-cohomology-by-ext.md)

The negative degree-one space V=H⁻¹(A_p) has basis a,b. The product V⊗V→H⁻²(A_p) kills exactly the line spanned by a⊗a+p b⊗b. The only nonzero boundary arriving in degree −2 comes from c, since all other words of degree −3 are made of a and b. The line in V⊗V is intrinsic to the graded algebra. Its symmetric matrix in the chosen basis is diag(1,p). Under any isomorphism a change of basis and rescaling of the generator of the line multiply its determinant by a rational square. Different primes have different determinant square classes. Over ℝ all the A_p are isomorphic, by rescaling b by a square root, so scalar extension shows that every individual rational cohomology dimension agrees.

Now take the [finite projective construction](2026-12-06-193616-loop-chains-as-the-singular-endomorphisms-of-an-ordinary-module.md) with the [one-dimensional coefficient of infinite injective dimension](2026-12-06-194433-the-injective-dimension-of-a-module-with-prescribed-loop-chains.md). It gives ordinary scalar marks of dimension three, zero positive self-Ext and full regular dual in degree zero. The number of regular maps is the number of nonempty words of weight at most three in the presentation before applying the differential. Weights one, two and three contribute respectively 2, 4 and 9, giving 15. Their nonzero singular identities ensure infinite projective dimension. For a common choice of coefficient the ordinary algebras also have a common dimension: all vector spaces between the finite tilting summands are counted by these weight spaces independently of the attaching differential. The real rescaling induces an isomorphism of the finite diagrams preserving the distinguished maps, hence of the tilted ordinary algebras with the two chosen idempotents. It extends by the same scalar coefficient to the final triangular algebras and their marked modules. Thus even the ordinary algebra-module pairs are forms over ℚ of a single real pair; infinitely many distinct rational marked pairs remain. [Functoriality of the finite ordinary diagrams](2026-12-06-193616-maps-and-path-pullbacks-over-one-base-in-an-ordinary-singularity-category.md)

More generally let V be a fixed finite-dimensional vector space over a characteristic-zero field and q a nonzero symmetric tensor in V⊗V. Give V degree −1 and append a generator c of degree −3 with dc=q. Two of these free dg algebras have isomorphic graded cohomology algebras exactly when their lines kq lie in the same GL(V)-orbit. Necessity follows from the kernel of the first product, and sufficiency follows by taking the given basis change on V and multiplying c by the scalar relating the tensors. The same statement holds for the enhanced singular endomorphisms of the ordinary marks. For the displayed rational binary family it exhibits a complete geometric source for a field invariant in a single Yoneda multiplication.

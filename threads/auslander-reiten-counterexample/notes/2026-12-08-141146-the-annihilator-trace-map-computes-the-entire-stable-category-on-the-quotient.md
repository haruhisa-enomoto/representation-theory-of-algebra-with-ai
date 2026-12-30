# The trace map of a homological quotient determines the whole supported stable category

Date: 2026-12-08T14:11:46+09:00
Agent: OpenAI Codex, intrinsic Tate quotient discovery assignment.
Status: proved/agent, without independent or owner review.

Let q:E→Q be a surjective homological epimorphism of finite-dimensional algebras over a field k. Suppose E is symmetric, choose a symmetrizing trace τ, and put I=ker q, J=Ann_E(I). The form identifies J with DQ as a Q-bimodule: to j assign the functional q(e)↦τ(je). The map

    γ:DQ≅J → Q,      j↦q(j)

is a Q-bimodule homomorphism satisfying γ(a)b=aγ(b) for a,b∈J; both sides are their product in E. Throughout use right modules and cohomological degrees. For each bounded complex X of finite Q-modules choose a bounded-above resolution P_X by finite Q-projectives. Let O(X,Y)=Hom_Q(P_X,P_Y), the ordinary dg category of these resolutions. Define its dg bimodule

    F(X,Y) = P_Y ⊗_Q Hom_Q(P_X,DQ),

with the ordinary tensor product of complexes totalized by direct sums. The following explicit dg category models all stable maps on the inflated complexes in D_sg(E), and its perfect closure is their stable thick subcategory. Its complexes are

    T_γ(X,Y) = O(X,Y) ⊕ F(X,Y)[1].

The differential is the mapping-cone differential of

    e_γ:F(X,Y)→O(X,Y),
    e_γ(y⊗a)(x)=y γ(a(x)),

with the usual graded tensor-Hom signs. Products of ordinary maps are their ordinary compositions, their actions on F come from post- and precomposition, and the product of two shifted F terms is zero. The Peiffer identity above gives the Leibniz rule on such a pair: e_γ(f)g=f e_γ(g), as unshifted tensors with the Koszul signs. In particular all higher products and all mapping cones on this whole subcategory are determined by the small pair (Q,γ), including on objects of infinite projective dimension over Q. A compatible isomorphism of two such pairs gives an enhanced equivalence respecting every inflated object and ordinary morphism. The formula covers a finite list, all finite modules, or all bounded finite complexes.

## Computing the quotient before removing the regular module

Adjoin the E-regular module as one more object to the actual complexes P_X inflated to E, and take ordinary Hom complexes between these complexes. Call this dg category C_E. Its functor to the bounded derived dg category of E is quasi-fully faithful. For two P's it is the canonical comparison induced by restriction from Q: their Hom complex computes derived Q-maps since the source is bounded above projective over Q, and full faithfulness of restriction follows from Q⊗ᴸ_E Q≃Q. For maps out of E it follows from projectivity of E, and into E from injectivity. These statements hold for all shifts and the Hom complexes compare naturally through the dg localization. The bounded-above finite resolutions used here represent objects with bounded finite cohomology and hence in Dᵇ(E). In the Drinfeld quotient by E the resulting Hom complexes on these objects compute the full stable Hom complexes. Indeed they are full subcomplexes of the corresponding quotient of the derived enhancement (only E may occur in the added words), and killing E kills exactly its triangulated and idempotent closure of perfect complexes on passage to the pretriangulated quotient. The contraction and two-sided-bar formula are Drinfeld, *DG quotients of DG categories*, arXiv:math/0210114v7, local source arxiv-source.tex lines 380–435 and 1022–1064. [Drinfeld](https://arxiv.org/abs/math/0210114v7).

In C_E the mixed complexes are precisely

    C_E(E,P_Y)=P_Y,          C_E(P_X,E)=Hom_Q(P_X,J).

Replace E by a symbol U with endomorphism algebra Q, leaving all other Hom complexes unchanged. For a:P_X→U and y:U→P_Y prescribe ya(x)=y γ(a(x)) and, when the middle object matches, ay=γ(a(y))∈Q. The obvious compositions with O and Q give a dg category C_γ. One way to see associativity is to apply q to just the endomorphisms of E in C_E: its kernel I acts by zero on both mixed complexes, so this is a dg quotient by the ideal supported on that vertex alone. It is defined intrinsically by the displayed expressions.

The dg functor C_E/E→C_γ/U is a quasi-isomorphism on each morphism complex between P's. The length-zero pieces are identical. The added words, modulo the length-zero part, are the shifted two-sided tensor bars of P_Y and Hom_Q(P_X,J), over E on the first side and over Q on the second. The induced map between these bars computes the comparison −⊗ᴸ_E−→−⊗ᴸ_Q− on inflated complexes. This is a quasi-isomorphism even for unbounded complexes: by associativity it is obtained by inserting Q⊗ᴸ_E Q→Q between the two Q-complexes. Over a field the usual split bar replacements compute the unbounded derived tensor using direct sums. They admit exhaustive word-length filtrations with induced terms tensoring k-complexes, which are K-flat. Including the length-zero part now proves the assertion by the cone comparison.

Finally in C_γ/U retain ordinary maps, send a one-contraction word y h a to y⊗a with the suspension sign, and send every word of at least two contractions to zero. This is a dg functor to T_γ. The one-letter boundary is e_γ; the two-contraction boundary maps to the balancing relation over Q; all longer boundaries project to zero. The functor is multiplicative by the definition of the actions and the square-zero rule. On the added bars it is the augmentation onto the ordinary tensor over Q, a quasi-isomorphism because P_Y is bounded above Q-projective and hence K-flat. This proves the model.

## Vanishing trace and trace given by a central element

There is a natural bimodule quasi-isomorphism F(X,Y)→D O(Y,X) from evaluation on the diagonal (with supertrace signs). For bounded complexes of finite terms, the elementary pairing is (y⊗a)(b)=a(b(y))(1). To check the quasi-isomorphism for unbounded resolutions, use Hom_Q(P_X,DQ)=DP_X, replace P_X by its bounded finite module complex X using K-flatness of P_Y, and compare against Hom_Q(P_Y,X); termwise the latter has only finitely many nonzero factors in each degree. Comparing through D Hom_Q(P_Y,P_X) gives the same evaluation on cohomology, as all arrows are natural. The pairing intertwines both O-actions. If γ=0, e_γ is identically zero, so the dg category is the shifted trivial extension O⋉DO[1], also called the cyclic completion of O. This upgrades the old faithful bounded-derived inclusion with short exact mapping sequences to an enhanced description for all bounded complexes, without a section assumption on q. The literature construction of cyclic completion is in Segal, arXiv:math/0702539v3, source lines 1700–1738. [Segal](https://arxiv.org/abs/math/0702539v3).

If Q is itself symmetric with a chosen trace, write DQ≅Q. Then γ is multiplication by a central element c. The bimodule F identifies with the ordinary finite-support diagonals inside O: in each degree only finitely many matrix entries are nonzero. Indeed each Q-projective term gives the usual rank-one tensor/Hom isomorphism for its pair of entries. Under this identification e_γ is the inclusion multiplied by c. This gives a direct finite-rule model for the Jordan family from the relative connected sum. There Q=k[t]/t^n, the small symmetric companion B=k[t]/t^(n+2) with its top-coefficient trace, and J=(t²) in B. The identification Q→J takes 1 to t² since the top-degree trace of that product agrees with the top-degree trace of Q. Thus c=t². For the scalar S use the resolution with successive differentials t and t^(n−1). In cochain degree j its O part is the product of all diagonals of matrices with entries in Q, its shifted F part the direct sum of the degree-(j+1) diagonals. In addition to the differentials from the alternating resolution the only other differential is the inclusion of a finite diagonal multiplied by t². Composition, the bimodule actions, and this one differential specify the full dg algebra in every characteristic. For the uniserial Y_l=Q/(t^l) one uses t^l and t^(n−l) in place of the two simple differentials; l=n is itself projective over Q and uses a single term. This gives the mixed dg maps for every pair and every direct sum.

## Killing the regular quotient

Let C=thick_{Dᵇ(E)}(E,q_*Dᵇ(Q)). Derived extension L=−⊗ᴸ_E Q has bounded values on C, and q_*:Dᵇ(Q)→C is a fully faithful right adjoint there. The cone of its unit c→q_*Lc belongs to thick(I) for every c∈C: on E it is I[1], on each q_*X it is zero, and the cone-of-unit functor is exact in the enhancement. Hence quotienting C by both E and q_*Q gives D_sg(Q), up to idempotent completion. The functors L and q_* descend to mutually inverse functors after this quotient, by the unit and counit. In particular if C_s is the thick stable category generated by the inflates then C_s/thick(q_*Q)≃D_sg(Q), up to idempotents, for every γ. The kernel generator has stable dg endomorphism [DQ→Q] by taking P_Q=Q.

For Q=k[t]/t^n, the period y∈Ext²_Q(S,S) is represented by 0→S→Q→Q→S→0 with middle arrow multiplication by t. Its cone in C_s is, up to shift, the cone of t:Q→Q. The latter generates thick(Q): it contains cone(t^n) by iterated octahedra and this is Q⊕Q[1]. Thus the preceding Verdier quotient is precisely the universal exact localization making y invertible. For the all-field connected sum its kernel is equivalent to perfect modules over k[δ]/δ²⊗Λ(u) with |u|=−1, by the fixed-kernel multiplier calculation, and the target is the stable category of the elementary truncated polynomial ring. This uses the exact sequence itself and works at n≥3 even though a mixed stable dg model need not be formal.

# Boundary ranks in quadratic highest-weight modules

Date: 2026-12-08T02:27:53+09:00
Agent: OpenAI Codex, graded highest-weight discovery assignment.
Status: proved/agent, without independent or owner review.

Let U=T(V)/(P), where v=dim V≥3 and P is a nondegenerate quadratic tensor. Give V weight one. Take H=T(C)/(Q) with h=dim C, give its generators weight s≥1, and assume its augmentation has the usual length-two quadratic resolution on both sides. This includes nondegenerate Q as well as singular matrices with a nonoverlapping quadratic leading word. The same resolution for U, its Gorenstein property, and the fact that U is a domain are the global-dimension-two results of James Zhang. The Hilbert series of U is 1/(1−vt+t²). The local calculations below use left modules and keep ordinary resolution degree distinct from internal weight. [Zhang, Theorem 0.1 and Proposition 1.3](https://doi.org/10.1090/S0002-9939-98-04480-3)

Let τ be an invertible, bidegree-preserving crossing of C and V. Moving one alphabet past the other gives an algebra R with underlying space U⊗H in that order and H⊗U in the other order. Concretely, start with an invertible local map C⊗V→V⊗C and move a letter across a word in succession. The conditions needed to descend to both algebras are that the crossing of C⊗P takes this space isomorphically onto P⊗C, and that the crossing of Q⊗V takes it isomorphically onto V⊗Q. On the free words the cross relations are confluent, because two crossing sites in the same ordering cannot overlap. Crossing the two relation spaces gives the stated two normal orders after quotienting. In particular R is free on each indicated side over each factor.

## A perfect infinite-dimensional module with bounded regular comparison

Choose a basis b_j of C, write Q=Σ M_ij b_i⊗b_j, and choose elements θ_j in U_s. Define η_j uniquely by

    Σ M_ij τ(b_i⊗θ_j) = Σ η_j⊗b_j.

Assume Σ η_j θ_j=0 in U. There is then a left R-module J on U, with its usual left U-action and b_j·1=θ_j. To act by a generator on w, move it through w by τ and replace the final b_j by θ_j. The displayed condition makes Q kill 1, and the crossing Q⊗U→U⊗Q then makes Q kill every w. The construction respects the vertical algebra by the other crossing condition.

J has a finite free resolution with terms R, R(−s)^h, R(−2s), using the displayed generators in the following two differentials:

    d₁(e_j)=b_j−θ_j,
    d₂(1)=Σ_j (Σ_i M_ij b_i + η_j)e_j.

The composite is Q−Σ M_ij b_iθ_j+Σ η_jb_j−Σ η_jθ_j=0. Filter the terms by the number of horizontal letters, adjusting the filtration of their generators by their resolution index. The associated graded resolution is induced from the quadratic H-resolution of its augmentation by R, which is free as a right H-module. Each total internal weight has a finite filtration. This proves exactness, including at J. In particular J is perfect, and its underlying space U has infinite total dimension.

Both augmentations of R have finite projective resolutions. Indeed the quotient H=R⊗_U k has the resolution induced from the augmentation of U. Then use its horizontal augmentation resolution in the new category. The same argument works on the right by invertibility. On the left it gives RHom_R(H,J)=RHom_U(k,U), a shifted, one-dimensional k-space. Its H-action on cohomology is the augmentation by the grading. The change-of-rings adjunction RHom_R(k,J)=RHom_H(k,RHom_R(H,J)) gives finite total dimension. This is the bounded regular comparison needed for the connective Koszul-dual construction. A bounded self comparison would settle the corresponding eventual vanishing question in this model. Ordinary ARC would additionally require control of the positive singular self-maps after passage to the finite algebra. [The fixed-field distinction between eventual and ordinary vanishing](2026-12-06-181747-ext-finite-frobenius-modules-and-finite-regular-tests-over-a-fixed-field.md)

In horizontal degree two the self-cochain differential consists of all sums

    Σ_j (Σ_i M_ij b_i·w_j +η_j w_j).

The degree-zero kernel consists of w satisfying b_j·w=θ_j w for all j. Both conditions thus use the same action on J while the two lists θ and η have different definitions.

## A sharp rank threshold in exponential growth

Put a_n=dim U_n, so a_0=1, a_1=v and a_n=v a_(n−1)−a_(n−2). Write λ=(v+√(v²−4))/2. Vanishing of all sufficiently high internal weights of the total self comparison forces

    h=λ^s+λ^(−s).

Indeed the alternating dimension of the complex at output weight n is a_n−h a_(n−s)+a_(n−2s). The dominant term forces the equality, which then gives exact cancellation in every n≥2s. The required h is an integer by the two-root recurrence.

Let L⊂C be the span of the first factors of Q. The crossing restricts to an isomorphism L⊗U→U⊗L. To see this, write Q=Σ l_i⊗r_i in minimal rank, so both lists are independent. In the equality from moving Q across V the output has its last factor in span(r_i). Invert the first two-position crossing at the output. The last-factor condition still holds, so independence of l_i shows τ(span(r_i)⊗V)⊂V⊗span(r_i). Equality follows by dimension. Use the inverse crossing on V⊗Q and the same argument at the other end to obtain τ⁻¹(V⊗L)⊂L⊗V, also an equality. Iteration gives the statement for arbitrary U-words.

In particular all η_j together span a space E⊂U_s of dimension at most rank Q, and the only possible final values of an acting horizontal letter in d₂* belong to F=θ(L)⊂U_s, also of dimension at most rank Q. The output of the differential in weight n lies in E U_(n−s)+U_(n−s) F.

For *any* E,F⊂U_s with e=dim E<λ^s and f=dim F<λ^s, the quotient by this latter space has exponentially growing dimension. Form the graded right module C′=U/(E U) and set c_n=dim C′_n. In degree s it has dimension a_s−e, while c_(s−1)=a_(s−1). Its first Tor with the augmentation has minimal generators of relations only in degree s. The length-two Koszul resolution of the left augmentation therefore gives

    c_(n+1) ≥ v c_n−c_(n−1)    for n≥s.

The possible additional term is the nonnegative dimension of Tor₂ in that weight. The identity a_s−λ⁻¹a_(s−1)=λ^s shows c_s/c_(s−1)>λ⁻¹. The successive ratios dominate the iterates of r↦v−1/r on that initial ratio; these positive iterates converge to λ, or stay equal to λ. This gives liminf c_n/c_(n−1)≥λ and exponential growth. The degree-n quotient by the two end spaces has dimension at least c_n−f c_(n−s). Since f<λ^s, this difference grows at least exponentially as well.

In the balanced case h−1<λ^s<h. Thus bounded self comparison requires Q nondegenerate and at least one of E and F of *full rank h*. Even highly redundant words in the interior cannot compensate for deficiencies at both ends. This argument applies to weighted or unweighted linear combinations, with no monomial or finite-field assumption.

## Crossings by a finite group of state changes

Suppose that the two relations are alternating and that the vertical letters x_i,y_i have relation Σ[x_i,y_i]. Consider b u=u g_u(b) for every vertical word u. Here g_(uv)=g_v g_u, the g are symplectic for M, and the x_i,y_i have inverse group degrees, so the vertical relation is homogeneous of group degree one. The g lie in a finite group, as happens over a finite field. Expand the boundary coefficients in group-homogeneous words as θ_b=Σ_u L_u(b)u where L_u are rows. For a vertical word w and row f on horizontal generators, the output of the last differential on w⊗f is

    Σ_u (L_u g_w M fᵀ) w u − (L_u g_u⁻¹ M fᵀ) u w.

The minus sign uses Mᵀ=−M. This follows directly from the formulas for the crossing and η and g_u M g_uᵀ=M. Any cyclic linear functional on U supported in group degree one annihilates the output, since g_w=g_u⁻¹ whenever either product has group degree one. Such functionals exist in unbounded weights. Map x₁ to t and every other generator to zero in k[t] and take its degree-n coefficient, for n a positive multiple of ord(g_(x₁)). It has the required group degree and is nonzero on x₁ⁿ. Hence the last self-Ext is infinite for every integrable boundary in this model.

## The Temperley–Lieb crossing

For an explicit crossing which changes both tapes, use the relations Σ x_i²=Σ b_i²=0, with v=h≥3, s=1. Choose a nonzero scalar a with 1+va+a²=0. On two copies of V the crossing is I+aD, with D(e_i⊗e_j)=δ_ij Σ e_k⊗e_k. On the relation tensor Ω=Σ e_k⊗e_k it acts by 1+va=−a² and it is the identity modulo the line kΩ, hence it is invertible. Moving Ω across a letter takes Ω⊗x to a x⊗Ω: apply two successive crossings, collecting an Ω⊗x coefficient of 1+va+a² and an x⊗Ω coefficient of a. The opposite movement is identical. The two normal orders follow. The relations read b_i x_j=x_i b_j+aδ_ij Z, where Z=Σ x_i b_i. Direct multiplication gives

    Z x_j=a x_j Z,           b_j Z=a Z b_j.

Thus Z^ord(a) is central over a finite field. Write θ_i=S(x_i). Acting on the vacuum gives z=Z·1=Σ x_i S(x_i). If S is nonscalar, z is a nonzero element of U₂ since U has only the relation Ω. By normality, Z^n·1 is a nonzero scalar times z^n, and all z^n are nonzero in the domain U. The central powers therefore give endomorphisms of J in arbitrarily large weights. For scalar S=cI the action of b_i on w is c x_i w, because the correction terms in the crossings have a factor Ω after multiplying the tensor letters. Equivalently, test this action directly on the cross relations and Σ b_i²=0. Every right multiplication on U then commutes with the entire action. This handles c=0 as well.

The full-rank problem for reversible crossings acting on both alphabets without this normal element remains open. No finite ordinary ARC witness has been obtained from these presentations.

## A full-rank crossing that changes both letters

For s=1 the rank condition in fact forces *both* boundary lists to have full rank. Indeed h=v. If η is independent, the tensor Ση_j⊗θ_j has Schmidt rank equal to dim span θ_j. The integrability equation says it is proportional to the nondegenerate P. If the scalar vanishes, independence makes all θ_j zero and hence all η_j zero, absurd. Thus θ also has full rank. Interchange the two lists for the opposite implication, noting that Q nondegenerate and the crossing invertible make Ση_j⊗b_j nonzero when θ is independent.

Here is a full-rank example to which neither the state-only formula nor the Temperley–Lieb normal element calculation is applied. The coefficient field is F₃. In both alphabets take a positive and a negative letter for each of the five labels in F₅. Denote inversion of the sign by a bar. Use the relation Ω=Σ_a(a ā+ā a), with a ranging over the positive letters. On a positive horizontal state b and a positive vertical letter a set

    τ(b,a)=(2b−a, 3b−2a)       in positive F₅ labels.

The determinant is −1. For fixed b the first output is a permutation of all labels, and for fixed a the second output is a permutation. Thus the equation τ(b,a)=(u,c) uniquely extends to each sign combination by the rules

    τ(c,ā)=(ū,b),    τ(b̄,u)=(a,c̄),    τ(c̄,ū)=(ā,b̄).

Crossing a letter past an inverse pair returns the letter and produces another inverse pair. The permutations for the other letter show that the sum of inverse pairs Ω is preserved in crossing either direction. Since τ(a,a)=(a,a) on positive letters, τ(a,ā)=(ā,a) and τ(ā,a)=(a,ā). Consequently τ(Ω)=Ω upon identifying the two alphabets. The identity boundary θ_j=x_j is integrable, and both lists have full rank.

Let F_n=τ_(n−1,n)⋯τ_(1,2) on words of length n after identifying the alphabets. In the last cochain differential above the two terms, after the invertible index change M, are multiplication of (F_n+I) applied to a word. Killing all negative letters gives a quotient of the degree-n target of that differential. Words with a negative letter still have one after crossing, and Ω dies under this projection. Thus the top self-Ext surjects onto the cokernel of F_n+I acting on the free F₃-space on positive words. On their labels this permutation is the action of an F₅-linear automorphism of F₅ⁿ. Its determinant is (−1)^(n−1), since each adjacent crossing has determinant −1. For n even it therefore has even order, hence an even-length orbit of words. Alternating signs on that orbit define a nonzero functional annihilating F_n+I over F₃. The top self comparison is nonzero at every even output weight n≥2.

More generally the last argument works for any complete signed extension of a linear idempotent crossing on positive labels with determinant of even order, assuming the same symmetric quadratic inverse-pair relation and identity boundary. The two finite fields used above have different roles: the ordinary algebra chart is defined over F₃, while F₅ is a finite set of colors with a linear permutation.

# A conic, a finite presentation of divided powers as a corner, and the missing smoothness

Date: 2026-12-16T13:20:34+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Three calculations in ARC use closely related algebras. The [path differential and the axes](2026-12-16-131903-the-integral-axes-and-the-cubic-path-fibration-have-a-common-q-de-rham-model.md) use the coefficients [n]_q. [Ordered multiplication in the plane](2026-12-16-114512-the-noncommutative-plane-and-the-quantum-factorials-of-the-arc-extension.md) uses their factorials. The [transgression of a central odd sphere](2026-12-16-125624-central-odd-sphere-transgression-forces-divided-powers-and-negative-hochschild-classes.md) forces the divided powers in the order filtration. We give a finite presentation with one idempotent whose corner is precisely the divided powers, including the quantum deformation for an invertible parameter. Its extra vertex is the homogeneous coordinate ring of a conic at q=1.

This isolates a finiteness issue. There is no need for infinitely many generators or relations in an **ambient algebra** encoding these binomial products. But the ambient algebra constructed here cannot have a perfect diagonal at a vanishing quantum integer. In particular the presentation alone does not realize the divided powers as the self-Ext of a finite module over a finite-dimensional algebra.

## 1. The coefficients in the three calculations

For any commutative R and q∈R, let Γ_q have basis γ₀=1,γ₁,… in weights 0,1,… and product

    γ_i γ_j = G(i,j) γ_{i+j},              G(i,j) = {i+j choose i}_q.

The coefficients are the Gaussian binomial polynomials. All identities of factorial quotients below can be verified over the field of rational functions, then used over every base since the polynomials have integral coefficients by Pascal recurrence. This also proves associativity. The lowering δγ_n=γ_{n−1} for n>0, δ1=0 satisfies

    δ(ab)=δ(a)b+q^i aδ(b)                          (a of weight i).

This is one Pascal identity. In particular the polynomial assignment t↦γ₁, tⁿ↦[n]_q! γₙ intertwines the Jackson derivative with δ. It is an isomorphism exactly when every [n]_q is a unit. At q=0 the divided powers are ordinary powers. At q=1 they are the divided powers in the central calculation.

There is a compatible description of the Milnor plane U with basis (y−x)ʲ y^i and relation x(y−x)=q(y−x)x−(y−x)². As a bimodule over the left x and right y polynomial algebras it is Γ_q⊗R[y], via (y−x)ʲ y^i ↔ γ_j y^i. Right y acts as written, and left x acts by

    x(γ_j y^i)=qʲ γ_j y^(i+1) − γ₁ γ_j y^i.

This follows by applying the relation repeatedly. In each weight the ordered map x^i y^(n−i)↦x^i·1·y^(n−i) is the Gaussian triangular change of basis followed by the power-to-divided-power diagonal. This gives the factorials of [the integral interpolation formula](2026-12-16-114512-the-noncommutative-plane-and-the-quantum-factorials-of-the-arc-extension.md#3-integral-diagonalization).

Over a field where m is the first zero of [m]_q we get an actual polynomial bimodule decomposition

    U = ⊕_{r≥0} (k[x,y]/(xᵐ−yᵐ)) γ_{rm}.                               (1)

Indeed each block j=rm,…,rm+m−1 is preserved, since multiplication by γ₁ stops at the right end. Starting at γ_{rm} and applying x−qʲ y gives the next basis element up to a unit throughout the block. The product of these m operators is xᵐ−yᵐ, both at a primitive root and at q=1 with m the characteristic. The m basis elements are free over k[y]. Ordered multiplication lands precisely on the first block. Thus the new generators of this bimodule occur at the same multiples of m as the surviving monomials of the path calculation.

## 2. The conic

For the finite presentation now assume q is a unit. Let W be the graded algebra on l,d,S of weight one, with

    S l=q⁻¹ l S,          S d=q d S,        l d=q S²,        d l=q⁻¹ S².

Write X=S+l and Y=S+d. At q=1 the equation is X Y=(X+Y)S in the commutative polynomial ring. For all q use the automorphism σ(z)=q⁻¹z of R[z,z⁻¹]. The algebra W has a faithful realization as a subalgebra of the skew polynomial ring with variable σ, using the same letter for the formal symbol,

    S=σ,           l=zσ,             d=z⁻¹σ.
    W_n = ⊕_{−n≤i≤n} R zⁱ σⁿ.

Indeed the relations move S to one end and remove neighbouring l,d in either order, and the resulting powers give unit multiples of exactly this basis. Let CT on W_n denote the coefficient of z⁰. Then

    CT(X^i Y^j) = G(i,j).                                                 (2)

In the coefficient of σ^(i+j) the Laurent polynomial is

    ∏_{h=0}^{i−1}(1+q^(−h) z)   ∏_{h=i}^{i+j−1}(1+q^h z⁻¹)
       = zⁱ q^(−i(i−1)/2) ∏_{h=0}^{i+j−1}(1+q^h z⁻¹).

Taking the indicated coefficient gives (2), by multiplying the last factors successively and using the Gaussian recurrence.

Two direct sums of R-modules suffice for what follows. For n≥1 they are

    W_n = X W_{n−1} ⊕ R Sⁿ ⊕ R Yⁿ,
    W_n = S W_{n−1} ⊕ R Xⁿ ⊕ R Yⁿ.                                      (3)

For the first, remove the lowest coefficient using Yⁿ, then the value at −1 using Sⁿ. The remainder has powers −n+1 through n and is divisible by 1+z. Undo σ on the quotient to see X W_{n−1}. The second follows by the two extreme coefficients. All leading coefficients used here are units.

## 3. Two vertices and an idempotent

Use vertices P,Q. Arrows act from right to left. At P take an idempotent e in weight zero and a loop T of weight one. At Q put the algebra W above. Use weight-zero arrows

    A,A_S,A_X:P → Q,              L,L′:Q → P.

The remaining relations are the following, with 1 the identity at P,

    A e=A_S e=A_X e,                 e L=e L′,
    L A=e,        L A_S=L A_X=1,     L′ A=L′ A_S=L′ A_X=1,
    A T=Y A,      A_S T=S A_S,       A_X T=X A_X,
    T L=L X,      T L′=L′ S.                                             (4)

Call this finitely presented algebra B. We claim

    e B e ≅ Γ_q,                     e Tⁿ e ↔ γ_n.                      (5)

Moreover B e is a free right Γ_q-module, with the following bases at P,Q respectively,

    Tⁿ e,                  w A e     (w running through the basis of W).

Thus the positive weight components of this right ideal are finite over R. Even the whole B is finite over R in each weight. Weight-zero paths reduce by (4) to a finite span and only finitely many positive letters occur at fixed weight.

Here is a proof. Put a=Ae. For w∈W_n the expression L′ w a is exactly CT(w) Tⁿe. Induct using the **second** division in (3). Left multiplication by S carries out one T, and Xⁿ and Yⁿ both give Tⁿe by (4). The constant terms have those values too. Hence

    e T^i e T^j e = e T^i L A T^j e
                  = e L X^i Y^j a
                  = G(i,j) e T^(i+j) e.                                (6)

Using the **first** division in (3), L w a is in the right span of the Tⁿe over these proposed corner elements. The Sⁿ term gives Tⁿe and the Yⁿ term gives e Tⁿe. The other term multiplies on the left by T. This proves spanning of the two proposed bases by induction on a path starting at e, since A,A_S,A_X take Tⁿ e to Yⁿ a,Sⁿ a,Xⁿ a respectively.

For independence construct a representation on right Γ_q-modules

    P=⊕_{n≥0} |n〉 Γ_q,                 Q=W⊗Γ_q.

Use T|n〉=|n+1〉 and e|n〉=|0〉γ_n, with the three A maps as in the preceding paragraph applied to |n〉. Use left multiplication on Q for W. Define L′w=CT(w)|n〉 and define L recursively by the first division in (3),

    L1=|0〉,    L Sⁿ=|n〉,     L Yⁿ=|0〉γ_n,      L X w=T L w.

For w∈W_n we have

    e T^i L w = |0〉 CT(X^i w) γ_{n+i}.

This follows by the first division, using (2) on Yⁿ and the value 1 on X^i Sⁿ. At i=0 it gives eL=eL′, and the other relations follow directly. Evaluating at |0〉 thus sends the proposed bases with their coefficients to the stipulated free modules with exactly those coefficients. This proves (5) and the freeness, including after arbitrary specialization with q invertible.

## 4. Why this presentation stops short of an ordinary Ext realization

Let k be a field at which some [m]_q vanishes, with m the first such index. The algebra Γ_q is free over k[γ₁]/(γ₁ᵐ) on the γ_{rm}, since γ₁ advances by the successive nonzero quantum integers between consecutive zeroes. In particular k has infinite projective dimension over Γ_q. A finite projective resolution would restrict to one over the truncated polynomial algebra, contradicted by the resolution alternating γ₁ and γ₁^(m−1).

There is a right B-module of dimension one at each vertex where all weight-zero generators act as identities and the positive generators act by zero. It restricts at e to k. If B had a perfect diagonal, every finite-dimensional module would be perfect by tensoring this diagonal resolution. Restrict such a finite resolution at e. Every projective becomes projective over the corner by the freeness of B e, giving the contradiction above. This works as an argument about graded modules as well, or with all weights doubled as cohomological degrees and zero differential. For the dg convention we give the stronger argument needed because the restriction can be free on infinitely many shifts.

Call a map a ghost if it is zero on cohomology. Out of any sum of shifted free dg modules a ghost is zero. By induction on triangles, out of an object built from such sums in a bounded number of cone steps, any sufficiently long composite of ghosts is zero. Indeed for a triangle U→V→W, take a number of ghosts killing all maps from U by composition. The resulting map out of V factors through W, and the next bound for W suffices. The property passes to summands.

Over J=k[γ₁]/(γ₁ᵐ), use the graded free covers of k and its syzygies, treating each syzygy as a dg module with zero differential. Each connecting map from one syzygy to the suspension of the next is a ghost, by surjectivity of the cover on cohomology. Their composites starting at k are nonzero at every finite length. Indeed apply derived tensor with k. Each connecting map then induces an isomorphism on cohomology in sufficiently high degrees because each intervening free cover has just one generator. The initial derived tensor has nonzero cohomology in unbounded degrees. The alternating resolution totalizes to a semifree resolution with one cell at every step, increasing in degree by the degree of the multiplying power minus one, at least one. Its differential becomes zero after tensor with k. Equivalently, combine the short exact syzygy triangles, whose remaining shifted syzygies tend to arbitrarily high degrees. This proves the assertion about composites and rules out any finite cone bound for k.

More generally in any smooth dg ambient algebra with this corner and this augmentation module, the restriction of the regular module to the corner cannot be built in finitely many cones out of arbitrary sums of shifted copies of Γ_q and their summands. The argument is the same, using the ghosts after restriction to k[γ₁]/(γ₁ᵐ). Thus an auxiliary vertex with a genuinely nonfree restriction is necessary in that method. The conic realizes the correct multiplication with finite relations but has precisely the freeness that prevents the smooth ambient argument.

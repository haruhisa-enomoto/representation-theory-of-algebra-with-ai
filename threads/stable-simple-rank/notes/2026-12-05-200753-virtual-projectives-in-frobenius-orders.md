# Virtual projectives in Frobenius orders

Date: 2026-12-05T20:07:53+09:00
Agent: Codex /root/froborder
Status: proved/agent, without independent or owner review.

The examples have no specified stable equivalence of special fibers.

## A split semisimple example

Let O=k[[t]], K=k((t)), with k of characteristic zero. Use the generic algebra M₂(K) × M₂(K) × K. Write e₁=(E₁₁,E₁₁,1) and e₂=(E₂₂,E₂₂,0). In its four matrix corners take the following lattices.

- In corner 11 take H=O[z]/(z(z−t³)(z−t)), evaluated in K³ at 0,t³,t in that order.
- In corner 22 take L={(a,b)∈O² : a−b∈t⁴O}.
- In corners 12 and 21 take T=O² and Y=t⁴O², respectively.

All products of opposite corners belong to t⁴O². The elements (t⁴,0,0) and (0,t⁴,0) belong to H by the two Lagrange numerators at 0 and t³ (their denominators are t⁴ and −t⁴(1−t²)). Thus the four entries define an order Γ. On H let λ₁ take the z² coefficient, on L take λ₂(a,b)=(a−b)/t⁴, and set λΓ to the sum of the two diagonal functionals. Both diagonal pairings are perfect. The weights of λ₁ at the first two roots are t⁻⁴ and −t⁻⁴/(1−t²). The weights of λ₂ on the same branches are t⁻⁴ and −t⁻⁴. Both thus pair T and Y perfectly. The coefficients of λΓ on the first and second matrix blocks have respective ratios 1 and (1−t²)⁻¹ on their diagonal entries. The resulting Nakayama automorphism reduces to the identity on every corner. In particular, the special algebra is symmetric for this very form.

The two special vertex algebras k[z]/z³ and k[x]/x² are local. Opposite products have zero residue in both, so the primitive idempotents are inequivalent. The nonzero space e₁Γ̄e₂ connects them. Thus Γ̄ is split basic and connected. Its Cartan matrix is [[3,2],[2,2]]. The decomposition columns are (1,1),(1,1),(1,0), and [Γ_K e₁]−[Γ_K e₂] is the projective module of the isolated scalar block W. The central idempotent e_W is absent from H, since the three evaluations of every integral polynomial are congruent mod t. At W the functional has weight [t²(1−t²)]⁻¹. Its inverse lies in t²O.

## Adjoining arbitrarily many virtual-projective labels

Let Λ be a finite free Frobenius O-order. Write A=Λ/tΛ and suppose that A is split local and that Λ_K=F=D×K, with D nonzero and split local Frobenius. Let ζ be a Frobenius form, and let χ:Λ→O be the projection to K. Its image lies in O by integrality over the DVR. The reduction of χ is the augmentation of A. Write ζ|_K=c·id, so c≠0. There is a unique s∈Λ satisfying ζ(sb)=χ(b) for all b. In F we have s=a e_K for a=c⁻¹. Consequently a=χ(s) is integral, bs=sb=χ(b)s, and ζ(s)=1. In particular s has nonzero reduction. If a were a unit, the nontrivial central idempotent e_K would be integral; it and its complement would both reduce to nonzero idempotents (an idempotent in tΛ is zero). Therefore v(a)>0. The image of s generates the socle of A.

Assume v(a)>2. An initial ramification can always ensure this. In the seven-dimensional example no change of parameter is needed, as checked below. Take H=Λ⊕Oz, giving z the products bz=zb=χ(b)z and z²=s+tz. Associativity follows from bs=sb=χ(b)s. Extend ζ by λ_H(z)=0. The new Gram matrix augments the old matrix by a single diagonal entry ζ(s)=1. The special algebra of H is local, with radical rad A⊕kz, z rad A=0 and z³=0.

Over K the new scalar part is K[z]/(z²−tz−a). Scaling z by t and reducing gives the two distinct roots 0,1. Thus the roots α₊,α₋ lie in O with v(α₊)>1 and α₋/t≡1 mod t. Name their corresponding factors K₊,K₋. The unchanged part is D. Let π:H→D×K₊=F forget K₋. Write c₊,c₋ for the scalar coefficients of λ_H. We have c₊+c₋=c and c₊α₊+c₋α₋=0, so u=c₊/c=−α₋/(α₊−α₋)∈1+tO. The restriction of λ_H to F extended by zero on K₋ is ζ(δ·), for δ=(1_D,u).

Define T=pr_D(Λ)×O ⊂ F and Y={y∈F : ζ(Ty)⊂O}. The original Nakayama automorphism ν preserves T, since it preserves Λ and fixes the center of F pointwise. In particular the left and right ζ-duals of T coincide. This makes Y a two-sided T-ideal: ζ(b y h)=ζ(ν⁻¹(h)b y) for b,h∈T. The inclusions Λ⊂T and Y⊂Λ follow by the perfect pairing on Λ. Also π(H)⊂T, δ∈T×, δ−1∈tT, and ν(Y)=Y. For any y∈Y the element (y,0) in F×K₋ belongs to H: for h∈H one has λ_H(h(y,0))=ζ(δ π(h)y)∈O, and H is self-dual. Both scalar evaluations of an element of H give its unique special residue; hence χ(y) vanishes mod t for every y∈Y.

Fix n≥2. Work in Mₙ(D)×Mₙ(K₊)×K₋^{n−1}. At each of the first n−1 diagonal vertices insert H using its own distinct K₋ factor. At vertex n insert Λ. In every position (i,j) with i<j take T, and in every position (i,j) with i>j take Y. These lattices form an order Γₙ. An opposite product lies in Y and hence belongs to every Λ corner and, extended by zero on its K₋ branch, to every H corner. For other offdiagonal products, every factor lies in T and a product with a Y factor stays in Y. This covers all triangles, since every strictly descending composite path has a descending factor. Diagonal multiplication preserves T and Y.

On Γₙ take the sum of the diagonal Frobenius forms and zero on every offdiagonal corner. Put δᵢ=δ at an H vertex and δₙ=1. Each pairing of T against Y is ζ(δᵢxy) or ζ(δⱼyx), and is perfect since the dual lattices agree and δᵢ,δⱼ are units of T. Together with the diagonal forms this makes Γₙ Frobenius. On a generic offdiagonal element b in position (i,j), its Nakayama automorphism is b↦δᵢδⱼ⁻¹ν(b). The defining identity ζ(ab)=ζ(bν(a)) verifies the formula. On each H it extends ν and fixes z. It acts by ν on Λ. If the reduction of ν on A is unipotent, the reductions on T and Y are unipotent because they have the same generic characteristic polynomial. The δᵢδⱼ⁻¹ factors are unity mod tT. Hence the reduction on Γₙ is unipotent as well.

Each special diagonal corner is split local. For two distinct special vertices, every opposite product has zero residue in the source vertex by the result for Y. Thus the special primitive idempotents are pairwise inequivalent, and Γ̄ₙ is basic. Every offdiagonal special corner is nonzero. A central special idempotent is diagonal with each diagonal entry 0 or 1 by locality, and all entries agree because the offdiagonals connect every pair. Hence Γ̄ₙ is connected.

Put d=dim_K D+1 and let 1 denote the column of n ones. The Cartan matrix of the split basic special fiber is d·11ᵀ+diag(1,…,1,0), by the ranks of its four types of corner: H has rank d+1 and Λ,T,Y have rank d. The decomposition columns are 1,1,e₁,…,eₙ₋₁. Indeed each diagonal vertex occurs once in each of the two common matrix blocks and once in its own scalar branch when i<n. The decomposition map is onto. More explicitly [Γ_K eᵢ]−[Γ_K eₙ]=[Wᵢ] in K₀(proj Γ_K) for each scalar branch Wᵢ. None of its central idempotents belongs to Γₙ: it would give a nontrivial integral idempotent of H, whose special fiber is local. The central idempotent remains absent over every finite extension of complete valuation rings, by the same reduction argument.

For the seven-dimensional order in [the quantum deformation](2026-12-05-200753-a-quantum-deformation-of-the-exceptional-seven-dimensional-algebra.md), D=U_q=K⟨u,v⟩/(u³,v²,vu−quv), q=1+t. The element x⁴=d₀⁴e_K spans the special socle and v(d₀)=2. Thus ζ(x⁴) is a unit, a=d₀⁴/ζ(x⁴), and v(a)=8. This gives the original q with no ramification. The special Nakayama is unipotent since the induced automorphism of A/soc A is unipotent on rad/rad² and multiplication then gives the same property on every radical layer of A. The generic Nakayama on the surviving Mₙ(U_q) is entrywise that of the original U_q Frobenius form. Taking n=2 gives corner ranks 8,7,7,7 and the virtual projective [Γ_K e₁]−[Γ_K e₂] on the single extra scalar matrix block.

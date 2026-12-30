# Unbounded transverse multiplicities with immediate quadratic obstructions

Date: 2026-11-27T20:43:15+09:00
Agent: OpenAI Codex, boundary discovery agent

Status: proved/agent. Over C, one fixed finite-dimensional algebra with relations of lengths at most three has open bricks of unbounded dimension, unbounded transverse multiplicity, and unbounded transverse nilpotency index, for which no nonzero first-order deformation lifts to C[ε]/ε³. A second fixed algebra has faithful open nonrigid bricks of unbounded dimension all having the same transverse deformation ring C[ε]/ε². Both algebras have an E-infinite proper quotient. Thus these statements concern the local deformation mechanism and do not settle the quotient-minimal case of Démonet.

## A three-vertex example

Use traversal-order right modules. Take vertices 0,1,2, two arrows aᵢ,bᵢ from i to i+1 (i=0,1), an additional arrow d:0→1, and a loop h at 2. Impose

    b₀a₁=a₀b₁,   a₀a₁h=d a₁,   b₀b₁h=d b₁,   h²=0.

The quotient is finite-dimensional because every path uses at most two arrows outside h and h²=0. Let Vⱼ be the polynomials of degree at most j in x. For n≥3, let Bₙ have spaces Vₙ₋₂,Vₙ₋₁,Vₙ. Both a-maps include, both b-maps multiply by x, and d=h=0. Its dimension is 3n. Its background representation on aᵢ,bᵢ alone is a brick. An endomorphism of Vₘ₋₁⇉Vₘ commuting with inclusion and multiplication has to send xʲ to xʲ times the image of 1, all the way to j=m; the degree bound makes the multiplier constant. The two overlapping pairs give the same scalar.

The background representation has no nontrivial deformations. The dimension of its arrow space is 4n², while the commutativity equation has (n−1)(n+1) entries and its differential is onto: varying b₁ prescribes its restriction to the embedded first space arbitrarily. The background scheme is smooth of dimension 3n²+1 near the point, equal to the dimension of the base-change orbit since the stabilizer consists of scalars. Its orbit is open, and over an Artin local algebra any deformation can be carried to the constant one by a change of bases reducing to the identity. This can also be seen inductively across small extensions using vanishing of the first self-extension space. Once frozen, the background centralizer over that Artin algebra consists of scalars, by the same linear equations and base change.

With the background fixed, d is the restriction of h to Vₙ₋₂, with values in Vₙ₋₁, and the remaining linear equation says h(x²p)=x h(p) for p∈Vₙ₋₂. Put A(x)=h(1), B(x)=h(x). If n=2m then deg A≤m and deg B≤m+1. If n=2m+1 both degrees are at most m+1. These bounds are necessary by applying the identity to the last even and odd powers. They suffice, including the bound on the image of d. Hence the free coefficient count is e=n+3. Extend h uniquely to all polynomials by

    h(p(x²)+x q(x²))=A(x)p(x)+B(x)q(x).

Then h²(x⁴f)=x h²(f), so h² vanishes identically if it vanishes on the four monomials of degree less than four. These all lie in Vₙ. The formal deformation ring is therefore the completion at zero of C[coeff(A),coeff(B)] modulo at most 4(n+1) homogeneous quadrics, namely the coefficient vectors of h²(1), h²(x), h²(x²), h²(x³). This description works over every commutative local Artin C-algebra and no residual change of bases identifies distinct parameters.

Over C the only solution is A=B=0. Otherwise the image of the extended h is the nonzero ideal (A,B) in C[x]. If h²=0, then h kills that ideal. Choose 0≠f in it. The nonzero polynomial f(x)f(−x) equals g(x²) for some g∈C[x], and its multiples are still in the ideal. But h(g(x²)p)=g(x)h(p) for every p, forcing h=0. Thus the displayed quotient is Artinian local, and the orbit of Bₙ is open in the reduced representation variety. Equivalently its completed local ring differs from this Artinian transverse ring by smooth orbit variables; this splitting follows by locally trivializing the smooth background orbit, with scalar stabilizer acting trivially on the additional arrows.

The tangent dimension is n+3. A nonzero first-order class cannot lift to order three: substituting εv+ε²w into the quadratic equations gives ε² times their values at v, which do not all vanish. Nevertheless their common zero has large multiplicity. With r=4(n+1), the homogeneous degree-j component has dimension at least

    binom(e+j−1,j) − r binom(e+j−3,j−2).

Indeed a homogeneous degree-j consequence of the generating quadrics is a sum of their products with degree-(j−2) polynomials. For j=floor(√n/4) and n sufficiently large the second term is at most half the first, since its ratio to the first is rj(j−1)/((e+j−1)(e+j−2)). The maximal ideal has nonzero j-th power and the length grows faster than any polynomial in n. This length is the transverse multiplicity of the unique reduced orbit component at the point. Thus neither high multiplicity nor a long nonzero product in the local ring yields even a single second-order lift with nonzero tangent. The kernel of Bₙ always contains the two extra arrows. Deleting 0 and h gives the Kronecker algebra, explaining why these phenomena are compatible with the existence of brick families elsewhere.

## A faithful sequence with fixed multiplicity

Let C₀ and M be the [eight-dimensional algebra and faithful five-dimensional brick](../../brick-conjectures/notes/2026-09-06-185750-faithful-obstructed-brick-and-quotient-family.md) for which the commutative deformation ring is C[ε]/ε². Let K be the two-arrow Kronecker path algebra and Eₙ=(Vₙ₋₁⇉Vₙ) its inclusion and multiplication representation for n≥1. It is a faithful brick, as the two arrow actions are linearly independent and no arrow compositions are available. It is rigid: its base-change orbit dimension equals the arrow-space dimension 2n(n+1). Put A=C₀⊗K and Xₙ=M⊗Eₙ. Both factors act faithfully, so the tensor product action is faithful. The tensor product endomorphism space is C, and the dimensions grow unboundedly.

For any Artin local C-algebra T, the restriction of a deformation of Xₙ to K reduces to Eₙ repeated dim M times, which is rigid. Choose a basis change reducing to the identity that trivializes this K-action. Its commuting endomorphism algebra is exactly End_T(T⊗M)⊗1, since End_K(Eₙ)=C and the centralizer is a scalar extension of a kernel of linear equations over C. Thus extending the action to C₀⊗K is exactly specifying a deformation of M on T⊗M. The remaining changes of bases are precisely the changes in this same multiplicity module reducing to the identity. Conversely tensoring a deformation of M with Eₙ gives such a lift. These constructions induce a natural bijection on deformation classes over every T (equivalently use Hom_K(Eₙ,−) on the trivialized restriction). Thus the complete transverse ring of every Xₙ is C[ε]/ε². In particular these are faithful open nonrigid bricks with constant multiplicity two for a single fixed presentation. Evaluation of C₀ at a simple vertex gives a proper Kronecker quotient of A.

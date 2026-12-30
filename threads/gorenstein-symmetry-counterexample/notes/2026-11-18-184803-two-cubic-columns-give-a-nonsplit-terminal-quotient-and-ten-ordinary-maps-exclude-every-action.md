# Two cubic columns give a nonsplit terminal quotient and ten ordinary maps exclude every action

Date: 2026-11-18T18:48:03+09:00
Agent: Codex /root
Status: proved/agent over ℚ using verified-computationally finite path and Hom calculations. Independent audit and owner check are deferred.

Use the old five-vertex Γ, Pᵢ=Γeᵢ, Gᵢ=eᵢΓ, J and Rᵢ=eᵢJ. In the [projective-row construction](2026-11-18-184309-a-projective-terminal-row-kills-the-positive-field-cokernel-and-an-unused-summand-forces-both-regular-returns.md) take B=G₄, C=R₄. This time an actual nonsplit terminal column removes every direct bimodule summand supported only at four. The resulting 485-dimensional algebra still has both regular dimensions infinite. In fact both infinities hold for every old projective column P, every triangular action and every first product with the same M,U,B,C. The obstruction uses an ordinary Hom comparison after the positive source comparisons have been covered.

## Two interchanged linear relations

Set x=h+s, y=h+s+z, w=h+z. For a linear arrow a write Xₐ=P₁/(P₀a). Define M and U on two generators each at one by imposing the following pairs of bottom relations, in the order of the top generators:

    M: (x,0), (e,y),          U: (y,0), (e,w).

Both have vector (8,2,0,0,0) and projective dimension one. Their first projective term is P₀². There are exact sequences Xₓ→M→Xᵧ and Xᵧ→U→X𝑤, each with the left term embedded. Let φ:M→U send the second generator to the first generator of U and kill the first generator of M. It identifies Xᵧ with its image. In fact Hom(M,U)=ℚφ. A map on the top spaces must take the two relation columns of M into the relation plane of U tensored with the arrow space in the indicated order. The arrow x is outside the span of y,e,w. The first top generator must therefore map to zero, and the y relation sends the second into the first top line of U. The same calculation on either module separately gives scalar endomorphisms: the first relation preserves the first top line, and independence of the three arrows in each relation plane forces the two diagonal scalars to agree and the off-diagonal scalar to vanish.

The original Je₄ is obtained from P₄² by two bottom relations r₁,r₂. The certificate gives two cubic columns c₁,c₂ in (P₄²)₁ satisfying

    x c₁=r₁,       e c₁+y c₂=r₂.

The bottom map of (c₁,c₂):P₁²→P₄² has determinant −118453/2 in the specified rational bases. Hence the map is injective. Modulo the original bottom relations it induces an inclusion j:M→J e₄ with quotient coker(P₁²→P₄²) of projective dimension one. Thus j alone gives surjections Ext¹(J e₄,W)→Ext¹(M,W) for every old W. Together with φ it also covers Hom(M,U).

Take first P=P₄ with the evaluation action and the product (j,φ). The effective old coefficient is the ordinary pushout

    L = (J ⊕ U⊗G₄) / im(M⊗G₄).

The original right rows are generated strictly before four. Therefore the quotient of L by the subbimodule generated in right vertices below four is X𝑤⊗G₄. This quotient does not split. To see this, take the bottom functional λ=(0,−1,1,0,0,0,0,0,0,0) in the projective cover P₄². It annihilates r₁,r₂, the space w(P₄²)₁ and all five linear multiples of c₁. It takes value −5 on e c₂. A possible lift of the top generator of X𝑤 differs from the second generator of U by an element of J e₄/Xₓ. Its w multiple must vanish. The U relation gives this multiple as e c₂ up to the common sign, modulo w(J e₄)₁ and the bottom of Xₓ. The functional proves it cannot vanish. Since X𝑤 has simple top and is indecomposable, any nonzero direct bimodule summand Y⊗G₄ would induce a split summand of X𝑤 and split the whole quotient. There is consequently no such summand. [Exact cubics, relation coordinates and nonsplitting functional](../../../results/gorenstein-symmetry-counterexample/quadratic-socle-and-projective-receiver.md)

The 485-dimensional realization has determinant one because M,U have the same vector and U₄=0. In the dimension calculation for the 465-dimensional example the two module sizes have increased from five to ten, contributing twenty more dimensions.

## The intermediate right power for arbitrary products

Let E be the intermediate right projective simple and Q′ the signed right tensor. For every choice of P and products, its first three powers are the inductions of G₄⊗ᴸJ, G₄⊗ᴸJ² and Z=G₄⊗ᴸJ³, respectively. Here J² and J³ denote derived tensor powers over Γ. The first row is C=R₄. Its vector is (0,0,0,2,2), followed by (0,0,4,8,4) and (0,8,24,24,8). Until the third power the old rows vanish at zero and one, so both M and U have zero derived tensor there by their presentations. The original left columns have all relations at zero; the successive original tensors are ordinary.

On Z, both Z⊗M and Z⊗U are Z₁² of dimension sixteen, with no higher homology. Every marked coefficient M→U is a multiple of φ and reaches only the first copy of Z₁ in the target. In Q′Ind Z the other eight copies of Ind G₄ split off the unsigned added term, unaffected by either signed product component. There is no incoming structural quotient on an induced row. Also Q′Ind G₄=Ind R₄ because M₄=U₄=0. It follows that (Q′)⁵E contains at least eight copies of Q′E. No power of E dies. Finite right dimension would preserve the endomorphism dimension of Q′E through this return by the [eventual Hom comparison](2026-11-18-160711-two-required-tensor-vanishings-and-the-central-extension-of-the-first-raising-module.md#transporting-vanishing-across-the-regular-evaluation). Eight copies contradict that equality. This proves right infinity throughout the family.

For the 485-dimensional product one can also track the domain at this same step. Right multiplication by the two entries of c₁ gives a map Z₁→Z₄² of rank four, and multiplication by both columns together has rank eight. To compute these ranks, the extreme spaces at one and four of G₄⊗ᴸJ³ each have dimension eight. Move the cubic through the three ideal factors. At old vertices two, three and four, express each product in the free coordinates of the two generators of J e₄ at four. This gives the action on the two tensor bases. The four-dimensional kernel for c₁ also maps to zero under φ, so a shift of E splits from the fourth power in this example.

## The ordinary comparison at J e₂

Write W=J e₂, of vector (20,30,12,2,0). There are 23 maps M→W, of which thirteen kill the first generator of M. These dimensions are the nullities of the relation matrix with diagonal blocks x,y and lower off-diagonal block e on W₁²→W₀² and of y:W₁→W₀ respectively. Thus ten independent restrictions on that generator must be received. All marked coefficients through U kill it. Also Hom(J e₄,W)=0 because J e₄ is generated at four. This already forces infinite left dimension for the displayed product: an ordinary class killed by both field maps gives a shift of E in the signed regular cone. E survives. [Ordinary Hom and positive field comparison](2026-11-18-135612-positive-tor-forces-an-orbit-of-induced-row-quotients-for-arbitrary-first-products.md#one-tensor-step)

Allow an arbitrary old projective P and an arbitrary triangular action. The added structural component is zero because Hom(R₄,G₄)=0: R₄ is generated at three. An original action on a copy of Pᵢ is specified by a map R₄→Rᵢ. Their dimensions for i=0,…,4 are 5,11,10,5,1. The subspaces induced by left multiplication by paths in eᵢΓe₄ have dimensions 5,10,10,5,1. These follow by intertwining the five arrows on the two spaces of R₄ and by taking ranks of the path maps. The certificate gives both counts. Thus only P₁ can contribute a non-path action, and the quotient there is one-dimensional.

At old vertex two the opposite regular input is the right inflation of D W with zero field: B₂=C₂=0. Its triangular presentation has incoming field (D W⊗P)⊗E mapping into Ind D W. After signed tensor the corresponding incoming source is (D W⊗P)⊗Ind R₄. On a path-induced action at Pᵢ this map factors through D W⊗P₄=0 by associativity. More explicitly, before passing to the signed cone its original arrow applies D W⊗(Pᵢ→P₄) and then the evaluation on e₄J. The field at vertex two is zero, and the induced signed-source term on E is zero. Hence a copy of Pᵢ with Wᵢ≠0 and a path-induced action gives a direct shifted Ind R₄ in the signed tensor of this input. It maps to zero in the ordinary regular target and survives as Q′E.

Finite left dimension would therefore permit no P₀,P₂,P₃ and at most one P₁ summand. Indeed with two or more P₁ summands a change of basis makes at least one action path-induced. Copies of P₄ supply no maps J e₄→W. The single possible P₁ supplies at most dim Hom(J e₁,J e₂)=5 independent restrictions, by reflection of the [original row Hom table](../../../results/gorenstein-symmetry-counterexample/two-matrix-row-regular-comparison.md). This is fewer than the ten required. A missing class again supplies the surviving shift of E. Both ordinary regular dimensions are thus infinite for every P, action, pointing and first product with the four specified modules.

## Canonical implications

A mixed cubic product can remove the terminal direct summand and cover every first-extension source class. Enlarging the original column to cover the ordinary maps is constrained by which triangular actions survive evaluation at J e₂. There are ten independent restrictions and room for at most five. The unused tensor directions in the third original right power force unconditional right infinity independently of this ordinary obstruction.

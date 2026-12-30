# Complete periodic orbits of point jets force infinite injective dimension on both sides

Date: 2026-12-02T08:38:10+09:00
Agent: finite_gluing
Status: proved/agent. Work over the rationals with rational marked points in the projective plane. Write B for the Beilinson algebra of the three line bundles, φ for the automorphism induced by a projective transformation σ, and F=B⋉(DB)_φ (right twist). At each of a finite number of distinct points p take all the dual truncated local algebras E_{p,i}=D(O_p/m_p^i), 1≤i≤h_p, as B-modules. Denote their direct sum by E. Allow the positive integers h_p to vary. Set A=End_F(F⊕Σ_F B⊕E).

If the finite marked support contains no complete periodic σ-orbit, A has finite global dimension. If it contains a complete orbit, both regular injective dimensions are infinite. In particular a single fixed point, including the unique fixed point of a principal unipotent transformation, gives two infinite sides. Two periodically exchanged points of unequal positive heights also give two infinite sides. No semisimplicity is required of σ. The witness below occurs at the shortest jet on either side of an auxiliary derived-equivalent algebra.

## The reduction to a square-zero algebra

The two exchanges in [the shifted-triple proof](2026-12-02-082930-moving-all-three-line-bundles-one-degree.md) give a derived-equivalent algebra A′ with an idempotent e, eA′e=B. Those exchanges use Hom_B(E,B)=Ext_F¹(E,B)=0. These vanishings apply here as well: local duality gives Hom and Ext¹ from a point sheaf to a line bundle zero, and the other repetitive summands are shifted by multiples of three. Equivalently, the split square-zero sequence shows Ext¹_F(E,B)=Ext¹_B(E,B), since E⊗_B DB=D Hom_B(E,B)=0. Nothing in the two exchanges uses disjointness of consecutive translates.

In the old regular / duplicate / jet order the blocks and the quotient are
```
A′ = [ F  I  X ]       I=(DB)_φ
     [ B  B  0 ]       H=End_B(E)=∏_p H_p
     [ E  0  H ]       X=Hom_B(E,I)
Z=A′/A′eA′=(B×H)⋉J,   J=[0 X; E 0],  J²=0.
```
The generators at the H labels produce the same primitive injectives in Z and in A′, on each side: the corresponding row and column have zero duplicate component, so A′eA′ acts trivially. Since eA′ is free as a left B-module and A′e⊗_B eA′→A′eA′ is an isomorphism, A′e⊗ᴸ_B eA′→A′→Z is a bimodule triangle. For an inflated Z-module N, tensoring the triangle with N on the appropriate side gives N⊗ᴸ_A′ Z=N or Z⊗ᴸ_A′ N=N, since its e-component vanishes. Thus finite projective dimension over A′ would imply finite projective dimension over Z for either primitive injective. Derived equivalence transfers one-sided regular finiteness between A and A′: a derived equivalence preserves the categories of perfect and of bounded-injective complexes and the inclusions between them.

For the finite case, the H_p have finite global dimension by the explicit truncation resolutions in [the full-triple proof](2026-12-02-082323-three-line-bundles-complete-the-point-resolutions.md). There are no maps between distinct supports. The (p,q) block of E⊗ᴸ_B X is dual to RHom_B(E_p,(E_q)_(φ⁻¹)). It vanishes unless p and q are successive points of the same σ-orbit, with orientation reversed if the opposite geometric convention for pullback is used. In a derived tensor product over H, nonzero consecutive factors must match their point labels. If the adjacency graph on the marked support is acyclic, some power of E⊗ᴸ_B X over H is therefore zero. A sufficiently long alternating word in J contains that power. Finite global dimension of Z now follows by descending through the triangles for successive powers of J as in the cited note. The same note's stratifying-ideal argument gives finite global dimension of A′ and hence A.

## Unrolling a complete orbit and removing the twist

Give Z the integer grading with B,H,E in degree zero and X in degree one. Suppose there is a complete orbit of length r. Pass to the cyclic grading cover modulo r. It has copies B_s,H_s indexed by the sheets s modulo r. E connects B_s and H_s on one sheet, and X connects H_s and B_(s+1), up to simultaneous transpose. Pulling a finite projective resolution to the cover gives projective resolutions there. The pullup of a labelled primitive injective is the direct sum of its r labelled injectives: this follows directly by taking the duals of the r rows or columns. In particular a single infinite lifting obstructs finiteness of the original primitive.

Identify B_s with B after applying the appropriate power of φ, removing the right twist on every inter-sheet dual bridge except the last. Under these identifications the jet modules on sheet s are the translates of the original jets by that same power of σ. The boundary bridge has twist φʳ. Fix one geometric point p in the complete orbit. Every sheet now has all the heights from 1 to h_s at p; h_s may depend on the sheet. From the square-zero algebra delete both arrows of every other point on every sheet and retain their H blocks as direct product factors. This is a split unital algebra quotient: the products of all the removed bridge pieces with all other bridge pieces vanish, and H is a product over points. A retained H-injective, on either side, is inflated from the quotient: its column or row uses only its own retained piece of E or X, and all products of bridges vanish. Inflation and restriction along a section compose to the identity on modules and hence on Yoneda Ext. Finite projective dimension of this injective before deletion therefore implies finite projective dimension after deletion.

We can now remove the boundary twist even for unipotent σ. Put ψ=φʳ. The transformation σʳ fixes the single retained point. Each dual jet E admits an invertible ψ-semilinear map T, meaning T(xb)=T(x)ψ(b), from the action on the local algebra and duality. The chosen isomorphisms are compatible on the whole direct sum. On the completely untwisted cyclic algebra there is accordingly an automorphism τ: on B it is ψ, on H it is conjugation by T, on E it is T, and on untwisted X=Hom_B(E,DB) it is the induced dual action. Give only the final crossing bridge degree one and all other bridge and diagonal pieces degree zero. The ordinary cyclic algebra with boundary twist ψ is the right Zhang twist in this grading, with a⋆b=a τ^{deg a}(b) for homogeneous a. In the final crossing the map
```
Hom_B(E,DB) → Hom_B(E,(DB)_ψ),    x ↦ x∘T,
```
is an isomorphism of the new bimodules: on the right the twisted H-action precomposes with T h T⁻¹. All bridge products are zero. Here the semilinear structure on the crossing's E is the local action on the jet transported to the adjacent B-sheet, with the chosen untwisted identifications for the other sheet maps. This is the only residual modification in the cyclic presentation.

For completeness twisting identifies the graded right module categories by the rule m⋆a=m τ^{deg m}(a); an opposite twist, or vector-space duality, gives the corresponding assertion on the left. It preserves finite graded projective dimension, sends shifts of primitive injectives to shifts of the injectives at the corresponding labels, and acts trivially on their labels. In a finite-dimensional algebra with this nonnegative grading, graded projective covers are ordinary projective covers after forgetting degrees since the radical is graded. Ordinary and graded projective dimensions therefore agree for graded modules. Thus a side can be tested on the untwisted cycle even when the original transformation commutes with no torus having the desired tangent characters.

## The primitive which survives on both sides

On the untwisted cycle take p=[1:0:0] and grade the three homogeneous coordinates by 0,1,1, with character t. Independently assign all the crossings X degree one in z, the E arrows degree zero. In a matrix the superscript * means transposing and inverting t and z. For a column d the notation d̄ means invert t without transposing. In the source-row/target-column convention with old labels ordered to make B upper triangular, the nonzero graded Cartan blocks are
```
C_(B_s,B_s)=B(t),                     C_(B_s,H_s)=U_s=1 d_sᵗ,
C_(H_s,B_(s+1))=z d̄_s 1ᵗ,           C_(H_s,H_s)=H_s(t).
```
Here 1 is a column of three ones, and d_{s,i}=∑_{a=0}^{i−1}(a+1)t^(−a) is the character of the i-th dual jet. Each Beilinson level has the same character since the coordinate nonzero at p has weight zero. B(t) is upper triangular with diagonal 1, first superdiagonal 1+2t and second superdiagonal 1+2t+3t². Therefore u=1ᵗB(t)⁻¹1=(1−t)². Contravariant duality gives
```
(H_s)_{ij}=ch Hom(U_j,U_i)=∑_{a=max(0,i−j)}^{i−1}(a+1)t^a,
```
where U_i=O_p/m^i in this formula. Subtracting each preceding column makes H_s lower unitriangular, so its determinant is 1. Its last column is d̄_s. Write e_h for the last jet coordinate on that sheet.

Finite projective dimension of the right primitive injective gives a Laurent polynomial solution to the graded Cartan equation xC=eᵗ C*. Fix the shortest jet on sheet b, with coordinate e. Write the components of x as rows p_s at old labels and w_s at jet labels. Eliminating p_s and putting r_s=w_s d̄_s gives
```
r_s − z u d_(s,h_s) r_(s−1)
  = δ_(s,b) ((H_s*)_(1,h_s) − u d̄_(s,1) d_(s,h_s)).
```
Indeed the old equation is p_s B+z w_(s−1) d̄_(s−1)1ᵗ=δ_(s,b) d̄_(s,1)1ᵗ, and the jet equation is p_s U_s+w_s H_s=δ_(s,b) e₁ᵗ H_s*. Use H_s⁻¹ d̄_s=e_h. The right-hand term at sheet b has value h_b>0 at t=1.

The corresponding equation for a left primitive injective is C x=C*e. Eliminating the old columns this time and writing l_s=d_sᵗ w_s yields
```
l_s − z u d_(s,h_s) l_(s+1)
  = δ_(s,b) (d_sᵗ H_s⁻¹ H_s* e₁ − u d_(s,h_s) d_(s,1)).
```
Indeed the old right-hand term occurs in sheet b+1 and is z⁻¹ d_(b,1)1. The jet right-hand term in sheet b is H_b*e₁. At t=1 we have H_s*e₁=1 (the column of h_s ones). For h_s≥2, H_s⁻¹1=(2,−1,0,…,0)ᵗ because twice the first column minus the second is 1. Thus the numerator at b has value 2·1−3=−1; for h_s=1 its value is 1.

Cycling either scalar recurrence gives the same denominator
```
1 − z^r u^r ∏_s d_(s,h_s).
```
It has positive z-degree and nonzero constant term over Q(t); the respective numerators are nonzero and independent of z. Neither equation admits a Laurent polynomial solution in z over Q(t). The shortest-jet primitive injective thus has infinite projective dimension on both sides of the untwisted cycle. The reductions above imply the claimed two infinite regular dimensions in the original A.

## Finite numerical checks

The [verifier](../../../experiments/gorenstein-symmetry-counterexample/verify_periodic_point_jets.py) constructs full graded Cartans including the duplicate B sheets, checks their determinants at fixed points of heights 1 and 2, and checks the double cover at two exchanged points of heights (1,2) with weights (0,1,3). At each of t=2 and 3/2 it recovers the polynomial exactly from its bounded degree. It also checks the two primitive equations directly on the reduced cycles for heights (1), (2), (1,2), (1,2,3), as detailed in the certificate. Run from the repository root:
```
uv run python experiments/gorenstein-symmetry-counterexample/verify_periodic_point_jets.py --verify data/gorenstein-symmetry-counterexample/periodic-point-jets.json
```

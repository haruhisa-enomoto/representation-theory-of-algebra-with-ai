# One-vertex descent of the full regular perpendicular

Date: 2026-12-04T17:11:23+09:00
Agent: serre_proof
Status: proved/agent. Independent audit deferred. Owner check pending.

Let A be finite dimensional and basic, let f be a primitive idempotent, and write e=1−f≠0 and B=eAe. Assume n=pd(DA_A)<∞. Write C=A/ᴸAeA for the derived idempotent quotient, and R_A for the canonical localization by the full right injective cogenerator.

* If eA is perfect as a left B-module, then Ae is perfect as a right B-module. The canonical regular quotient of B is defined on perfects, and restriction to e identifies the full A-regular quotient with the full B-regular quotient. The latter's regular generator corresponds to L_A(eA), so its canonical dg algebra is eR_A e up to dg Morita identification with this specified generator, compatibly with the original B action. In particular the full residual is preserved and its canonical excess cannot increase.
* If just Ae is known perfect as a right B-module, then B has finite left regular dimension, and Gorenstein symmetry of B implies Gorenstein symmetry of A. Thus an actual asymmetric A descends to an asymmetric B whenever either of the adjacent cross modules fAe on the right or eAf on the left has finite projective dimension over B.
* The first hypothesis has an equivalent form inside the ambient algebra: the inflated right A-complex C belongs to thick(DA). It is sufficient for realization by first eliminating the entire derived one-vertex sector. Mere generation of per R_A by L_A(eA) only says q(DA) generates per C, for q=−⊗ᴸ_A C, and does not supply that stronger inclusion.

The right-perfect-column implication to finiteness also follows from the [previous finitistic-dimension bound](2026-11-18-102215-finitistic-dimension-from-a-corner-omitting-one-simple.md): first restrict the resolution to give the corner its finite left regular dimension, use the assumed symmetry of B and hence its finite finitistic dimension, and apply the bound. The two-simple nonfree consequence had already been recorded in [the resolution endpoint note](2026-11-21-194546-disjoint-endpoints-and-two-simple-injective-resolution-anatomy.md). The orientation transfer for arbitrary multivertex B and the identification of the true quotient are the new points here.

## The two ordinary column modules

For right modules let ρ(X)=Xe, F(V)=V⊗ᴸ_B eA, J(V)=RHom_B(Ae,V). The outside functors F and J are fully faithful and are respectively left and right adjoint to ρ. The quotient A→C is a dg homological epimorphism; its restriction i_* identifies D(C) with ker ρ. Its bimodule triangle is

    Ae⊗ᴸ_B eA → A → C → .

These are the usual derived idempotent quotient constructions used in [the local corner comparison](../../gorenstein-symmetry-counterexample/notes/2026-12-02-041144-orthogonality-after-quotienting-by-the-projective-injectives.md). In particular C is nonpositive and H⁰C=A/AeA is local artinian and nonzero. On right modules the triangle gives

    C_A perfect ⇔ (Ae)_B perfect.

Indeed its first term is F(Ae). The functor F carries perfects to perfects, and reflects compactness since it is fully faithful and commutes with direct sums. On the left the analogous equivalence identifies left-A perfection of C with left-B perfection of eA. If either column is perfect, C is proper (finite total cohomology), by the bimodule triangle. Also if d=pd_B(Ae)<∞ then pd(DB_B)≤n+d: the exact restriction of a projective resolution of DA has terms in add(Ae), and (DA)e=D(eA) contains the right B-module DB as a summand.

## Proper nonpositive dg algebras with one primitive

For a proper nonpositive dg algebra C whose H⁰ is artinian local, if DC is right-perfect then DC≅C[−h] as right modules, where h=−inf H*(C). The same implication holds on the left. One proof uses the [local dg amplitude lemma](../../gorenstein-symmetry-counterexample/notes/2026-12-02-041144-orthogonality-after-quotienting-by-the-projective-injectives.md). For completeness the tensor at the sum of the upper cohomology degrees of any two nonzero bounded-above modules over C is the tensor of the top cohomologies over H⁰C. It is nonzero by passing to the two nonzero heads over the residue division algebra. For a nonzero perfect right P put P₀=P⊗ᴸ_C k₀ for this residue. The test gives sup P₀=sup P. By perfect duality and the same test, sup P∨=−inf P₀, where P∨=RHom_C(P,C). Thus sup RHom(P,P)=sup P₀−inf P₀. If this is zero then P₀ has a single degree. Lifting a basis at this degree gives a map from a finite shifted free module to P inducing an isomorphism after reduction; its perfect cone vanishes by the top test. For P=DC there are no positive self-Homs: finite-dimensional cohomology duality turns them into positive self-Homs of the left regular C. Its degree-zero endomorphism algebra is local by the same duality, so exactly one copy of a shifted free occurs. Its ordinary support fixes the shift −h. This argument permits a nonsplit residue division algebra.

If eA is left B-perfect then C is left A-perfect. Consequently DC is in thick(DA) on the right and in particular is A-perfect, since DA itself is right A-perfect. As a right C-module DC is already local; applying −⊗ᴸ_A C to its A-perfect model preserves the object and makes it C-perfect. The local lemma gives DC≅C[−h] as right C-modules. On restricting to A this proves simultaneously that C_A is in thick(DA), and that C_A is perfect. Hence (Ae)_B is perfect by the column equivalence.

Conversely, if C_A belongs to thick(DA), its cohomology is finite and DC as a left A-complex belongs to thick(_A A). Localizing on the left makes DC left C-perfect. The left local lemma and restriction show that C is left A-perfect. This gives the stated equivalent condition. In particular the finite dg cohomology of the one-vertex quotient is Frobenius up to the shift: the right graded H⁎C-module D H⁎C is isomorphic to H⁎C[−h], and duality gives the corresponding left statement. Apart from degree zero and the kernel in degree −1, these ordinary cohomologies are Tor_j^B(fAe,eAf) in degrees −j−1. Thus, under this hypothesis, their nonzero degrees, dimensions and module structures must obey the resulting duality around the finite interval [−h,0].

## Identification of the canonical residual

Continue to assume left-B perfection of eA. The kernel of ρ on D(A) is Loc_A(C), because i_* is fully faithful and preserves direct sums. Since C_A belongs to thick(DA), we may localize first by Loc(C) and then by the image of DA. The first quotient is D(B) via ρ. The image (DA)e=D(eA) contains DB and has finite B-injective dimension, by left-B perfection of eA. It therefore generates exactly Loc_B(DB), as well as thick_B(DB) on compact objects. All the objects used here are compact when required: A's dual is perfect by hypothesis, ρ preserves perfects by the orientation transfer, and C_A is perfect. The successive quotient agrees with the genuine regular localization of B. Equivalently the embedding of the B-regular perpendicular into D(A) is restriction along J on that perpendicular. Under ρ, eA maps to B, giving the assertion about the dg regular generator and its B-action. On a nonzero residual its top degree is at most that of the original A-generator because L_A(eA) is a direct summand of L_A(A).

For the right-perfect-column case alone, assume for the moment B is Gorenstein. Then DB generates per B. The functor J takes per B into per A since J(DB)=D(Ae) is an ordinary right A-injective and thus perfect. Perfectness of Ae_B makes i_* preserve perfects and ρ take per A into per B. The right adjoint i^! in the triangle

    i_* i^!X → X → J(ρX)

therefore takes per A into per C: the fibre is A-perfect and C-local, and applying the left adjoint −⊗ᴸ_A C to it gives a C-perfect model. The dual Hom pairing on per C now has right Serre functor i^!ν_A i_* since all functors just mentioned preserve perfects. In particular DC, the dual-corepresenting object at C, is right C-perfect. The local lemma gives DC≅C[−h] in per C. Thus i^!ν_A i_*C already generates per C. Meanwhile J(per B)=thick(D(Ae)) lies in thick_A(DA). Apply the displayed triangle to ν_A i_*C. Its middle object and its last object are in thick(DA), hence i_* i^!ν_A i_*C is there as well. It follows that i_*(per C) lies in thick(DA). The same triangle for arbitrary perfect X now proves per A=thick(DA). This establishes Gorenstein symmetry of A. In view of the preceding equivalence, the extra conclusion C_A∈thick(DA) also recovers left-B perfection of eA whenever this argument succeeds.

## A test using only the retained injectives

There is a second route to asymmetric descent, which does not start from the projective dimension of either cross module. Suppose

    thick_C(q D(Ae))=per C,           q=−⊗ᴸ_A C.

Then pd_B(DB_B)<∞ if and only if pd_B(Ae_B)<∞. We already proved the reverse implication by restriction. If DB_B is perfect, the triangle F(DB)→D(Ae)→q D(Ae), viewed over A, makes q D(Ae) right A-perfect. The displayed generation then makes C_A right A-perfect by restriction from C, so Ae_B is perfect. It follows that in an asymmetric A with this generation condition, either B is already a smaller asymmetric algebra or B has infinite left regular dimension.

Here is a sufficient test using only the finite projective resolution of one retained indecomposable right injective I_j (j a summand of e). Suppose that the projective fA occurs in precisely one degree, or in two consecutive degrees and nowhere else, of that resolution; repeated copies in each degree are allowed. In the local quotient C, every other projective vanishes. A single occupied degree gives qI_j a nonzero sum of copies of the shifted free. Two consecutive degrees give a shifted cone of a matrix between nonzero free sums over C. Its entries in H⁰C are radical by minimality of the original resolution. More formally, project to the consecutive two-degree subquotient of the projective filtration; all other graded factors are zero in the quotient, and the induced matrix is the actual consecutive differential between the f-summands in H⁰C. The cone generates per C. Indeed after killing it the matrix becomes an isomorphism, so every inclusion of a source summand followed by the matrix is split monic. Replace every target summand by another such split monomorphism and iterate. The composite remains split monic but eventually has zero entries, by nilpotence of the radical of the artinian local ring H⁰C. This kills the free generator in the further quotient. It proves the required generation by the retained injectives without needing boundedness of C.

In particular, if A has two simples and n=2, then symmetry holds if **either** primitive corner is self-injective. To prove this by contradiction assume asymmetry. The [two-label resolution endpoints](2026-11-21-194546-disjoint-endpoints-and-two-simple-injective-resolution-anatomy.md) give a partition into the regular-socle vertex 1 and the other vertex 2. In the minimal resolution of each right injective P₁ can occur only at homological degrees 0 and 1 and P₂ only at 1 and 2. The degree-zero term is a nonzero sum of P₁. Both injectives have projective dimension two by the [last-projective theorem](2026-12-04-164806-the-last-projective-of-infinite-injective-dimension.md), so the degree-two term of each is a nonzero sum of P₂. Consequently whichever vertex is omitted, the retained I_j satisfies the test. If B is the stipulated self-injective corner then DB_B is perfect, so Ae_B is perfect. The right-column descent gives a contradiction since B is Gorenstein. The statement is valid over arbitrary fields. This strengthens the previous two-uniserial-corners conclusion and recovers symmetry if a single primitive corner is uniserial in the split basic case.

## The negative tail when the complementary projectives generate

Retain M=fAe as a right B-module and L=eAf as a left B-module. The triangle for C gives, in all degrees j≥1,

    H^(−j−1)C=Tor_j^B(M,L).

The same triangle after tensoring on the left with DA gives

    D H^(−j−1)(q DA) = Ext^j_(left B)(eA,eA)
                        = Ext^j_(left B)(L,B⊕L).

Indeed the restricted right module (DA)e is D(eA), and the degree in question comes entirely from its derived tensor with eA. Since DA is right A-perfect, qDA is C-perfect. It follows already that eventual vanishing of the cross Tor groups implies eventual vanishing of these ordinary self- and regular Ext groups. If L_A(eA) generates per R_A, killing eA and DA in either order shows qDA generates per C. In that case the documented eventual vanishings are equivalent: finite total cohomology of qDA makes the same true of C. All cohomology groups are individually finite.

Hence in a counterexample of least vertex count with excess one and finite grade at the omitted simple, either the cross Tor groups remain nonzero arbitrarily far out or L has infinite B-projective dimension while Ext^j(L,B⊕L)=0 for all sufficiently large j. The latter is a counterexample over the smaller B to the module-wise generalized Auslander–Reiten implication that eventual vanishing forces finite projective dimension. The use of excess one here is only to invoke deletion of the designated projective. If the implication about L is known for B, bounded cross Tor supplies the left-perfect column and hence the exact residual descent.

## A finite obstruction independent of the proposed smaller host

Let A have s primitive labels, and let G be the s×s integer matrix of the projective Grothendieck classes of the indecomposable right injectives. The actual full regular quotient has K₀(per R_A)=coker G: the compact localization sequence continues into K_(−1)(thick DA)=K_(−1)(A)=0 for this artinian algebra, by invariance modulo the nilpotent radical and semisimple vanishing. The resulting presentation is also the one used in [the compact quotient argument](2026-12-04-151440-gorenstein-symmetry-at-excess-one-and-nonsingular-cartan-matrix.md).

For every prime p, G has rank at least one modulo p. With the raw field-dimension Cartan matrix C₀, C₀ᵗG=C₀. Divide C₀ by the greatest common divisor of all its entries; the same equality still holds and its right-hand side is nonzero modulo p for every p. Thus the first Smith invariant of G is 1. In particular if d is the least number of abelian-group generators of K₀(per R_A), any realization of the same residual by the full regular localization of an ordinary finite-sided algebra has at least d+1 primitive labels. If G has second Smith invariant larger than one, or second invariant zero, d=s−1. Deletion of even one label while preserving the residual category is then impossible for any ordinary host. This includes rank-one G. It is compatible with generation by fewer residual summands: generating a triangulated category under cones and retracts does not require that the Grothendieck classes of the selected generators span its Grothendieck group.

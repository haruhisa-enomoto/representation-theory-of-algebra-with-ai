# Two rational bridge replacements of dimension 161

Date: 2026-12-02T04:37:00+09:00
Agent: Codex finite_side
Status: proved/agent. Independent audit and owner check pending. Exact computations are identified separately.

In the rational cyclic Frobenius construction with m≥3 colours, retain all projectives, all vertex simples and the preinjective I₁ on colour 1. Only the proper modules on colour 0 change. The original three-colour example had dimension 151. We give it two alternative replacements, each of dimension 161 when m=3. Their global Cartan matrices both have rank 12, Smith factors (1 repeated twelve times, 0), and equal integral column and row lattices. For one replacement both regular injective dimensions are finite and global dimension is infinite. For the other both regular injective dimensions are infinite, with exactly m+7 right injectives of infinite projective dimension and exactly one on the opposite. At m=3 the counts are ten and one. No exact value for the finite regular dimension is asserted.

## The modules and the source cycle

Use QPA right Kronecker modules with arrows acting from the top vector space to the lower vector space in row-vector convention. Let A₀,A₁,A₂,A₃ be the thin points with arrow vectors x,y,z and x+y+z. For two distinct points let Eᵢⱼ be their length-two extension with top Aᵢ and socle Aⱼ. Use upper triangular 2×2 matrices with these diagonals and with off-diagonal vector the first of x,y,z,x+y+z independent of them. Retain X=E₀₁, Y=E₁₀, E₂₃, E₃₂ and A₂. In place of E₁₂ use either of the following indecomposables.

* **The chain.** Use top-to-bottom A₀,A₁,A₂. Use upper triangular 3×3 matrices with the specified diagonals, the preceding off-diagonal rule between consecutive entries and zero (1,3) entry.
* **The fork.** Use the extension with top A₂ and socle A₀⊕A₁. Use diagonal A₂,A₀,A₁, the two off-diagonal vectors determined by the extensions A₂→A₀ and A₂→A₁ at entries (1,2) and (1,3), and zero at (2,3).

The local Hom matrices certify endomorphism dimension one in both cases. All common summands remain indecomposable and pairwise nonisomorphic. The global Hom convention is ordinary composition. Write V for the six proper Kronecker modules on colour 0, ordered X,Y,E₂₃,E₃₂,A₂ and the new module. Its local algebra is H=End_K(V). The established relative resolution argument for the 151-dimensional example applies to these new lists: finite projective dimension of every right injective forces finite pd over H of Hom_K(V,τM) for each regular marked M. A finite local resolution of any proper target with zero top socle leaves only copies of the incoming preinjective I₁ on the next colour. An empty colour sends a proper target with nonzero top to a positive number of these copies. These transfers are applications of the full-radical approximation with all simples marked. For the proof see the thread note dated 2026-12-02T01:46:54 on the original bridge between two cycles.

## Repair with the chain

The eight local right H-modules obtained from the six translates τM, the incoming I₁=(3,1), and I₂=(8,3), the translate of the top simple, all have projective dimension exactly one. The reflected eight modules also have projective dimension one. These are explicit ordinary projective-cover checks in the two 16-dimensional algebras.

For the original orientation, all finite local resolutions on colour 0 have exits absorbed by I₁ on colour 1. That colour has only the brick I₁; any exit starting there crosses the empty colours, passes the finite incoming test at 0 and terminates. All original right injectives thus have finite pd. In the reflected orientation the single additional proper module is the Kronecker projective L=(1,3) on colour m−1. It absorbs an arbitrary incoming target using a surjection that is an isomorphism on tops with kernel marked bottom simples. Its own start is the I₁ test on colour 0, by τ_R L=rad P_{m−1}. The reflected finite tests therefore settle every primitive too.

The two arrows X↔Y have radical-square-zero composites. Their corner is the selfinjective radical-square-zero algebra of the directed two-cycle. For the chain, all maps Hom(X⊕Y,T) form projective modules over that corner as T ranges over the whole generator; so do the maps in the opposite direction. The two vector spaces must have equal dimension equal to the sum of the two arrow ranks, as for an exact two-periodic complex. The verifier gives all ranks. Restriction at the corner thus takes right projectives to right projectives, whereas the simple of the ambient algebra at X restricts to a nonprojective corner simple. The global dimension is infinite even though both regular dimensions are finite. In particular the chain keeps the singular cycle and removes the regular obstruction.

## A balanced obstruction with the fork

For the fork F both Hom(X,F) and Hom(Y,F) are one-dimensional and both cycle arrows act by zero. These spaces are the maps into the two socle points through the heads of the respective extensions. In the other direction Hom(F,X)=Hom(F,Y)=0. For all other generator summands the corresponding two-periodic tests are exact on both sides. The reflected corner restriction therefore sends every projective to a projective, and the reflected right injective at F to a nonprojective corner module. It detects infinity at F despite the balanced dimensions 1,1 and the equality of the two integral global Cartan lattices.

The complete local results give a stronger conclusion. Let S_X,S_Y denote the two source simples of H. For each of the six translates, then I₁,I₂, a minimal syzygy is a direct sum of copies of S_X⊕S_Y, in the respective multiplicities

    5, 5, 3, 4, 1, 6, 2, 4.

The degrees are 1,1,1,1,2,2,1,1. Each such syzygy is nonprojective and isomorphic to its first syzygy. In the reflected list all local pd values are one except at F. Its second syzygy has dimension vector (1,1,0,2,2,2), is nonprojective, and is isomorphic to its following syzygy.

On the original side the six local-mark injectives fail and I₂ excludes the simple-indexed injective starting on colour 0. Each empty colour forces an exit to the failed I₁ on colour 0. The translate of the marked I₁ and the simple-indexed test on colour 1 have vectors (21,8) and (8,3); neither receives any map from I₁. Hence positive top multiplicity forces both to exit and reach the same failed test. All m+7 nonprojective-indexed right injectives fail. The m projective-indexed ones are projective because the underlying algebra is Frobenius. The reflected finite tests propagate through the absorbing colour exactly as in the chain case, giving the single exception F.

There is a restriction on further repairs preserving this reflected corner obstruction. For any enlarged proper list V' containing X and Y, the complex Hom(V',X↔Y) is exact precisely when Hom(V',X)→Hom(V',A₀) and Hom(V',Y)→Hom(V',A₁) are surjective. This follows by factoring each arrow through the corresponding socle inclusion. Under this exactness assumption the represented projectives at X,Y give minimal two-periodic resolutions of both Hom(V',A₀) and Hom(V',A₁); minimality follows since X,Y are nonisomorphic indecomposables. The unwanted local syzygies above must consequently be removed from the regular resolutions. Enlarging the list while retaining the stated corner property cannot give those two Hom modules finite pd.

## The local finitistic dimensions of the fork

The fork's local algebra H is quadratic monomial with radical layer dimensions 6,8,2. Use zero-based indices in the order of V. The only nonzero length-two paths on the QPA right quiver are 3→4→2 and 3→4→5. In the opposite they are 2→4→3 and 5→4→3. For an arbitrary projective sum P, each arrow with possibly nonzero action on rad P is a last arrow of one of these paths. On the entire fibre (rad P)₄ the two outgoing maps to 2,5 in the original case are injective. In the opposite case the single map to 3 is injective. The path bases above give this also for arbitrary projective multiplicities. The same maps on a submodule of rad P remain injective on its fibre at 4. Choosing complements to the images at the other vertices splits such a submodule as copies of P₄ and simples away from 4.

The simple pds of H in order 0 through 5 are ∞,∞,2,1,∞,∞; those of its opposite are ∞,∞,1,2,3,1. The verifier checks every finite degree and the simple-summand returns giving infinity. Every first syzygy of finite pd therefore has pd at most two on either side. In the original algebra the quotient of P₄ by a socle copy of S₂ has pd three. In the opposite S₄ already has pd three. Hence findim(H)=findim(Hᵒᵖ)=3.

## Reproduction

The standalone verifier constructs all local and global modules from the displayed rational matrices. The local monomial algebras are built from the actual irreducible maps. Their dimensions and the represented indecomposable projectives are checked against QPA. It verifies all finite local resolutions, the periodic isomorphisms, the corner ranks, Smith and Hermite forms in dimension 161, and the fork's simple dimensions and finitistic witnesses. It records package versions and the local syzygy data. The rational results are verified-computationally in the stated scope. See the [calculation and reproduction commands](../../../results/gorenstein-symmetry-counterexample/bridge-replacements.md) and the [original two-cycle algebra](2026-12-02-014654-one-infinite-injective-at-a-bridge-between-two-cycles.md).

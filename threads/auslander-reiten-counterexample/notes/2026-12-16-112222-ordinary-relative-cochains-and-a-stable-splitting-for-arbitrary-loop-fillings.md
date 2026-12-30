# A relative cochain formula for arbitrary diagrams of loop fillings

Date: 2026-12-16T11:22:22+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The [face formula](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md) and the [join with an arbitrary space](2026-12-16-111901-a-torus-joined-to-any-finite-space-and-its-cup-ring-in-three-ordinary-arc-modules.md) have a common generalization. A loop can be filled over any subcomplex of a finite space, independently of the other loops. The mixed cochains detect **where all the changed loops are filled simultaneously**. There is a multiplicative decomposition using only ordinary relative simplicial cochains. This gives a limit on simplifying the integral construction within this whole class of diagrams.

## 1. A space and its subsets

Let P be a finite nonempty poset and I:P→2^[d] increasing. Use the face diagram with one copy of the pinned leaf at i∈I(p) and the common leaf elsewhere. The marks Nₓ for x∈ℕᵈ have constant transition identifications. At the level of spaces take the homotopy colimit Z of

    Zₚ=∏_{i=1}^d Bᵢ(p),        Bᵢ(p)=D² if i∈I(p),    S¹ otherwise,

under the coordinate inclusions. For S⊂[d] let F_S be the union of the subspaces where at least one i∈S lies on its boundary circle. The homotopy colimit can be formed from a simplex for each chain p₀<⋯<pₘ times Z_{p₀}, with face identifications by inclusions on dropping the first entry. Thus the coordinate maps to D² are defined everywhere. Set

    P_S={p:S⊂I(p)},                X_S=|P_S|,              X=X_∅.

Here ⊂ permits equality. In particular X_S is the intersection of X_{ {i} } for i∈S. Every finite family of subcomplexes of a finite simplicial complex occurs in this way up to barycentric subdivision. Use the **opposite** of its nonempty face poset and mark a face by the subcomplexes containing it.

Use any coefficient ring k as in the face calculation. Write ⟨m⟩ for raising degrees by m. For labels x,y let S be their set of changes. A dg model for their maps before degree reflection is

    C(x,y)= ⊕_{J⊂[d]∖S}
       C*( X_S , ⋃_{j∈J} X_{S∪{j}} ; k ) ⟨2|S|+|J|⟩.                     (1)

The cochains are ordinary ordered simplicial cochains. An empty union is empty, so for J=∅ these are unreduced cochains on X_S. Their total cohomology is H*(Z,F_S;k). A product of two components indexed by (S,J),(T,L) is zero if the sets S∪J and T∪L meet. Otherwise restrict both to X_{S∪T} and use the cup product to reach (S∪T,J∪L), with the Koszul rule for exterior degree-one variables on J,L. As always the composition uses the endpoint labels in order.

## 2. Proof including composition

Replace each coordinate restriction by the disk model of [the one-coordinate arrow](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md#2-one-coordinate-including-the-restriction-arrow). The only positive letters in one factor are u of degree one and v of degree two with du=v on the disk, u alone on the circle, and all positive products zero. Changed coordinates require v. Compute the homotopy limit by chain cochains with values at the first face and compose by cutting chains, as in the [bar proof](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md#1-a-finite-category-for-the-face-diagram). Neither that resolution nor its multiplicative diagonal requires the indexing poset to be a face poset. For the underlying complex there is also a cellular interpretation. The cells in the homotopy colimit are the strict chains times the product cells at their first entries. Their boundaries are precisely the chain boundary using the first inclusion and the signed product boundary. The cells outside F_S are those with a disk interior in all coordinates in S. Thus the resulting groups are the stated relative groups.

Split into the total supports S∪J of monomials. In this piece the monomials are v_{S∪T}u_{J∖T} for T⊂J. The coefficient of such a monomial on a chain is available exactly on chains in P_{S∪T}, since these are upper subsets. It gives a copy of

    C*(X_{S∪T}) ⟨2|S|+|J|+|T|⟩.

The differential besides the ordinary one is alternating restriction adding an element of J∖T, from replacing u by v. This is the augmented complex for the union of subcomplexes in (1), with the |T|=0 term all cochains on X_S. Include the relative cochains in that term, on the monomial v_S u_J. This is a quasi-isomorphism. Indeed, with the simplicial degree fixed, each simplex belongs to some subset of the indicated subcomplexes. If this subset is nonempty its alternating complex contracts by choosing one of its members, and if empty just the relative term remains. The finite filtration by simplicial degree proves the assertion.

These inclusions respect the products. Overlap repeats a positive letter and gives zero. With disjoint supports the orientation is the product v_{S∪T} and the remaining exterior letters are u_{J∪L} with the indicated signs. On a chain in P_{S∪T} any cut is still there. If the chain is in one of the extra subcomplexes for J∪L then at least one of the two relative cochains vanishes on its part of the cut. This proves (1) as a dg category formula. The root is evaluation of the empty component at the chosen poset vertex and all scalar lines are preserved. The functor from full pinned tuples is given on orientations by the constant zero-cochain on X_S in the J=∅ term, zero when X_S is empty.

## 3. Stable splitting of the spaces

There is a stable homotopy version underlying the additive formula. Use (Z/F_S) with a disjoint basepoint when F_S is empty and the same convention for all other quotients. Then in spectra,

    Σ^∞(Z/F_S) ≃ ⋁_{J⊂[d]∖S}
         Σ^(2|S|+|J|) Σ^∞( X_S / ⋃_{j∈J} X_{S∪{j}} ).                    (2)

We give the splitting directly. In the chain model collapsing F_S keeps just chains in P_S, and replaces the factors in S by the smash of |S| disk quotients D²/S¹. The other factors form the same product diagram over P_S with disjoint basepoints on the products. For a based circle or disk B with a fixed marked boundary point, the pointed inclusion S⁰→B₊ at that point has the canonical retraction collapsing B to the nonbase point. In suspension spectra it splits off S⁰ naturally, with complementary quotient the based B. The retraction and quotient maps give this splitting simultaneously on the diagram. Smash the splittings, using (B×C)₊=B₊∧C₊. The summand J is the smash of the based factors on J. It is contractible where any such factor is a disk, and otherwise it is the same sphere S^|J|. Collapsing the contractible upper subdiagram to the basepoint is an objectwise equivalence. Taking the based homotopy colimit now gives the indicated relative quotient suspended |J| times. Indeed its simplices are those starting outside the upper subdiagram, the others having been collapsed. The subcomplex of chains in that upper subdiagram is exactly the displayed union, since any chain therein has its first element in one of the upper subsets. This proves (2), including the empty cases. No splitting of the original space as an unstable wedge is asserted.

## 4. Rigidity, reflection and one changing coordinate

Suppose X is connected. Over a field the cohomology of C(x,y) is zero **exactly when X_S is empty**. Indeed H^(2|S|) is H⁰(X_S), and all other degrees can only come from spaces over X_S. On the diagonal the first two positive groups are

    H¹ = H¹(X) ⊕ ⊕ᵢ H⁰(X,X_{ {i} }),
    H² = H²(X) ⊕ ⊕ᵢ H¹(X,X_{ {i} })
               ⊕ ⊕_{i<j} H⁰(X,X_{ {i} } ∪ X_{ {j} }).

In particular H¹ vanishes iff H¹(X)=0 and every index is filled somewhere. Under this condition H² vanishes iff H²(X)=0 and every X_{ {i} } is connected, by the relative sequences. The group H¹ detects precisely the first failure of degree reflection.

Indeed apply [the two readings with a separate full pinned copy](2026-12-16-111558-the-two-readings-split-into-a-product-ideal-and-a-square-zero-ideal.md). The hypotheses on the model hold since repeats of any v factor vanish. With X connected, before the independent signed orbit the cohomology on the diagonal is k plus the reversed dual of the reduced cohomology of (1) raised by two. Hence it has no positive degree exactly when the stated H¹ vanishes. Its degree zero then consists of scalars with a square-zero ideal dual to H². This is local, so after the independent square and the ordinary line we still have indecomposable ARC witnesses after deletion of projectives. For H²=0 the stable endomorphisms are scalar. Mixed positive extensions are nonzero exactly when X_S is nonempty by the product ideal in the splitting theorem.

In particular, to have both no positive self-map and complete orthogonality along a sequence in this reflected diagram, the labels of any two terms must differ in **at least two coordinates**. For one changing coordinate i, either X_{ {i} } is empty and the diagonal has its degree-one obstruction, or X_{ {i} } is nonempty and the two marks have a nonzero mixed map. This proof permits arbitrary filling subcomplexes, even disconnected ones, and every field. It is a limitation on this construction, with the stated constant marks and the two readings. It gives no general lower bound on Betti numbers of ARC witnesses.

For P=K ordered by inclusion with I(σ)=σ the sets P_S have least element S whenever nonempty. Formula (1) then specializes to the relative link formula. For the cone on Y with all d loops filled precisely over Y, one has X_S=Y for every nonempty S, so only J=∅ remains in the mixed calculation. Thus the same formula explains both the nonface criterion and the appearance of the entire cup ring of Y.

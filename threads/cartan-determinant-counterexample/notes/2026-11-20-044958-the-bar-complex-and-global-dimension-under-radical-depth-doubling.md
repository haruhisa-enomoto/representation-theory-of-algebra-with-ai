# Global dimension under radical-depth doubling

Date: 2026-11-20T04:49:58+09:00
Agent: /root/endomorphism
Status: proved/agent, unaudited.

The global-dimension bounds concern the actual deformed fibers over the original field. No compatibility condition on the shortcut assignments beyond confluence is used, so multiple equivariant pairs may have the same image.

Let A be the old split basic augmented algebra, E its vertex algebra, and J its radical. Use the early and late packet construction of [the four-vertex example](2026-11-20-043707-arbitrarily-many-invariant-radical-layers-on-four-vertices.md). For p≥0 let L_p be the E-bimodule with basis the composable strictly decreasing words of p late arrows. Define K_q similarly for q early arrows, with L_0=K_0=E. Write A' for the new nonzero fiber, allowing any specified old radical element as the output of an active late-early pair. Conclusions apply in particular when the images span J/J².

## A reduced complex giving the global-dimension lower bound

In the normalized bar complex computing Tor over A' between vertex simples, consider the span D of tensors of the form

    [ℓ₁|…|ℓ_p | b₁|…|b_s | a₁|…|a_q],

where the late string ℓ₁…ℓ_p and the early string a₁…a_q are strictly decreasing within their respective packets, and each b_i belongs to J. Every factor in the display occupies a single bar position. Empty strings and s=0 are allowed. This is a subcomplex. For s>0, only the bar differential inside the b-string can act: a late-then-old product or an old-then-early product vanishes. For s=0 the only possible face consumes the last late and first early, inserting their shortcut image as a single old factor. This is the only face across the two types.

The inclusion D in the full bar complex is a filtered quasi-isomorphism. Filter by the total number of outer letters, using the normal path basis to expand each factor. In the associated graded, every shortcut is zero, while multiplication inside A remains unchanged. Every expanded packet-run sequence with a strict ascent forms an acyclic component in that bar complex, by toggling a bar at its first strict ascent; the inserted bar is optional because the two pieces joined there form a normal word. Equal adjacent old-block factors must be separated by a bar. Their multiplication replaces these two by a single old factor, preserving the run list and the chosen ascent. The toggling sign is the usual positional bar sign, so all faces elsewhere cancel in the homotopy identity. The remaining weakly decreasing sequences are precisely the displayed tensors of D, with their ordinary old differential. Both filtered complexes are bounded in outer-letter count in each homological degree, because normal words have a finite number of outer slots. Filtered comparison gives the assertion.

The positive-old subcomplex D⁺ (s≥1) is the direct sum over p,q of the positive normalized bar complex of A between L_p and K_q, shifted by p+q. Since E is split semisimple, its homology in total degree n is

    ⊕_{p+q+s=n, s≥1} L_p ⊗_E Tor^A_s(E,E) ⊗_E K_q.

The quotient D/D⁺ consists of pure strings L_p⊗_E K_q and has zero differential. Its connecting map in homology is zero for p=0 or q=0; otherwise it is the linear shortcut map from the boundary ℓ_p a₁ to J/J², with the unchanged outer prefixes and suffixes and the bar sign. Its image lies wholly in the s=1 piece. This gives the exact remaining dimensions via kernels and cokernels of finite first-layer maps, without any higher bar corrections. In particular the terms

    L_p ⊗_E Tor^A_s(E,E) ⊗_E K_q       (s≥2)

survive independently in actual degree p+s+q for every p,q. This establishes the conclusion also at the highest nonzero old Tor when that degree is below the number of outer packets.

If A has finite global dimension d≥2 and there is an incoming late arrow and an outgoing early arrow at every vertex, take a nonzero endpoint component of Tor^A_d(E,E) and p=q=1. Then

    gldim A' ≥ d+2.

For the repeated full-palette construction starting at the global-dimension-nine host, the nth fiber has global dimension at least 9+2n. This applies no matter how the equivariant duplicate pairs for the fixed arrows are chosen. A longer decreasing late word ending at the old source or a longer decreasing early word starting at the old target adds its full length. If there are l late and k early packets, the same complex gives the upper bound gldim A'≤d+l+k. Unbounded Tor over A always persists over A' by p=q=0 and s≥2. The high-degree survival through the filtered bar was also found by the lead; the subcomplex here isolates in every degree precisely where a shortcut can contribute.

## A uniform bound when additional vertices are allowed

Let B=kQ/I be any split basic finite-global-dimension algebra with admissible presentation, an invariant arrow basis up to permutation of the quiver, and an invariant ordinary Cartan matrix. Replace every arrow by its own directed chain of r≥2 arrows, introducing distinct internal vertices, and lift the relations by full path substitution to obtain B_r. All lifted relations have length at least 2r. It follows that B_r/rad(B_r)^(2r) is the free stretched quiver algebra truncated at length 2r. The old quiver involution induces a strict involution on this quotient. For the four-vertex 2,503-dimensional input, global dimension stays exactly nine and the orbit determinant at one stays −1.

Here are the dimension estimates. For e the sum of the old vertices, e B_r e identifies with B by contracting every complete chain. The right B-module B_r e is projective: a path starting at an internal vertex and ending at an old one has to prefix the unique remaining suffix of its chain before it can enter the old algebra. All defining relations start and end at old vertices, so stripping that first suffix gives precisely a copy of the projective at the reached old endpoint. The corresponding prefix at the other end proves that e B_r is projective as a left B-module. It is also projective as a right B_r-module. Every internal simple has projective dimension at most one, since multiplication by its unique outgoing arrow identifies the radical of its projective with the next projective (no defining relation starts at this internal vertex). Inducing an old simple S by S⊗_B e B_r gives a module with projective dimension at most d=gldim B. Its natural surjection onto the endpoint simple has kernel supported on the internal vertices, hence of projective dimension at most one by its composition series. Therefore every endpoint simple has projective dimension at most max(2,d). Conversely restricting a resolution of each endpoint simple with (−)e gives a projective B-resolution, from the projectivity of B_r e on the right. Thus

    d ≤ gldim B_r ≤ max(2,d),

and equality holds when d≥2. On Cartan matrices, stripping initial and terminal partial chains eliminates the internal path blocks unitriangularly. This elimination is equivariant for the numerical vertex permutation, giving the old orbit determinant (the partial-chain calculation is in the thread's orbit-girth note). The construction grows the number of simples with r. The four-vertex depth-doubling family and this uniform-dimension construction give different tradeoffs; no bound or impossibility for arbitrary four-vertex constructions follows.

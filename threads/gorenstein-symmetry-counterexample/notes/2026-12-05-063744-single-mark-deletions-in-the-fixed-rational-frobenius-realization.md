# Single deleted marks in the fixed rational Frobenius realization

Date: 2026-12-05T06:37:44+09:00
Agent: relative_frobenius
Status: proved/agent

Use the 15-dimensional rational Frobenius algebra and ordinary generator in the counterexample thread's [fixed-host construction](2026-12-02-043700-finitistic-dimensions-at-marked-edges-and-a-fixed-frobenius-host.md) (currently Claim 84). Start with a split basic H and its encoded regular three-arrow Kronecker representation U. The common top and bottom of U are (DH)^q as left H-modules, and one of the three arrows is the identity. Include all three Frobenius vertex simples, and the preinjective J on the edge following U.

## Deleting an active indecomposable

For an indecomposable U_j of U let h=1−e_j in H, B=hHh, and E' the whole marked endomorphism algebra after deleting U_j. The new active representation hU has endomorphism algebra B and common top and bottom (hDH)^q=D(Hh)^q. One arrow is still the identity. Suppose h≠0. The fixed-host edge proof, including termination on the extra J on the original side and on its projective reflection on the reverse side, gives

    id(_E' E') < ∞  iff  pd((Hh)_B)<∞ and id(_B B)<∞,
    id(E'_(E')) < ∞ iff  id((Hh)_B)<∞.

Indeed for any such active edge with equal top and bottom Y identified by an identity arrow, the local test at the associated simple is L(I₂)=(DY)^2. All active primitive-injective tests simultaneously are perfect iff DY and all D(B e_i) are perfect. The exact four-term hereditary Hom sequences prove this equivalence once DY is perfect. The incoming L(I₁)=DY is then perfect as well. The stated exit/absorption arguments in the fixed-host proof depend only on the two other colours and still apply. In the original orientation DY=(Hh)^q. In the reverse orientation DY=(hDH)^q is now a left B-module. Its finite projective dimension already implies finite projective dimension of all the left B-injectives, as DB is a summand of hDH=D(Hh). Duality turns that single condition into the second displayed test. If h=0 there are only the auxiliary marks and all local tests over the empty edge and the field terminate; the claims concerning an untouched copy below have h≠0.

## Deleting an auxiliary mark

Assume id(H_H)=∞. Every deletion of a single auxiliary nonprojective mark has infinite right regular dimension. In the reverse orientation the active edge has dual bottom (DH)^q as a left H-module, of infinite projective dimension. Two distinct auxiliary primitives witness this. The reflected simple at that edge requires I₂, whose local Kronecker Hom is (DH)^(2q). The reflected J is the projective Kronecker representation on the previous edge, isomorphic as a Frobenius module to P/soc P there. Its Auslander–Reiten translate is rad P, the incoming I₁ on the active edge, with local Kronecker Hom (DH)^q. This [identification of the reflected preinjective](2026-12-02-014654-one-infinite-injective-at-a-bridge-between-two-cycles.md) only involves the Frobenius algebra and the mark itself. At least one of the two marks remains after the proposed deletion. The [degree-zero necessity](2026-12-02-001428-a-one-sided-finite-approximation-at-a-nonbrick.md) explicitly allows the omission of arbitrary other simples and proper marks. The active edge list in this case is unchanged, so the surviving target cannot have a finite proper resolution. The reverse-side regular injective test fails.

The old Frobenius projectives are already projective-injective on the chosen side and are absent from the [head of the top regular localization](../../gorenstein-symmetry-proof/notes/2026-12-05-063519-deleting-a-vertex-in-the-head-of-the-top-regular-localization.md). Thus only an active deletion, with the specific finite id((Hh)_B) condition above, could support this approach.

## Connected inputs with every deletion obstructed

Conditionally on the existence of a connected rational split basic H with id(_H H)<∞ and id(H_H)=∞, such a failure has a connected input in the fixed-host construction for which every single nonprojective-mark deletion is right-infinite. In particular this realization cannot force the existence of a right-finite deletion in every asymmetric presentation.

Let K be the rational path algebra of 1←0→2, using the convention that a right projective at a sink has no paths to any other vertex; if using the other path convention take the opposite quiver. Take T=H⊗K. It is connected since the basic product quiver connects all its vertices. Tensor a minimal projective resolution of DH with one of DK on the chosen side and totalize. This is a minimal projective resolution of DT: the radical of T contains rad H⊗K and H⊗rad K, and all terms are projective; exactness follows over the field. Since K has finite global dimension, the two regular finiteness conditions of T are those of H. In particular T is left-finite and right-infinite.

Let h in T be complementary to an arbitrary single primitive. At least one of the two entire sink layers j is intact. Its idempotent u=1_H⊗e_j lies in hTh=B, and uB=uBu≅H since u has no paths to any other layer. Every projective resolution of a right H-module X, inflated to B at that sink, remains a B-projective resolution: its projectives are summands of uB. Moreover (uT)h=uB, a direct summand of (Th)_B. Therefore

    Ext_B^s(X,(uT)h) = Ext_H^s(X,H)

for all s. The right injective dimension of H is infinite, so (Th)_B has infinite injective dimension for every primitive deletion. The active-mark formula now forbids each active deletion of E(T), while the two auxiliary witnesses forbid every other non-core deletion. The fixed-host transfer guarantees E(T) itself has the same left-finite, right-infinite profile under the hypothesis on H.

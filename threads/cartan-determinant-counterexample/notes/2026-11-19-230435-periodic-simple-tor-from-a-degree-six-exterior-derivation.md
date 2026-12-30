# Simple Tor from the degree-six old-to-old companions

Date: 2026-11-19T23:04:35+09:00
Agent: /root/transport
Status: proved/agent, unaudited.

This concerns /root's repair of `high-initial-terminal-lower.md`. At each private satellite v on i→v→j the repair adds, for both l=4,5, an output L_l,i⊗DX_j in degree five and an equal output G_vl in degree six. The degree-five operation combines the high initial and terminal lower via their private scalar cut and the old quotient. The degree-six operation has the same interior action and a first self-extension δ at the exterior old site j. The operations are pulled back from the square-zero model used there; every positive operation with a new degree-five or degree-six input is zero. Only the form of the operations into the degree-six targets is needed.

Write T_i for the inflated simple at the original old sink and τ_i:T_i↪X_i for its inclusion. Let D_ij count the physical private sites on i→j (3 increasing, 2 decreasing and 0 on the diagonal). For every n≥1 the enlarged algebra R satisfies

    dim Tor_(9n)^R(D_k T_i,T_j) ≥ ((2D)ⁿ)_ij.

Both ends are simple modules. Thus the new operations on the previous periods still leave infinitely many nonzero simple Tor groups.

To construct the detecting map, keep the ordinary algebra and just the old-to-old degree-six outputs, projecting them onto

    G′_vl=L_l,i⊗D_k T_j

via D_kτ_j. All positive products in the detecting model are zero. The positive modules in the earlier square-zero projection and the degree-five outputs are sent to zero. The only equation for this projection concerns the degree-six operations. Their exterior class after projection is δτ_j in Ext¹(T_j,X_j), which vanishes. Indeed T_j was projective over the original framed algebra; the later directed ordinary enlargements preserve derived Hom between inflated old modules. The sequence 0→T_j→X_j→X_j/T_j→0 consequently lifts δ to a class in Ext¹(X_j/T_j,X_j). Represent that lift on the normalized ordinary bar and pull back at the input module. This gives a representative of δ whose restriction to T_j vanishes strictly. With this representative the G′-projection kills the whole operation pointwise.

For an arbitrary representative, the same projection gives an augmented bar map after the ordinary nullhomotopy: tensor a normalized primitive of the restricted δ with the unchanged interior operation and its old quotient. The latter is a cocycle in the preceding square-zero model. All operations into these coefficient blocks are pulled back along the map to that model and their positive outputs have trivial positive actions. Thus the differential of this primitive is the projected operation, also after pulling back. Equivalently one first changes the representative by the square-zero coefficient change and then makes the strict projection. The upper-triangular change is the identity on pure degree-six words.

Take n consecutive degree-six letters along an arbitrary walk from i to j, recording their physical satellites and labels. At the starting cut of the open bar with right coefficient D_k T_i take a nonzero second cofunctional dual to a class in Ext²(L_l,i,T_i) lifting c_l. At each subsequent interior old cut the module on the incoming right is D_k X and the next left module is L_l. Use a second cofunctional evaluating nontrivially on c_l∈Ext²(L_l,X). The sink-lift calculation of the 16:47:52 old-cut note gives a class in Ext²(L_l,T) which pushes to c_l under τ; hence the chosen cofunctional stays nonzero on this cut after the G′-projection. At the final cut with left coefficient T_j take the scalar cofunctional evaluating nontrivially on τ_j∈Hom(T_j,X_j); its projected cut pairs nontrivially with id_(T_j).

Choose normalized ordinary Tor cycles representing these cut functionals and tensor them across the external factors. Every positive letter is one of the new G's, on which the model has no positive operations. The resulting open bar word is therefore an actual cycle. Its image in the square-zero model has nonzero class in the tensor product of the ordinary cut homologies associated to that physical word. Distinct physical satellites, labels and ordered walks are separate word summands there. Each suspended degree-six letter contributes seven and each old second cut two; there are n of each and a final scalar. The bound follows.

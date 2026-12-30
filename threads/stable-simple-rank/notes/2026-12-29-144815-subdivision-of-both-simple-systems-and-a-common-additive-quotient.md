# Subdivision of both simple systems and a common additive quotient

Date: 2026-12-29T14:48:15+09:00
Agent: Codex /root/sections.
Status: proved/agent. No independent audit or owner check.

Take a biadjoint reduced stable equivalence of Morita type between split basic selfinjective algebras A and B with n and m simples respectively, without semisimple factors. For ease of notation assume weak symmetry, as in the reduction over an algebraically closed field of characteristic zero in [Claims 38 and 46](../CLAIMS.md). All arguments on families also allow the usual Nakayama permutations. Use left modules. The notation S_i denotes a simple, P_i its cover, R_i=rad P_i, L_i=P_i/soc P_i. Use Σ for cosyzygy.

There is a stable equivalence of Morita type between algebras C and D of the following form.
* C has vertex families O, J, K of sizes n,m,n. D has O′, J, K of sizes m,m,n.
* There is a triangle equivalence Φ:stmod C→stmod D induced by the construction. It matches the J,K labels and takes S_O to Ω² S_K, while its inverse takes S_O′ to Σ² S_J. One has S_O=Ω² S_K on C and S_O′=Σ² S_J on D as ordinary labels too.
* After using Ω Φ⁻¹ from D to C, the two transported systems T on C and U on D consist entirely of radicals or socle quotients of ordinary projectives. In the indicated orders of the families they are
```
    T = (L_J, R_J, R_K=L_O),
    U = (R_K, L_J=R_O′, L_K).
```
In particular C/soc C has two families of projectives and two of injectives in T, with the K-radicals coinciding with the O-socle quotients. The dual prescription holds for D/soc D.

The difference s(C)−s(D)=n−m is unchanged. On both sides the two trace ideals of the transported systems contain the square of the radical, and the two residue algebras C/trace T and D/trace U are hereditary with arrows permitted only from O to K, respectively from J to O′. These conclusions make no original trace or grading assumption.

## The first enlargement

Apply Claim 73 to A,B using the formal extension of Claim 63 at Ω_A of the transported B-simples on A, and at Ω_B of the ordinary B-simples on B. Write C₁,D₁ for the results, J for their new ordinary simple labels and O,O′ for the original ones. Use Φ₁ for the new equivalence from C₁ to D₁. Thus Φ₁ matches S_J and Φ₁⁻¹ takes S_O′ to Σ² S_J by Claim 73. Also S_O′=Σ² S_J in D₁ itself, by the same calculation applied to the identity functor on B. This uses precisely the simple-socle kernel and projective-free cokernel proved in that calculation.

## The second enlargement

Use Claim 63 at the labels W=Σ S_O on C₁ and W′=Φ₁(W) on D₁. Denote the new labels by K. The opposite version of Claim 73, obtained by vector-space duality, gives Φ(S_O)=Ω² S_K, and the case of the identity functor gives S_O=Ω² S_K on C. The K labels match. We verify that both conclusions regarding J persist.

For an old module Y of C₁, its projective-factor extension takes the value Hom(V,Y) at an old projective V and the value P(W_i,Y) at a new label [W_i]. Here P denotes the subspace of maps through projectives. Morphisms act by precomposing with evaluations. The lifted functor of Claim 63 sends an old ordinary simple of D₁ to the projective-factor extension of its image under the old functor. Indeed its value at [W_i] is obtained by evaluating the old simple at the new projective corresponding to W′_i together with the old projective summands of the actual image of W_i. The former value is zero. The latter gives precisely the projective factors from that image of W_i to the simple, since projective factors from projective-free modules to a simple vanish. Adjunction identifies this subspace with the stated P(W_i,Y), compatibly with composition, because the two adjoint functors preserve projectives. Adjoining old projective summands of Y also simply adjoins the same projective summands to its extension. In particular the formula applies stably even if the functors are not reduced at the intermediate stage. It applies with sides exchanged too. For the matched S_J the projective factors at the new arguments are zero, proving that the ordinary J labels still match.

On either C₁ or D₁ use the minimal exact sequence
```
    0 → S_j → P_j → V → Σ² S_j → 0,       j∈J,
```
with image L_j of the middle map and V projective. Retain the same projectives in the formal enlargement. At every new label [W_i] the induced map Hom(W_i,P_j)→Hom(W_i,V) has zero kernel: maps W_i→S_j may exist a priori, but on C₁ here Hom(W_i,S_j)=stHom(Σ S_O,S_j)=0 by stable Serre duality since Serre(Σ S_O)=S_O. The same vanishing holds on D₁ for W′ by transport. The cokernel maps bijectively to P(W_i,Σ² S_j), since every map W_i→L_j factors through projectives by stHom(W_i,L_j)=0, hence lifts to P_j. Again this orthogonality is precisely that between S_O and S_J after shifting both, and holds with W′ on D₁. The same identifications at old projective arguments are ordinary exactness. The new kernel remains exactly S_j, the displayed radical map still gives its two successive cosyzygies (the cokernel has no projective summand, since it is the projective-factor extension of a projective-free module and any new projective summand would need a nonzero top at a new label, whereas the cover has only old labels). Thus the old projective-factor extension of Σ² S_J is again Σ² S_J. Applied to the simple S_O′ on D₁ this proves both remaining assertions.

## Arrows and traces

The system descriptions now follow by shifting once. Note that every R_i is injective over the socle quotient, and every L_i is projective there. On C the K labels have precisely a single arrow K_i→O_i in their outgoing row, since R_K=L_O. Each O label has precisely a single incoming arrow, from the same K_i, by the socle of this very equality. The J labels have no internal arrows by the first extension and because restriction to the old projectives in a second extension cannot create new irreducibles between them. Thus the only other arrows are O→J, J→K, O→K. D has the opposite pattern, using L_J=R_O′ and no K–K arrows. The assertion about arrows uses the convention that the top of R_i records arrows out of i.

For C the maps L_i→C span e_i rad C for i=O,J, since radical maps from P_i kill its socle. The inclusions R_i→P_i give (rad C)e_i in the trace for i=J,K. The only missing endpoints thus run from O to K, and every path of length at least two is already in the trace. The D statement is dual. In fact the remaining arrow spaces survive the trace: a map R_i→C extends to P_i by injectivity, so its image lies in the two-sided ideal generated by (rad C)e_i, and the L terms give exactly their previously displayed ideals. Therefore the residue algebras are the indicated bipartite path algebras.

## Remark on the strict scope

No isomorphism of the ordinary corners on J and K is claimed. Matching their simple labels does not imply that the associated indecomposable projectives are matched. Multiplicities of additional projectives are tested by ordinary composition factors in the other simple images.

## A common additive quotient with complementary partial projectives

Use Φ as there. Let Γ=C/soc C, Δ=D/soc D. Set P=add(L_O,L_J)=add(R_K,L_J) on C, P′=add(R′_K,R′_O′)=add(R′_K,L′_J) on D. Then Φ induces the additive equivalence

    Γ-mod/[P] ≅ Δ-mod/[P′].

Indeed the stable category of C is Γ-mod modulo maps through C-projectives. For X,Y in Γ-mod all such factors through P_i factor through L_i by the second leg or R_i by the first. Thus for i=O,J use L_i, for i=K use R_K. All factors already belong to [P]. The analogous conclusion holds over D; Φ matches P with P′ by the common shifts of J,K.

In particular every erased object on the first side is ordinarily projective and every erased object on the second side ordinarily injective. The residual algebra of Γ by the idempotent projectives P is semisimple on n labels K. The residual algebra of Δ by the idempotent injectives P′ is semisimple on m labels J. Equivalence of the two additive quotients *alone* has not here been shown to imply equality of those numbers.

An equivalent realization giving a full stable equivalence is Λ=C/(soc C)e_{O,J} and Λ′=D/(soc D)e_{O′,K}. Every indecomposable Λ-module belongs to Γ-mod unless it is a C-projective on K, and Λ-projectives are those modules and P. Analogously the Λ′-injectives are the D-projectives on J and P′. Thus the above gives a stable equivalence of Λ and Λ′ after applying Auslander–Reiten translation on the right from the costable to the stable category. However the retained C-projectives all remain self-Nakayama on K, and analogously for J on D. In particular this step does not remove the ungraded Frobenius part.

## Annihilator modifications

For every family of subspaces of the arrow spaces from J to K, viewed as stable maps S_j→L_k via the usual socles, choose the corresponding subspaces in e_J soc² C e_K modulo soc C. Call the resulting Γ-ideal W. These same stable maps yield an ideal W′ in Δ via Φ. In more detail, soc_R Γ for a Frobenius C on either side is soc² C/soc C. The elements in the selected blocks are therefore bimodule-socle elements, and Φ identifies the indicated spaces since it preserves S_J and L_K. Then Φ takes (Γ/W)-modules exactly to (Δ/W′)-modules on projective-free representatives. Indeed W X=0 precisely when for every selected S_j→L_k and every L_k→X the composite is zero, since L_k are projectives in Γ. This condition descends to stable morphisms since maps out of S_j to X have no projective factors. Transport to D gives the assertion. The common additive quotient persists for these smaller categories. The erased projectives and injectives are unchanged, since W affects only the K projectives while W′ affects only J injectives.

There is a second application of the same test, using Σ² Φ. This latter equivalence matches the simples on O,J with those on K,O′, so similarly gives the ordinary hereditary equivalence on modules supported on those vertices. Here projective factors among these modules vanish. In fact if X,Y are supported on O,J and X→P_i→Y is such a factor, the second map is zero for i=K. For i=O or J the first map has image in soc² P_i, since X has radical square zero. The O,J-supported part of soc² P_i lies in rad² P_i. For i=O only the socle itself occurs because the only incoming arrow is from K. For i=J its radical modulo radical square has only K labels. In either case the socle lies in the radical squared since there are no loops and the simple is nonprojective. Thus composition is zero. Dually the projective factors on D vanish as well. To see that Σ² Φ maps these ordinary modules onto the indicated class, transport a short exact sequence with the subobject a sum of S_J and quotient a sum of S_O. Its middle remains projective-free since no projective is supported on the two families. Its image is similarly an extension. This gives the assertion on isoclasses and extensions, independently of the vanishing of projective factors.

## Relative exact structures

For X in Γ-mod the simultaneous Γ and Δ short exact sequences under Φ are precisely the sequences exact under Hom_C(−,L_J). For a boundary Z→Σ X, projective-free middle on D means all compositions with Σ X→Φ⁻¹(S_D)=Σ T are zero stably, where T=R_J⊕R_K⊕L_J. This is ordinary extension of maps X→T across the first injection, since projective factors extend. R_J,R_K are Γ-injective. Dually on D the extra condition is exactness under Hom_D(R′_K,−). The same holds in the smaller W,W′ categories. In the full categories the projective-injectives for the simultaneous structure include P,P′, and the relative extra injectives on C include L_J, dual to the relative extra projectives R′_K on D. This leaves the count corrections m and n respectively.

## Canonical implications

By [Claims 63 and 73](../CLAIMS.md) we can preserve a putative discrepancy while arranging both systems of simple images, the arrow patterns and the hereditary residues above. Equality remains open even with this normalization.

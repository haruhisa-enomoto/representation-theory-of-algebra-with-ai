Date: 2026-09-09T11:16:30+09:00
Original audit date: 2026-09-09T11:09:47+09:00
Agent: Codex, independent subagent extension_criterion_audit

# Audit of the fixed torsion-quotient obstruction

**PASS.** The uniform Hom and Ext calculations are correct for every n≥m≥1, in every characteristic. They exclude a corrected detector with its nonzero indecomposable quotient endpoint in the specified F_Σ, even when the nonzero indecomposable kernel endpoint can be any A(n,m)-module. No mathematical repair is required.

For this verdict, a corrected detector means an indecomposable pair U,V with Hom_A(U,V)=0 for which a stable subbimodule of Ext_A^1(V,U) has a top of dimension at least two after quotienting by the two endpoint radical actions. The candidate proves the stronger obstruction that the entire remaining extension bimodule is uniserial. It does not merely calculate the top of the whole Ext space.

I checked [the proof](2026-09-09-111630-fixed-torsion-quotients-can-exclude-every-detector.md) directly. The positive comparison was matched to the explicit one-loop construction cited in claim 55; its previously established detector is used only for that comparison. No computation, classification of representation types, or minimality assertion is an input.

## 1. Algebra and torsion-free category

For traversal-order path multiplication, the nonzero corner spaces of A(n,m) are R_n=k[t]/(t^n) at vertex 1, k at vertex 2, and the bridge span(b,tb,…,t^(m−1)b). Thus A(n,m) has dimension n+m+1 and its right modules are precisely the displayed maps f:X→Y with X an R_n-module and f(t^mX)=0. The bridge can be identified with L_m as a vector space carrying multiplication by t from the source corner. There is no loop action required on Y itself.

For Σ={2}, every module (0,Y) is a sum of copies of S_2. In M=(X,Y,f), the pair (0,Y) is a submodule and contains every submodule supported at vertex 2. It is therefore t_Σ(M). Its quotient is (X,0).

More explicitly, Hom_A(S_2,(X,Y,f))≅Y. Consequently the support torsion-free category consists exactly of modules with Y=0, and is the inflated category mod R_n. Its nonzero indecomposables are L_1,…,L_n by elementary nilpotent-operator decomposition. Both halves have finite indecomposable lists. Every module has its canonical exact sequence

0 → (0,Y) → (X,Y,f) → (X,0) → 0.

This description holds without a minimal representation-infinite hypothesis.

## 2. Hom vanishing tests every kernel endpoint

Fix V=(L_i,0), with 1≤i≤n, and let U be arbitrary. A morphism U→V consists of an R_n-map a:U_1→L_i and the zero map U_2→0. The arrow-commutation equation is automatically satisfied, so

Hom_A(U,V)=Hom_Rn(U_1,L_i).

If U_1≠0, choose a surjection U_1→k and an injection k→L_i. Their composite is nonzero. This uses the unique simple R_n-module and does not depend on the arrow map of U or on an extension presentation of U.

Thus Hom_A(U,V)=0 if and only if U_1=0. If U is also nonzero and indecomposable, it must be S_2. In particular the proof has not restricted U in advance to the original torsion category: membership there, and then simplicity, is forced by Hom vanishing.

## 3. Ext from the projective cover

The right projective P_1=e_1A has source R_n, target L_m, and arrow the quotient R_n→L_m. Its map to V=(L_i,0) is the source quotient and the zero target map. The kernel K_i has source t^iR_n, target L_m, and arrow image t^iL_m.

This map is a projective cover: its source kernel is contained in tR_n because i≥1, and the whole target component of P_1 belongs to its radical. The calculation also remains valid at i=n, where the source component of K_i is zero.

An A-map K_i→S_2 is exactly a linear functional on L_m that vanishes on t^iL_m. Therefore

Hom_A(K_i,S_2)=D(L_m/t^iL_m).

Also Hom_A(P_1,S_2)=0, either by the surjective arrow of P_1 or by Hom_A(e_1A,S_2)≅S_2e_1=0. The long exact sequence for the cover gives

Ext_A^1(L_i,S_2) ≅ D(L_m/t^iL_m) ≅ D L_ell,

where ell=min(i,m). There is no omitted contribution from the source component of the kernel: a map to S_2 is zero at vertex 1, and the only condition on its vertex-2 functional is precisely vanishing on the arrow image.

## 4. Endpoint actions and the subbimodule obstruction

End_A(L_i)=k[t]/(t^i). Multiplication by t on L_i lifts to the endomorphism of P_1 that multiplies both its source R_n and its target bridge L_m by t. It preserves K_i. Precomposition with its restriction to K_i sends a functional on L_m/t^iL_m to its composite with multiplication by t.

The right endpoint action on Ext is therefore the dual of the single nilpotent Jordan block on L_ell. It factors through k[t]/(t^i), since ell≤i. This verifies the claimed natural action, not just the vector-space dimension.

The resulting right module D L_ell is uniserial of length ell. Its annihilator is (t^ell), and it is isomorphic to the usual cyclic length-ell module. The left endpoint ring End_A(S_2)=k acts by scalars, so its bimodule submodules are exactly these right-module submodules. Every nonzero one is a uniserial cyclic module whose quotient by its right radical action is one-dimensional. The left endpoint radical is zero.

Hence no stable subbimodule has the two-dimensional radical quotient required for a corrected detector. This excludes all pairs with V an indecomposable of the fixed F_Σ and U any nonzero indecomposable A-module. The conclusion is stronger than saying that the whole Ext top has dimension one: it also rules out the refinement using stable subbimodules.

The boundary cases cause no exception. For i=1 the extension bimodule has length one; for i≥m it has length m; and for i=n the zero source kernel of the projective cover still gives exactly the same formula.

## 5. Positive comparison and precise scope

The comparison matches `threads/multiplicative-basis-conceptual-proof/notes/2026-09-09-102525-one-loop-extension-detectors-and-inflation.md`: the algebra presentation and endpoint lengths appear at lines 9–26; the length-8q families at lines 84–87; and inflation to n≥4,m≥3 at lines 91–99. I used these passages to check the comparison's identity and scope, rather than treating a catalog status or a previous audit verdict as a new proof.

That construction has U=(L_2,0) and a quotient endpoint V with a nonzero vertex-2 space. Thus V lies outside this F_Σ, exactly as the obstruction forces. Its existing detector makes the negative statement nonvacuous when n≥4 and m≥3. In particular the A(4,3) comparison concerns a distributive representation-infinite algebra with a known detector; it does not assert that A(4,3) is minimal representation-infinite.

The candidate therefore refutes the extra requirement that a final quotient endpoint remain in this original finite torsion-free category in an extraction principle applying to such finite torsion decompositions. It does not refute the active universal detector proposal, nor does it establish failure of that extra requirement within the narrower minimal-infinite class. It also does not show that every support cut fails; choosing another support torsion pair is left open.

The final universal-extension observation is correct. In every extension of a nonzero L_j by copies of S_2, the source space of the middle term is L_j. It is therefore nonzero, independently of the extension class. The preceding Hom calculation gives a nonzero map from that middle term to every L_i in F_Σ. Universal extension cannot change this source-space obstruction for the fixed cut. Any indecomposable summand with nonzero source obeys the same obstruction; a summand with zero source is S_2 and is already covered by the Ext calculation.

## Repairs and disposition

There is no required mathematical repair. For a standalone durable version, define “corrected detector” on first use and replace the unspecific reference to the one-loop construction with the exact note link above. These are reference and terminology improvements, not changes to the result.
The durable proof incorporates both suggestions.

The auditing agent created only its scratch report. The lead preserved that
report here and incorporated the two terminology and reference suggestions
into the durable proof. No computation or manuscript edit was part of the audit.

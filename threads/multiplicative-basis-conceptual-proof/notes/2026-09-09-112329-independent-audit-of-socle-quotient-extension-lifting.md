Date: 2026-09-09T11:23:29+09:00
Original audit date: 2026-09-09T11:21:03+09:00
Agent: Codex, independent subagent extension_criterion_audit

# Audit of extension activation over a socle quotient

**PASS.** The exact sequence, its endpoint actions, the projective-cover description of its image, and the added obstruction map to Ext_B² are correct. The barbell example correctly has a uniserial old part and a uniserial new quotient inside a nonuniserial four-dimensional extension bimodule. No mathematical repair remains outstanding.

The lead made the finite-dimensional module convention explicit and added the second-extension obstruction during the audit. I reread the corrected opening and the entire added passage before finalizing this report. The first exact sequence itself is more general, but the finite-quotient argument is being audited in the stated finite-dimensional setting.

I checked [the proof](2026-09-09-112329-socle-quotients-and-the-extension-lifting-obstruction.md) directly. The barbell calculation below is independent of its representation type or minimality. No classification or computation is an input. No universal common-annihilator or universal-detection claim is proved by this audit.

## 1. Definition and normalization of activation

Let 0→U→M→V→0 represent an A-extension of B=A/I-modules. Multiplication by the specified u sends M into U because VI=0. Replacing a lift m of v by m+x, with x∈U, does not change mu because UI=0. Thus it defines a linear map V→U.

This map kills VJ. Indeed, an element of VJ can be written as a sum of v_j a_j with a_j∈J; choose lifts m_j and multiply their corresponding sum by u. Every term m_j a_j u vanishes because JI=0. The relation u=eu makes the map depend only on the e-component of the top. The relation u=uf places its image in Uf, and IJ=0 makes that image annihilated by J. Hence the target is exactly

Hom_k(top_e V,soc_f U).

Changing the extension representative by an equivalence fixes this map, because the equivalence is A-linear and fixes the endpoint U. Replacing u by c u scales the map by c. The chosen generator therefore gives precisely the stated scalar normalization.

## 2. Exactness and actual endpoint actions

The map is zero if and only if multiplication by u on M is zero, equivalently MI=0. In that case the middle term is a B-module, so the extension comes from Ext_B^1(V,U). Conversely every B-extension has zero activation.

Inflation on Ext^1 is injective: the endpoints and middle terms of the inflated B-extensions are B-modules, and an A-linear equivalence between them is automatically B-linear. The same observation applies to an A-linear splitting.

For the Baer sum, pullback along the diagonal V→V⊕V and pushout along addition U⊕U→U add the two u-actions. Scalar pushout scales them. This verifies linearity without relying on a chosen projective presentation.

If a∈End_A(U) and b∈End_A(V), pushout postcomposes the activation with the action of a on soc_f U, and pullback precomposes it with the action of b on top_e V. These are the actual induced maps on those spaces. They are not asserted to factor through the residue fields of the endpoint endomorphism algebras. This proves the bimodule assertion and the displayed exact sequence. Exactness at the last displayed Hom space does not mean surjectivity onto it; the candidate correctly makes no such assertion.

## 3. Projective-cover formula

Let P→V be a minimal A-projective cover with kernel K⊆PJ. Since VI=0, one has PI⊆K. Also KI⊆PJI=0, so K is itself a B-module.

The quotient P/PI is B-projective because the quotient of each summand e_iA is e_iB. Its kernel over V is K/PI. It is still a projective cover: rad B=J/I and K/PI⊆PJ/PI=rad_B(P/PI).

Fix the primitive system containing e and f. The multiplication map identifies

((P/PJ)e)⊗_k I → PI,  [p]⊗u' ↦ p u'.

It is well defined because JI=0. It is an isomorphism: on a primitive projective e_iA, the I-multiple is zero unless e_i=e, and for e_i=e it is exactly I. The cover identifies P/PJ with V/VJ, giving PI≅top_e V⊗_k I. As a right A-module, I is S_f, with generator u. Therefore

Hom_A(PI,U) ≅ Hom_k(top_e V,soc_f U).

The long exact sequences for the A-cover and the B-cover give respectively

Ext_A^1(V,U)=Hom_A(K,U)/res Hom_A(P,U),

Ext_B^1(V,U)=Hom_B(K/PI,U)/res Hom_B(P/PI,U).

Every map P→U vanishes on PI because UI=0, and Hom_A(P,U)=Hom_B(P/PI,U). The kernel of restriction Hom_A(K,U)→Hom_A(PI,U) is exactly Hom_B(K/PI,U). Quotienting these statements by the common restrictions from P proves the claimed exact sequence again, with last image precisely the maps PI→U that extend to K→U.

For the sign check, represent the pushout of g:K→U by

M_g=(U⊕P)/{(g(k),−k):k∈K}.

The lift represented by (0,p) satisfies (0,p)u=(0,pu)=(g(pu),0). Thus activation is the positive restriction g|PI with this standard convention. No hidden minus sign changes the endpoint action.

If two lifts of an endomorphism of V to P differ by d:P→K, then d(PI)=d(P)I⊆KI=0. They induce the same map on PI. Through the displayed multiplication isomorphism that map is exactly the induced endomorphism of top_e V, tensored with the identity on I. This verifies the claimed lift independence and the contravariant endpoint action.

## 4. The added second-extension obstruction

Because KI=0, the sequence 0→PI→K→K/PI→0 lies in mod B. Applying Hom_B(−,U) gives an exact segment

Hom_B(K,U) → Hom_B(PI,U) → Ext_B¹(K/PI,U).

The B-projective cover sequence 0→K/PI→P/PI→V→0 gives a dimension-shifting isomorphism Ext_B¹(K/PI,U)≅Ext_B²(V,U), since the two intervening positive Ext groups from P/PI vanish. Compose these maps to obtain ∂_I.

By the restriction calculation already checked, the image of a_I is the image of the first map in this segment. Thus im a_I=ker ∂_I. This proves exactness through the Hom term of

0→Ext_B¹(V,U)→Ext_A¹(V,U)→Hom_k(top_e V,soc_f U)→Ext_B²(V,U).

The source two-extension is exactly 0→PI→K→P/PI→V→0: the kernel of K→P/PI is PI, and its image is the kernel of P/PI→V. The connecting map from Hom_B(PI,U) first pushes out the short exact sequence ending in K/PI, and dimension shifting splices it with the projective-cover sequence ending in V. Consequently the description of ∂_I as pushing out this two-extension is correct with the usual Yoneda convention.

An endomorphism of V lifts to P and induces compatible maps on PI, K, K/PI, and P/PI. These are maps of both B-exact sequences. The map on PI is the intrinsic top action already checked, so naturality of the two connecting maps gives precisely the right endpoint action on Ext_B². Postcomposition or pushout in U gives the left action. Changing lifts does not change this result. Changing the minimal projective cover gives an isomorphic cover over V, inducing the identity on the identified top tensor I, so the resulting obstruction is independent of that choice as well.

If Ext_B²(V,U)=0, this exactness makes a_I surjective. This is a sufficient condition, not a necessary one. No exactness at Ext_B², surjectivity onto Ext_B², or later term is required or inferred. The inserted paragraph respects these limits.

## 5. Why surjectivity is a genuine limitation

There can be maps PI→U that do not extend to K→U. The target dimensions alone do not determine the new extension directions.

For a direct illustration even with Hom(U,V)=0, take the two-vertex algebra with a loop t at 1, an arrow b:1→2, and relation t²=0. Let I=k tb, U=S_2, and V=S_1. The ideal I satisfies all the initial socle-line assumptions. The target Hom_k(top_1 V,soc_2 U) is k. Yet every extension of S_1 by S_2 has one-dimensional source space, where the square-zero operator t is zero. Hence tb acts as zero on every middle term and activation is the zero map. No representation-type assertion about this example is needed.

This confirms the candidate's precise distinction between an embedding of Ext_A/Ext_B into the Hom space and an equality with that entire space.

## 6. The finite-quotient consequence

Keep the candidate's later hypotheses: k algebraically closed, B representation-finite, and U,V nonzero indecomposable B-modules with Hom_A(U,V)=0. Inflation does not change their endomorphism rings, indecomposability, or Hom spaces.

The fixed-endpoint orbit consequence is applicable in exactly this scope. Its mechanism can also be checked directly. A nonzero extension between these endpoints has indecomposable middle term: every endomorphism of that middle term preserves U because Hom(U,V)=0. An idempotent consequently induces idempotents 0 or 1 on each indecomposable endpoint. Unequal endpoint values would force the extension class to be zero; equal values leave only the zero or identity middle idempotent, because a map with zero endpoint values factors through V→U and squares to zero.

If the finite endpoint bimodule Ext_B^1(V,U) were nonuniserial, it would contain a subbimodule with top dimension at least two. One way to see this is to take the sum of two incomparable submodules: its quotient by their intersection is a direct sum of two nonzero modules, and therefore has a quotient consisting of two copies of the unique simple module of the local split endpoint tensor algebra. Endpoint automorphisms act by scalars on that top. Distinct lines in a two-dimensional top thus give infinitely many endpoint-automorphism orbits. Under Hom separation, an isomorphism of middle terms must induce endpoint automorphisms, so those orbits yield infinitely many indecomposable B-middle terms of the same dimension. This contradicts representation finiteness.

Therefore the old Ext_B bimodule is uniserial, including the zero case. If a detector subbimodule for A were entirely inside ker a_I, it would lie in this uniserial old part and could not have a two-dimensional top. Thus a detector with these fixed annihilated endpoints must have nonzero activation, indeed nonzero activation on its detector subbimodule. If top_e V=0 or soc_f U=0, the old and full extension spaces agree and no such detector exists.

The finite list of B-indecomposables gives a finite list of possible endpoint pairs, but it proves neither existence of a successful pair nor existence of a common annihilating socle ideal for some universal detector. The non-surjectivity issue remains even for candidate pairs with both indicated vector spaces nonzero.

The indecomposability assertion for nonzero classes retains the preceding hypothesis that U and V are indecomposable. It does not need minimality of A; minimality is an extra, harmless hypothesis in the candidate's sentence. Nonzero activation means precisely that I does not annihilate the middle term. It makes no statement about annihilation by other ideals and therefore does not imply faithfulness.

## 7. Direct barbell verification

Use the stated algebra with loops α²=γ²=0, arrows β:1→2 and δ:3→2, and I=kγδ. This is a one-dimensional ideal killed by the radical on both sides. Here e=3 and f=2.

The endpoints U=(R_2,R_2,0;β=id) and V=(0,0,R_2) are annihilated by I and have Hom(U,V)=0 by their disjoint vertex supports. The identity β identifies the two endomorphism components of U, giving End(U)=R_2; also End(V)=R_2. Both endpoints are indecomposable.

Every extension has its vertex spaces and all maps other than δ fixed. It is therefore determined by an arbitrary linear map g:R_2→R_2 on δ. Equivalence fixing the endpoints cannot change g, because at each vertex one of the two endpoint spaces is zero. Hence the full extension bimodule is E=Hom_k(R_2,R_2), with left action g↦t g and right action g↦g t.

The quotient relation γδ=0 is precisely g t=0. Thus the old Ext_B part is the subspace of maps vanishing on t. It has basis consisting of the maps 1↦1 and 1↦t, both sending t to zero. The left radical carries the first to the second and kills the second. The right radical kills both. This is a two-dimensional uniserial bimodule.

Evaluation g↦g(t) is onto R_2 and has exactly that kernel. Since vertex 2 is a sink, soc_2 U=U_2=R_2 as a vector space, with its regular left End(U)-action. Also top_3 V=k, with the right endpoint radical acting as zero. Evaluation is consequently precisely the activation map into Hom_k(top_3 V,soc_2 U). The new quotient is another two-dimensional left-uniserial bimodule with zero right radical action.

This surjectivity also agrees with the added criterion: over B the cover e_3B→V has kernel S_2, which is projective because vertex 2 is a sink. Hence Ext_B²(V,U)=0 for this pair.

Finally let g_0 send 1 to 0 and t to 1. The four maps

g_0,  t g_0,  g_0 t,  t g_0 t

are the four independent matrix units in the basis 1,t. This identifies E with the regular module of k[α,γ]/(α²,γ²). Its radical has dimension three and its radical square has dimension one, so the first radical layer has dimension two. Thus E is nonuniserial despite the two uniserial pieces just computed. This verification holds in characteristic two as well and uses no classification or minimality statement.

## Disposition

The mathematical assertions pass, including the added ∂_I map and the criterion Ext_B²(V,U)=0 for surjectivity of activation. The finite-dimensional scope clarification is present in the candidate and has been verified. In a durable version it would also help to link the exact fixed-endpoint orbit result and the previously established barbell pair, while retaining the direct calculations supplied here.

The last image must remain described as a restriction image, not the full top-to-socle Hom space. The hypotheses UI=VI=0 are essential to the stated construction, and the existence of a universal pair with a common annihilating ideal remains unproved.

The auditing agent created only its scratch report. The lead preserved that
report here, added the exact evidence links, and retained the directly checked
non-surjectivity illustration. The lead also checked the dimension shift and
actual endpoint actions. No computation or manuscript edit was involved.

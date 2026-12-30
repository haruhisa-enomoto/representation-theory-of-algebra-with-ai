# Independent audit of the Guo complement counterexample

Date: 2026-09-11T13:55:04+09:00
Audit completed: 2026-09-11T13:52:24+09:00
Agent: /root/last_layer_audit
Status: PASS, proved/agent, for the revised M-based proof with the completion justification below. The optional infinite-complement conclusion also passes separately.

Audited candidate: the revised M-based proof, with the completion repair below; incorporated by /root into the [durable proof](2026-09-11-135504-guo-infinite-complement-counterexample.md). The audit was frozen in scratch before promotion. The ordinary-versus-traversal endomorphism algebra B is removed from the proof.

## Verdict and required clarification

Over C, the construction supplies a 2-rigid good completed 4-Calabi–Yau dg algebra with a liftable almost complete 2-cluster-tilting object having at least four complements. Thus it refutes the exact formal conjecture, which predicts three. The stronger conclusion of infinitely many complements is also justified.

The initial sentence identifying completion by tensor-length bounds alone did not yet justify passage to the completed good quiver model, whose degree-zero paths are also completed. This audit supplies a complete positive-weight argument in §3. It is part of the certified proof, not an unresolved assumption. The finite endomorphism-algebra convention issue is eliminated by working directly with M throughout §5.

This is a mathematical and source-scope audit. It does not certify publication novelty or the completeness of the independent forward-citation search. No QPA computation is used as a proof premise.

## 1. Exact source and conventions

Lingyan Guo, *Almost complete cluster tilting objects in generalized higher cluster categories*, arXiv:1201.1822v1, `source/arxiv-source.tex`:

- Lines 2211–2217 formally state the conjecture for m-rigid good completed deformed preprojective dg algebras with finite-dimensional H^0.
- Lines 2065–2071 define m-rigidity using continuous/pseudocompact Hochschild homology: HH_0=l and HH_p=0 for 1≤p≤m−1.
- Lines 1112–1121 give the good-model requirements: base arrow degrees in [−m/2,0] and a reduced potential of degree 1−m and length at least three.
- Lines 693–708 define almost complete and liftable; liftability requires a summand deletion from some basic silting object, without a fundamental-domain restriction.
- Lines 329–351 give the smoothness, connectivity, H^0-finiteness, and bimodule Calabi–Yau assumptions and the completed Ginzburg Calabi–Yau theorem.

Here m=2. Guo's 2-cluster-tilting convention is the 3-cluster-tilting convention of Iyama–Yang and Hanihara–Iyama: self-Hom vanishes in shifts one and two. All finite modules are right modules, and paths multiply in traversal order. Dg endomorphisms multiply by ordinary composition, so RHom(Z,−) takes values in right modules over REnd(Z).

## 2. Independent finite-algebra and Hochschild checks

Let A=CQ/(ab) for the oriented triangle 1→2→3→1 with arrows a,b,c. Word reduction gives the nine-element basis in the candidate. The right projectives have bases

    P1=(e1,a), P2=(e2,b,bc,bca), P3=(e3,c,ca).

The radicals are rad P1≅S2, rad P2≅P3, and rad P3≅P1. This gives the stated simple projective dimensions (2,1,1) and global dimension two.

The map P1→P3 taking e1 to c is injective with quotient S3. Every map P1→P2 is a multiple of bc and factors through P3→P2, e3↦b; every map P1→P3 is a multiple of c. Therefore this is a minimal left add(P2⊕P3)-approximation.

For T=S3⊕P2⊕P3, the only positive self-Ext groups needing a check have first argument S3 and degree one. Applying Hom(−,P2), Hom(−,P3), and Hom(−,S3) to 0→P1→P3→S3→0 gives zero in all three cases: the relevant maps onto Hom(P1,P2) and Hom(P1,P3) are respectively b↦bc and id↦c, while Hom(P1,S3)=0. The sequence also recovers P1 from T. Hence T is the asserted tilting module.

For M=P3/soc P3, the map P2→P3 given by ca has image soc P3≅S2 and kernel rad P2≅P3. Thus

    0→P3 --b→ P2 --ca→ P3→M→0

is its actual terminal minimal resolution. Applying Hom(−,M) gives terms C,0,C, proving

    End_A(M)=C, Ext_A^2(M,M)=C,
    Ext_A^i(M,M)=0 for all i≠0,2.

Also Hom(P2,M)=0, Hom(P3,M)=C, Hom(S3,M)=0. In the resolution of S3, the map Hom(P3,M)→Hom(P1,M) is an isomorphism, since c acts as the identity in M. Therefore RHom_A(T,M) is concentrated in degree zero and supported only at the third summand of T.

The single relation ab has no self-overlap. The standard vertex/arrow/relation bimodule resolution consequently terminates in degree two. The degree-two Hochschild cochain group is e1Ae3=0; hence HH^j(A)=0 for j≥2.

Tracing that same resolution gives dimensions 4,2,1 in homological degrees 0,1,2. Bases are exactly those in the candidate, and the differentials, with compatible signs, are

    (ab)⊗c ↦ a⊗bc+b⊗ca,
    a⊗bc ↦ −bca, b⊗ca ↦ bca.

Thus HH_0(A)=C^3 and HH_j(A)=0 for all j>0. No additional cycles or chain generators were omitted: the reverse path for c would lie in e1Ae3, which is zero.

## 3. Ordinary and completed good models

Choose the finite projective A-bimodule model Θ=A^![3] obtained by dualizing the displayed length-two bimodule resolution. It is concentrated in degrees −3,−2,−1. The ordinary completion Π_ord=T_A(Θ) is therefore nonpositive, locally finite, and has H^0=A. For each fixed cohomological degree only finitely many tensor lengths occur, and each such term is finite-dimensional.

The quasifree dg model of A has a,b,c in degree zero and ρ:1→3 in degree −1, with dρ=ab. Its augmentation to A is a quasi-isomorphism because ab has no self-overlap. This is the same elementary non-overlap resolution underlying the finite bimodule calculation.

Keller, *Deformed Calabi–Yau completions*, arXiv:0908.3499v5, `source/arxiv-source.tex`, Proposition `CY-completion-htfp` at lines 2558–2596, applies to this quasifree dg model with nonzero differential. It gives opposite arrows and vertex loops with potential

    W=Σ(−1)^|α| α* dα=−ρ*ab

in the corresponding convention. Morita invariance at lines 1685–1695 identifies this ordinary quiver model with Π_ord. The opposite degrees are −2−|α|, and loops have degree −3. This meets Guo's good-model conditions for m=2.

To pass to Guo's completed model, put a,b,c in auxiliary weight one, ρ in weight two, their opposite arrows in weights two,two,two,one respectively, and the vertex loops in weight three. All weights are positive. Every differential preserves this weight: W has weight three, dρ=ab has weight two, and a vertex commutator has weight three.

Let G_w be the weight-w complex of the ordinary quiver dg algebra. Each G_w is finite-dimensional. The ordinary algebra is the direct sum of the G_w, while the completed algebra is their product, degree by degree. The weight completion and arrow-ideal completion coincide because all generator weights lie between one and three.

The cohomology of the ordinary algebra is locally finite by its identification with Π_ord. Hence for each cohomological degree i only finitely many weights have nonzero H^i(G_w). Products of vector spaces are exact, so

    H^i(Π_hat)=∏_w H^i(G_w)=⊕_w H^i(G_w)=H^i(Π_ord).

Thus ordinary-to-completed is an actual quasi-isomorphism. Guo's completed good-model theorem supplies the required topological smoothness and Calabi–Yau structure directly; no unsupported transfer of a merely weak Calabi–Yau class into continuous cyclic theory is needed.

The perfect categories agree under this quasi-isomorphism. If continuous dg modules are used for the completed presentation, finite free dg modules and their Hom complexes have the same maps as in the ordinary setting: such maps are matrices over the completed algebra and are continuous. Passing to finite cones and summands therefore gives the same perfect category. The finite-dimensional subcategories are generated by the three simple H^0-modules by bounded truncations, and those simples are perfect on both sides. Consequently the actual cluster quotients agree as well.

## 4. Continuous Hochschild homology and 2-rigidity

For the ordinary tensor algebra T_A(Θ), the two-term relative tensor bimodule resolution gives the Hochschild trace triangle. Its tensor-length-zero part is the Hochschild complex of A. At length r≥1 both terms identify with

    C_r=Θ^(⊗_A^L r)⊗_(A^e)^L A,

and the connecting morphism is the difference between the identity and cyclic rotation. Its cone has terms C_r and C_r[1].

For r≥2, C_r belongs to D^≤−r, since A and A^e are ordinary algebras and derived tensor preserves the stated upper bounds. Thus these lengths cannot contribute to H^0 or H^(−1).

For r=1, finite bimodule duality gives

    C_1≅RHom_(A^e)(A,A)[3].

The vanishing HH^{≥2}(A)=0 proved above means C_1 belongs to D^≤−2. Therefore its cone likewise contributes neither H^0 nor H^(−1). In particular the argument does not require cyclic rotation to be literally the identity at length one.

It follows that HH_0(Π_ord)=C^3 and HH_1(Π_ord)=0.

The positive auxiliary weight also handles continuous Hochschild homology. Relative normalized bar chains over l=C^3 inherit this weight. Every reduced bar factor has positive weight, so bar length is bounded by total weight. For fixed weight the ordinary and continuous chain complexes are identical finite constructions. The ordinary Hochschild complex is their direct sum and the continuous Hochschild complex their product. Since ordinary HH_0 is exactly the weight-zero copy of l and ordinary HH_1 vanishes, taking products introduces no new homology in these degrees. Hence

    HH_0^cont(Π_hat)=C^3, HH_1^cont(Π_hat)=0.

This is precisely Guo's 2-rigidity, with the required completed homology theory. The sum/product comparison is justified independently of the tensor-length decomposition used for the original calculation.

## 5. The simple after silting mutation and idempotent reduction

The map P1Π→P3Π remains the same minimal left approximation because its degree-zero Hom spaces are computed in H^0Π=A. Thus Z=T⊗_A^LΠ is a basic silting mutation of Π. Its image is a 3-cluster-tilting object in the modern convention. Deleting the third summand gives Y=π(Z1⊕Z2), which meets Guo's exact definition of liftable almost complete.

Let Γ=REnd_Π(Z) with ordinary composition. The equivalence RHom_Π(Z,−) is a right-module equivalence. Adjunction and §2 show that the inflated finite module M is carried to the third simple S of Γ. This proof uses no presentation or opposite convention for End_A(T).

The split Ext formula has an exact primary reference: Keller 0908.3499v5, `source/arxiv-source.tex`, lemma `cy-completion-morphisms-between-restrictions`, lines 1723–1768, especially part (b). It states

    RHom_Π(U,V)≅RHom_A(U,V)⊕D RHom_A(V,U)[−4]

under exactly the smoothness and finite-dimensional hypotheses here. Its proof uses the two-term relative tensor resolution; the comparison map is zero because Θ acts trivially on both inflated modules. In particular

    Ext_Γ^*(S,S) has dimensions (1,0,2,0,1)

in degrees zero through four and vanishes elsewhere.

The algebra Γ is connective since Z is silting; its H^0 is finite-dimensional and basic with the three indicated primitive vertices. Degree-one Ext in its standard heart equals degree-one derived Ext, so the third vertex has no ordinary loop. On taking the derived quotient R=Γ//(e1+e2),

    H^0R=H^0Γ/(H^0Γ(e1+e2)H^0Γ)=C.

For clarity, the no-loop argument is enough: after deleting the other vertices, the radical of this one-vertex finite algebra has zero quotient by its square, and hence is zero by nilpotence.

Derived restriction from R to Γ is fully faithful and its image consists of modules on which the deleted projective summands act acyclically. It contains S. Thus the remaining simple k of R satisfies

    Ext_R^*(k,k)=(C,0,C²,0,C)

and in particular Ext_R²(k,k)=C².

The quotient is connective and has a Hom-finite perfect category by silting reduction, hence is locally finite. It is also smooth and bimodule 4-Calabi–Yau. One may verify this last assertion directly: Γ→R is a dg localization, R⊗_Γ^L R≅R, and base-changing the finite perfect bimodule resolution and its duality gives R^!≅R[−4].

Iyama–Yang, arXiv:1408.2678v3, `source/arxiv-source.tex`, lines 1933–1971, identifies the cluster quotient of the silting reduction with the Calabi–Yau reduction by add Y. Lines 346–359 give the cluster-tilting correspondence. These are the required actual reductions, not just numerical correspondences.

## 6. At least four complements

In C_R, the objects R,R[1],R[2],R[3] are indecomposable 3-cluster-tilting objects with endomorphism ring C. Rigidity separates pairs whose shift differences are one or two.

Suppose R[3]≅R. The comparison from perfect to cluster Hom is an isomorphism for Hom(R[i],R), i≥0; see Hanihara–Iyama 2508.12836v2, `source/correspondence.tex`, lines 889–900, and its application at lines 1936–1972. Periodicity and rigidity then give

    dim H^(−i)R = 1 if 3 divides i, and 0 otherwise.

A lift of the period is represented by a cycle t of degree −3 in R. Every power has nonzero image in the cluster category, hence gives a nonzero cohomology class. Therefore the algebra morphism C[t]→R induces an isomorphism in every degree and is a quasi-isomorphism. Here C[t] is the associative one-generator dg algebra; it is not being subjected to an odd graded-commutativity relation.

Its augmentation module has Ext only in degrees zero and four, as the two-cell resolution with generator in degree −4 shows. Thus its Ext² vanishes, contradicting Ext_R²(k,k)=C².

The four objects are therefore pairwise nonisomorphic. Under the reduction correspondence, each supplies one indecomposable complement to Y. The Hom-finite Krull–Schmidt quotient by add Y identifies indecomposable objects outside add Y with their nonzero images, so the count is a count of actual distinct complements. Equivalently they are realized by successive silting mutations with Z1⊕Z2 held fixed.

This proves the minimum counterexample independently of the next section.

## 7. Separate audit of infinitely many complements

The complete Ext calculation in §5 shows that the minimal strictly unital A-infinity model E of RHom_R(k,k) has components only in degrees 0,2,4, with dimensions 1,2,1. For l≥3, an l-ary product on positive-degree inputs has output degree at least 2l+2−l=l+2>4. It is therefore zero. Strict unitality handles inputs from degree zero. Thus the model is formal as an augmented A-infinity algebra.

Relative 4-Calabi–Yau duality gives a nondegenerate symmetric pairing in degree two. The inflation Ext_A^*(M,M)→Ext_Π^*(M,M) is multiplicative and split by restriction to A. Its nonzero degree-two element squares to zero because Ext_A^4(M,M)=0. It remains a nonzero isotropic vector after the equivalences and fully faithful restriction to R.

Over C, a two-dimensional nondegenerate symmetric form with a nonzero isotropic vector has a hyperbolic basis. Consequently

    E≅C[x,y]/(x²,y²,xy−yx), |x|=|y|=2.

Koszul double duality applies to the connective locally finite R with H^0R=C; Fushimi 2409.08842v2, `source/main.tex`, lines 904–929 and 1191–1201, gives the needed equivalences and double-dual identification. Since the positive model E is finite and has E^1=0, its ordinary cobar dual is locally finite and no completion ambiguity occurs. Hence R is quasi-isomorphic to

    C⟨p,q,t⟩, |p|=|q|=−1, |t|=−3, dt=pq+qp.

The relation pq+qp has a leading word with no self-overlap. An explicit convergence-safe proof is as follows. Give p,q auxiliary weight one and t weight two. For each fixed total weight, expand t as pq and filter by the number of p-before-q inversions of the expanded word. The pq term of dt preserves this filtration and the qp term lowers it. Each fixed-weight filtration is finite. In the associated graded, dt=pq. For a fixed expanded word, the possible contractions of occurrences of pq to t give a tensor product of two-term complexes. The occurrences cannot overlap, so this complex is contractible if there is any occurrence. The survivors are exactly q^i p^j, all in filtration zero. The spectral sequence therefore collapses and the quotient map induces an isomorphism on cohomology. This identifies the dg algebra with the graded skew polynomial plane

    C⟨p,q⟩/(pq+qp).

Its PBW basis is q^i p^j, i,j≥0, so dim H^(−n)R=n+1. Any positive period of the canonical object in C_R would force these dimensions to be periodic by the same comparison of negative Hom. This is impossible. All shifts of R are therefore pairwise nonisomorphic, and their lifts give infinitely many complements to Y.

## Handoff

Both the minimum refutation and the stronger infinite-complement theorem pass with the completion repair recorded here. The numerical B presentation is auxiliary and is not an input. Publication novelty and campaign eligibility remain subject to the lead's separate literature checks.

No subagents were spawned. No canonical records, source originals, computation outputs, ledgers, claims, or Git state were edited. The lead subsequently promoted this frozen audit and incorporated its repairs into the durable proof; mathematical audit text and agent provenance are preserved.

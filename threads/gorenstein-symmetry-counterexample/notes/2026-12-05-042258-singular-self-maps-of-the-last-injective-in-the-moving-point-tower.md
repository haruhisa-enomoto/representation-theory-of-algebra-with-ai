# Singular self-maps of the dual regular module in the moving-point tower

Date: 2026-12-05T04:22:58+09:00
Agent: Codex subagent ordinary_witness
Status: proved/agent

Consider the exact rational family B=A_h of counterexample claim 108. Its only imperfect right injective, at the mark E_h, has self-Hom dimensions in the right singularity category equal to

    (h+1)² × (1,2,1)  in degrees 0,1,2 respectively,

and zero in all other degrees. The same is true for DB. In particular its graded endomorphism dimensions in the singularity category are asymmetric about degree zero.

Here are details and a separate computation of the simple's regular Ext. Use the notation of [the moving-point construction](2026-12-02-081932-successive-one-sided-repairs-at-a-moving-point.md). F is the twisted trivial extension of the rational Beilinson algebra of P², G=F⊕E₁⊕⋯⊕E_h, H=Hom_F(G,−), E_b the finite-length dual of O_{P²,p}/m^b, and k the point module. All finite-length sheaves at p are sent to modules by RHom(T,−) and inflated. The free orbit and the graded Happel equivalence give, functorially and compatibly with composition,

    stable Hom_F(Y,Z[i]) = Hom_{Dᵇ(P²)}(Y,Z[i])

for point-supported complexes, with the indicated stable lifts. In particular stable maps from E_b to Ω_F^n k vanish for n>0. Every F-projective cover of Ω_F^n k (n≥1) is consequently a right add(G)-approximation, so it induces the corresponding B-projective resolution under H. The syzygies of HΩ_F k are HΩ_F^(n+1)k up to projective summands.

For the simple S_h at E_h, every nonisomorphism to E_h from a marked indecomposable factors through the inclusion j:E_(h−1)→E_h, where E₀=0. After duality this says maps R/m^h→R/m^b for b<h factor through R/m^(h−1), and radical endomorphisms of R/m^h annihilate m^(h−1)/m^h. This is true since such endomorphisms multiply by m. The quotient E_h/E_(h−1) is k^h. Add an F-projective lifting the cover of this quotient to j; the resulting epimorphism has kernel Ω_F(k^h) by projecting its kernel to the projective source. On applying H its image is rad H(E_h): the maps from projectives lift, and all nonisomorphisms from the marked summands were accounted for. Thus the second syzygy of S_h is H(Ω_F k)^h up to redundant projectives. All projective terms after the first use only other labels, and from degree two onward they have old F-labels only. In particular S_h is exceptional with infinite pd, and for i≥3 and Y∈add G

    Ext_B^i(S_h,HY) = Ext_F^(i−1)(k^h,Y).

This follows by dimension shifting across the first two projective terms and evaluating the rest on the F-projective resolution just constructed. For Y=E_b the right side at i=3 is nonzero (with dimension h b, since top E_b has dimension b). It vanishes in all degrees i≥4. Thus the last simple is detected by regular Ext in degree three.

For the unique imperfect injective I_h, the usual presentation in counterexample claim 106 gives in D_sg(B) the isomorphism π I_h ≅ (π H τ_F E_h)[2]. Its two intervening terms have old F-projective labels. The stable Auslander–Reiten translate is E_h[1]; the right approximation by k^(h+1) in claim 108 has fibre E_(h+1). Adding projective disks as necessary and applying H therefore identifies π I_h with (π H E_(h+1))[3]. For E_(h+1) itself, all stable maps from the available E_b factor through the inclusion E_h→E_(h+1), again by the quotient calculation for the truncated powers. The quotient is k^(h+1). Adding an F-projective cover as above gives an add(G)-approximation with kernel Ω_F(k^(h+1)), so

    π I_h ≅ (π HΩ_F k)^(h+1)[4].

All the other injectives vanish in the singular category. The right module DB of this split basic algebra is the sum of all primitive injectives once, so has the same image.

Finally, compute singular morphisms from L=HΩ_F k to L[i] by the direct limit of stable morphisms Ω_B^t L→Ω_B^(t−i)L for t≫0. At these depths the two syzygies come from the ordinary F-syzygies just found. H is fully faithful since G contains F. Modulo B-projectives, its morphisms identify with F-maps modulo add(G). Every map from any E_b into the negative target suspension of k factors through F-projectives by free orbit and negative-Ext vanishing. Thus the stable maps at this stage are precisely the F-stable maps, and the transition is stable F-syzygy, an isomorphism. Consequently Hom_sg(L,L[i])=Ext^i_{P²}(k,k) in every integer degree, interpreting negative Ext as zero. The Koszul resolution of the rational smooth surface point gives dimensions 1,2,1 in degrees 0,1,2. This proves the assertions.

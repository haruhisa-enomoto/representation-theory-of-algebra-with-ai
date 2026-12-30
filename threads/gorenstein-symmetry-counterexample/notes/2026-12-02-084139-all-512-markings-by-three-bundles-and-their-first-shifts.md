# All 512 selections of the nine phased bundle marks at height two

Date: 2026-12-02T08:41:39+09:00
Agent: receiver and Codex
Status: proved/agent.

Let F be the 30-dimensional rational Frobenius host in the [phased Hom computation](../../../results/gorenstein-symmetry-counterexample/phased-repairs.md). The fixed marks are the three ordinary indecomposable F-projectives and the two point modules S,E. The optional marks, in mask-bit order from lowest to highest, are

    L₀,L₁,L₂,D₀,D₁,D₂,U₀,U₁,U₂.

Here Lᵢ=Pᵢ is the ith inflated projective over the 15-dimensional Beilinson algebra B, Dᵢ=Ω_F Pᵢ is its inflated B-injective up to the diagonal twist, and Uᵢ=Ω_F⁻¹Pᵢ uses a minimal injective envelope. At height two, exactly 102 of these choices have finite global dimension; the other 410 have both regular injective dimensions infinite. The two arguments below give finite resolutions for the 102 cases that pass the Cartan tests.

## Any retained L/D superset of a terminal triple

Begin with no U marks. Suppose the proper generator contains a terminal triple: retain Pᵢ for i<k and Dᵢ for i≥k, for some 0≤k≤3. One may add arbitrarily many of the other Pᵢ and Dᵢ to this list while retaining finite global dimension.

Write G for the resulting generator and h=Hom_F(G,−). Adjoin all missing Pᵢ to get G⁺. Its inflated part consists of B, the two points and a subset of the B-injectives. Their endomorphism algebra has finite global dimension by the directed three-block argument in [the terminal-triple theorem](2026-12-02-082930-replacing-a-terminal-interval-of-the-beilinson-projectives.md): there are no maps from an injective to an inflated projective or point, none from a point to such a projective, and the three diagonal blocks have finite global dimension. Hence the complete generator with the F projectives, G⁺, has endomorphism algebra of finite global dimension by the full-generator theorem.

It suffices to show that each missing h(Pᵢ) has finite projective dimension over A=End_F(G). For i≥k, Dᵢ is retained. Applying h to 0→Dᵢ→eᵢF→Pᵢ→0 gives

    0 → h(Dᵢ) → h(eᵢF) → h(Pᵢ) → Zᵢ → 0,

where Zᵢ is the stable Hom from G to Pᵢ. Indeed any factorization through another F-projective lifts to eᵢF by its projectivity. The support of Zᵢ consists only of retained P_l with l≥i. The original projective vertices are zero stably, points and the retained B-injectives have no maps to Pᵢ, and the Beilinson projectives satisfy Hom(P_l,Pᵢ)=0 for l<i. At vertex i, if retained, Zᵢ has dimension exactly one: the identity of the nonprojective Pᵢ survives, and its endomorphism ring is the ground field.

Proceed in decreasing i from 2 to k, maintaining both the desired assertion at missing indices and finite projective dimension for the vertex simple at any retained P_i already treated. If Pᵢ is absent, the possible composition factors of Zᵢ lie at the already treated indices l>i. Hence Zᵢ is perfect and the displayed exact sequence makes h(Pᵢ) perfect. If Pᵢ is retained then h(Pᵢ), h(Dᵢ), h(eᵢF) are projective, so Zᵢ has finite projective dimension. It has exactly one occurrence of the simple at Pᵢ in a composition series, all other factors being finite-pd simples at l>i. Taking the subquotient at this occurrence now shows that this simple has finite projective dimension as well. This completes the induction.

Every projective of End_F(G⁺) restricts to a perfect A-module, since its restriction is represented by a summand of G⁺. Every A-module lifts to an End_F(G⁺)-module by ordinary induction at the idempotent, with restriction back to the original module. Resolving this lift over End_F(G⁺) and restricting proves finite global dimension of A. This argument goes beyond the four minimal triples by allowing a retained higher P_l to map stably into a missing Pᵢ.

## Inserting a positive shift when its unshifted mark is present

Begin with any such finite L/D-only selection. Choose a subset of indices at which Pᵢ itself is present and insert the Uᵢ at those indices in increasing order. Each insertion preserves finite global dimension.

For each insertion the stable maps from all preceding marks to Uᵢ vanish. For the inflated point modules this is Ext¹_F(E_a,Pᵢ)=0; for P_l and D_l these groups are Ext¹_F(P_l,Pᵢ) and Ext²_F(P_l,Pᵢ), both zero. These facts also follow from an eight-row native stable Hom computation at height two: computing dim Hom by QPA and subtracting the dimension of the native basis of maps factoring through projectives gives zero from each of S,E,L₀,L₁,L₂,D₀,D₁,D₂ to each Uᵢ. For two positive shifts the calculation reduces, by suspension, to the old stable maps between the P_j. The rows from U₀,U₁,U₂ to U₀,U₁,U₂ are (1,0,0),(3,1,0),(6,3,1), respectively, so earlier indices do not map nontrivially into the new one. Its stable endomorphism ring is k.

For G' obtained by adjoining Uᵢ let h'=Hom_F(G',−). Apply h' to 0→Pᵢ→I_F(Pᵢ)→Uᵢ→0. The quotient of h'(Uᵢ) by maps through the middle term is just the new vertex simple: the preceding stable Hom groups vanish, and the single remaining component is the stable scalar identity. Every factorization through an F-projective lifts to the epimorphism from I_F(Pᵢ), since F is Frobenius. Both Pᵢ and I_F(Pᵢ) are retained, so this exact sequence gives projective dimension at most two for the new vertex simple.

For completeness, put A'=End_F(G') and let e select the preceding generator, with eA'e of finite global dimension. For a finite right A'-module X, take a bounded projective resolution of Xe over eA'e and induce to A'. The comparison to X is an isomorphism after restricting to e. The bounded cone has cohomology supported only at the new vertex and consequently of finite projective dimension, since that vertex simple has finite projective dimension. Thus X is perfect as well. Induction on the insertion order proves the assertion. This is a direct corner argument and does not assume that shifting only the bundle marks fixes the point modules.

## Finite coverage

At t=2,3,5 the certificate gives an exact obstruction on each regular side for 410 masks. The following elementary checks use only its sorted 102 masks with no witness.

    import json
    from pathlib import Path
    scan = json.loads(Path('data/gorenstein-symmetry-counterexample/phased-repairs.json').read_text())['lattice_scan']
    assert scan['optional_mask_bits'] == ['L0','L1','L2','D0','D1','D2','U0','U1','U2']
    survivors = set(scan['masks_without_a_witness_at_any_nonsingular_probe'])
    no_u = {mask for mask in survivors if mask < 64}
    assert len(survivors) == 102 and len(no_u) == 20
    terminal = {7, 35, 49, 56}
    assert all(any((mask & core) == core for core in terminal) for mask in no_u)
    exceptional = 64 + 128 + 256
    assert exceptional in survivors
    others = survivors - {exceptional}
    assert len(others) == 101
    assert all((mask & 63) in no_u for mask in others)
    assert all(((mask >> 6) & 7) & ~(mask & 7) == 0 for mask in others)

    predicted = {mask for mask in range(512)
                 if any((mask & core) == core for core in terminal)
                 and (((mask >> 6) & 7) & ~(mask & 7)) == 0}
    assert predicted | {448} == survivors

Hence 20 no-U survivors are finite by the descending induction. Each of the 101 masks other than 448 is obtained from one of these 20 by adding positive shifts at indices already represented by Pᵢ, so all 101 have finite global dimension. Mask 448 is the full positive triple by itself; its finite global dimension requires the simultaneous syzygy exchange and point-module argument from [the positive triple theorem](2026-12-02-082930-moving-all-three-line-bundles-one-degree.md). In particular no monotonicity principle for adding arbitrary marks is used.

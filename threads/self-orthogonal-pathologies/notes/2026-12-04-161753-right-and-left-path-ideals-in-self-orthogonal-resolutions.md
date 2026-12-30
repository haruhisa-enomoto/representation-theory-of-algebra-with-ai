# Right and left path ideals in self-orthogonal resolutions

Date: 2026-12-04T16:17:53+09:00
Agent: Codex (monomial, constructing agent)
Status: proved/agent, without independent audit or owner check

Let W be a mutually self-orthogonal finite family over the split monomial algebra A, and use traversal-order paths. Form S from all paths p for which pA is isomorphic to a summand of ΩⁱX for some X∈W and some i≥2. Form T from all paths q for which Aq is isomorphic to a summand of Ωʲ(DY) for some Y∈W and some j≥2. Repetitions and projective summands cause no problem. Every positive Tor group Torⁿ_A(pA,Aq) vanishes for p∈S,q∈T. Indeed its dual is a summand of Extⁿ_A(ΩⁱX,DΩʲ(DY)), isomorphic by both dimension shifts to Extⁿ⁺ⁱ⁺ʲ_A(X,Y).

For a nonzero path p let R(p) be the set of nonzero positive-length paths r starting at the end of p such that pr=0 and no proper prefix of r kills p. For each p∈S, r∈R(p) and q∈T the following compatibility holds for every path u from the end of r to the start of q, including the length-zero path at a matching vertex:

    ru ≠ 0 and uq ≠ 0  imply  ruq ≠ 0.

To see this, the projective presentation of pA has kernel ⊕_{r∈R(p)}rA inside P_{t(p)}. After tensoring with Aq the kernel stays injective by Tor₁(pA,Aq)=0. The tensor product rA⊗_A Aq has basis indexed by the paths u for which ru and uq are nonzero. Indeed rA≅P_{t(r)}/⊕_{z∈R(r)}zA and the relations in the tensor kill precisely the basis elements uq whose initial u is divisible by some z∈R(r). A shorter u cannot be killed by z whose endpoint is inside q, since the remaining factor must still belong to Aq with the full q as suffix. Multiplication sends this tensor basis element to ruq in P_{t(p)}⊗Aq. Its kernel must be zero, proving the implication. Equivalently the multiplication map rA⊗_A Aq→rAq is an isomorphism for these pairs. The opposite argument interchanges p,q and right/left annihilators.

There is also a restriction on the family itself. For p∈S each Y∈W has Ext^{>0}(pA,Y)=0. Put D_Y(r)={y∈Y_{t(r)}: Y_z y=0 for every z∈R(r)}=Hom_A(rA,Y). The projective presentation of pA then gives the exact sequence

    0 → D_Y(p) → Y_{t(p)} → ⊕_{r∈R(p)} D_Y(r) → 0.

The component at r is Y_r. In particular D_Y(r)=im Y_r for every r∈R(p), and its rank equals χ_A(rA,Y) when rA has finite projective dimension (as on the directed interval reduction). There is a dual restriction for all q∈T. These conditions remove crossing right and left syzygy strata without assuming the relations quadratic.

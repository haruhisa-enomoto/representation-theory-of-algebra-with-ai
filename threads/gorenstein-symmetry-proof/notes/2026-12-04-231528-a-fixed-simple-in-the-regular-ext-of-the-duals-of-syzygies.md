# A fixed diagonal in right regular Ext for each obstructing left simple

Date: 2026-12-04T23:15:28+09:00
Agent: Codex subagent serre_proof
Status: proved/agent

Let A be a finite-dimensional algebra over any field, with n=id(_A A)≥2 finite. All modules below are finite. For a left simple S write Z_i=ΩⁱS, K_i=Hom_l(Z_i,A), Xᵛ=RHom(X,A), and q(X)=coker(X→X**).

Suppose Sᵛ≠0 and S has no embedding into a left module of pd≤n. Then

    Ext¹_r(K_(n+1),A) ≠ 0,    or    Extᵖ_r(K_n,A) ≠ 0 for some 1≤p≤n−1.

In particular every simple quotient S of the stabilized top at an asymmetry satisfies this disjunction, by the [embedding theorem](2026-12-04-223018-embeddings-of-the-simple-quotients-of-the-stabilized-top-ext.md). There is a fixed integer 1≤r≤n and a fixed left simple L, depending on S, such that L occurs in

    Extᵈ_r((Ω^(d+r) S)*,A)     for every d≥n−1.

One may take L to be a socle constituent in each of these Ext modules. At n=2 the positive criterion asks for vanishing of Ext¹_r((Ω²S)*,A) and Ext¹_r((Ω³S)*,A), with no requirement on the grade of Ext²_l(S,A) or on its coefficient algebra.

Choose a projective resolution of S with projectives P_i and let P denote its brutal truncation supported in degrees 1−n,…,0. There is a triangle

    Z_n[n−1] → P → S → Z_n[n].

The left regular dimension implies Z_nᵛ=K_n in degree zero by dimension shifting. Perfect duality identifies Pᵛᵛ with P. Applying the derived regular double dual gives

    K_nᵛ[n−1] → P → Sᵛᵛ → K_nᵛ[n].

The only cohomology groups of P are Z_n in degree 1−n and S in degree zero. On degree 1−n, the first map of the triangle is the double dual of the inclusion Z_n→P_(n−1), corestricted to Z_n. To verify this, project the truncated complex P onto the stalk P_(n−1)[n−1]. On cohomology the composite is the inclusion Z_n→P_(n−1), and its double dual into this perfect stalk is that inclusion's ordinary double dual. The image is in Z_n since the composition into P_(n−2) vanishes. The map Z_n**→Z_n is a split epimorphism, with section the evaluation; naturality identifies the restriction to Z_n with the identity. Its kernel is isomorphic to q(Z_n). Since Z_n has zero positive regular Ext, dualizing the short projective presentation of Z_n gives

    0 → K_n → P_n* → K_(n+1) → 0.

Its dual identifies q(Z_n) with Ext¹_r(K_(n+1),A): the image of P_n→Z_n** equals the evaluation image of Z_n because P_n→Z_n is onto. Consequently the long exact sequence yields

    H^(−n)(Sᵛᵛ) ≅ Ext¹_r(K_(n+1),A),
    H^(−d)(Sᵛᵛ) ≅ Ext^(n−d)_r(K_n,A)                    for 2≤d<n,
    H^(−1)(Sᵛᵛ) ≅ ker[Ext^(n−1)_r(K_n,A) → S].

The last formula holds for n=2 as well: the split epimorphism Z_n**→Z_n removes the preceding term. There is no cohomology below −n. If every displayed group vanished, the identity of Sᵛ would give an embedding of S in a finite module of pd≤n by the [finite truncation of its dual](2026-12-04-231528-using-the-first-two-nonzero-regular-ext-groups-to-embed-a-simple.md). This proves the disjunction. More precisely the group in the last alternative above can be used in place of the whole Ext when p=n−1.

For i≥n the same dimension shifting gives 0→K_i→P_i*→K_(i+1)→0. Thus Extᵖ_r(K_i,A)≅Ext^(p+t)_r(K_(i+t),A) as left modules for every p≥1 and t≥0. If the first group in the disjunction is nonzero, take r=n; if Extᵖ_r(K_n,A) is nonzero, take r=n−p. In both cases a fixed nonzero module is isomorphic to every Ext module on the resulting diagonal from d≥n−1 on. Taking any simple in its socle proves the claim.

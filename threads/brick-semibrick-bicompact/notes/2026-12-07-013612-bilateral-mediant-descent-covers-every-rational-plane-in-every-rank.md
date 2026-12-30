# Bilateral descent of first shifted Hom under the mediant

Date: 2026-12-07T01:36:12+09:00

Agent: OpenAI Codex, irrational weights discovery agent.

Status: proved/agent, pending independent audit and owner check.

Let A be any finite-dimensional algebra over k (without a splitting assumption). For a covered integral g let U_g be its unique presilting with that class, obtained from its unique minimal fan face by unimodularity, and write M_g=H⁰U_g and N_g=H⁻¹νU_g. Pair projective classes against modules by the ordinary k-dimension of Hom from each projective. Define E(g,h)=dim Hom_K(U_g,U_h[1]). For any two covered weights there are simultaneous numerical identities

    E(g,h)=max_{S⊆N_g} h[S]  = max_{Q quotient of M_h} (−g[Q]).

Indeed E(g,h)=hom_A(M_h,N_g) by Serre duality and two-term truncation. For any covered v the support-function identity says hom(M_v,Z)=max_{S⊆Z}v[S] (see the normalized-instability note of Nov 27, first section). Applying the Euler evaluation gives hom(Z,N_v)=hom(M_v,Z)−v[Z]=max_{Q quotient of Z} (−v[Q]). These identities also follow directly from the numerical torsion classes: the trace t of M_v in Z is in Fac M_v and Z/t has no maps from M_v. The Euler formula gives hom(M_v,Z)=hom(M_v,t)=v[t], and the usual intersection and image argument gives v[t] as the submodule maximum. A nonzero S⊆N_v has v[S]≤−1 because hom(M_v,N_v)=0 and the inclusion is nonzero. Dually every nonzero quotient Q of M_v has v[Q]≥1.

Let g,h,g+h all be covered and put k=g+h. The preceding formulas and strict margins immediately give

    E(g,k), E(k,h) ≤ max(0,E(g,h)−1),
    E(h,k), E(k,g) ≤ max(0,E(h,g)−1).

For E(g,k), add g[S]≤−1 on every nonzero S⊆N_g to h[S]≤E(g,h), allowing S=0. For E(k,h), add −h[Q]≤−1 on every nonzero quotient of M_h to −g[Q]≤E(g,h), allowing Q=0. Interchange g,h for the second line. No mutual, one-sided, or generic-extension hypothesis is used.

In E-finite type this descent is available at every node of the ordinary mediant subdivision of the sector spanned by g,h. At depth at most max(E(g,h),E(h,g)) both directions of every remaining edge vanish. At each terminal edge U_g⊕U_h is presilting, so a single chamber contains the entire closed sector. Thus at most 2^max(E(g,h),E(h,g)) actual chambers cover the original sector. In particular EVERY rational plane in EVERY rank is contained in finitely many chambers, by applying this argument to four quadrants of a lattice basis. Any missing ray of an E-finite algebra has rational rank at least three. All statements work over arbitrary fields.

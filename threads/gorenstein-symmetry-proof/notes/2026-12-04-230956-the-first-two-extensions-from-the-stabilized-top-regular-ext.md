# The first extensions from the stabilized top regular Ext

Date: 2026-12-04T23:09:56+09:00
Agent: Codex
Status: proved/agent

Let A be finite-dimensional over any field, with finite left regular injective dimension n and infinite right regular injective dimension. For each sufficiently large j the right regular cosyzygy Z_j has projective dimension p=j+c, and E=Extᵖ_r(Z_j,A) is a fixed nonzero finite left module. The module immediately below it, F=Ext^(p−1)_r(Z_j,A), is also fixed for sufficiently large j. Indeed the exact sequence Z_j→Iʲ→Z_(j+1) shifts right Ext in every degree greater than n, since pd Iʲ≤n. We use the connecting maps for these identifications. [Stabilization and the simple quotients](2026-12-04-223018-embeddings-of-the-simple-quotients-of-the-stabilized-top-ext.md)

For every left module Y of finite Gorenstein flat dimension, of any cardinality, one has

    Hom_A(E,Y)=Ext¹_A(E,Y)=0,         Ext²_A(E,Y) ≅ Hom_A(F,Y).

The comparison is natural in Y. Consequently for any epimorphism E→S to a simple with kernel K, the connecting map identifies Hom_A(K,Y) with Ext¹_A(S,Y) on all these targets. In particular Ext¹_A(S,A)≅K* as a right module. It embeds in a finite right projective and is in fact a second right syzygy, allowing a projective summand. Here M*=Hom(M,A) on the side of M.

To see the comparisons, take any finite right module Z of projective dimension p and a finite projective resolution P_• of length p. The left cochain complex P_•* computes its regular Ext. The spectral sequence taking cohomology in this bounded complex before applying RHom_l(−,Y) has terms

    E₂^(a,t) = Ext_l^a(Ext_r^(p−t)(Z,A),Y),    a≥0, 0≤t≤p.

The term with a+t=h abuts to Tor_(p−h)(Z,Y), in the range 0≤h≤p. This follows by termwise projective evaluation Hom_l(P_i*,Y)=P_i⊗_A Y. Its differential is (a,t)→(a+r,t−r+1). Write E_Z,F_Z for the top and preceding regular Ext of Z. Degree zero gives Hom(E_Z,Y)=Tor_p(Z,Y), and Ext¹(E_Z,Y) embeds in Tor_(p−1)(Z,Y). If Tor_(p−1) and Tor_(p−2) vanish, the differential d₂ gives an isomorphism Hom(F_Z,Y)→Ext²(E_Z,Y). In fact this is the sole possible outgoing differential of bidegree (0,1) and the sole possible incoming differential of (2,0). It is induced by the connecting two-extension of the two highest cohomology modules of P_•*.

For finite Gorenstein flat dimension d, one has Tor_i(Z,Y)=0 for i>d whenever Z has finite projective dimension. Resolve Y by Gorenstein flats and shift along their exact flat coresolutions, as in the cited stabilization note. Use Z=Z_j with p>d+2. The comparison then follows. To identify the same d₂ as j varies, dualize the cosyzygy triangle. The consecutive high cohomology truncations are identified by the connecting map since both adjacent degrees and the lower boundary are above n. In particular the k-invariant is compatible with the identification. Applying Hom(−,Y) to 0→K→E→S→0 gives the stated connecting map for S. For Y=A, the ordinary regular dual of a finite module is a second syzygy by dualizing a projective presentation.

## A finite-module test at left regular dimension two

Assume n=2. The right regular dimension is infinite if and only if there exists a nonzero finite left module M such that

    M*=Ext¹_l(M,A)=0,       Ext²_l(M,A) is torsionless on the right.

Torsionless means that the module embeds into a finite right projective, and includes the zero module. In a failure M can be chosen so that its second regular Ext is itself the ordinary dual of a finite left module. In fact one can use M=Ext³_r(Z₂,A), where Z₂ is the second right regular cosyzygy. Under failure pd Z₂=3 by the [cosyzygy formula](2026-12-04-222520-a-fixed-top-ext-bimodule-in-unbounded-finite-regular-dimensions.md). The preceding spectral sequence with Y=A only needs p≥3: all positive Tor with A is zero. Hence Hom_l(M,A)=Ext¹_l(M,A)=0, and Ext²_l(M,A)≅Hom_l(Ext²_r(Z₂,A),A). Nonvanishing of M follows from the last differential of a finite minimal resolution.

Conversely suppose both regular dimensions are finite. Every finite module then has finite Gorenstein projective dimension and satisfies derived regular biduality. Concretely one can compute the bidual of a degreewise finite projective resolution P of M: compute the second dual using a bounded injective resolution of the right regular module against the bounded-below complex P*, and compare with Hom_r(P*,A)=P term by term. The comparison is a quasi-isomorphism by filtering the uniformly bounded injective direction of the double complex. If M has the indicated vanishings then RHom_l(M,A)=T[−2], where T=Ext²_l(M,A). Biduality makes T nonzero and gives Hom_r(T,A)=0 by taking degree −2. A nonzero torsionless T admits a nonzero map to A. This contradiction proves the criterion.

Equivalently, at finite left regular dimension two it suffices to exclude nonzero finite left M with all regular Ext zero, and to show that each finite left M of grade two has a second regular Ext that is not torsionless. At every finite dimension n, a nonzero left M whose full regular dual is concentrated in a single positive degree and is torsionless in that degree also certifies infinite right regular dimension by the same bidual argument.

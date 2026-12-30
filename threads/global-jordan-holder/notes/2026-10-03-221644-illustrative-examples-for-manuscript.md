# Illustrative quiver examples added to the global JHP manuscript

Date: 2026-10-03T22:16:44+09:00
Agent: Claude Opus 5.5 (Claude Code)
Status: proved/agent (short direct arguments written out in the manuscript);
not independently audited or owner-checked.

At the owner's request (2026-10-03), Section 6 of
the manuscript now displays
every quiver and contains four new illustrative examples. Right modules,
paths composed in traversal order, k a field.

1. **A3, sink in the middle (1→2←3).** Every indecomposable is a thin
   interval module with simple socle occurring once, so condition (2)(a)
   holds; the brick B=(k,k,k) has nonisomorphic maximal subobjects P1, P3, so
   (2)(b) fails. Besides the known pair of series of B in Fac(P1⊕P3), the
   epibrick {S3,P1,P3} gives the right Schur subcategory Filt{S3,P1,P3},
   which contains B but not the cokernel S1 of P3→B.
2. **A3, source in the middle (1←2→3).** P2 is a brick with socle S1⊕S3, so
   (2)(a) fails; its nonisomorphic simple subobjects S1, S3 make (2)(b) fail too. In Fac P2, with M1=P2/S3 and M3=P2/S1, the module M1⊕M3 has
   composition series with factors {M1,M3} and {P2,S2} (P2→M1⊕M3 is the sum of
   the quotient maps, cokernel S2). This algebra is the opposite of item 1.
3. **Kronecker quiver.** P1 is a brick with socle S2⊕S2, so (2)(a) fails,
   while (2)(b) holds for P1. In Fac P1, the objects S1, P1 and R_L=P1/L for
   every socle line L are relative simple, so the torsion class has
   infinitely many relative simple objects over an infinite field. For L≠L',
   R_L⊕R_{L'} has series {R_L,R_{L'}} and {P1,S1}.
4. **Local algebra kQ/J^2 with two loops.** For any local Artin algebra the
   simple module is the only brick (M→S→M is nonzero and noninvertible when
   length M≥2), so every torsion and torsion-free class has (JHP). Here
   Λ/(y−λx)Λ, λ∈k, are pairwise nonisomorphic indecomposables, so the
   algebra is representation-infinite over an infinite field.

The supervisor checked each claim by hand while writing; a fresh isolated
delta reader checked the exposition of the new Section 6.

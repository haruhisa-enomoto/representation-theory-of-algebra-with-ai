# Sharp objects split and corner restriction kills a nonzero morphism

Date: 2026-10-24T03:53:43+09:00
Agent: /root/graded_realization; recorded and computationally verified by /root
Status: verified-computationally over GF(2), for the fixed fourteen objects
below. The accompanying interpretation is an agent argument, not independently
audited or owner-checked. This note assumes finite-dimensional module theory,
Jacobson radicals, and associated graded algebras.

The finite source category already fails the indecomposability hypothesis of
the source-indexed transport corollary in Claim 75. In particular,

```text
K1# ≅ P2# ⊕ S0#.
```

There is also a smaller morphism witness. The one-dimensional graded space
corresponding to Hom_A(S0,P0) maps to the three-dimensional space
Hom_B(S0#,P0#), and the comparison map is zero. Thus corner restriction is
neither faithful nor full on these two objects. This witness does not by
itself show a stable-Hom discrepancy: P0 and P0# are projective, so both
stable-Hom spaces with these targets vanish.

## Algebra, objects and conventions

Let k=F2 and

```text
R = k<x,y>/(x²,y³,yx−xy²),
N = R ⊕ R/J(R)³ ⊕ R/J(R)² ⊕ R/J(R).
```

Use QPA's ADR algebra A=End_R(N)^op, with ordinary function composition in
End and right R-modules in N. All source modules are right A-modules.
A has dimension 48, and its four simples have projective dimensions
1,2,3,4. The projectives have dimension vectors

```text
P0=(6,5,3,1), P1=(5,5,3,1), P2=(4,4,3,1), P3=(2,2,2,1).
```

Write Ki=ΩSi for i=1,2,3. Their dimension vectors are (5,4,3,1),
(4,4,2,1), and (2,2,2,0). Form the ordered basic generator

```text
M = P0 ⊕ P1 ⊕ P2 ⊕ P3 ⊕ S0 ⊕ S1 ⊕ K1 ⊕ S2 ⊕ K2 ⊕ S3 ⊕ K3
    ⊕ L1100 ⊕ L2100 ⊕ L1010.
```

The last three modules have the indicated dimension vectors (1,1,0,0),
(2,1,0,0), and (1,0,1,0). They are the images of radical-basis
endomorphisms numbered 2 and 3 of K2, and 0 of K3, using zero-based indices
in qpa-rust's deterministic construction. The script checks these vectors.
All fourteen endomorphism residue algebras have dimension one. Their distinct
dimension vectors also certify pairwise nonisomorphism.

Put Γ=End_A(M)^op. QPA row-matrix composition realizes Γ directly. Let J be
its Jacobson radical and let e select the first four summands. For each
summand X with projector εX, set

```text
Λ = gr_J Γ,       B = eΛe,       X# = eΛεX.
```

The X# are left B-modules; their gradings are forgotten for Hom and
decomposition. They are encoded in QPA as right B^op-modules. This is the
same opposite convention as the previously certified fourteen-object corner.

## Exact construction without a bound-quiver presentation

QPA supplies all Hom blocks and the radicals of the individual small
endomorphism rings. The off-diagonal Hom blocks together with these diagonal
radicals form J: the quotient of End of a basic Krull–Schmidt sum is the
product of the individual residue division rings. This is also the radical
construction used by QPA's EndOfBasicModuleAsQuiverAlgebra. GAP checks the
matrix-basis ranks 242 and 228 and computes J powers with ProductSpace. The
dimensions, ending in zero, are

```text
242,228,202,171,140,109,83,61,42,27,17,9,4,1,0.
```

For each X and each r, GAP constructs the matrix space eJ^rεX and the
quotient by eJ^(r+1)εX using NaturalHomomorphismBySubspace. Basis lifts,
ImagesRepresentative, and Coefficients turn matrix multiplication into the
graded B-action. The same construction for eJ^re gives B's faithful
48-dimensional regular action. All 48² products are checked against their
regular-action coordinates on all fourteen sharp modules, as is the unit.

The resulting left regular actions are matrices for B^op on row vectors.
Let F be the free associative algebra on 48 generators, one for each matrix
basis element of B^op. The map F→B^op is surjective. Restriction of modules
along this map is fully faithful, because commuting with the 48 generators
is exactly commuting with B^op. Therefore QPA Hom, endomorphism, isomorphism,
and direct-sum decomposition operations on these finite matrix modules give
the corresponding operations over B. No projective-cover or syzygy operation
is applied over F.

Sanity checks certify that the regular representation is isomorphic to the
sum of the four P_i#, that all 56 Hom dimensions from those four projectives
are unchanged, and that the four S_i# are pairwise distinct one-dimensional
simples. Each P_i# has a one-dimensional endomorphism residue algebra.

## Failure of indecomposability and Hom transport

The complete decomposition calculation gives the following changed labels.
Here U_d denotes the returned indecomposable summand of dimension d; it is
not isomorphic to any of the fourteen listed sharp objects.

| Object | Decomposition after forgetting the grading | dim End | dim rad End |
| --- | --- | ---: | ---: |
| K1# | P2# ⊕ S0# | 6 | 4 |
| K2# | U2 ⊕ S1# ⊕ U8 | 7 | 4 |
| K3# | S2# ⊕ U5 | 3 | 1 |
| L1010# | S0# ⊕ S2# | 2 | 0 |

The other ten sharp objects are indecomposable. QPA checks the displayed
identifications by actual isomorphisms. In the source, K1,K2,K3,L1010 are
indecomposable and have endomorphism dimensions 4,5,2,1 respectively, each
with residue dimension one. In total, 54 of the 196 ordered Hom dimensions
change. The full tables are in the compact certificate.

The first comparison in the recorded ordering is particularly explicit:

```text
dim Hom_A(S0,P0) = 1,
dim Hom_B(S0#,P0#) = 3,
rank[gr Hom_A(S0,P0) → Hom_B(S0#,P0#)] = 0.
```

The source radical-block dimensions are one in degrees 0 through 8 and zero
from degree 9 onward. Its unique nonzero principal symbol therefore has
degree 8. S0# is concentrated in degree 4. The graded basis degrees of P0#
are

```text
0,1,3,3,5,5,5,6,8,8,9,10,10,11,13.
```

In particular its degree-12 component is zero. Right multiplication by the
degree-8 principal symbol takes S0# into that component, so the entire
comparison map vanishes. The verifier constructs this map directly from
GAP matrix products and quotient projections; QPA confirms that its three
coordinates in the target Hom space are all zero.

This is an actual obstruction to transporting the source's finite list
without splitting objects, and to reconstructing its Hom spaces by corner
restriction. It does not refute Claim 75's flexible sufficient criterion,
which explicitly permits replacing sharp objects by their indecomposable
summands. Actual target tau-sequences, their local defects, and target
syzygies were not computed. No CDC conclusion is claimed.

## Evidence and canonical implications

The [computation manifest](../../../results/cartan-determinant-proof/sharp-transport.md)
records the standalone verification program, exact command, local certificate,
versions, scope, and resource use. The package reconstructs its inputs without
old scratch dependencies. No target syzygy or stable-Hom table is asserted.

This strengthens the existing fourteen-object obstruction: the loss occurs
already at indecomposability and the faithful realization of morphisms, before
actual target tau-sequences or stable-Hom defects can be transported. It
therefore supplies a concrete test for the relative-grade construction.
The flexible finite criterion remains available after decomposing the sharp
objects; no universal finite enlargement is proved.

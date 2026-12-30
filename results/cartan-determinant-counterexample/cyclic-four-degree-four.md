# The degree-four binary stabilizer calculation

Date: 2026-12-03 JST
Agent: Codex, constructing agent /root/descent
Status: verified-computationally for all 134 lifts and attached scalar characters in the two specified slot groups. The double-transposition case has a separate agent proof.

## Question and scope

Let J≤C₄⁴⋊S₄ have nontrivial slot sign, K the kernel of that sign, and β any characteristic-zero scalar cocycle on J. On the sixteen binary vectors, each generator of a coordinate C₄ flips that bit, and S₄ permutes the bits. For every K-orbit choose one tuple x and let K_x be its stabilizer. The test is the parity of

    Σ_x |Irr_(β|K_x)(K_x)|.

The calculation covers every J whose slot projection is a Sylow dihedral subgroup D₈ or all of S₄, up to permuting the slots. Its required answer is even for every β. The theoretical binary reduction in the accompanying proof covers all other degree-four slot images. Together with the odd fully marked degree argument, they exclude every twisted cyclic-four tensor-permutation construction through degree five for the specified blind character profile. This is an obstruction to that construction, rather than a proof of the ordinary determinant conjecture.

## Encoding and completeness

Use sixteen points in four consecutive blocks of four. The cyclic translation generator rotates its block by one step. A binary color chooses the first and third or the second and fourth points of its block. The sixteen tuples are the resulting sets of eight points. For D₈ take the slot four-cycle (1234) and transposition (13); for S₄ take (1234) and (12).

For the chosen slot group P, a lift J has P-stable translation kernel D=J∩C₄⁴. Enumerate all such D. The image of J modulo D is precisely a complement to C₄⁴/D in (C₄⁴/D)⋊P. GAP enumerates complement conjugacy classes, and pullback supplies all possible J. Conjugating a lift has no effect on the parity question after transporting β. K and all its orbit stabilizers are computed directly as permutation groups. Stabilizers conjugate in J count equally for every β and cancel in pairs.

For each remaining lift, compute the central relation extension F/[R,F]→J in a polycyclic presentation, and express the torsion of its kernel, the Schur multiplier, as a direct product of cyclic groups. For every conjugacy class representative g of each remaining stabilizer L, form the commutators of a lift of g with lifts of generators of C_L(g). Their multiplier exponents determine precisely which characters of the multiplier kill all the commutators. For such a character, the conjugacy class is projectively regular and contributes one to the projective simple count. The program checks every multiplier character on J before restricting it to L.

## Reproduction

The self-contained input is `cyclic-four-degree-four.g`, and its standard output is `cyclic-four-degree-four.json`. It needs GAP with the Polycyclic package. It reads no data file, and its input contains the mathematical generators and the entire case enumeration. The following command reproduces the certificate from the repository root.

    gap -q --quitonbreak experiments/cartan-determinant-counterexample/cyclic-four-degree-four.g > data/cartan-determinant-counterexample/cyclic-four-degree-four.json

The run used GAP 4.11.1 and Polycyclic 2.15.1 on Ubuntu 22.04, x86_64. The program resets both standard GAP random sources to 1. Library representatives and their ordering need not be canonical across versions. The mathematical case counts below are the intended comparison.

The JSON contains ordered columns for each case summary and each individual lift, including the generator image lists on the sixteen points. For an immediately canceled lift no multiplier is needed. A zero in the checked-character column then means that all twists were covered by stabilizer conjugacy.

## Result

| Slot group | Lifts | Cases canceled directly | Schur characters checked otherwise | Odd outcomes |
| --- | ---: | ---: | ---: | ---: |
| D₈ | 109 | 9 | 1,559 | 0 |
| S₄ | 25 | 2 | 130 | 0 |

Of the 1,983 translation subgroups, 23 are stable under D₈ and 11 under S₄. The producing JSON is 59,064 bytes with SHA-256 `81696b808caa756e02c04a5e9c30077e115fc4c980e3a818f0398afeaa9fc0c1`. The summary invariants remain the comparison across library versions.

The untwisted rank is also checked directly from ordinary conjugacy class counts for every one of the 134 groups. The verifier checks the direct cyclic coordinates of every multiplier it uses. A separate control on C₂×C₂ has four projective simples for the trivial scalar twist and one for the nontrivial twist. This tests a genuine odd case against the same projective-regularity routine. Both controls ran in GAP.

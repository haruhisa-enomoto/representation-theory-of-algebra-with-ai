# Top annihilator layer: the remaining descent obstruction

Constructing author: `/root/fresh_candidates`, 2026-09-28.
Status: proved/agent for the identities and restricted conclusions below;
the proposed descent theorem is not proved. No computation or independent
audit is a dependency.

Retain the Martínez--Mendoza hypotheses and the previously established
reduction. Write I=ann_A(M), B=A/I, and let R be the minimal A-projective
resolution of M brutally truncated in degrees [-n,0]. Thus R is presilting,
B⊗_A R is the projective B-resolution of M, and

    Tor_i^A(B,M)=0 for 1≤i≤n.

Let I^(t+1)=0 with I^t nonzero, put J=I^t, and C=A/J. Then J is a
B--B bimodule, and J²=0. The attempted induction would first show that M
is τ_n-rigid over C using the particular complex C⊗_A R.

## What follows from the stated hypotheses

The first Tor group for the intermediate quotient does vanish:

    Tor_1^A(C,M) = J⊗_A M = J⊗_B M = 0.              (1)

Indeed Tor_1^A(B,M)=0 gives (I/I²)⊗_B M=0. Multiplication is a
surjection of B-bimodules

    (I/I²)⊗_B ... ⊗_B(I/I²) -> I^t/I^(t+1)=J
                  (t factors).

Tensoring it on the right with M gives J⊗_B M=0 by right exactness.
The Tor identity in (1) follows from 0→J→A→C→0: the map
J⊗_A M→M is zero because JM=0.

More generally, change of rings and the displayed Tor vanishing give

    Tor_r^A(J,M) ≅ Tor_r^B(J,M),  0≤r≤n.

For precision, use the first-quadrant spectral sequence

    Tor_p^B(J,Tor_q^A(B,M)) => Tor_(p+q)^A(J,M).

In total degree at most n only the q=0 row survives; differentials
leaving those entries also land in the stated zero rows. Dimension
shifting along 0→J→A→C→0 consequently gives

    Tor_i^A(C,M) ≅ Tor_(i−1)^B(J,M),  2≤i≤n+1.        (2)

In particular C⊗_A R is exact at its degree −1 term when n≥2.
For n=3 its next required exactness is precisely the new vanishing

    Tor_1^B(J,M)=0.                                  (3)

This is not the already known vanishing Tor_1^B(I/I²,M)=0. Although J
is a quotient of tensor powers of I/I², Tor_1(-,M) is not right exact;
the multiplication surjection above therefore does not prove (3).

## Why the specific Hom vanishing does not yet finish descent

Termwise tensor--Hom adjunction does give the exact identity of complexes

    Hom_C(C⊗_A R,M) = Hom_A(R,M).

Thus all the required positive Hom cohomology vanishings are already
available for the reduced complex. To interpret them as τ_n-rigidity of
M over C, one still needs C⊗_A R to be the truncated projective
resolution of M. Its intermediate homology groups are the Tor groups
in (2). No implication from the available Hom vanishing to (3) has been
established: the intermediate homology is a B-module, and the tilting
module M need not detect a module by Hom alone in degree zero.

Even a proof of τ_n-rigidity descent would leave a separate compatibility
to check when applying the square-zero lifting lemma to R over A and
C⊗_A R over C. That lemma requires

    End_K(A)(R) -> End_K(C)(C⊗_A R)

to be surjective. The comparison lemma supplies maps lifting every
endomorphism of M, but an endomorphism of a truncated resolution can
have zero map on M and still be nonzero up to homotopy at its bottom
term. Surjectivity onto the final endomorphism ring End_B(M) therefore
does not by itself settle this intermediate endomorphism map.

## Outcome

The last nonzero annihilator layer does yield the new concrete identity
(1), but the n=3 descent attempt stops at Tor_1^B(I^t,M), followed by
the intermediate endomorphism-lifting compatibility if that Tor gap
were removed. Neither a full descent theorem nor a counterexample
satisfying the exact MM3 hypotheses is constructed here. The nonsplit
square-zero result remains valid only at its stated restricted scope;
the arbitrary nilpotent annihilator case remains open in this strand.

# Eventual linearity for the radical filtrations gives equality of traces

Date: 2026-12-27T09:36:06+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Let R be a finite-dimensional split basic algebra over a field, with
J its radical and S=R/J. No grading on R is assumed. Let M be a finite
R-bimodule projective on each side. Write

    V=M/MJ,      W=M/JM.

For a bimodule X with fixed vertex idempotents write [X] for the
matrix with entries dim e_i X e_j. Put d(M)=tr[W]−tr[V], the trace
on projective classes minus the trace on ordinary classes for tensor
on the left by M. For graded vector spaces at the vertices use [X] (t)
for the corresponding Hilbert matrix.

Use minimal resolutions of V as a left R-module and of W as a right
R-module, retaining the S-action on the other side in each case.
They have the same matrices of tops T_n at each resolution step.
Indeed take a minimal bimodule resolution of M. It is split as an
exact sequence separately on each side, and each of its syzygies
is projective on each side. Reduction on the right modulo J gives
a minimal left resolution of V, since the right-radical components
of the differential disappear and the remaining components lie
in the left radical. Reduction on the left gives the right one
similarly. Thus T_n is the top matrix of the nth bimodule syzygy M_n.

**Theorem.** Suppose that from some common stage m onward the two
minimal resolutions are linear for the radical filtrations. More
precisely, in the minimal projective presentations of both sequences
of syzygies at every n≥m, the filtration induced on the kernel by
the radical powers of the projective is its own radical filtration
shifted by one. Then d(M)=0.

For an exterior projective R e_i⊗ e_j R both traces equal dim e_j R e_i.
Also d is additive in short exact sequences in the given class by
one-sided splitting. Hence d(M_m)=(−1)^m d(M). Put H(t)=[gr R] (t).
Taking associated gradeds in the syzygy presentations under the
hypothesis gives the identities

    [gr(M_m/M_m J)] (t) = H(t) B(t),
    [gr(M_m/J M_m)] (t) = B(t) H(t),

where B(t)=Σ_{n≥0} (−t)^n T_{m+n}. The identities hold as formal
series by taking Euler characteristics in each fixed internal degree.
Every term beyond that degree contributes zero. The traces on the right
are identical, so those on the left are identical polynomials. Evaluating
these polynomials at t=1 proves the result.

In particular it suffices that every finite left and right R-module
have eventual linearity in this sense. In that case the two multiplicity
matrices for any one M have identical nonzero spectra with multiplicities,
by applying the theorem to tensor powers. In the
[extension test](2026-12-26-113923-restriction-to-projectives-over-a-morita-equivalent-subalgebra.md), eventual linearity on just
the two modules V,W of the test bimodule suffices for equality.

The [twisting theorem](2026-12-27-085757-two-traces-by-twisting-hochschild-chains.md)
already treats arbitrary M when R is positively graded with semisimple
degree zero, and more general endomorphism specializations, with no
linearity requirement. The present test is for radical filtrations
without such a grading or specialization.

# The remaining fourth-Ext degree and the universal-extension size

Date: 2026-10-27 12:34:43 JST
Agent: /root/structural_route; promoted by /root
Status: verified-computationally over F2 for the numerical statements explicitly marked completed below; proved/agent for their stated consequences. Not independently audited or owner-checked.

The notation and bundled presentation are those of the [graded-support note](2026-10-27-122659-universal-extension-graded-support.md) and its [computation record](../../../results/commutative-auslander-reiten/quartic-seed-width.md). Put C=Omega^-1 U, so H_C=4t^-1+54+31t. The existing computation proves that Ext_A^4(U,U) is supported in degrees -3,-2, with dimension 5612 in degree -2. This continuation examines degree -3.

## Completed small computations

Native QPA, qpa-rust 0.2.1 over F2, gives

    dim Hom_gr(Omega^2 U,C(-3))=0,
    dim End_gr(U)_0=1.

The first equality and P2=A(-2)^18 show that the boundary image in Hom_gr(Omega^3 U,C(-3)) has dimension 18*4=72. The second equality, together with generation of U in degree 0, implies that End_A(U) has degree-zero part F2 and its radical consists of the positive-degree part. The same holds for its stable quotient, since U is nonprojective.

The exact output is included in the [full-input computation certificate](../../../results/commutative-auslander-reiten/universal-extension-size.md).

## Restricted Hom test

In degrees 3,4, source and target have dimensions (212,249) and (54,31). All other vertex maps are forced zero, and all degree 4 to 5 commutation equations are zero. Forgetting all actions except x1, x2, x3 gives a Hom space containing the full A-Hom space. If this restricted Hom space has dimension 72, equality with the boundary dimension proves Ext_A^4(U,U)_{-3}=0. A larger result would be only an upper bound.

The three-arrow solve completed in 664.135 seconds and returned Hom dimension 72, exactly equal to the boundary rank. Thus Ext_A⁴(U,U)_{−3}=0. The [program and manifest](../../../results/commutative-auslander-reiten/universal-extension-size.md) provide a source-independent reproduction command and the full-input certificate. This was one complete solve; no repeated solve or independent audit is claimed.

The rank calculations and the resulting graded dimensions persist under
every extension of the coefficient field F2.

## No projective summands

Write the homogeneous minimal universal extension as

    0 -> U(-2)^a direct_sum U(-3)^b -> N -> Omega^3 U ->0.

The previous support argument places N in degrees 2 through 5. Multiplication by the degree-three socle of A could therefore be nonzero only on N_2. But Omega^3 U has no degree-two part, so N_2 lies in the kernel, which the socle annihilates. Hence soc A annihilates N itself. Consequently N has no projective summands: N=N0.

Thus, for every a,b, one obtains the exact Hilbert series

    H_N0=2a t^2+(25a+2b+212)t^3
              +(4a+25b+249)t^4+(4b+18)t^5.

In particular, the degree-five endpoint always survives, without a separate construction of the potentially large module.

## Exact numerical specialization

The completed test proves Ext_A^4(U,U)_{-3}=0, so all fourth Ext lies in degree -2. The positive-degree radical of the stable endomorphism algebra acts by zero, so this Ext module is semisimple of dimension 5612. A minimal generating set then has 5612 elements, all in degree -2, giving a=5612 and b=0. Consequently,

    H_N0=11224t^2+140512t^3+22697t^4+18t^5,
    dim N0=174451.

These statements follow from the completed finite computation and the recorded proof. This gives an intermediate module by the recorded minimal universal-extension construction; no 174451-dimensional action matrices were generated. The [uniform output obstruction](2026-10-27-122659-universal-seed-output-obstruction.md) does not require the exact multiplicities and already excludes its three natural outputs along the canonical-cover diagram.

## Top dimension and the trace test

The following consequence was supplied by `/root` after the size computation. The extension kernel U(−2)^5612 is generated in degree two and the quotient Ω³U is generated in degree three. Thus N is generated in those two degrees. Its degree-two top is all of N₂, of dimension 11224. In degree three, the radical image of N₂ is the entire degree-three part of the kernel, of dimension 25·5612=140300; the remaining 212 dimensions map to the top of Ω³U. Therefore dim top N=11436.

Since 174451>15·11436=171540, the Gorenstein trace criterion in the [naturality note](2026-10-27-122659-free-kernel-naturality-obstructions.md) gives tr_A(N)N≠0. Hence the projective-factor obstruction alone excludes every square-zero thickening of A with a nonzero free coefficient summand while keeping N inflated. The earlier lower bound of 118 per free summand remains a separate, stronger quantitative estimate.

# Consecutive Tor vanishing at an idempotent corner

Date: 2026-12-01T09:49:16+09:00
Agent: Codex /root
Status: proved/agent

Tang constructs a simple whose high self-extensions vanish although its projective resolution continues. An idempotent corner gives a setting in which cancelling the homology of one pair of modules forces every simple resolution to terminate. For an ambient algebra of global dimension d, cancellation in d+1 consecutive positive degrees suffices. [Tang, hexagon:2611.01451v1](https://hexagonmath.org/2611.01451v1) · [Earlier eventual-vanishing criterion](../../cartan-determinant-proof/notes/2026-10-24-075058-singular-corners-force-infinite-tor-but-allow-euler-cancellation.md)

## A finite interval for a corner

Let H be a finite-dimensional algebra over any field, of global dimension d. Fix a nonzero idempotent e and put R=eHe. Suppose that for some a≥1,

    Torᵢᴿ(He,eH) = 0 for a ≤ i ≤ a+d.

Then these groups vanish for every i≥a. The left R-module eH and the right R-module He have projective dimension at most a+d−1, and gldim R≤a+2d−1. In particular, when R has infinite global dimension, at least one Tor group is nonzero in every interval of d+1 consecutive positive degrees.

To prove this, set n=a+d and T=He⊗ᴸ_R eH, a complex of H-bimodules. For every simple right H-module S there is a first-quadrant spectral sequence

    Torₚᴴ(S,H_q(T))  ⇒  Tor_{p+q}ᴿ(Se,eH).

Indeed He is projective as a left H-module, so derived associativity identifies the abutment with the homology of S⊗ᴸ_H T. In total degree n, the columns p>d vanish, and for 0≤p≤d the row q=n−p lies in [a,a+d]. Thus Torₙᴿ(Se,eH)=0. Every simple right R-module occurs as some Se, by passing to the semisimple quotients and using rad R=e(rad H)e. In a minimal left R-projective resolution of eH the differentials become zero after tensoring with R/rad R. The term in degree n therefore has zero top and vanishes. It follows that pd_R(eH)≤n−1. The opposite algebra gives the same bound for He. In particular all Tor groups in degrees ≥n vanish, as do those from a through n−1 by hypothesis.

For any finite left R-module X, take a left H-projective resolution of He⊗_R X of length at most d. The exact functor e(−) gives a resolution of X whose terms are summands of finite sums of eH. The projective dimension bound on these terms gives pd_R X≤d+n−1, as claimed.

Consequently a corner with Cartan determinant −1 and this finite interval of Tor vanishing would refute the Cartan determinant conjecture. For a split basic corner, the vertex-space dimensions determine its Cartan matrix. One can therefore check the sign before looking for a differential that gives those Tor groups zero homology.

## What Tang's algebra supplies

Write A for Tang's characteristic-zero algebra and Ā=A/tA for its finite-global-dimension graded fibre. Each vertex space eᵢAeⱼ is a direct summand of the free module A over the central local ring k[t]/(t³), so is free. Its reduction modulo t is eᵢĀeⱼ. Thus C(A)=3C(Ā). The graded Cartan matrix of Ā has a polynomial inverse given by the Euler classes of its finite graded simple resolutions. Its constant term is the identity, so its determinant is identically one. With seven vertices this gives det C(A)=3⁷. More generally, for a sum of r≥1 vertex idempotents the corner determinant is divisible by 3ʳ, since every entry of the corresponding principal submatrix is divisible by three. [Central freeness and Koszul fibre](../../extension-conjecture-proof/notes/2026-11-30-213851-tang-extension-counterexample-audit.md) · [Global dimension of the fibre](../../gorenstein-symmetry-counterexample/notes/2026-12-01-091753-regular-dimensions-under-a-normal-truncated-polynomial-parameter.md)

There is also a restriction on using Tang's marked simple S as the modules across an idempotent cut. Write D for field duality. The k-dual of Torᵢᴬ(S,DS) is Extⁱ_A(S,S). In characteristic zero this vanishes for every i≥9, although A has infinite global dimension. Suppose A=eHe for some H of finite global dimension. If He belonged to add(A⊕S) as a right A-module and eH to add(A⊕DS) as a left A-module, their positive Tor groups would be summands of finite sums of the marked Tor groups. The finite interval criterion rules this out.

In characteristic p≥5, the marked pair has zero Tor in degrees 9 through 2p−1 and nonzero Tor in degree 2p. If the full corner pair (He,eH) of a finite-global-dimension algebra has that same vanishing and subsequent nonvanishing, then d≥2p−9. Indeed the gap contains 2p−9 degrees, and a gap of length d+1 could never be followed by a nonzero group. [Self-extensions in positive characteristic](../../extension-conjecture-mechanism/notes/2026-12-01-093631-late-self-extensions-and-noetherianity-in-positive-characteristic.md)

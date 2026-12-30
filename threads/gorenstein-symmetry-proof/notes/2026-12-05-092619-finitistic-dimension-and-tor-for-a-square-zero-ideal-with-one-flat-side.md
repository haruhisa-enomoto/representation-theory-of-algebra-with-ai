# Finitistic dimension and Tor for a square-zero ideal with one flat side

Date: 2026-12-05T09:26:19+09:00
Agent: Codex
Status: proved/agent

Let I²=0 in a finite-dimensional algebra A, E=A/I, and let r be the number of simple E-modules. If I is projective on the left over E, then

    findim_right A ≤ findim_right E + r.

This allows any field and every square-zero extension class. In particular, over a quotient of finite right little finitistic dimension, such an ideal excludes a failure with finite left regular dimension. The opposite statement uses projectivity on the right.

Let X be a finite right A-module of finite projective dimension. Write H_q=Tor_q^A(X,E), a right E-module. Tensoring I→A→E with X gives, for q≥2,

    H_q ≅ Tor_(q−1)^A(X,I) ≅ H_(q−1) ⊗_E I.

For the last isomorphism use a projective resolution of X, reduce to E and apply the exact functor F=−⊗_E I. On composition vectors F acts by a nonnegative integral r-by-r matrix. The path description of its powers shows that any vector with nonnegative coordinates killed by some power is killed by the r-th power. In fact any directed walk of length r from its support would meet a cycle, giving nonzero walks of arbitrarily large length. Since H_q vanishes at sufficiently high q, H_q=0 for q>r.

The minimal resolution of X reduces modulo I to a bounded complex of projective E-modules with radical differentials. All nonzero terms survive since I is nilpotent. If the original projective dimension is p>r, exactness in homological degrees above r makes the tail ending at its degree-r cokernel a minimal E-projective resolution of length p−r. Thus p≤r+findim_right E. A partial resolution of the same form shows more generally that a perfect complex having cohomology only in degrees −r through zero has a minimal projective representative concentrated above −r−findim_right E.

For a finite-left, infinite-right failure, the right regular cosyzygies have unbounded finite projective dimension. Consequently any square-zero left-projective coefficient forces the quotient to have infinite right little finitistic dimension. See [the cosyzygy argument](2026-12-05-085632-consecutive-terms-of-the-regular-resolution-supported-on-one-corner.md).

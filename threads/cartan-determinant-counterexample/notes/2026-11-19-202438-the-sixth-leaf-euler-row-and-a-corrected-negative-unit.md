# The sixth old leaf and a corrected negative Euler unit

Date: 2026-11-19T20:24:38+09:00
Agent: /root/endomorphism (raw table, correction and witness), /root (replay and synchronization)
Status: proved/agent for the reduction; verified-computationally for the stated integer determinants. No independent audit or owner check.

The [20-exit construction](2026-11-19-200653-a-negative-euler-unit-for-the-crossed-leaf-source.md) has Euler determinant +95,222,457. Its asserted negative unit used the wrong pairing at leaf 6. The 165-component construction below has determinant −1, the same two early isomorphisms and the same exact three-term cyclic comparison.

## Raw old pairings

The first diagonal packet has left class q=L₄+L₅. The raw pairing of D L₆ with q is zero. Against the three packet columns q, S and L₄+L₅+L₆ the full raw row is (0,−1,1). At leaves 4 and 5 its first coordinate is one. Let K₀ be the raw three-by-three packet matrix and let B₀ be its three rows against the six ordinary columns. There are two copies of each packet. The Schur complement subtracts twice the raw packet row times (I+2K₀)⁻¹B₀. Its first row is (18,−4,0,−3,−3,−3), so correcting the sixth old row adds twice this vector. In the order X,S,Pₒ,L₄,L₅,L₆ the resulting row is

    (22, −5, 0, −4, −4, −3).

The [integer verifier](../../../experiments/cartan-determinant-counterexample/verify_crossed_165_euler.py) constructs the nine-by-nine raw pairing matrix from source, center, seven leaf and sink dimensions of the modules. It uses the hereditary star Euler form and the two triangular framing terms. The first five rows of the former six-type contraction agree with this calculation. The other parameters previously evaluated with the erroneous sixth row are addressed in the [ordered-profile correction](2026-11-19-202438-corrected-euler-determinants-for-the-ordered-five-site-profiles.md).

## The corrected 165-component family

Keep the physical positions of all 100 crossed old leaves, all 110 replacements and all 38 private exits ending in DX. Set the old S⊗DT multiplicities to the following matrix, with site indices starting at zero.

    2 0 0 0 0
    2 2 0 0 0
    3 0 2 0 0
    0 0 0 2 0
    0 0 0 0 2

Use the 21 distinct private-to-third-old sink exits in the [physical witness](../../../experiments/cartan-determinant-counterexample/crossed_165_euler_profile.json). The output lists their satellite and destination IDs. For each ordered triple place the DT exits after the old DX exits, so the two types occupy disjoint positions. The new exits still meet the old sink only through Hom(X,T) or Ext¹(X,T) at these cyclic degrees; both groups vanish by the framing. The changed connectors have no cut of total degree at most three against a lower, and no scalar or first reciprocal upper mate. Thus the [generic exactness and dimensions](2026-11-19-194554-exactness-of-the-sixth-cyclic-comparison-with-crossed-old-leaves.md) and the [two-site Tor bound](2026-11-19-194554-alternating-first-marks-at-two-old-sites-force-unbounded-tor.md) continue to hold. Acyclic ordinary eliminations and the private column and row transfers are the same as in the 20-exit construction, with the new DT destinations inserted in the exit rows.

Before eliminating the diagonal packets, the five old sites give a matrix of order 45 after the satellite transfers. Its determinant is −1. The matrix of order 80 retaining the fifty private transfers and the reduced matrix of order 30 also have determinant −1. In order five the reference determinant and its projected value both equal 18,614,589, giving prefactor +1. The projected determinant of the witness is −1.

The [replay record](../../../results/cartan-determinant-counterexample/2026-11-19-crossed-165-euler.md) gives the command and all input files.

The uncrossed 195-component predecessor also has a corrected unit. Keep its original 38 private brick exits, use 33 further private sink exits and the connector multiplicities in the [195-component replay](../../../results/cartan-determinant-counterexample/2026-11-19-reverse-195-corrected-euler.md). Its 6550 incoming columns remain generically independent and its middle excess is 110.

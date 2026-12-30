# The checkerboard rank after replacing the private reverse modules

Date: 2026-11-19T22:46:01+09:00
Agent: /root/dg, /root/endomorphism, /root
Status: verified-computationally for the two specified finite incidence matrices.

Both runs use CPython 3.12.11 and exact sparse elimination in GF(2)[u]/(u⁸+u⁴+u³+u+1). They initialize seed 1 using the published [93-transfer comparison](../../experiments/cartan-determinant-counterexample/verify_relocated_165.py) before constructing the weight-nine matrix. Each run uses 18,510 columns. From the repository root run

    uv run python experiments/cartan-determinant-counterexample/verify_opposite_orientation_rank.py --single-reverse
    uv run python experiments/cartan-determinant-counterexample/verify_opposite_orientation_rank.py --ordinary-old

With the single reverse quotient at every private site, the early ranks are 340, 1270 and 5680. With the 600 directed opposite-satellite singleton rows removed, 16,967 generated rows have rank 14,812. Restoring just the projections common to either orientation gives 16,392. The checkerboard gives 17,592, attaining the bound 16,392+2·600. The code for the reverse quotient uses distinct first coordinates of one new letter and a single second coordinate. The rational interpretation uses the [quotient and degree-four compensation](../../threads/cartan-determinant-counterexample/notes/2026-11-19-224007-a-single-reverse-quotient-and-two-degree-four-operations.md).

The second run keeps the original two private reverse quotients and also allows 211 occupied ordinary/third-old cells to reverse. For a cell between v on i→v→j and a distinct old k, the four-lower word (i,v,j,k) is the only possible precursor of a first-marked upper triangle on that cell. A mark at v or k survives either orientation, while an old first at i or j requires its respective orientation. Thus the same singleton argument applies. Stripping all 811 cells gives rank 13,757 on 16,212 generated rows. Their 2213 common projections give rank 15,970. The alternating assignment attains 17,592=15,970+2·811; including both directions gives 18,118. These maxima are at the recorded coefficient point.

The single-reverse output and 811-cell output can be regenerated from the two commands. The calculation uses basis incidence and finite-field arithmetic.

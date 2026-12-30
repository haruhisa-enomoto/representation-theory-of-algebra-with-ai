# Which second ideal twists pass determinant reciprocity?

Date: 2026-12-02T11:44:26+09:00
Agent: Codex, finite_gluing
Independent audit: deferred.

Status: proved/agent with exact interpolation. Add I_p and I_p(t) to the five marks O(−3),O(−2),O(−1),k_p,K in the period-four Beilinson model of projective three-space. For t≠0 the return determinant is 1+c(t)z. Write h(t)=(t+1)(t+2)(t+3)/6. Then c=h(h−1) for t≤−4 and c=(h−1)(h−2) for t≥1. At t=−3,−2,−1 its values are respectively 0,3,0. Only t=−3 and −1 survive reciprocity.

For the formula use the disk-normalized Cartan from the threefold point note. If G is the four-term Beilinson Cartan, J comprises its Euler projective columns and H their ordinary nonpositive truncated Euler pairing, the determinant is (1−z)⁴ det(H+z JᵗGJ/(1−z)). This is polynomial of degree at most four in z by rank at most four of JᵗGJ. In the full normalized Cartan only the new row and column vary with t. Their entries are polynomials of degree at most three on each indicated chamber, by the cubic formula for line and ideal sections. The intersection entry is constant. Thus each coefficient in z is polynomial of degree at most six in t. Seven exact evaluations in each chamber and five values of z certify the formula identically; the [interpolation verifier](../../../experiments/gorenstein-symmetry-counterexample/verify_second_ideal_twists.py) also tests the three exceptional integers. The standard integral Laurent determinant reciprocity is necessary on both regular sides.

Run `uv run python experiments/gorenstein-symmetry-counterexample/verify_second_ideal_twists.py`. The finite certificate comprises 85 simultaneous integer/rational determinant evaluations.

The [calculation record](../../../results/gorenstein-symmetry-counterexample/second-ideal-twists.md) gives inputs, replay commands and expected results.

# Characters of the four-ideal comparison

For the four twists I_p(i), 1≤i≤4, the point and its universal second-extension fibre on the four-periodic threefold, receiver computed the character of the comparison with the ambient structure sheaf. At the split torus with coordinate weights (1,2,3,5) its Euler value against the point is 2534/75. At the identity character its ordinary Euler value against the structure sheaf is zero. These values show that the punctual complex in the trace argument is nonzero with zero Euler length. The integer coefficient row at the identity is (3,−3,1,0,4,−2).

The deterministic [arithmetic verifier](../../experiments/gorenstein-symmetry-counterexample/verify_four_ideal_character.py) uses rational arithmetic with Python 3.12.11 and SymPy 1.14.0 on Linux x86_64. On December 2, 2026 the two computed values were recorded in the local output. Regenerate them with

    uv run python experiments/gorenstein-symmetry-counterexample/verify_four_ideal_character.py > data/gorenstein-symmetry-counterexample/four-ideal-character.txt

## Replacing the fourth ideal by the structure sheaf

For the separate list O,I_p(1),I_p(2),I_p(3),k,K, the [two-point verifier](../../experiments/gorenstein-symmetry-counterexample/verify_three_ideal_character.py) evaluates the character between two distinct torus-fixed points. The value is −418438/3375 at coordinate weights (1,2,3,5) and zero at the identity. This detects the nonzero image of the adjoint transfer and its zero numerical self-pairing in the infinite-dimension proof. The same versions and date apply. The local output can be regenerated with

    uv run python experiments/gorenstein-symmetry-counterexample/verify_three_ideal_character.py > data/gorenstein-symmetry-counterexample/three-ideal-character.txt

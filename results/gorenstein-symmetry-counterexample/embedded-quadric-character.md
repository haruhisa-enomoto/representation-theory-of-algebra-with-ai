# An involution on the embedded quadric and its two ideal marks

At the split Segre quadric in projective three-space the two ruling involutions fix the marked point. For a rational cyclic return interchanging their two ambient eigenspaces, use two sheets to make the square of the return commute linearly with the involution. The signed determinant on the 52-label cover is 1−4z+16z²−16z³. At z=2, the opposite comparison at O(1) has coefficient 173/71 and the preferred comparison at the same label has coefficient −13/71. The two 26-label algebra regular dimensions are infinite. The individual opposite point test also fails at 87/71. The certificate lists all primitive outcomes; three opposite ruling labels remain undetermined by this specialization.

The deterministic [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_embedded_quadric_character.py) and local certificate were prepared by finite_side on December 2, 2026 with Python 3.12.11 and SymPy 1.14.0 under Linux x86_64. The point is cyclic and its only incidence with the original quadric is at the marked point. The general proof of opposite point infinity uses the five-step recurrence and does not require this involution.

    uv run python experiments/gorenstein-symmetry-counterexample/verify_embedded_quadric_character.py --output data/gorenstein-symmetry-counterexample/embedded-quadric-character.json

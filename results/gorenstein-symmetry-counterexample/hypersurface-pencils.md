# Cartan comparisons for three plane arrangements

On December 2, 2026, finite_gluing used exact integer and rational matrices in SymPy 1.14.0, Python 3.12.11, Linux x86_64. Choose one, two, or three distinct planes through a common line in projective three-space. For each nonempty subset S, take the sheaf of its union in every twist from |S|−1 to 2. Mark also a point on the common line and the fibre of its universal second extension. The three algebras have 21, 26 and 34 primitive labels. On every stated arrangement, both graded injective lattices equal the corresponding projective lattices. The [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_hypersurface_pencils.py) computes the intersection Hom spaces, the projective coordinates and the unimodular constant block, and checks the two polynomial identities which imply the comparisons. Both regular dimensions are nevertheless infinite by the local hypersurface calculation.

To regenerate the local output, run

    uv run python experiments/gorenstein-symmetry-counterexample/verify_hypersurface_pencils.py > data/gorenstein-symmetry-counterexample/hypersurface-pencils.txt

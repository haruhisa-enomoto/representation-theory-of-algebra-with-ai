# Three tangent jets on a rational quartic

On December 2, 2026, receiver computed two successive proper kernels for each jet of the split triple point of ZXY(X−Y)=X⁴+Y⁴ over ℚ. The calculation covers three jets, four possible residues of the lower normalization index, and two orientations. All 24 second kernels have exactly one copy of the indicated shifted residue field. In each case two maps between the kernel and that shift have isomorphic composite. The [geometric construction and the splitting test](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-103441-the-three-tangent-jet-injectives-on-a-rational-quartic.md) give the two shifts, the dual normalization indices and the plane-twist argument extending these finite checks to every integer index. The [Euler-class calculation](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-102509-the-arithmetic-genus-and-jets-on-a-normalized-rational-plane-curve.md) proves the infinite proper dimensions of the two shifts.

The verifier uses QPA-Rust 0.2.1 for the algebra, module and map operations and python-flint 0.9.0 for exact rational vector spaces. The run used Python 3.12.11 on Linux x86_64. The inputs and choices of bases are deterministic. From the repository root run

    uv run --with python-flint python experiments/gorenstein-symmetry-counterexample/verify_quartic_tangent_jets.py --all-residues --output data/gorenstein-symmetry-counterexample/quartic-tangent-jets.json
    uv run --with python-flint python experiments/gorenstein-symmetry-counterexample/verify_quartic_tangent_jets.py --all-residues --verify data/gorenstein-symmetry-counterexample/quartic-tangent-jets.json

The local certificate retains the Hom ranks, dimensions of the covers, summand multiplicities and the isomorphic-composite witnesses. Its SHA-256 is a65daae652313bbddccb189bfd16e7788f7e557856eea7a8cb5608792799db8c.

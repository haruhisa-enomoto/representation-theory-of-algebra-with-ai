# Regular dimensions for point pencils on fixed rational lines

The ordinary host is the 30-dimensional twisted trivial extension of the plane Beilinson algebra over ℚ. The [incidence calculation, complete primitive tests, and orbit proofs](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-092814-the-two-regular-dimensions-for-a-fixed-list-of-point-pencils.md) determine both regular dimensions for each of 229,369 choices. These choices consist of one of the 32,767 nonempty subsets of the 15 specified point modules and the first one through seven members of a fixed sequence of lines. There are exactly 51 algebras with both dimensions four and 229,318 with both infinite. The separate arbitrary-direction result counts 407 numerical incidence patterns passing the integral graded test. It does not classify the dimensions of arbitrary lines realizing those patterns.

The finite replay regenerates its list from the incidence computation, removes the six configurations with certified escaping summands, and evaluates both Betti ranks against every simple, on both sides, over ℚ. The transverse command checks the two orbit-summand splittings in the separate 238-dimensional example.

    e=experiments/gorenstein-symmetry-counterexample/verify_pencil_markings.py
    d=data/gorenstein-symmetry-counterexample
    uv run --with python-flint python "$e" lattice --verify "$d/point-pencil-lattice.json"
    uv run --with python-flint python "$e" escape --verify "$d/escaping-point-pencils.json"
    uv run --with python-flint python "$e" transverse --verify "$d/transverse-escape.json"
    uv run --with python-flint python "$e" finite --jobs 4 --verify "$d/finite-point-pencils.json"

Use `--output` in place of `--verify` to regenerate each certificate. Local data comprise point-pencil-lattice.json, escaping-point-pencils.json, transverse-escape.json, finite-point-pencils.json.

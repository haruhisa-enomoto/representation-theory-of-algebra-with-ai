# Python-QPA AR-map classifier

This is the maintained shared classifier for the Auslander--Reiten-map
counterexample campaign. Candidate generators construct a genuine
`qpa.QuiverAlgebra`; this module then uses the Python boundary onto the
source-faithful Rust QPA engine for every algebra and module computation.

Python performs only campaign-specific control flow and finite graph
bookkeeping. It does not implement a separate module category.

Run the calibration suite from the repository root with:

```bash
uv run python -m unittest discover -s tests -p 'test_ar_map_qpa.py'
```

The frozen Rust implementation in `lib/ar-map-rust-qpa/` remains available to
reproduce existing Rust experiments. Agreement between the two boundaries
checks this translation; it is not independent mathematical verification.

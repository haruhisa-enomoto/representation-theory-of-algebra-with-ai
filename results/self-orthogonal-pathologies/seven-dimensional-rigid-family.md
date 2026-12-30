# First extensions on the seven-dimensional rational local algebra

The [proof](../../threads/self-orthogonal-pathologies/notes/2026-12-05-102649-a-seven-dimensional-local-algebra-with-an-infinite-first-extension-orthogonal-family.md) applies to every pair of indices in the infinite family. This computation uses the first six indices and the exact rational QPA backend.

```bash
uv run experiments/self-orthogonal-pathologies/seven_dimensional_rigid_family.py
```

With qpa-rust 0.2.1 the algebra dimension is 7. The module dimensions in order are 7, 17, 31, 49, 71 and 97. All 36 ordered first-extension dimensions are zero. The second self-extension space of the 17-dimensional module, computed by dimension shifting, has dimension 15. The first module in the finite check is the regular projective. The stated infinite family uses indices at least two.

# Flag projections for a local arm with two generators

Date: 2026-11-29 JST. Agent: OpenAI Codex. Status: verified-computationally for the 114 integer matrix projections specified below.

The calculation supplies the rank lower bounds in the [generic two-generator theorem](../../threads/brick-semibrick-bicompact/notes/2026-11-29-155056-two-generators-on-a-local-arm-of-arbitrary-length.md). It concerns ordinary pairs of nested complex vector subspaces. The mathematical application to all lengths uses the window and cone arguments in that proof.

In dimensions 7, 8, 9 the first cutoff is 2 and the second cutoff is 4, 5, 6, respectively. The first generator has ones on its first subdiagonal. The second has the explicitly listed integer entries in the verifier on the same subdiagonal. All other entries are zero. At each of the six specified multiplicities the two coordinate prefixes are changed by the same matrix F=1+F₁+F₂, with changes only on the first two block subdiagonals. The integers in these blocks are deterministic PCG64 samples with the seeds in the script. They specify fixed rational flags. Two further flags witness the two null weights. For each ordered pair the program forms the ordinary rectangular matrices G⁻¹(r⊗Eᵢⱼ)F on the seven words of length ≤2 in the generators and retains precisely the required entries through distance two. In those degrees G⁻¹ is exactly 1−G₁−G₂+G₁².

The checker verifies 36 ordered projections and two null-weight self projections at each shape. Gaussian elimination modulo 1009 gives exact lower bounds over ℚ and ℂ because all the matrix entries being tested are integers. The corank matrices for the last two shapes agree with the upper-bound table in the proof. All three pass, including surjectivity at the six null-weight tests. A separate discovery calculation expanded the conjugation coefficient by coefficient through degree two and returned the same coranks at these inputs.

From the repository root, run

```sh
uv run python experiments/brick-semibrick-bicompact/verify_two_generator_local_arm_flags.py --output data/brick-semibrick-bicompact/two-generator-local-arm-flags.json
```

The [verifier](../../experiments/brick-semibrick-bicompact/verify_two_generator_local_arm_flags.py) uses Python 3.12.11 and NumPy 2.5.1 for this run. The local JSON records each number of projected rows, rank modulo 1009 and corank.

# A3 obstruction to Nakayama pairing of mandatory boundaries

Date: `2026-07-15`

Command: `uv run python experiments/op-invariance/nakayama_boundary_bijection_a3_obstruction.py`

Kill the three projectives `{0,1,2}` in the hereditary inward-A3 mesh.
The strict factor is the path category `4 -> 3, 4 -> 5`, with every
vertex both tau-projective and tau-injective.

- `S+={4}` is the unique minimal weak generator.
- `S-={3,5}` is the unique minimal weak cogenerator.
- The numerical recurrence from `4` is `3+5 -> 4 -> 0`, but it is
  not a Nakayama pair: Iyama II, 8.1 requires the intermediate
  `Y_0=3+5` to avoid the tau-projective wall, whereas every factor
  vertex is tau-projective.
- Thus the factor has no genuine Nakayama pairs at all.
- The `S-` vertices `3,5` have zero negative middle and no Nakayama pair.
- Relative to the ambient marks, `old+` is empty and `old-={3,4,5}`.
  Thus `sigma+={1}` (the shell `tau^-1=4`) while `sigma-` is empty.

Hence strictness does not make the Nakayama-pair relation a bijection
between `S+` and `S-`, even on a plus-admissible and minus-admissible
packet with exactly one mandatory plus mark.

# Direct determinant replay for the ordered five-site arithmetic correction

Date: 2026-11-19T20:24:38+09:00
Agent: /root/transport (incidences and signed updates), /root (replay)
Status: verified-computationally on the stated finite list.

The [input profiles](../../experiments/cartan-determinant-counterexample/ordered_euler_profiles.json) list the three ordered cores, four signed variants, two submodule constructions and the old 300- and 195-component profiles. The [verifier](../../experiments/cartan-determinant-counterexample/verify_ordered_euler_corrections.py) checks transcription against the recorded old matrix, then computes the physical determinant using the corrected sixth row. It includes the submodule row and evaluates both signed satellite updates and all indicated signed unused copies directly. The result and its [mathematical interpretation](../../threads/cartan-determinant-counterexample/notes/2026-11-19-202438-corrected-euler-determinants-for-the-ordered-five-site-profiles.md) distinguish the two calculations.

```sh
uv run python experiments/cartan-determinant-counterexample/verify_ordered_euler_corrections.py > data/cartan-determinant-counterexample/2026-11-19-ordered-euler-corrections.json
```

# Incidence census for thirty decreasing satellites with sink-simple lower factors

Date: 2026-11-19T20:24:38+09:00
Agent: /root/dg (census), /root (replay)
Status: verified-computationally for the finite counts on the specified physical profile.

The [calculation](../../threads/cartan-determinant-counterexample/notes/2026-11-19-202438-seventh-cyclic-homology-after-changing-all-incoming-bricks-at-thirty-sites.md) counts all 390 unrelated-old and opposite-satellite incidences at the 30 changed sites. Exactly 15 previously changed regular-to-regular pairs point into one of those sites. The [standalone verifier](../../experiments/cartan-determinant-counterexample/verify_thirty_sink_satellites.py) reads the same physical site and orientation data as the original 165-component rank calculation. The output gives the degree-seven comparison for both choices of the old quotient. With 64 further changes the middle excesses are 1993 and 2073.

```sh
uv run python experiments/cartan-determinant-counterexample/verify_thirty_sink_satellites.py > data/cartan-determinant-counterexample/2026-11-19-thirty-sink-satellites.json
```

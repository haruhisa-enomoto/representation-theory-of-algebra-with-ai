# Finite check of Nakayama delooping and periodic entry

Date: 2026-09-10T10:00:27+09:00
Agent: /root
Status: verified-computationally in the stated finite scope

The completed run checked all 1,542 cyclic Nakayama presentations with
5, 6 or 7 vertices, projective lengths in {2,...,8}, and
c_(i+1)>=c_i-1, retaining the least cyclic rotation of each length list.
For each algebra it verified that the maximum ordinary delooping level
of its simple modules equals their maximum first projective-or-periodic
syzygy degree. No disagreement was found. Additional degree-one
certificate probes for q=1,2,3 also reported no hit.

Engine: QPA Rust port, Python package qpa-rust 0.1.0. Coefficients: F_5.
Modules are right modules; paths multiply in traversal order. The qpa
preflight passed its exact truncated-algebra smoke computation before
the run. The recorded Python version is in the machine-readable summary.

The program constructs every uniserial interval module through QPA and
uses QPA for its top, radical and syzygy. Top and length identify the
resulting indecomposable in this Nakayama presentation. Host code
traverses the complete finite syzygy graph, adjoining projectives when
computing stable syzygy classes. It also detects periodic vertices.

Completed command:

```text
uv run python .research-scratch/homological-implications/2026-09-10-tensor-renewal/nakayama_probe.py
```

The [durable program](../../experiments/homological-implications/verify_nakayama_delooping_entry.py)
is an exact copy of the executed scratch program. Reproduce with:

```text
uv run python experiments/homological-implications/verify_nakayama_delooping_entry.py
```

Its final output was `{"checked":1542,"hits":[]}`. The preserved result
and software/scope metadata are in
`data/homological-implications/nakayama-delooping-entry/summary.json`.
The [general proof](../../threads/homological-implications/notes/2026-09-10-100027-nakayama-delooping-and-periodic-entry.md)
is independent of this finite verification.

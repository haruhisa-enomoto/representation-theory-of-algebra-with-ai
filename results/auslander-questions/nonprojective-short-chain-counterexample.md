# Nonprojective short-chain and Hom-length counterexamples

Date: 2026-09-12T10:06:10+09:00
Agent: /root

Status: verified-computationally in the exact scope below; the linked
proof establishes the unrestricted statement independently.

The [proof](../../threads/auslander-questions/notes/2026-09-12-100610-nonprojective-modules-outside-short-chain-starts-can-share-composition-factors.md)
refutes the nonprojective versions of AUS-041 and AUS-042 over every
field. This computation checks its eight- and twelve-dimensional
examples over Q and F₂.

The first algebra has vertices 1,2,3,4, arrows 1→2, 2→1, 1→3 and
2→4, and all length-two paths zero. The second adds vertices 5,6 and
arrows 5→1 and 6→2, keeping every length-two path zero. In both,
M and N have one-dimensional spaces at 1 and 2 and zero elsewhere;
M has only 1→2 nonzero and N only 2→1 nonzero, with scalar one.

For both fields and algebras QPA confirms:

- M,N are nonisomorphic bricks, both of projective dimension one;
- their minimal resolutions have P_1,P_2 in degree zero and the
  respective simple projectives P_3,P_4 in degree one;
- τM=S_3 and τN=S_4;
- the witnesses are injective in the eight-dimensional algebra and
  noninjective in the twelve-dimensional algebra.

The F₂ AR-knitting queues exhaust at 10 and 18 indecomposables,
respectively. Every indecomposable X in these complete censuses satisfies

    Hom(M,X)=0 or Hom(X,τM)=0,
    Hom(N,X)=0 or Hom(X,τN)=0,
    dim Hom(M,X)=max(0,dim X_1−dim X_3),
    dim Hom(N,X)=max(0,dim X_2−dim X_4).

No full Q census is claimed. The general proof needs no census.

Engine: Python bindings of the source-faithful Rust QPA port,
`qpa-rust` 0.1.0. The `qpa` preflight passed. Fields: Q and F₂.
Conventions: right modules, row vectors and traversal-order path products.
These encode the same arrow representations as the proof's left modules
with composition-order products. All algebra and module operations use
QPA; Python constructs the presentations and checks the returned data.

Generate from the repository root:

```sh
PYTHONPATH=. uv run python experiments/auslander-questions/verify_nonprojective_short_chain_counterexample.py
```

Certificate:
`data/auslander-questions/nonprojective-short-chain-counterexample.json`.
It records both presentations, engine version, witness invariants, and
each F₂ census with the Hom values. Check an existing certificate with:

```sh
PYTHONPATH=. uv run python experiments/auslander-questions/verify_nonprojective_short_chain_counterexample.py --verify data/auslander-questions/nonprojective-short-chain-counterexample.json
```

The citation audit is separately preserved at
`data/auslander-questions/nonprojective-short-chain/citations.json`.
Regenerate it with the repository citation tool for
`doi:10.1215/ijm/1256045730 --json`. The recorded query exhausted 102
OpenAlex records, merged to 97; Semantic Scholar returned HTTP 429.

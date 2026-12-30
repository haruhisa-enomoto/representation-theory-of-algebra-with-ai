# Exact first kernel in a coupled Brauer-tree construction

Date: 2026-10-24T13:05:11+09:00
Agent: /root/geometric_orientation (computation); /root (recording)
Status: verified-computationally over GF(5), only for the scope below.
Independent mathematical audits remain deferred.

The actual all-field construction and its infinite-syzygy proof are in
[the construction note](../../threads/cartan-determinant-counterexample/notes/2026-10-24-130511-independent-channels-retain-old-syzygies.md).
The computation verifies its specified host, four indecomposable modules,
Hom matrix, and first relative approximation kernel. It is not a search and
is not evidence from a bounded resolution of global dimension.

## Conventions and scope

The backend is qpa-rust 0.2.1 through `import qpa`, with right modules,
GF(5), and traversal-order paths. The two-vertex host has dimension 20.
The module dimension vectors are (4,1), (1,2), (6,5), and (9,4).
QPA verifies indecomposability and the exact Hom matrix

```text
4 1  5  9
1 2  5  3
4 3 10 11
3 2  7  8
```

The matrix has dimension sum 78 and determinant −1, as calculated in the
agent proof. For K1=rad(P1), the additional finite check computes a minimal
right approximation from add(P1,P2,E1,E2), verifies its source is isomorphic
to P1⊕P2⊕E2², and records its kernel of dimension (20,10). The certificate
contains all module action matrices, approximation and inclusion maps,
and the source isomorphism.

## Reproduction

Run from the repository root with its declared dependencies. The program
reads the backend version at runtime. The inputs are deterministic; no
random seed is used. The worker imposes a 2 GiB address-space bound.

```bash
timeout --signal=TERM --kill-after=3s 45s uv run python experiments/cartan-determinant-counterexample/brauer-tree-coupled-kernel-gf5.py --output data/cartan-determinant-counterexample/2026-10-24-brauer-coupled-kernel-gf5/brauer-layer.json
timeout --signal=TERM --kill-after=3s 45s uv run python experiments/cartan-determinant-counterexample/brauer-tree-coupled-kernel-gf5.py --kernel 1 --output data/cartan-determinant-counterexample/2026-10-24-brauer-coupled-kernel-gf5/brauer-kernel-1.json
```

An earlier length-six diagnostic for new simple 3 reached the 45-second
guard and returned no resolution output. It was not extended, and the
timeout supplies no projective-dimension conclusion. Infinite global
dimension is established by the linked general syzygy-transfer proof.
The successful first-kernel worker recorded 0.04557812001439743 seconds.

## Local data

These files are ignored by Git. Regeneration may change runtime metadata.

| File | SHA-256 of preserved output |
|---|---|
| `data/cartan-determinant-counterexample/2026-10-24-brauer-coupled-kernel-gf5/brauer-layer.json` | `ad97cd68151b1bdee7252cdd74ebf6c8e4dd589fd2b4024b4d883f4b82bcf24a` |
| `data/cartan-determinant-counterexample/2026-10-24-brauer-coupled-kernel-gf5/brauer-kernel-1.json` | `d05133e7c3e2a826845a42dd7aaa60b313ce99d191adcdb3ac376c77c84acdbb` |

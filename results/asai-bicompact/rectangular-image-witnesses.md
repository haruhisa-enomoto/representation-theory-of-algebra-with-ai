# Finite modules for two direct-sum decompositions

Date: 2026-11-19
Agent: OpenAI Codex
Evidence: verified-computationally for the four rational instances below.

The [proof note](../../threads/asai-bicompact/notes/2026-11-19-111114-finite-witnesses-for-two-incompatible-decompositions.md) gives a finite incoming module M and outgoing module N on the quiver of a map of representations. The source witness X and target witness Y take s=1. In each case the five dimensions of Hom(M,N), Hom(M,X), Hom(X,N), Hom(M,Y), Hom(Y,N) are zero.

| (p,q) | algebra dimension | nonzero vertex dimensions of X | nonzero vertex dimensions of Y |
|---|---:|---|---|
| (1,2) | 33 | (2,3,1) | (1,2,1) |
| (2,1) | 33 | (1,2,1) | (1,3,2) |
| (2,2) | 39 | (2,3,1) | (1,3,2) |
| (2,3) | 45 | (3,4,1) | (1,3,2) |

The vertex order is o,h,z on the source, then o,h,z on the target. The verifier uses right modules and path products in traversal order. It constructs the projective cokernel and the injective kernel from bases of the Hom spaces for the arrows, then evaluates the Hom spaces on the doubled bound quiver with QPA. The proofs of the lower bounds and the assertions about finite enlargements are in the note.

The deterministic run used Python 3.12.11 and qpa-rust 0.2.1. The local output is `data/asai-bicompact/rectangular-image-witnesses.json`, SHA-256 `e891d15c0d5ff6b78a6f9a96676c3f3078309c7c767f6bc74cf5b5fc74633453`. From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/asai-bicompact/verify-rectangular-image-witnesses.py > data/asai-bicompact/rectangular-image-witnesses.json
```

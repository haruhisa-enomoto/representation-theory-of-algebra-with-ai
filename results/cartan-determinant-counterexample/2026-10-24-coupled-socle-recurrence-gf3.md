# Completed construction pilot: coupled-socle-recurrence-gf3

Date: 2026-10-24T11:52:07+09:00
Agent: /root (record preparation); mathematical construction by /root/graded_realization

All outputs are local under `data/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3/`. Create that directory before regeneration. The exact output manifest is below; timings and absolute diagnostic paths need not reproduce byte for byte. No independent mathematical audit was performed.

The scripts use qpa-rust 0.2.1. For the GF(5) scripts, pass each output path explicitly as shown below. For the GF(3) scripts, the output directory is set from the repository root. Run QPA preflight before regeneration.

# Coupled negative-Cartan sources and the retained syzygy cycle

Date: 2026-10-24T11:52:07+09:00
Agent: /root/graded_realization; record prepared by /root
Scope: exact computations over GF(3), qpa-rust 0.2.1, right modules and
traversal-order path multiplication. Cartan projectives index rows.
No counterexample was found. These records preserve the completed pilot before the owner redirected
the campaign to theoretical chains of constructions. No nearby pilot is pending.

## The coupled source

Take vertices0,1,2 and arrows

    a,e:0->1, b:1->0, c:1->2, d:2->1, f:2->0.

For L=6,8,10 the source tested was

    A_L = GF(3)Q/(dc,eb,be,fa,ecf-ab,dba-fe,R^L),

where R is the arrow ideal. The two mixed-relation weight equations imply
w(c)+w(d)=0, so no strictly positive arrow weights make this displayed
presentation homogeneous. This does not exclude a grading after changing
coordinates, and is not a finite-global-dimension argument.

QPA returned:

    L=6:  dim32, C=[[5,5,2],[5,5,3],[2,3,2]], det=-5;
    L=8:  dim39, C=[[5,6,3],[6,7,4],[3,3,2]], det=1;
    L=10: dim42, C=[[6,6,3],[7,8,4],[3,3,2]], det=3.

No resolutions were requested for those three algebras. Each worker completed
in less than0.42 seconds wall time; maximum recorded RSS was72,692KiB.
The exact inputs/results are coupled-L6.json, coupled-L8.json and
coupled-L10.json, produced by coupled-nonhomogeneous-cartan-gf3.py.

## Five actual determinant-minus-one quotients

The two cofactors C_(0,1) and C_(1,0) of A_6 are -4. QPA identifies the
nonzero two-sided socle paths acdba, bacdb, bacf. Thus the five quotients

    B_0=A_6/(acdba),
    B_1=A_6/(bacdb),
    B_2=A_6/(bacf),
    B_3=A_6/(bacdb+bacf),
    B_4=A_6/(bacdb+2bacf)

all have dimension31 and determinant-1. The Cartan matrices are

    C(B_0)=[[5,4,2],[5,5,3],[2,3,2]],
    C(B_i)=[[5,5,2],[4,5,3],[2,3,2]] for i=1,2,3,4.

The code verifies the correction is nonzero and is annihilated on both
sides by every arrow, then recomputes the exact quotient Cartan matrix.
The four lines in span{bacdb,bacf} are all its GF(3)-rational projective
lines. No claim about every socle line in other corners is made.

## Finite prefix and exact nontermination detector

The first B_0 calculation used minimal projective covers and verified each
cover/kernel short exact sequence. Its syzygy dimension vectors for S_0 are

    Omega^0=(1,0,0),       Omega^1=(4,4,2),
    Omega^2=(6,6,4),       Omega^3=(9,7,3),
    Omega^4=(21,20,12),    Omega^5=(28,30,18),
    Omega^6=(64,56,31),    Omega^7=(112,107,61),
    Omega^8=(184,184,110).

The next projective term exceeded the preset768-dimensional guard. This
prefix alone proves pd(S_0)>=8. It does not prove infinite projective
dimension. Its full matrices and checks remain in socle-correction.json;
the worker took1.288 seconds wall time and recorded182,968KiB maximum RSS.

Root then proposed the specific bA/eA direct-summand detector. QPA verifies
it for every B_i. Put U=bB_i and V=eB_i. For B_0,

    dimvec U=(3,2,1), dimvec V=(2,2,1),
    Omega U ~= V,
    Omega V ~= U direct_sum N,  dimvec N=(0,1,1).

For i=1,2,3,4,

    dimvec U=dimvec V=(2,2,1),
    Omega U ~= V direct_sum L, dimvec L=(1,1,0),
    Omega V ~= U direct_sum N, dimvec N=(0,1,1).

These are direct-summand assertions, not just dimension-vector equalities.
Each certificate stores the projective covers, kernel inclusions, exactness
checks, QPA summand matrices, a check that their direct sum is isomorphic
to the full kernel, and explicit isomorphism matrices identifying U or V
with the indicated summand. The nonzero mutual summands force infinite
projective dimension: finite projective dimensions would give
pd(U)>=pd(V)+1 and pd(V)>=pd(U)+1. Consequently all five B_i have infinite
global dimension. This is verified-computationally only over GF(3).

The detector workers each completed in less than0.115 seconds wall time,
with maximum recorded RSS37,756KiB. Their exact files are socle-line-0.json
through socle-line-4.json. All workers had external180-second wall and
1.5GiB address-space guards; none hit either guard.

## Regeneration and record boundaries

From the repository root:

    uv run python tools/research_preflight.py --profile qpa
    uv run python experiments/cartan-determinant-counterexample/coupled-nonhomogeneous-cartan-gf3.py
    uv run python experiments/cartan-determinant-counterexample/coupled-socle-prefix-gf3.py
    uv run python experiments/cartan-determinant-counterexample/coupled-socle-recurrence-gf3.py

The scripts use QPA for all algebra, module, kernel, decomposition, and
isomorphism operations. Existing lib/cartan_search helpers only enumerate
path words and solve integer weight equations. No experiment is imported
as a library. The initial first chart in pilot.py had a38-element prescribed
normal basis and a seven-slot deformation. Its monomial baseline passed
the Cartan test and the positive-grading exclusion. The first nonzero
specialization stopped before construction on a scalar-multiplication
API error, subsequently corrected to scale_left. It was not rerun:
root proved the whole flat chart is unitriangularly gauge equivalent to
its monomial seed. That proof belongs to root; this file does not audit it.

The socle-line certificate byte sizes and SHA-256 values are:

    0:19646 47a276927014361392fbf728ba13b05992e05455212d52f374d250d245c4bbee
    1:19849 0a3ee24401fd32aaa74da7ff2675de3bfdaaffccac58ffb8fd8032e3e53dd0a3
    2:19848 2ff71dc5a88d6660c68079a09ea805182c6e157a9082b5df50f31b6a9b9cfe06
    3:19882 b8ac34746e4d6f96eeb0d3747536250c06db28c74ca1a6111ba3ea44c47d83e8
    4:19884 c69c221142add91e2d0bf5878746d0de521378e5f6545f05225ca30df5952c8f

The final multistep realization task supersedes the suggested nearby
deformation be-cd. That suggested pilot was not run.


## Local output manifest

```json
[
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3/coupled-L10.json",
    "bytes": 1278,
    "sha256": "b6c2e43381857de6aa1dcfa77b9eef147a9b036f996a68f675a6df969f928e86"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3/coupled-L6.json",
    "bytes": 1277,
    "sha256": "6bfced3fa7c44b7697261b42d7a49d14e00b04a4e5024c5fc00aabc9c4014ae8"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3/coupled-L8.json",
    "bytes": 1275,
    "sha256": "359c62af2fe0d9d2031f172dff7e602e1bf2f3c17e6d1b4f419a3f86f4efc03a"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3/coupled-disposition.json",
    "bytes": 474,
    "sha256": "a54b9a13e6b1db262402cc5bcb2aaba8a95f399c20e3e617d2874af66e1a9f57"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3/socle-correction-disposition.json",
    "bytes": 132,
    "sha256": "58e1ed721e09d79b3c2b75849b8c4802435ef57d3fe53af739469fddc2f205e1"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3/socle-correction.json",
    "bytes": 25131339,
    "sha256": "4a9e64c4c6d4cd29fb6d103f6e42408dff7c23a8f3996a787e50760d46cb630f"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3/socle-family-disposition.json",
    "bytes": 705,
    "sha256": "64b4516c5346cb3bdf42c2d5f10f8030f132b6d5c5b654c27e1634c3762b2c81"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3/socle-line-0.json",
    "bytes": 19646,
    "sha256": "47a276927014361392fbf728ba13b05992e05455212d52f374d250d245c4bbee"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3/socle-line-1.json",
    "bytes": 19849,
    "sha256": "0a3ee24401fd32aaa74da7ff2675de3bfdaaffccac58ffb8fd8032e3e53dd0a3"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3/socle-line-2.json",
    "bytes": 19848,
    "sha256": "2ff71dc5a88d6660c68079a09ea805182c6e157a9082b5df50f31b6a9b9cfe06"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3/socle-line-3.json",
    "bytes": 19882,
    "sha256": "b8ac34746e4d6f96eeb0d3747536250c06db28c74ca1a6111ba3ea44c47d83e8"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3/socle-line-4.json",
    "bytes": 19884,
    "sha256": "c69c221142add91e2d0bf5878746d0de521378e5f6545f05225ca30df5952c8f"
  }
]
```

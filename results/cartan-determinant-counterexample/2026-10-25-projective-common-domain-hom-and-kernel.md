# Exact shared-source Hom matrix and an active row kernel

Date: 2026-10-25T05:48:13+09:00
Agent: /root/geometric_orientation; integration and promoted run by /root
Status: verified-computationally over GF(7), at the scope below

## Input and conventions

The [projective-domain source](../../threads/cartan-determinant-counterexample/notes/2026-10-25-054813-a-projective-common-domain-retains-the-negative-unit-and-resolves-the-first-radical.md)
specifies the coefficient T, ordinary R, common domain D=R and shared
evaluators. The base B has dimension220. The ordered right modules are
P0,P1,P2,Z,S2,E1,E2',A, with dimensions40,37,33,2,1,150,139,11,
summing to413. Products of paths follow traversal order and matrices
act on row vectors. The matrix has Hom sources in rows. Its determinant
is unaffected by switching to the transposed Cartan convention.

QPA constructs T and its products, B as a quotient with its multiplication
table, each module from exact actions, all Hom spaces, the full relative
approximation and its kernel, and the four summand tests. Python encodes
the stated presentation and literal graph basis; no module algorithms
are reimplemented. B has three vertex generators and217 redundant arrows,
with15774 composable quadratic multiplication relations. This quotient
has dimension220; the presentation contains linear relation terms and
is not claimed admissible. No simple resolution of that presentation is
requested.

## Reproduction and output

- Self-contained program: [2026-10-25-projective-common-domain-hom-and-kernel.py](../../experiments/cartan-determinant-counterexample/2026-10-25-projective-common-domain-hom-and-kernel.py)
- Backend: qpa-rust 0.2.1, Python 3.12.11, exact GF(7)
- Deterministic input; no random seed or external input files
- Command from repository root:

```text
uv run python experiments/cartan-determinant-counterexample/2026-10-25-projective-common-domain-hom-and-kernel.py --output data/cartan-determinant-counterexample/2026-10-25-projective-common-domain-hom-and-kernel.json
```

The promoted program completed successfully in 30.125 seconds.
Output: `data/cartan-determinant-counterexample/2026-10-25-projective-common-domain-hom-and-kernel.json`. SHA256:
`89b411279c7d4a29bbf4a7396648ef078e755f241c1998e639034569d36edbc6`. Timing metadata changes on regeneration.

The output contains all64 Hom entries, module dimension vectors, exact
approximation matrices and kernel-inclusion matrices, and the four
summand decisions. It saves completed stages before proceeding. No
untracked input is needed to regenerate the certificate.

## Results and exact limits

All64 Hom entries match the symbolic basic matrix in the source note.
Their sum is912. Basicness and determinant-1 are supplied by that
constructing proof; this program certifies the Hom matrix directly.

For fX=(fI,fT,fT), with dimension vector(2,3,3), the incoming Hom
dimensions are2,3,3,0,3,11,12,6. QPA's full right approximation uses
the ordered list P0,S2,A,P2,Z,E1,E2',P1. Its source has dimension372
and vector(109,120,143). The actual kernel has dimension364 and
vector(107,117,140). This is a full approximation, not a claimed
minimal cover; redundant projective summands may remain.

None of fX, inflated V', inflated B_b, or J_e is a B-module direct
summand of that particular kernel. These four negative answers do not
exclude a return through a nonsplit extension or through represented
submodules. No global-dimension computation is claimed.

The separate [nonsplit row return](../../threads/cartan-determinant-counterexample/notes/2026-10-25-054813-retained-inflated-domains-have-an-infinite-nonsplit-row-return.md)
does prove infinite global dimension, over Q and GF(7), for all common
domains in add(R+Z+S2+A). Its status is proved/agent, not independently
audited or owner-checked. The computational negative summand tests and
that symbolic obstruction are compatible.

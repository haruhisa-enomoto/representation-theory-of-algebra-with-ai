# An actual projective model of the changed exceptional object N_Y

Date: 2026-10-10T01:07:00+09:00
Agent: /root/adjoint_construction; record assembled by /root
Status: `verified-computationally` over Q for the exact maps, Ext² basis,
projective terms and four cohomology dimension vectors below;
`proved/agent` for their interpretation and minimality.
No independent audit or owner check was performed.

This realizes cotilting_construction's changed exceptional object

    N_Y=L_(N_F)(N_G)=Cone(N_F[-2]^7 --evaluation→ N_G).

Its purpose is to supply an actual finite projective complex for a later
ordinary transfer. No endomorphism algebra, full transfer algebra, orbit,
eventual counit, or GSC counterexample is computed here.

## Input and conventions

The source is the ordinary25-dimensional Liu–Shen algebra already used
in the campaign. The exact rational modules are loaded from
the `higher_serre_modules.json` member of `data/gorenstein-symmetry-counterexample/liu_shen_higher_serre.zip`, specifically
`negative.F` and `negative.G`. Their dimension vectors are

    N_F=(4,12,33),       N_G=(21,66,187).

That bundle is also retained in root's durable higher-Serre ZIP. Its
SHA256 for this run was

    d011cf6373d12a095bb499984b95c6ef0d89ae886bb13170c589b6012ae2a9bf

The established input identifies N_F=S^(-1)F[2] and N_G=S^(-1)G[2].
Thus the already established exceptional-pair calculation gives
RHom(N_F,N_G)=Q[-2]^7. This input and the exceptional-pair mutation
interpretation are retained with cotilting_construction's provenance;
the earlier Serre calculations were not independently rechecked here.

QPA uses right row representations with arrows1→2→3, representing the
opposite of the paper-left algebra. Let P_i denote its indecomposable
projectives. Their dimension vectors are

    P_1=(1,4,13),       P_2=(0,1,5),       P_3=(0,0,1).

The saved complex uses QPA's homological degrees. Its cochain degree is
the negative of its QPA degree. A module M[-2] therefore sits in
cochain degree2, or QPA degree-2.

## Actual resolutions and evaluation representatives

QPA constructed the minimal resolutions

    0→P_3 --d_F2→ P_2^4 --d_F1→ P_1^4 → N_F→0,
    0→P_3^4 --d_G2→ P_2^18 --d_G1→ P_1^21 → N_G→0.

Their total term dimensions are97 and490. All term representations,
differentials and augmentations are saved in the expanded mutation certificate.

The only Ext calculation needed is

    Ext²(N_F,N_G)
      =Hom(P_3,N_G) / Im(Hom(P_2^4,N_G)→Hom(P_3,N_G)).

The two Hom spaces have dimensions187 and264. Instead of solving a
large generic module-Hom system, the script calls QPA's
`ModuleElement.hom_from_projective` on each of the66 basis vectors of
N_G at vertex2 and on each of the four projective summands. QPA map
composition with d_F2 produces the264 rows in Q^187. The exposed QPA
`complement_in_full_row_space` operation returns a7-dimensional
complement. The seven representatives are standard coordinate rows
at zero-based positions

    31, 84, 124, 154, 166, 175, 185

in the saved vertex3 basis of N_G. Every representative is instantiated
as a checked QPA module map P_3→N_G. Thus these are actual evaluation
maps, not just Ext dimensions.

QPA's `lift_from_projective` then lifts each representative through
P_1^21→N_G. Each of the seven equalities

    lift_j followed by augmentation = representative_j

is checked as equality of module maps. Combine the lifts into

    E_tilde:P_3^7→P_1^21.

No further comparison components are required: the shifted projective
resolution of N_F[-2] and the resolution of N_G overlap only in
cochain degree0. All seven lifts are saved explicitly.

## The minimal four-term complex

After reordering each direct sum to put the N_G term first, the
cochain projectives and differentials are

    C^-2 = P_3^4,
    C^-1 = P_2^18 direct_sum P_3^7,
    C^0  = P_1^21 direct_sum P_2^28,
    C^1  = P_1^28,

    d^-2 = (d_G2,0),

    d^-1 = [[d_G1, -E_tilde],
            [0,    -d_F2^7]],

    d^0 = (0,-d_F1^7).

These signs match QPA's mapping-cone convention. Changing the uniform
evaluation sign gives an isomorphic cone. The saved matrices use
QPA's direct-sum order, namely the shifted N_F term first and the
N_G term second, rather than the displayed reordered notation.

The term data are:

| Cochain degree | Dimension vector | Total dimension |
|---|---|---:|
| -2 | (0,0,4) | 4 |
| -1 | (0,18,97) | 115 |
| 0 | (21,112,413) | 546 |
| 1 | (28,112,364) | 504 |

The total is1169. The complex was built using QPA's finite complexes,
chain-map constructor and mapping-cone operation. QPA checked that
every pair of adjacent differential matrices composes to zero.

This complex is already minimal. The resolution blocks lie in the
radical. The only new block E_tilde goes from P_3 to P_1 and hence
also lies in the radical (indeed in its square for this presentation).
The same-vertex projectives occurring in adjacent total degrees have
zero blocks between them. Thus no projective isomorphism block can
cancel. This minimality argument does not call a large decomposition
or endomorphism calculation.

## Cohomology and interpretation

QPA computed all four cohomology dimension vectors over Q:

    H^-2(C)=0,
    H^-1(C)=0,
    dimvec H^0(C)=(21,66,187),
    dimvec H^1(C)=(28,84,231).

The actual mapping-cone triangle identifies the modules themselves:

    H^0(C)=N_G,       H^1(C)=N_F^7,

with no other cohomology. This follows from the long exact sequence of
the triangle N_F[-2]^7→N_G→C; it is not an inference of module
isomorphism from dimension vectors alone. The direct
homology calculations are finite consistency checks of the assembled
complex, not an independent proof audit.

Because the seven source maps form the complete Ext² basis and the
other derived Hom groups vanish by the established input, C is the
left-mutation object N_Y. Its exceptionality is the usual consequence
of mutation of the established exceptional pair; exceptionality was
not tested by a new large self-Ext computation.

## Replay and resource record

The Python QPA preflight passed with qpa-rust0.1.0. All arithmetic in
the completed run was rational. The promoted equivalent invocation from the
repository root is

    uv run python experiments/gorenstein-symmetry-counterexample/build_liu_shen_mutated_ny.py --ext --homology

Both this builder and the replay script enforce a3GiB address-space
guard and180 CPU-second guard. The resolution-only pilot took8.4s
and peaked near161MiB. The complete successful construction and four
homology computations took119.16s and peaked at417556KiB, about408MiB.

An initial call to the generic QPA `ext1` routine on ΩN_F,N_G hit the
3GiB guard and aborted. It was replaced by the projective-generator
calculation described above, not retried with a larger allocation.
No unrelated process was stopped. The failed call supplies no
mathematical evidence.

The durable output is `data/gorenstein-symmetry-counterexample/liu_shen_mutated_ny.json.gz`, a61601-byte deterministic gzip of the10198391-byte JSON certificate. It saves all projective terms, differentials, the Ext boundary matrix, basis representatives, lifts and homology. The standalone builder and replay programs are under `experiments/gorenstein-symmetry-counterexample/`; see the [computation manifest](../../../results/gorenstein-symmetry-counterexample/liu-shen-mutated-ny.md).

The certificate hashes are

    JSON: 07fa4f655e58417ec0fbe33cc759f7f0d00049c91ce567dbbeeee4c916b8d046
    gzip: f8367ee284ff00caf4bd41999adfe144a564bb11d01e9d85e854f6f458a159b1

The direct replay was run successfully:

    uv run python experiments/gorenstein-symmetry-counterexample/replay_liu_shen_mutated_ny.py

It reconstructs the algebra, checks the saved term representations and
module maps, and checks the differential composites. Adding
`--homology` recomputes the four groups; that optional second homology
run was not needed after the successful builder run.

The compressed certificate is self-contained for reloading the
projective complex. Regenerating its Ext representatives uses the
existing rational module bundle. The lead promoted the completed certificate without rerunning the full construction; the quick exact-complex replay passed after promotion. No process remains running.

At completion, root relayed cotilting_construction's theoretical
exclusion of the concrete three-projector word motivating this input:
its relevant comparison functors are conservative. That sibling result
is not rechecked here. The complex remains a reusable positive mutation
building block, not a surviving GSC candidate.

The full [changed-word exclusion](2026-10-10-010700-changed-projectors-and-an-ordinary-coupled-block.md) is preserved separately with its constructing provenance.

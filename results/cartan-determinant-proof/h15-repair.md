# One projective-map image repairs the graded corner

Date: 2026-10-24
Agent: /root/graded_realization (construction); /root (canonical verification)
Status: verified-computationally over GF(2), for the fixed fifteen-object
category. Scalar extension is proved/agent in the linked note. No independent
mathematical audit or owner check.

## Exact result

Start with Claim 73's 48-dimensional ADR algebra A and its fourteen-object
category M14. Adjoin only H=image(f), where f:P2->P3 is the source lift
identified by the [singular-corner certificate](singular-corner.md).
The resulting graded projective corner B15 has global dimension four,
simple projective dimensions [1,2,3,4], and the original Cartan matrix.
Its graded Cartan determinant is one, and all fifteen categorical
self-loop dimensions are zero.

The [mathematical note](../../threads/cartan-determinant-proof/notes/2026-10-24-042812-one-projective-map-image-repairs-the-graded-corner.md)
gives the source algebra, exact H matrices, both corner presentations,
all simple-resolution multiplicities, the graded Cartan matrix, and the
separate scalar-extension argument. In the repaired presentation the old
zero product a3a1 becomes a3a1=a5a8a6. The arrow a1 moves from degree two
to degree three, making this a homogeneous relation of degree five.

The ordinary A-module H has dimension vector (2,2,1,0), endomorphism
algebra GF(2), and projective dimension one. The enlarged endomorphism
algebra has dimension 273 and radical dimension 258. The projective corner
still has dimension 48. This is one fixed repair, not a module census,
full image closure, or universal termination theorem.

## Program and exact command

The standalone tracked programs are
[verify_h15_repair.py](../../experiments/cartan-determinant-proof/verify_h15_repair.py)
and its [GAP companion](../../experiments/cartan-determinant-proof/h15_repair.g).
They reconstruct A and all fifteen modules directly. GAP computes the
radical powers once and uses them both for the Cartan layers and for the
48-dimensional regular action. There is no dependency on old scratch
output and no experiment is imported as a library.

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python tools/research_preflight.py --profile qpa-gap
timeout 185s uv run python experiments/cartan-determinant-proof/verify_h15_repair.py \
  --output-dir .research-scratch/cartan-determinant-proof/2026-10-24-corner-resolutions/canonical-h15-repair \
  --certificate data/cartan-determinant-proof/h15-repair/certificate-GF2.json \
  --timeout 180 --memory-mib 1536
```

The driver defaults to scratch output; the certificate option above promotes
only the compact result. The larger matrix exports and logs are regenerable
in the chosen scratch directory.

## Checks and module conventions

Source modules are right A-modules in the QPA ADR convention. The corner
is B15=e gr_rad End_A(M15)^op e. Its regular matrix algebra is presented as
B15^op through the supported `StructureConstantsAlgebra.as_quiver_algebra`
operation, so its QPA right modules represent left B15-modules. Projective
labels are matched by their distinct dimensions 15,14,12,7.

The verifier checks the original simple projective dimensions, the fifteen
distinct source dimension vectors and residue dimensions, the H image and
projective kernel, all radical layers, C(0)=I and C(1)=C(A), and det C(t)=1
over Z[t]. It then computes actual minimal projective covers of all four
corner simples through termination, within the initial depth-eight guard.
Each cover source is checked projective; each cover is surjective and has
the same top as its target. Every nonzero kernel passes the short-exact
sequence check. Every terminal zero-kernel cover is checked to be an
isomorphism and to have an exact two-term complex. The precise projective
terms and all kernel/cover matrices are in the certificate.

The terminal check handles a qpa-rust 0.2.1 boundary behavior: its
`short_exact_sequence_with` constructor rejects a zero-kernel case even for
the projective cover of the dimension-(1,1) projective over GF(2)(1->2).
The isomorphism and two-term homology checks verify exactness directly;
no failed nonzero-kernel check is ignored and no engine is modified.

Actual algebra and module operations use QPA or its source-faithful Rust
port; GAP supplies the matrix and quotient spaces. SymPy computes the
polynomial determinant. No projective cover is taken over a free algebra.
Operation sources are QPA's `EndOfBasicModuleAsQuiverAlgebra`,
`AlgebraAsQuiverAlgebra` and projective-cover routines, with GAP
`ProductSpace` and quotient-vector-space operations. This is computational
verification, not an independent mathematical audit.

## Local certificate

The sole data output of the canonical repair run is

`data/cartan-determinant-proof/h15-repair/certificate-GF2.json`.

Size: 302,611 bytes. SHA-256:

`4e0d8b85128c0ec8ae92c3be09a58db378a6574c192a4b72c65c48eb5b108e43`.

The certificate includes deterministic source data, H maps, all radical
layers, the corner presentation and grading, exact resolution matrices,
minimality and terminal checks, versions, resource measurements, and scope.
The complete canonical run took 65.52 seconds, with peak child RSS
304,852 KiB, under the 180-second/1536-MiB guards. Versions: qpa-rust 0.2.1,
GAP 4.11.1, QPA 1.36. Both preflight profiles passed. The hash identifies
this run; timing fields can change on regeneration.

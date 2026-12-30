# Finite-syzygy radical-grading obstruction

Date: 2026-10-24T02:33:30+09:00
Agent: /root/graded_realization (construction); /root (integration and verifier execution)
Status: verified-computationally over GF(2); mathematical interpretation and
characteristic-two transport are proved/agent, not independently audited or
owner-checked.

## Question and exact result

Does including every simple, projective, and simple syzygy summand suffice to
extend the representation-finite graded-realization proof of CDC?

The specified 48-dimensional algebra A has four simples of projective
dimensions 1,2,3,4. Its eleven-object syzygy category has a 174-dimensional
endomorphism algebra Gamma. The projective corner of gr_rad Gamma has graded
Cartan determinant 1-t^4+t^5 and therefore infinite global dimension. The
original A has determinant one. This refutes the proposed automatic
preservation of finite global dimension; it does not refute CDC.

The [mathematical note](../../threads/cartan-determinant-proof/notes/2026-10-24-023159-finite-syzygy-closure-does-not-preserve-graded-corners.md)
gives the exact objects, full graded Cartan matrix, strictness criterion,
failed shifted-kernel identity, and characteristic-two scalar-extension
argument. Only the GF(2) computation is certified here.

## Programs and conventions

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/cartan-determinant-proof/verify_finite_syzygy_graded_corner.py --field GF2
uv run python experiments/cartan-determinant-proof/inspect_finite_syzygy_images.py
uv run python experiments/cartan-determinant-proof/probe_two_sided_graded_corner.py
```

All programs default to `data/cartan-determinant-proof/finite-syzygy-graded-corner/`; --output-dir changes the destination.
The first verifier reconstructs the complete endomorphism presentation from
the specified modules and rejects an incomplete-relations flag. There is no
saved-presentation shortcut in the promoted verifier. The other two commands
are small diagnostic probes; the two-sided command does not compute a
presentation unless --compute-corner is explicitly supplied.

Backend: qpa-rust 0.2.1 through Python 3.12.11; SymPy 1.14.0 is used only for
integer-polynomial matrix arithmetic. QPA owns algebra construction,
projective covers, kernels, decomposition, isomorphisms and radical layers.
The QPA smoke preflight passed. Inputs are deterministic and use no random
seed. QPA uses right modules and traversal-order multiplication. Its
endomorphism presentation is opposite to ordinary function composition; the
note translates this to the repository's simple-row/projective-column
left-module convention. Transposition does not change any determinant.

The original complete GF(2) certificate construction took 39.67 seconds.
After integration of the output-directory option, the full promoted verifier
passed in 38.74 seconds. This repeated run validates the edited program and
its certificate; it is not a mathematically independent proof audit.
Expected final invariants are:

```text
field = GF2
gldim_A = 4
Gamma_dim = 174
graded_corner_determinant = t**5 - t**4 + 1
verified = true
```

The image probe identifies missing indecomposable images with dimension
vectors (1,1,0,0), (2,1,0,0), and (1,0,1,0). Adding them is an untested repair.
The small two-sided probe constructs 21 indecomposables and computes total
endomorphism dimension 933. Its radical-graded corner is not computed by
that command and is not known from this record.

## Incomplete probes and resource limits

A separate Q execution verified the simple projective dimensions,
indecomposability and the stated syzygy identities, then stopped during its
endomorphism presentation after approximately 368 seconds and 434 MiB RSS.
No rational graded-corner conclusion is claimed.

One GF(2) two-sided presentation pilot used a 180-second wall limit and
1.5 GiB virtual-memory limit. It exited with timeout status 124; its last
observed RSS was about 222 MiB. No complete presentation or corner determinant
was obtained. The historical exact command is in two-sided-outcome.json;
the promoted equivalent command adds --compute-corner to the third probe
above and needs the same external resource guard. These time limits do not
constitute mathematical exclusions. Neither pilot is restarted by the listed
successful verification commands.

## Local outputs

All six files below are untracked under `data/cartan-determinant-proof/finite-syzygy-graded-corner/`.
The main verifier regenerates certificate-GF2.json and Gamma-GF2.txt; the
image and two-sided object probes regenerate their respective JSON files.
Q-partial.json and two-sided-outcome.json record the historical interrupted
runs and are not complete certificates.

| File | SHA-256 |
|---|---|
| `Gamma-GF2.txt` | `3a540579ef8f829ffdba01c889a27dfb89f79d46d2bb2da42ecff216dea6efa5` |
| `Q-partial.json` | `192485d0f89bedc1d44bfa6423046959cebaf4c2864bde78fe882e8c1d68debe` |
| `certificate-GF2.json` | `5ba9ed0f2e6456e8d5c62df9d9918a363c78cb17a3839b319e0ab0d2cc6f317c` |
| `image-obstruction.json` | `fec7c2ea34ea066d0a1a035c221da38ae0f786467a1f4ae0bb5c8a695588efd2` |
| `two-sided-outcome.json` | `7bbb62bb0276f25207cab76dca3ceb16d7e80808d8e596a9f66782ed3558a52d` |
| `two-sided-pilot.json` | `0cdb770a5614b277ab7caa8e9626bda5af0ded50cfadedfe885a5c5d5686803b` |

The tracked scripts and mathematical note determine the successful witness
without assuming the local data files are available in another checkout.

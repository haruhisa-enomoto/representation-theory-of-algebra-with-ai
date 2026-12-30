# Two incompatible Newton restrictions on the outfork

Date: 2026-09-26T12:12:00+09:00
Agent: codex
Status: verified-computationally in the exact rational scope below

The right-module algebra is `Q Q/(ab,ac)`, with arrows
`1 -a-> 2 -b-> 3` and `2 -c-> 4`; paths use traversal order.
The [proof note](../../threads/wide-sperner/notes/2026-09-26-121200-filtered-newton-restrictions.md)
gives the eight modules explicitly and proves completeness over every
field. The computation verifies the named witness over `Q`; it is not
a search or a field-extension argument.

## Scope and result

For the eight named thin modules, QPA checks scalar endomorphism rings,
`tau(S_1)=S_2`, `tau(b)=S_4`, the two perpendicular-category membership
lists, and Hom orthogonality of their proposed simples. It then checks
all 16 semistable reduction images. Each image is computed as the
appropriate reject followed by quotient by the generator trace, after
verifying that the reject belongs to the required perpendicular class.
This membership check is necessary: a reject is not generally the
perpendicular torsion radical without it.

In the Newton degree-one bases the restrictions have ranks 3 and 4;
their stacked matrix has rank 7 and kernel `Q z_2`. The intersection
of their associated graded kernels has basis `z_2,z_b`. A stored
7-by-7 inverse certifies the rank. The table also gives
`r_V(z_b)=z_3` and `r_W(z_b)=0`, the nonfunctoriality witness in the
proof note. This refutes a proposed compatibility of restriction maps,
not wide-Sperner.

## Reproduction and certificate

Program: [`experiments/wide-sperner/newton_restriction_kernels.py`](../../experiments/wide-sperner/newton_restriction_kernels.py).

From repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/wide-sperner/newton_restriction_kernels.py
uv run python experiments/wide-sperner/newton_restriction_kernels.py --verify
```

Generation validates the certificate before writing it. Standalone
verification loads and checks that certificate, reconstructing only the
eight explicit modules, with no broad enumeration or fan-localization
search. The analytic reduction table in the note provides a separate
check on the mathematical result; repeating the same QPA calculation
is not claimed as an independent implementation.

- Data: `data/wide-sperner/newton_restriction_kernels.json` (local, ignored).
- Schema: `wide-newton-restriction-kernels-v1`.
- Size: 3,770 bytes.
- SHA-256: `cd7809c8bc6d9bc0b41afe31f45ada0e328912fb09d027b6025f2caed794405b`.
- Run timestamp: `2026-09-26T12:10:30+09:00`.
- Python 3.12.11; qpa-rust 0.1.0; SymPy 1.14.0.
- Linux 6.18.33.2-microsoft-standard-WSL2-x86_64; glibc 2.35.
- Module field and Chow coefficient field: `Q`, exact arithmetic.
- No random inputs. Regeneration changes the timestamp and hence the hash.

The certificate contains the presentation, dimension vectors, target
membership and simple lists, all images, the two matrices, a minor
inverse, and the two kernel descriptions. The proof note states the
same witness independently of access to the ignored data file.

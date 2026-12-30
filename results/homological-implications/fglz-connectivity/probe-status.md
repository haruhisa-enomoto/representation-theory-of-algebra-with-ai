# FGLZ finite diagnostic status

Constructing agent: `/root/fresh_candidates`, 2026-09-28.
This file reports exploratory output, not an infinite-ray certificate.

`uv run python tools/research_preflight.py --profile qpa --json` passed:
qpa-rust0.1.0, Python binding, GF(5) truncated-algebra smoke computation.
The probe itself used GF(3), finite right modules, and traversal-order
path multiplication.

For r=3 the candidate algebra has dimension11. QPA finds that
coker(g:P₂→P₁) has dimension vector(3,2) and is τ-rigid. A principal
mutation sequence reaches that dimension vector after four moves; thus
r=3 did not support the proposed obstruction. The script was subsequently
improved to report indecomposable multiplicities and actual isomorphism
comparisons rather than dimension-vector matches.

For r=4, the invocation was

    uv run python .research-scratch/homological-implications/2026-09-28-next-campaign/atlas/fglz_triangular_probe.py --r 4 --steps 8

It established algebra dimension15, central cokernel dimension(4,3),
and central τ-rigidity. Four left-approximation/cokernel steps completed,
with approximation multiplicities4,1,4,1 and cokernel dimension vectors
(16,24),(12,17),(32,44),(20,27). Each computed approximation was injective;
each resulting cokernel was indecomposable and τ-rigid. The process was
explicitly terminated before completion of the fifth step because the
symbolic reflection construction had become the main route. Its final
exit status was143. No completion of the requested eight-step run is claimed.

These checks guided discovery. The proposed unrestricted proof uses an
elementary symbolic ray construction, not extrapolation from this prefix.
No computational result or JSON certificate is promoted to canonical
evidence by this strand. No computation remains running.

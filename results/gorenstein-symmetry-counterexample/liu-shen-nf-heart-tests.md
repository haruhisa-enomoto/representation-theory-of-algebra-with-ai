# Two finite tests for the common tilted heart

Date: 2026-10-10T01:07:00+09:00
Agent: /root/cotilting_construction and /root/regular_ext_construction;
package assembled by /root
Status: verified-computationally for the two rational module tests below.
The heart and torsion-class deductions are proved/agent, not independently
audited or owner-checked.

## Results and scope

For the inverse-Serre module N_F=(4,12,33) over the ordinary25-dimensional
Liu–Shen algebra, QPA computes dim Hom(N_F,E)=5. The evaluation from
N_F^5 has image dimension vector(3,2,1) and is surjective. The five Hom
basis maps and their evaluation are saved exactly. This proves the
finite module statement placing E in Fac(N_F).

Deleting the sink vertex3 gives a16-dimensional module M=(4,12) over
the four-arrow Kronecker algebra. The second test constructs its four
arrow maps and computes dim End(M)=1, with nonzero identity. Thus
End(M)=Q. The hereditary Euler form is−32, so dim Ext¹(M,M)=33; the
Ext dimension is a deduction, not a separately computed resolution.

The [common-heart construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-010700-changed-projectors-and-an-ordinary-coupled-block.md)
uses the first result. The [finite-generator obstruction](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-010700-the-common-tilted-heart-has-no-finite-generator.md)
uses the second result with Asai's theorem and exact quotient descent.
It proves Tors(N_F) is not functorially finite, and the proposed HRS heart
has no finite generator. Neither calculation enumerates a torsion class
or computes a regular injective dimension.

## Inputs and conventions

Both tests use Q and qpa-rust0.1.0 through Python `qpa`, after the session
preflight. Representations use right rows over the opposite of the
paper-left algebra. The source algebra is Liu–Shen,
[arXiv:2609.27191v1](https://arxiv.org/abs/2609.27191v1), local
`draft5.tex` lines167–298. The evaluation program embeds its presentation
and the original modules. It reads N_F from `negative.F` in the existing
`higher_serre_modules.json` ZIP member; its hash is
`d011cf6373d12a095bb499984b95c6ef0d89ae886bb13170c589b6012ae2a9bf`.
See the [input manifest](liu-shen-higher-serre.md).

The sink-quotient program embeds the four rational matrices and needs
no external module data at replay. Promotion checked that they equal
the first four matrices of that certified input, after normalizing
string numerators and denominators to integers. No experiment imports
another experiment.

## Outputs and replay

Local outputs, both ignored by Git:

- `data/gorenstein-symmetry-counterexample/liu_shen_nf_to_e_evaluation.json`,
  19381bytes, SHA256
  `6faee34a1540cfc81e2e069229d72417732ebd8167c9ab87b25640541e50bc39`.
- `data/gorenstein-symmetry-counterexample/liu_shen_nf_sink_quotient_brick.json`,
  19294bytes, SHA256
  `8029c84cef56833364bc966f9eaacb5e634a1dcc323fae52f16cbc8f339615de`.

Recreate the tests from the repository root:

```bash
uv run python experiments/gorenstein-symmetry-counterexample/check_liu_shen_nf_to_e_evaluation.py
uv run python experiments/gorenstein-symmetry-counterexample/check_liu_shen_nf_sink_quotient_brick.py --output .research-scratch/gorenstein-symmetry-counterexample/changed-projectors-replay/nf_sink_quotient_brick.json
```

The first program defaults to the existing higher-Serre ZIP and a scratch
output in the same replay directory. It accepts `--bundle` and `--output`.
It completed in0.074seconds during discovery. The ZIP-input change was
tested after promotion and the expected Hom dimension and surjectivity
passed; timing metadata may differ on rerun.

The second program was promoted unchanged. Its4977bytes have SHA256
`e2927515e3a46a1dbb615dd897873dabe2afcf4211ee9abc891b06d1487fc51d`,
also saved inside its certificate. Promotion checked the program hash,
syntax and exact input correspondence. The completed finite computation
was not repeated solely for byte comparison. No independent mathematical
audit is claimed.

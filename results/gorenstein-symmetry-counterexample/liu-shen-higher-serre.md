# Five-pair certificate for the third Serre return

Date: 2026-10-10
Agent: /root/cotilting_construction; package assembled by /root
Status: verified-computationally for the stated finite scope. The
specialization and categorical implications are proved/agent, not
independently audited or owner-checked.

## Result and exact scope

For the ordinary25-dimensional rational Liu–Shen algebra A, let
T=E⊕F⊕G be the source exceptional triple. Actual modules M_X,N_X were
constructed with S X=M_X[2] and S^(-1)X=N_X[-2], where S is Serre.

| X | dimension vector M_X | dimension vector N_X |
|---|---|---|
| E | (119,50,12) | (2,5,12) |
| F | (28,12,3) | (4,12,33) |
| G | (6,3,1) | (21,66,187) |

The complete finite Ext scope is:

| pair (M_X,N_Y) | rational (Hom,Ext1,Ext2) | vanishing computation |
|---|---|---|
| G,E | (0,0,243) | Q |
| G,F | (0,0,696) | Q |
| G,G | (0,0,3976) | F_101, lifted to Q |
| F,E | (0,0,1224) | F_101, lifted to Q |
| E,E | (0,0,5248) | F_101, lifted to Q |

The last three rational conclusions use a proved specialization argument,
not an assumption that dimensions agree between fields. All saved rational
matrix denominators are units in Z_(101), A has a free rank25 model over
that ring, and the finite-free bound-quiver Hom/Ext1 complex has vanishing
cohomology in degrees0,1 modulo101. Rank specialization gives the same
vanishing over Q. Rational Ext2 then follows from the ordinary Euler form
and gl.dim A≤2.

Only one row and one column of RHom(T,S^(-2)T) are certified. The other
four entries and all higher powers are outside this computation. The
[categorical proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-000531-third-serre-twist-and-higher-return-boundary.md)
uses these five entries to prove conservativity of U_3 and U_(-2), hence
GSC for the844-dimensional Lambda_3. It does not assign its regular
injective dimensions finite or infinite values.

## Input, conventions and backend

Source: Yeqin Liu and Yu Shen, *Phantom categories on 3-vertex directed DG
quivers*, [arXiv:2609.27191v1](https://arxiv.org/abs/2609.27191v1), local
`source/draft5.tex`, lines167–298. The algebra and original E,F,G matrices
are embedded in the program. Paper-left column representations are
transposed to QPA right row representations of the opposite algebra.
The seven relations have coefficients in Z; dimensions and input projective
resolutions are checked by QPA.

Rational operations used qpa-rust0.1.0 through Python `qpa`. The three
remaining pairs used GAP4.11.1 with original QPA1.36 over F_101. Both
preflight profiles passed. The two backends are not presented as independent
implementations; their different finite scopes are combined with the
mathematical specialization argument.

A direct rational third-pair Ext1 attempt reached a32GiB process guard;
it supplied no Ext1 result. The completed finite-field fallback used a
24GiB GAP workspace limit and32GiB process guard, with observed resident
memory about3.3GB. No computation remains running for this certificate.

## Durable outputs

- `data/gorenstein-symmetry-counterexample/liu_shen_higher_serre.json`:
  consolidated five-pair certificate; SHA256
  `4c0f8587f1ab76c56813f8ec13fb104db7c65c75e88e340d8b69b9ca019a7a3f`.
- `data/gorenstein-symmetry-counterexample/liu_shen_higher_serre.zip`:
  actual six-module matrix bundle, rational source/pair outputs, generated
  GAP input, completed log, denominator manifest and certificate; SHA256
  `0c224e2829b063d1158af332e9027603c47702326bcbd62743854220021b722f`.

The archive member `higher_serre_modules.json` has SHA256
`d011cf6373d12a095bb499984b95c6ef0d89ae886bb13170c589b6012ae2a9bf`.
These local outputs are ignored by Git. The certificate also records each
source-output hash. The recorder checks output completeness, exact triples,
the actual module-bundle hash and its complete denominator set; it does not
recompute module operations or independently verify the mathematical proof.

## Regeneration

From the repository root, the following uses disposable replay files under
`.research-scratch/gorenstein-symmetry-counterexample/higher-serre-replay/`:

```bash
uv run python experiments/gorenstein-symmetry-counterexample/check_liu_shen_higher_serre.py --build-only --output .research-scratch/gorenstein-symmetry-counterexample/higher-serre-replay/higher_serre_shifted_build.json
uv run python experiments/gorenstein-symmetry-counterexample/check_liu_shen_higher_serre.py --load-modules
uv run python experiments/gorenstein-symmetry-counterexample/prepare_liu_shen_higher_serre_gap.py --run
uv run python experiments/gorenstein-symmetry-counterexample/record_liu_shen_higher_serre.py
```

The first command constructs the six actual rational modules and checks
positive Serre concentration. The second computes only the two small
rational pairs. The third checks denominator safety, generates the three
remaining finite-field tests and runs GAP/QPA. The last consolidates the
outputs. To check the archived output package without rerunning Ext, extract
the ZIP to a scratch directory and pass it to the recorder with `--work-dir`.

The completed discovery computations were run before promotion. Promotion
changed output paths and orchestration defaults; syntax and the saved-output
recorder were checked separately, without repeating the module calculations.

# Extensions on the two-vertex support of the symmetric counterexample

On 2026-12-08 OpenAI Codex checked the three syzygies controlling extension growth for one, two and three arrows, over ℚ, 𝔽₂ and 𝔽₃. The calculation works in the two-vertex quotient. The [proof over every field](../../threads/auslander-reiten-counterexample/notes/2026-12-08-132946-a-syzygy-recurrence-classifies-self-orthogonality-and-one-way-extension-growth.md) identifies these extension groups with the ones over the symmetric algebra.

Use finite right modules and paths read in chronological order. The algebra Q has arrows z:s→s, a_i:s→v and b_i:v→s (1≤i≤l). Of products of two arrows only b_i a_i survives and all these products agree. Over each field QPA obtained the following isomorphisms, with U the radical of the projective at v.

    Ω S_s ≅ S_s ⊕ l S_v,     Ω S_v ≅ U,     Ω U ≅ l S_s ⊕ (l²−1) S_v.

The Ext¹ dimensions from the three modules S_s,S_v,U to the two simples give the rows (1,l), (l,0), (l,l²−1). The projective P_v agrees with the injective I_v. The projective P_s and injective I_s are distinct, have dimension vector (2,l), and each has a two-dimensional endomorphism algebra. Ext¹(P_s,I_s)=0. The reverse extensions have the following dimensions in all three coefficient fields.

| l | dim Q | dim Ext¹(I_s,P_s) | dim Ext²(I_s,P_s) |
|---:|---:|---:|---:|
| 1 | 6 | 1 | 1 |
| 2 | 8 | 7 | 16 |
| 3 | 10 | 17 | 81 |

The reverse first two coefficients have closed formulas 2l²−1 and l⁴. To see this, write the projective cover of I_s as P_s⊕lP_v. The kernel contains l simple copies of S_v from the a_i in P_s. The remaining part is l copies of U: take b_i in summand j minus δ_ij z in P_s as the l generators of copy j, and c=b_i a_i in that same summand as its socle. Thus Ω I_s=lU⊕lS_v. Maps from U to P_s send its l generators to multiples of z, and maps from I_s to P_s are a freely chosen l-by-l map at v and a scalar from its top at s to kz. These give Hom dimensions l and l²+1. Applying Hom(−,P_s) to the projective covers of I_s and of S_s,S_v,U gives the first dimension 2l²−1 and the Ext¹ row (l²,l,l³−l) respectively. The second follows by dimension shifting. Higher reverse coefficients use that row times the syzygy matrix in the linked proof, starting with the multiplicity column (0,l,l) of Ω I_s.

## Reproduction

Run from the repository root with CPython 3.12.11 and qpa-rust 0.2.1. QPA constructs the path quotient, projectives, injectives, syzygies, module isomorphisms, Hom and extensions. The calculation is deterministic and iterates over the indicated nine inputs.

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-reiten-counterexample/check_one_sink_extension_growth.py
```

The output is `data/auslander-reiten-counterexample/one-sink-extension-growth.json`, SHA-256 `c315aa69428a89b3265f97e642b1f8d9628a95d71b2348640be44cd082307653`. The same command with `--check` verifies an existing output. The finite computation verifies the stated comparisons in its nine cases. The syzygy proof supplies the unbounded and all-field conclusions.

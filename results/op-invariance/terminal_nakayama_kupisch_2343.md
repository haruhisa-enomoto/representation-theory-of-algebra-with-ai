# Terminal discriminator for cyclic Nakayama Kupisch (2,3,4,3)

Date: 2026-07-15T16:11:04+09:00
Command: `uv run python experiments/op-invariance/terminal_nakayama_kupisch_2343.py`

## Exact candidate

QPA reconstructs 12 indecomposables. The original projectives are `0,1,2,3`; the injectives, hence reverse walls, are `1,2,8,10`. The genuine Nakayama map is `0->10, 1->2, 2->8, 3->1`. Its inverse, not a predecessor-label surrogate, is used for every reverse-wall owner. Neither arrow graph has a source.

The co-Kupisch series is `(3,4,2,3)`, outside the dihedral orbit of `(2,3,4,3)`.

## Corrected terminal sector

Every terminal term meets its shore wall. Q has 32 terms and nine maximal cubes; S has 28 terms and eight maximal cubes. Five S cubes fix at least two reverse walls. Exactly two pass the all-owner test:

- `[2987;2,4,6]` fixes walls `1,8`, hence owners `3,2`; after inverse-total pullback its directions are `1,5,7`, while the radical branches are `0,3`.

- `[3945;2,4,7]` fixes walls `8,10`, hence owners `2,0`; after inverse-total pullback its directions are `1,6,7`, while the radical branches are `3,5`.

All four displayed owners are nonsimple. Each unique radical branch lies outside the pulled-back directions, so all four branch currents are nonzero. Within each cube the two owner currents are distinct and have disjoint supports. The other three multi-fixed cubes each have one owner killed by radical-direction absorption; this does not remove the two surviving cubes.

## Transport and anchors

Completed translation is neither a TQ automorphism nor a TQ anti-isomorphism: the arrow `5->0` maps to `6->10`, which is an arrow of neither shore. An exact relation-colored TQ search finds no anti-isomorphism at all.

Raw completed translation maps only 10 of the 32 Q terminal terms to S terminal terms; all ten preserve charge, but the remaining 22 are nonterminal, and S has only 28 terms. Thus the special global transport from the self-injective `C3/J3` control is absent.

Of 16 positive Q terms, five have positive raw S images. Two have a unique second-step relay. Their four target endpoints lie in the surviving cube `[3945;2,4,7]`; the other surviving cube `[2987;2,4,6]` contains no raw positive anchor target and no reserved second-step endpoint. Hence the tested anchor rule does not resolve the entire surviving sector.

This is a discriminator witness, not yet a terminal-reversal, weak-OP, or OP counterexample. It shows that the corrected sector survives all four tested easy mechanisms on this one candidate.

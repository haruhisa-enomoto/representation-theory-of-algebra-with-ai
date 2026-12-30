# Graded Cartan compatibility and the extensions of two cyclic modules

Date: 2026-11-18T19:02:56+09:00
Status: verified-computationally over ℚ for the two specified modules and the exact polynomial identities below.

Write U=P₄/Γ(s+h) and B=G₀/(ef G₂+eh G₂) over the original five-vertex Γ. Reflection makes U the right quotient of G₀ by 2z−s+h. In QPA traversal notation the exterior letters e,f,h,z are E,F,H,t. The program reads the original 97-relation certificate, reverses the traversal presentation, and takes its 45 old relations to construct Γ. It forms each row Rᵢ=eᵢJ using the canonical paths with exactly one return arrow and right multiplication by the old arrows. Quotient maps of projectives, syzygies, minimal tops, Hom and first extensions are computed in qpa-rust 0.2.1. Shifting the first extension along a syzygy gives the higher groups.

| Right module | Dimension vector | Projectives from the cover | Ext³ into R₀,…,R₄ |
| --- | --- | --- | --- |
| Reflection of U | (1,4,5,2,0) | G₀, G₁, G₃², G₄⁵ | (8,30,42,26,6) |
| B | (1,5,8,5,1) | G₀, G₂², G₃⁵, G₄⁹ | (10,38,54,34,8) |

For each row all five Hom, Ext¹, Ext² and Ext⁴ entries are zero. The fourth syzygies are zero. In the [family indexed by n](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-190256-a-reciprocal-cartan-condition-for-projective-terminal-rows-and-a-family-passing-integral-duality.md), SymPy checks the five polynomial moments (1,0,0,0,0), the common-kernel pairings and the terminal reciprocal inverse column symbolically. The two cyclic modules give the dimensions at n=0. The implications for the regular dimensions use the signed-tensor proof in the linked note.

For the [noncyclic replacements](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-190455-noncyclic-replacements-clear-all-higher-original-extensions-on-both-sides.md), the six explicit maps out of P₂/Γz give a bottom matrix of determinant −2 on ef,eh,es,fh,fs,hs. QPA provides the word products, and exact rational elimination supplies the scalar bottom coordinates of the point quotients.

Regenerate with `uv run python experiments/gorenstein-symmetry-counterexample/check_quadratic_socle_repair.py --reciprocal`. The output is `data/gorenstein-symmetry-counterexample/reciprocal-cartan-and-cyclic-receivers.json` and includes the presentation hash, software versions, minimal multiplicities and extension tables. [Verification program](../../experiments/gorenstein-symmetry-counterexample/check_quadratic_socle_repair.py)

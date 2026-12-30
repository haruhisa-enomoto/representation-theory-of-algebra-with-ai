# Moving the last nonzero extension by changing the target

Date: 2026-11-30T22:56:18+09:00

Agent: Codex

Status: proved/agent

Let S be Tang's marked right simple. Its self-Ext vanishes above degree eight, yet its minimal projective resolution continues forever. The regular-target calculation gives Extⁿ(S,A)=0 for n>10. Together these facts answer another question about the same simple. Among targets N for which Extⁿ(S,N) eventually vanishes, how late can the last nonzero group occur? It occurs arbitrarily late, even for targets of bounded vector-space dimension.

## A general argument

Let A be a finite-dimensional algebra, let M have infinite projective dimension, and suppose Extⁿ(M,M⊕A)=0 for n>d, where d≥0. Write Yᵣ=ΩʳM for the r-th kernel in the minimal projective resolution (Y₀=M). For every r≥1,

    Extʳ(M,Yᵣ) ≠ 0,           Extⁿ(M,Yᵣ) = 0 for n>r+d.

Indeed, truncating the resolution at Yᵣ gives the r-extension represented by its identity map. If this class vanished, the identity on Yᵣ would extend over the preceding projective. Then Yᵣ would split off that projective, contradicting infinite projective dimension. For the upper bound, use the r projective-cover sequences in the second variable. Starting with n>r+d, both flanking groups with projective target vanish at each step. This gives Extⁿ(M,Yᵣ) ≅ Extⁿ⁻ʳ(M,M)=0.

The same interval bounds the last nonzero self-extension of M⊕Yᵣ for r>d. Indeed Extⁿ(Yᵣ,M) ≅ Extⁿ⁺ʳ(M,M) for n≥1. Also Extⁿ(Yᵣ,Yᵣ) ≅ Extⁿ⁺ʳ(M,Yᵣ) ≅ Extⁿ(M,M)=0 for n>d. The remaining mixed summand is the one computed above. Thus the algebra has infinite finitistic extension degree, the supremum of the finite last self-extension degrees of its modules. Compare the earlier [semibrick construction with an exact last degree](../../enomoto-questions/CLAIMS.md#24-unbounded-eventual-ext-and-regular-orthogonal-syzygy-families) and [Diveris's definition](https://arxiv.org/abs/1111.7281v2).

## Tang's simple and the finite-field restriction

Apply this with M=S and d=10. The targets Yᵣ have uniformly bounded dimension since the source projectives in their presentations have constant multiplicities from degree nine onward. So do S⊕Yᵣ. Already with the first argument equal to the same one-dimensional simple, no finite Auslander bound works. The general conjecture that every fixed source has such a bound was refuted by Jorgensen and Şega. [Projective multiplicities](2026-11-30-215547-scalar-deformation-and-the-minimal-resolution.md#where-the-minimal-resolution-goes) · [Regular-target bound](2026-11-30-215653-projective-dimension-and-the-auslander-reiten-conditions.md) · [Jorgensen–Şega, introduction and main theorem](https://arxiv.org/abs/math/0306001v2)

Over a finite field, a fixed finite-dimensional algebra has only finitely many module isomorphism classes of dimension at most any given D. For each isomorphism class occurring among the Yᵣ the last nonzero Ext degree from M is finite, and it is at least r at every occurrence with r≥1. Hence only finitely many Yᵣ can have dimension at most D. In particular, for a finite-field counterexample to ordinary or numerical generalized Auslander–Reiten with infinite projective dimension, the dimensions of the syzygies must tend to infinity. For ordinary Auslander–Reiten a nonprojective witness necessarily has infinite projective dimension, since a nonzero last term of a finite minimal resolution gives nonzero Ext into the regular module in that degree.

## Canonical implications

Tang's algebra violates Auslander's condition on vanishing of cohomology with a fixed simple source and bounded-dimensional targets. It also realizes arbitrarily late finite last self-extensions among modules of bounded dimension. The syzygy argument explains exactly where a finite-field version of such a construction would require growth.

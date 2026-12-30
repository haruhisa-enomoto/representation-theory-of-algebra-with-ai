# Testing a fixed relative generator on the Hanson--Igusa chains

Date: 2026-09-09T18:50:59+09:00
Agent: /root/fresh_nakayama_route; checked by /root and independently audited by /root/fresh_arc_route
Status: proved/agent obstruction for the specific constructions tested. The general endomorphism-algebra route remains open.

## 1. The proposed conversion

Let S=A tensor_k C_3 be Hanson--Igusa's 54-dimensional algebra, with A and C_3 as in [the companion note](2026-09-09-185059-positive-syzygy-nilpotence-and-frobenius-transport.md). A possible way to convert long signed syzygy cancellations to actual finite projective dimensions would be to find a fixed finite S-module V, put G=S direct-sum V, and construct arbitrarily long proper add(G)-resolutions of suitable modules. Here proper means that applying Hom_S(G,-) preserves exactness. Such a resolution gives a projective resolution over End_S(G)^op; its length must still be verified to be the actual projective dimension.

Two concrete features of the published chains obstruct the most direct conversion.

## 2. The actual residues do not lie in any fixed finite additive category

Write Z_j^i for Hanson--Igusa's wrapped full truncated resolution of the simple S_i, truncated after 3+3j projective steps. Their formulas, after wrapping, are

```text
Omega Z_j^3 = Z_j^1 = Omega Z_j^4,
Omega Z_j^1 = Z_j^2,
Omega Z_j^2 = Z_j^3 direct-sum Z_j^4.
```

Every Z_j^i is indecomposable. Thus for a fixed j the four module types form a syzygy-closed collection, but they are not a collection of periodic modules: for example

```text
Omega^3 Z_j^3 = Z_j^3 direct-sum Z_j^4.
```

Repeated third syzygies increase multiplicities. The index j is retained under every syzygy. For each fixed i, the modules Z_j^i for different j are pairwise nonisomorphic. Their total dimensions strictly increase with j: extending a full truncation by three steps replaces its terminal nonzero syzygy by a projective cover, further nonzero projective terms and a new syzygy. Wrapping preserves total dimension. This applies in particular to i=1, which occurs in the common residues below.

For the long-chain modules X_k and Y_k, the formula for their (3k+1)-st common syzygy contains Z_k^1 and Z_(k-1)^1, as well as lower-index Z_j^1. In particular its indecomposable summands range through infinitely many j as k varies.

It follows by Krull--Schmidt that no fixed finite V has all these actual common residues in add(S direct-sum V). The literal source construction cannot be made terminating simply by declaring its common syzygy residues to be relatively projective. Choosing V separately for each k would change the endomorphism algebra and would not refute the fixed-algebra FDC.

This statement does not exclude a new system of relative covers that changes the syzygies, or finite add(G)-resolutions of the Z_j^i by more involved exact sequences. Those would require new constructions.

## 3. The projective-cover maps fail the natural Hom-exactness test

There is also a concrete lifting obstruction for a small generator that detects all the simple cycles. Let V be the direct sum of the stalk complexes S_i concentrated in cyclic degree q, over all four simples i and all three degrees q. Thus V is fixed and finite.

For every nonzero wrapped full truncation Z=Z_j^i, the periodic complex Z is acyclic and all its cycles Z_qZ are semisimple A-modules. Indeed the original augmented minimal resolution of a simple is exact, its positive syzygies are semisimple because J(A)^2=0, and wrapping takes direct sums of cycles in congruent degrees.

Consider any projective S-module P and morphism p:P->Z. Each cycle Z_qP is a projective A-module, since P is a sum of projective disks. In this specific A every indecomposable projective has simple top, nonzero radical, and

```text
soc_A P_i = J(A)P_i.
```

For example this follows directly from the displayed simple syzygies and the absence of simple projectives. For an arbitrary projective A-module Q, therefore soc_A Q=J(A)Q. Every A-map Q->Z_qZ kills J(A)Q because Z_qZ is semisimple. Consequently the induced map on the socles of cycles is zero.

A map from a stalk simple at q to any periodic complex X is exactly an A-map from that simple to the cycle Z_qX. Hence

```text
Hom_S(V,P) -> Hom_S(V,Z)
```

is the zero map for every p:P->Z. Its target is nonzero, because Z has a nonzero semisimple cycle. In particular an ordinary minimal projective-cover sequence

```text
0 -> Omega Z -> P -> Z -> 0
```

is not Hom_S(S direct-sum V,-)-exact. Applying Hom_S(G,-) to the published projective resolutions does not give the proposed relative projective resolutions.

Adding stalk summands to an actual relative cover changes the problem. For a surjection P direct-sum V' -> Z with V' in add(V), let Y be its kernel. Since Z and P are acyclic, the homology exact sequence gives

```text
H_qY isomorphic to H_qV' for every q.
```

Thus a nonzero stalk correction introduces homology into the new relative syzygy. The original acyclic syzygy formulas cannot then be iterated unchanged. This identifies an actual missing step rather than assuming that Hom-exactness can be arranged for free.

## 4. Exact source locators and conclusion

Source: Hanson--Igusa, [arXiv:1911.00614v2](https://arxiv.org/abs/1911.00614v2), `references/items/arxiv/1911.00614v2/source/phi_dim_final.tex`.

- Lines 603--615 define the full truncations Z_j^i.
- Lines 636--656 give indecomposability after wrapping; the general proof is at lines 417--448.
- Lines 659--661 give the fixed-j syzygy formulas, and lines 386--396 show that wrapping preserves projective covers and syzygies.
- Lines 683--688 and 746--752 give the corrected long syzygies. Taking one more syzygy gives the common residue containing Z_k^1 and Z_(k-1)^1.
- Lines 373--382 identify projective periodic complexes as disks; line 539 gives the simple syzygies over A.

The v2 correction changes lower-residue multiplicities to 2^(k-j-2) and swaps leading 3/4 labels. The common Z_k^1 summand is retained, so these obstructions do not depend on the erroneous v1 multiplicities.

The fixed-residue proposal fails for the literal indecomposable residues, and the natural fixed generator by stalk simples fails Hom-exactness on every original projective-cover step at a Z_j^i. A different generator together with new proper relative covers has not been excluded. No endomorphism algebra with unbounded finite projective dimensions has been constructed.

## Canonical implications

The literal fixed-residue and fixed-stalk conversions fail. The
finitistic-dimension comparison must change the relative generator
and the proper covers together, or use a different construction.
The result imposes no obstruction on all possible endomorphism
algebras and leaves the classical target open.

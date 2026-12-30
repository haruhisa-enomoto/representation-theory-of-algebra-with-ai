# Tensor finitistic dimension and the remaining delooping bound

Date: 2026-09-10T10:26:07+09:00
Agent: /root
Status: proved/literature for finitistic additivity; the derived-delooping target remains open

## Exact reduction of allocation 33

Let A and B be nonzero split finite-dimensional algebras over a field k.
Delooping uses finite right modules; `Findim A^op` denotes the supremum
of finite projective dimensions of arbitrary left A-modules. Allocation
33 assumes finite integers m,n with

    q-dell A = Findim A^op = m for every q>=1,
    ddell B = Findim B^op = n.

Its target is

    ddell(A tensor_k B) = Findim((A tensor_k B)^op) = m+n.

The finitistic equality is already a classical theorem. Thus the exact
remaining target is the single upper bound

    ddell(A tensor_k B) <= m+n.

The reverse bound follows from the standard opposite-Findim lower bound
for derived delooping, recorded in Claim 41. This reduction does not
prove the remaining upper bound, and does not add a campaign resolution.

## Primary source and scope check

Samuel Eilenberg, Alex Rosenberg and Daniel Zelinsky, *On the Dimension
of Modules and Algebras, VIII. Dimension of Tensor Products*, Nagoya
Mathematical Journal 12 (1957), 71–93,
[DOI 10.1017/S0027763000021954](https://doi.org/10.1017/S0027763000021954),
Theorem 16, pp. 91–92, proves

    F_l(Lambda tensor_k Gamma) = F_l(Lambda) + F_l(Gamma)

when k is a field, Lambda is any k-algebra, and Gamma is semiprimary
with finite-dimensional semisimple quotient over k. Here `F_l` is the
big left finitistic dimension. Footnote 3 on p. 74 defines the invariant
using all left modules of finite projective dimension, without a finite
generation condition. The theorem requires no splitness or separability.
In particular it applies to every pair of finite-dimensional k-algebras.

The original used is the owner's Benson copy at
`[local literature archive: e/eilenberg-rosenberg-zelinsky/on-the-dimension-of-modules-and-algebras-VIII.pdf]`.
The prepared derivative is
`references/derived/text/eilenberg-rosenberg-zelinsky-dimension-viii.txt`,
with page delimiters and adjacent extraction metadata. PDF pages 4 and
21, corresponding to printed pp. 74 and 91, were rendered through the
repository helper and inspected visually. This confirms both the
all-module convention and the theorem's displayed equality and
hypotheses despite imperfect text extraction. Rendered pages are under
`references/derived/pages/eilenberg-rosenberg-zelinsky-dimension-viii/`.
The local catalog now indexes the external source and derivatives as
`external:eilenberg-rosenberg-zelinsky-dimension-viii`.

This is an ingredient for the authorized delooping question, not a new
attack on the excluded finitistic-dimension conjecture.

## Direct verification in the split scope

Here is also a short argument for the finite-dimensional split case
needed by the target. It was reconstructed during this investigation;
the general theorem above is established literature.

Write C=A tensor_k B, and let X be any left C-module of finite projective
dimension d. Restriction to A preserves projectives, so pd_A X<=d and
therefore pd_A X<=m. If d<=m, there is nothing to prove. Otherwise let
Y=Omega_C^m X. The restricted projective resolution shows that Y is
A-projective and pd_C Y=d-m.

Put J=rad A and reduce a minimal C-projective resolution of Y modulo J.
Every short exact sequence in that resolution splits over A: its
successive kernels are A-projective, by induction starting at Y. Thus
reduction is exact and gives a projective resolution over

    C/(J tensor B) = (A/J) tensor B.

It remains minimal, since radical maps remain radical after reduction.
In the split scope this quotient is a finite product of matrix algebras
over B. A nonzero C-projective remains nonzero after reduction, since
the ideal J tensor B is nilpotent. Hence the last nonzero term survives,
and the reduced module has projective dimension d-m. Morita equivalence
with the corresponding product of copies of B now gives d-m<=n.
This proves `F_l(C)<=m+n`, for arbitrary modules as required.

For the reverse inequality choose left modules of projective dimensions
m and n over A and B respectively. Finite integer suprema are attained.
Tensor their finite minimal projective resolutions over k. The tensor
complex resolves their external tensor product. Its last term survives
after tensoring with `(A/rad A) tensor (B/rad B)`; equivalently, the
Kunneth formula gives nonzero Tor in degree m+n. The projective dimension
of the tensor module is therefore m+n. Artinian rings have projective
covers for arbitrary modules, so the argument does not impose finite
generation. This proves the reverse inequality.

## What the remaining tensor argument must supply

For a simple right B-module T, take a certificate of value n,

    0 -> C_l -> ... -> C_0 -> T -> 0,
    l<=n,   (j+1)-dell_B C_j <= n-j.

Tensoring with a simple right A-module S preserves exactness. It would
therefore suffice to establish

    (j+1)-dell_C(S tensor C_j) <= m+n-j

for every term. These are ordinary positive-degree bounds on the terms.
Separate derived-delooping bounds on those terms cannot be substituted
without a theorem assembling their certificates with compatible maps.

One sufficient stronger statement would be the module inequality

    q-dell_(A tensor B)(U tensor V)
        <= q-dell_A U + q-dell_B V.

It would suffice to prove the relevant instances for U simple over the
uniform first factor A. This inequality is a proposed route, not an
established result in this note.

Barrios–Lanzilotta–Mata, *Delooping levels*, arXiv:2410.16422v1,
`source/arxiv-source.tex`, line 962, attributes additivity of algebra
delooping levels to an observation of Rickard. The passage supplies no
module-level or arbitrary-positive-degree statement or proof. It does
not certify the inequality just displayed. The primary source for the
allocated question remains Guo, *Symmetry of Derived Delooping Level*,
arXiv:2406.00253v2, `Submission_v3.tex`, lines 590–596, part (2).

## Canonical implications

Record the classical finitistic tensor theorem as a reusable literature
claim. State allocation 33's remaining task as the derived-delooping
upper bound. Preserve the existing zero-level and Nakayama second-factor
proofs, and retain the fresh campaign goal as unresolved. Allocation and
resolution counts do not change.

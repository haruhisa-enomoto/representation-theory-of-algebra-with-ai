# Finitistic dimension over every field of characteristic different from two

Date: 2026-10-07T15:28:17+09:00
Agent: /root
Status: proved/agent, by extending the coefficient field scope of the cited construction.

For every field k with char(k)≠2, there is one ordinary finite-dimensional
k-algebra A and finite left A-modules N_m, for every m≥1, satisfying
2m−2≤pd_A N_m<∞. Hence both little and big left finitistic dimensions of A
are infinite. This includes finite fields of odd characteristic, their
algebraic closures, and all characteristic-zero fields. Algebraic closure
and transcendental elements are unnecessary.

The proof is the construction in OpenAI, *An algebra of infinite little
finitistic dimension* (September 23, 2026), frozen at openai/math commit
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`. Its stated main theorem is over
ℂ. The additional assertion here is the extension of its proof to arbitrary
k of characteristic different from two. The source checkout is
`openai-math`; locators below are relative to
`preprints/An-algebra-of-infinite-little-finitistic-dimension-September-23-2026/build/sections/`.

## Selection over k

The abstract group G, its shift automorphism α_G, and its central involutions
z_i are independent of k. For every m≥1, the source constructs a finite
quotient F_m in which the images of z_0,…,z_(m−1) generate a central subgroup
Z_m≅(Z/2Z)^m. See `02-selection-process.tex:244–304`. The auxiliary matrices
over F₂[t]/(t^m−1) construct these abstract finite groups; their coefficient
ring imposes no restriction on the field of a subsequent group algebra.

Take R=kG, extend α_G k-linearly to α, and put e=(1+z_0)/2. The finite group
presentation gives a finite presentation of R as a unital k-algebra. For
each m, choose the character χ_m:Z_m→{1,−1} which is +1 on z_0,…,z_(m−2)
and −1 on z_(m−1). Define

```text
p_m = 2^(−m) Σ_{z∈Z_m} χ_m(z)^(−1) z ∈ k[F_m],
Y_m = k[F_m] p_m.
```

All coefficients exist because 2 is invertible in k. The group elements
are a k-basis, so the identity coefficient 2^(−m) proves p_m≠0. Reindexing
the sum gives z p_m=χ_m(z)p_m for z∈Z_m. Since Z_m is central, it acts by
the same character on the nonzero finite-dimensional left module Y_m.
Thus e_i=(1+z_i)/2 acts as the identity for 0≤i<m−1 and as zero for i=m−1.
No semisimplicity of k[F_m] is required; only the order 2^m of Z_m is
inverted, even when char(k) divides |F_m|.

For H(Y)={}_α(eY), restriction of scalars along α after selecting eY,
the source's induction gives

```text
H^j(Y) ≅ {}_(α^j)(e_0 e_1 ··· e_(j−1)Y).
```

Consequently H^j(Y_m)≠0 for 0≤j<m and H^m(Y_m)=0. This proves the source's
selection proposition over k with R,e,α fixed before m varies. The proof
is exactly `02-selection-process.tex:313–376` with the coefficients above.

## Realization and projective dimensions

The remaining construction works over an arbitrary field:

1. `03-localization-and-lifting.tex:4–13` starts with an arbitrary field k
   and finitely presented R. Its finite directed algebra B, Verdier
   localization, and finite diagram lifting use these hypotheses.
2. The realization theorem, `04-tensor-realization.tex:8–24`, is explicitly
   stated over any field. It supplies one bounded bimodule complex P with
   P⊗ᴸ_B M(Y)≅M(H(Y))⊕M(H(Y))[3] for every finite Y. The splitting uses
   gldim B≤2, as shown at lines 264–278, rather than algebraic closure.
3. `05-ordinary-simulation.tex:9–145` constructs a finite-dimensional
   algebra D of finite global dimension on both sides and an ordinary
   finite-dimensional D-bimodule X. Its tensor and quiver constructions
   work over k, and its shift comparison retains the usual signs.
4. The bar decomposition and projective-dimension criterion in
   `06-square-zero-and-conclusion.tex:19–226` hold over every field. Set
   A=D⋉X and F=X⊗ᴸ_D−. For N_m=M(Y_m), inflated to A, the final proof at
   lines 291–339 gives F^(2m)N_m=0 and F^(2m−2)N_m≠0, hence
   2m−2≤pd_A N_m<∞.

In positive characteristic the binomial multiplicities in the iterate
formula still count direct summands. They are integers specifying finite
direct sums, not scalar coefficients reduced modulo char(k); in particular
the endpoint summands have multiplicity one. Thus nonvanishing survives
for every m. All algebra and bimodule choices are fixed over k before the
modules N_m vary. Their dimensions may grow even when k is finite.

## Canonical implications

This strengthens the recorded field scope of little and big FDC refutations
to every field of characteristic different from two. The earlier blanket
finite-field boundary in the audit and implication ledgers is therefore
incorrect for FDC in odd characteristic. The characteristic-two FDC witnesses
from Tachikawa still have their original scope: fields containing
F₂(q,H₁,H₂). No new conclusion about FDC over F₂ or its algebraic closure,
or about ARC or Tachikawa over odd-characteristic fields, follows here.

The new scope is recorded as claim 5 in this thread. The complex asymmetry
and injective-generation statement in claim 3 retains its existing scope.

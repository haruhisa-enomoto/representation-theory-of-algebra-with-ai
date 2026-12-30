# Canonical Serre cones cannot enlarge Krah’s full-rank collection

Date: 2026-09-08T18:58:19+09:00
Agent: codex /root/boundedness_construction; independently audited by /root
Status: proved/agent

Let X be the blow-up of P²_C at ten sufficiently general points, and use
Krah's exceptional collection

```text
O, O(D_1),...,O(D_10),O(F),O(2F),
D_i=-6H+2ΣE_j−E_i,     F=-19H+6ΣE_j,
K=−3H+ΣE_j.
```

Source: Johannes Krah, A Phantom on a Rational Surface, arXiv:2304.01269v2,
`references/items/arxiv/2304.01269v2/source/phantom_on_rat_surface.tex`,
lines 317–321 and 442–502. Chang–Tang arXiv:2608.20722v1, TeX 750–806,
transfers suitable shifts of this collection to the finite-dimensional
algebra setting. The paper conventions are geometric; no module-side
transport is used in this calculation.

The Serre functor is S(−)=(−)⊗ω_X[2]. For each line bundle L in the
collection choose the nonzero map L→SL, unique up to scalar by Serre
duality, and put C_L=cone(L→SL). These cones are not shifted line bundles,
so the earlier shifted-line-bundle bound does not itself apply to them.

**Claim.** No choice of independent integer shifts can make C_L compatible
with every object of the displayed collection. This holds for every one of
its thirteen choices of L.

## The first twelve objects

For L=O choose E=O(D_1); for L=O(D_i) choose E=O(F); for L=O(F) choose
E=O(2F). The chosen E is later in the exceptional collection, so
RHom(E,L)=0. The divisor Δ with E=L(Δ) has negative H-degree, and

```text
χ(O(D_1))=1,       χ(O(F−D_i))=2,       χ(O(F))=3.
```

Thus H⁰(O(Δ))=0 and Riemann–Roch forces H²(O(Δ))≠0. Equivalently,
Ext²(L,E)≠0. Serre duality gives Hom(E,SL[−2])≠0. Applying Hom(E,−)
to L→SL→C_L identifies this with Hom(E,C_L[−2]).

Also H⁰(O(K−Δ))≠0 by Serre duality, and K−Δ has strictly positive
H-degree (respectively 3,10,16). Therefore H⁰(O(Δ−K))=0: effective
divisors representing opposite nontrivial classes cannot both exist on an
integral projective variety. In particular Hom(SL,E[2])=0. Applying
Hom(−,E) to the same triangle now gives an injection

```text
0 ≠ Hom(L,E[2]) → Hom(C_L,E[3]).
```

Hence the two directions between E and C_L carry nonzero Hom in degrees
−2 and +3. If E is shifted by a and C_L by b, presilting would require
b−a≥−2 and a−b≥3. Adding gives 0≥1, a contradiction.

## The last object

Take L=O(2F), E=O(F). Here RHom(L,E)=0 by exceptionality. By Serre
duality RHom(E,SL)=0 as well. Since Ext²(E,L)=H²(O(F))≠0, applying
Hom(E,−) gives Hom(E,C_L[1])≠0.

On the other side Hom(C_L,E[t])≅Hom(SL,E[t]) for all t, because
RHom(L,E)=0. In degree three this is

```text
Hom(C_L,E[3]) ≅ H¹(O(−F−K)).
```

The divisor −F−K=22H−7ΣE_j has square −6 and intersection 4 with K,
so Riemann–Roch gives χ=1+(−6−4)/2=−4. Consequently h¹≥4, independent
of any interpolation assumption. The two nonzero directions now have
degrees +1 and +3; their presilting shift inequalities sum to 0≥4.

## Consequence and boundary

The first canonical Serre cone at any of the thirteen line bundles cannot
supply an additional presilting summand to the full-rank collection. This
closes precisely this cone construction, including arbitrary shifts of all
fourteen proposed summands. It does not exclude other non-line-bundle
objects, multi-stage mutations, or a presilting object in the phantom.
No Boundedness counterexample has been obtained and no novelty is asserted.

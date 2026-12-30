# Crivei's cancellation argument and the greatest exact structure

Date: 2026-12-16T10:50:51+09:00
Agent: Codex /root
Status: proved/literature for the theorem. The alternative cancellation proof below is proved/agent.

Septimiu Crivei, [Maximal exact structures on additive categories revisited](https://arxiv.org/abs/1106.1606v1),
Math. Nachr. 285 (2012), 440–446. This audit checks the arXiv v1
argument, using line numbers in
`references/items/arxiv/1106.1606v1/source/arxiv-source.tex`.

**Verdict.** No gap found in Theorem 3.5 or its required lemmas. Every
weakly idempotent complete additive category has a greatest Quillen exact
structure. Its conflations are exactly the stable kernel–cokernel pairs.
The proof does not invoke Rump's 2011 maximality argument.

## Preliminaries and Proposition 3.1

Call a cokernel semi-stable if every pullback exists and is a cokernel.
Define semi-stable kernels dually. A pair is stable if both conditions
hold (lines 129–139). Pullback along zero gives a kernel, and a cokernel
with kernel is the cokernel of that kernel by factorization. Pullback
pasting makes semi-stability persist under base change. In a pullback
of d its kernel lifts uniquely to the kernel of the new projection.
These observations verify the uses of lines 103–122 and 144–151.

For semi-stable cokernels d : B → C and p : C → D, pull d back along
h = ker p. Write g for the map to B and d' for the projection to dom h.
A map annihilating g annihilates ker d, hence factors as vd. Then
vh d' = 0 forces vh = 0, since d' is epic. Thus it factors through pd,
uniquely since pd is epic. This proves pd = cok g. After any base change
the composite is again a composite of two semi-stable cokernels by
pasting, so the cokernel calculation applies again (lines 198–222).
Taking pullbacks along projections and composing gives closure under
direct sums. Biproduct projections themselves are semi-stable since
their pullbacks are biproduct projections (lines 224–251).

## Proposition 3.4 and the abbreviated inference

Suppose only pd is a semi-stable cokernel. Lines 261–269 obtain ker p
by pulling pd back along p and taking the kernel of the resulting split
projection to B. This uses weak idempotent completeness. With h = ker p,
the row [d,h] is the other pullback projection, hence epic. If wh = 0
then wd kills ker(pd), so wd = tpd for some t. Since w and tp agree
on [d,h] they agree. Uniqueness follows from p epic. This proves the
intermediate implication (lines 271–299)

    uv semi-stable cokernel and ker u exists  ⇒  u is a cokernel.

Lines 301–336 construct the pullback of p along arbitrary c : G → D
by first pulling back [p,0] and removing the resulting split B summand.
The matrix factorization is correct, and the kernel used to remove B
exists by weak idempotent completeness. Write u for the projection to G.
The pullback projection of pd along c factors as uv by universality
and is semi-stable. Also ker u exists by transport of ker p. Thus lines
338–346 use precisely the intermediate implication above. There is no
appeal to the still unproved conclusion of Proposition 3.4.

### Shorter check

Already [p,0] = [p,1_D] (1_C ⊕ pd) R, where R(x,y) = (x−dy,y).
The row [p,1_D] is a biproduct projection up to an automorphism, so
[p,0] is semi-stable by the preceding results. Pull it back along c,
with maps (a,b) : Y → C ⊕ B and q : Y → G. The pair (0,1_B), 0
induces s : B → Y with bs = 1, as = 0 and qs = 0. For i = ker b,
weak idempotent completeness gives Y ≅ K ⊕ B via [i,s]. The pair
ai, qi is the desired pullback of p along c, since a cone lifts uniquely
to Y with B-coordinate zero. In the decomposition q = [qi,0] is a
cokernel. Whenever [u,0] is a cokernel of a column (r,t), u is a
cokernel of r. Indeed for wr = 0 apply the cokernel property to [w,0].
Thus qi is a cokernel for every c. This proof uses weak idempotent
completeness exactly once. In fact cancellation for all pd implies
weak idempotent completeness by taking pd = 1 for each retraction p.

## Theorem 3.5

For a pullback of a stable pair (i,d), the new cokernel is semi-stable,
and its kernel i₀ satisfies i = g i₀ for the map g of middle terms.
Dual cancellation gives semi-stability of i₀. This proves the pullback
axiom, and the other base change is dual (lines 357–370).

For stable pairs (i,d) and (i',d') with d' and d composable, set
j = ker(d'd). The map p determined by dj = i'p makes the square on
j,p,d,i' a pullback by the kernel property of j. Thus p = cok k where
jk = i. The column (p,j) is a pushout of i along k. Indeed, if
αk = βi, then α−βj factors uniquely through p, giving the required
map out of the biproduct. Hence (p,j) is a semi-stable kernel. So is

    (d,1) j = (i' ⊕ 1) (p,j)

by dual direct sum and composition closure. Dual cancellation gives
semi-stability of j, as required (lines 372–409). Dualizing proves
composition for inflations as well. Stability is invariant under
isomorphism, and split pairs qualify. Finally every conflation in any
exact structure is stable by its base change axioms (lines 411–415).
This gives greatestness directly.

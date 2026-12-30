# Passing a finite count to the costable quotient

Date: 2026-12-29T11:15:06+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

For the conclusion at **one fixed size**, one can use the square
in the finite-type proof of Theorem 3.12 directly. The point is
that each vertical map exhausts the corresponding list downstairs.
This saves the separate approximation argument for the next hull.

Let C be an essentially small, idempotent-complete, Hom-finite
extriangulated category over a commutative Artinian ring with
bilinear extensions and enough projectives and injectives. Write
Q,S for closure under deflation targets and inflation sources,
respectively, and H for biclosed closure. Count full replete
additive families by the number of indecomposable isoclasses. Let
aₙ(C), bₙ(C) count the Q-closed and S-closed families of size n.
A second argument B restricts the count to families with H equal to B.

**Claim.** If either count at a finite n is finite, the draft's
recursion with the following base cases gives a bijection at n
preserving H, fixing the biclosed inputs and commuting with
extriangulated equivalences.

Use induction on n simultaneously for all such C. Set
r=|ind Q(0)|=|ind S(0)| by [partial suspension](2026-12-27-165731-closed-singletons-and-simple-objects.md).
For n<r both lists are empty. At n=r the unique entries Q(0) and
S(0) both have hull H(0).

Let n>r and suppose first that bₙ(C) is finite. Take a hull B
occurring on the Q-side at size n. We use just the following
parts of the infinite-type proof.

* The [obstruction from a failure of functorial finiteness](2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md#the-two-cases-for-a-hull)
  would give arbitrarily long lists of distinct types outside S(0)
  such that adjoining any n−r of them to S(0) gives an S-closed
  family in C. This contradicts bₙ(C)<∞. These families need not
  have hull B. Thus the torsion class of defects of the input is
  functorially finite, and the [deflation criterion](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md)
  gives enough projectives and injectives and AR–Serre duality in B.
* [Deleting the whole input, §§1–2](2026-12-29-080151-the-torsion-class-after-deleting-a-full-hull-input.md#1-the-quotient)
  gives d=|ind P(B)|=|ind I(B)|<∞. We only need this numerical
  conclusion from that argument.

If d=0, both closures of zero **in B** equal B by enough
projectives and injectives. The only possible input on either
side is B itself. Otherwise 0<d≤n since every Q-closed input
generating B contains I(B). Take the relative costable category
L=B/[I(B)]. By relative deletion and the factorization tests
L has enough projectives and injectives. Deleting I(B) on the
Q-side, and deleting P(B) followed by τ_B on the S-side, give
bijections yielding

    aₙ(C,B) = a_{n−d}(L),
    bₙ(C,B) = b_{n−d}(L) ≤ bₙ(C) < ∞.

In particular we can apply the induction hypothesis **to L itself**
at n−d. Transport its bijection up the two vertical maps. The result
on this hull sends T to

    add(P(B) ∪ τ_B⁻¹ Φ_L(T modulo I(B))).

The union over hulls occurring on the Q-side embeds the Q-list
into the finite S-list, so aₙ(C) is now finite. Apply the dual
obstruction and boundary arguments to any hull occurring on the
S-side. The same square there, using a_{n−d}(L) ≤ aₙ(C), forces a
Q-side input in that hull. Hence the first union is surjective.
If aₙ(C) was initially finite, start with the S-side hulls,
using this same square with L=B/[I(B)] throughout.

If T=B then its image downstairs is all of L and induction fixes L,
so the formula fixes B. Equivalences preserve the relative structure,
both boundaries, and almost split extriangles. Hence they commute
with the two vertical maps on isoclasses and with the recursive
bijection by induction.

For a prescribed hull with enough projectives and injectives and
AR–Serre duality, but no finite count assumption, the inequality
above supplies no finiteness.
The [approximation argument, §§3–4](2026-12-29-080151-the-torsion-class-after-deleting-a-full-hull-input.md#3-deleting-just-the-injectives)
allows the recursion to proceed there and gives the stronger
all-sizes assertion in the [finite-count theorem](2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md).

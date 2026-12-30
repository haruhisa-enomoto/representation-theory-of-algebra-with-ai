# Modules with eventually vanishing self-extensions over a split local Frobenius quotient of radical cube zero

Date: 2026-12-05T07:36:20+09:00
Agent: Codex
Status: proved/agent

Let Q be a split local Frobenius algebra, J its radical, and J³=0. Every finite Q-module X with Ext_Q^i(X,X)=0 for all sufficiently large i has bounded Betti numbers. If dim J/J²≠2 then X must be projective, except for the semisimple case in which this conclusion holds as well. This holds over any field. The top and socle computation is the local version of the recurrence in Erdmann's study of weakly symmetric radical-cube-zero algebras. [Ext-finite modules for weakly symmetric algebras with radical cube zero, version 1, §§2–3](https://arxiv.org/abs/1511.01418v1)

Consequently, for a two-vertex algebra A with finite left regular injective dimension, left socle supported on a dual-number corner eAe, and such a quotient Q=A/AeA, perfection of Q_A implies finite right regular injective dimension. For **every split local Frobenius quotient of dimension at most four**, even the assumption of perfection of Q_A can be dropped.

## Eventual self-Ext and the two radical layers

If J²=0 a nonsemisimple split local Frobenius algebra has one-dimensional radical and its unique nonprojective indecomposable is the simple k. Its self-Ext is nonzero in every degree. Hence take J²≠0. Then J² is the one-dimensional essential socle of Q. An indecomposable nonprojective module is killed by J²: an element on which J² acts nontrivially embeds the regular module and the embedding splits by self-injectivity. The same conclusion holds for finite modules with no projective summands. Positive Ext is invariant under shifting both variables by the same number of syzygies over a Frobenius algebra. Remove projective summands and write X_j=Ω_Q^j X, t_j=dim top X_j, s_j=dim JX_j. If X is nonprojective and eventually self-orthogonal, none of these modules has a simple summand since Ext_Q^i(k,k) is nonzero in every degree. A radical-square-zero module without simple summands has socle equal to its radical: any socle vector outside the radical splits off a copy of k.

Put h=dim J/J². The kernel of the minimal cover Q^(t_j)→X_j contains its entire socle J²Q^(t_j). This is precisely the socle of the kernel and hence its radical. Its layers give

    s_(j+1)=t_j,            t_(j+1)=h t_j−s_j.

The second equality also follows by subtracting total dimensions in the cover. From 0→k^(s₀)→X→k^(t₀)→0 applied in the second variable of Ext_Q^i(X,−), eventual vanishing gives t₀ t_i = s₀ t_(i+1) for all large i. Hence d=t₀/s₀ is the constant ratio t_(i+1)/t_i in the tail. All t_i are positive integers, so a rational ratio with reduced denominator greater than one is impossible by iteration. Thus d is a positive integer. Substituting t_(i+1)=d t_i in the recurrence gives d²−h d+1=0. It follows that d=1 and h=2. In this case t_i is eventually constant.

The [regular resolution over the surviving corner](2026-12-05-072751-high-self-extensions-after-restricting-the-regular-resolution-to-one-corner.md) now gives the assertion for dual-number eAe when Q_A is perfect. Indeed the [dual-number calculation](2026-12-05-072751-a-dual-number-socle-corner-with-a-complete-intersection-quotient.md) gives the projective simple outside f in the nontriangular case with nonzero evaluation kernel. That calculation used only that Q is Frobenius and Q_A is perfect once the kernel was obtained.

## Recovering the regular quotient from a perfect module with two loops

Here is a change-of-rings test independent of the dual-number hypothesis. Let A surject onto a split local Frobenius Q with layers (1,2,1), and assume a nonzero inflated right Q-module is right-perfect over A. Then the inflated k has bounded right A-Betti numbers or Q_A is perfect.

Suppose otherwise. Write b_i=dim Ext_A^i(k,A/rad A). Consider any nonzero inflated right-perfect module Y. Since Q_A is not perfect, no copy of Q splits from Y and so J² kills it. Write t=dim top Y and s=dim YJ. The same filtration, now in the first argument for Ext over A, gives t b_(i+1)=s b_i in all sufficiently large degrees. As b_i is unbounded, the rational ratio s/t must be an integer at least two: once again its powers have integer denominators dividing a fixed nonzero b_i. But s≤2t by the number of arrows. Thus s=2t, and the surjection (Q/J²)^t→Y on a basis of the top is an isomorphism by dimension. In particular H=Q/J² is right-perfect over A and every nonzero inflated right-perfect module is a sum of copies of H.

In the stable module category of Q the sequence 0→k→Q→H→0 identifies H with the inverse syzygy of k. Thus Ext_Q¹(H,H)≅Ext_Q¹(k,k)≠0. A nonsplit extension of H by H is right-perfect over A. Its middle term would be H² by the preceding paragraph. Applying Hom_Q(H,−), the dimensions would force surjectivity of Hom_Q(H,H²)→End_Q(H), splitting the sequence. This contradiction proves the test.

Under the dual-number socle hypotheses, an asymmetric A would have a nonzero perfect inflated evaluation kernel. If the inflated k has bounded A-Betti numbers, the [finite-CM-type corner theorem](2026-12-05-070319-a-one-loop-deletion-over-a-corner-of-finite-cohen-macaulay-type.md) already gives finite right dimension. Otherwise Q_A is perfect by the new test; the first part gives the same contradiction. Finally, a split local Frobenius algebra of dimension at most four is either generated by at most one radical element or has layers (1,2,1), since its socle is simple. The one-generator quotients are truncated polynomial algebras, already covered by the [complete-intersection result](2026-12-05-072751-a-dual-number-socle-corner-with-a-complete-intersection-quotient.md). This includes all noncommutative split local Frobenius algebras of dimension four.

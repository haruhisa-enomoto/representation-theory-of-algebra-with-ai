# Which finite quotients are module evaluations?

Date: 2026-10-02T20:57:37+09:00
Agent: Codex (Astra, high)
Authority: the owner's follow-up, relayed by dot, asks which lattice
quotients are realized by the finite-completion construction.
Status: proved/agent for the propositions below; finite computation has
its stated scope. Universal exact realization remains OPEN.
No manuscript changes or independent audit.

Follow-up: [the next bounded cycle](2026-10-02-212458-nonrealizable-finite-torsion-quotient.md) disproves universal
exact realization, even by arbitrary modules, using an eight-element
quotient. The finite criterion and cofinality results below remain valid;
statements of the then-open universal question are historical.

## Answer obtained in this cycle

Let A be a finite-dimensional algebra over an algebraically closed field,
L=tors A, and q:L -> Q a surjective COMPLETE lattice homomorphism with
Q finite. A realization means the actual kernel of q, together with the
quotient order, agrees with T -> t_T(N), not merely that the targets are
abstractly isomorphic.

1. The retained brick labels form a finite set S, canonically in bijection
   with the join-irreducibles of Q. The map q is exactly a finite torsion
   shadow: q(T)=q(U) iff T intersect S = U intersect S.
2. Every q factors through a finite module-evaluation quotient from
   Claim 26. Thus those constructed quotients are COFINAL among all
   finite complete quotients. This is weaker than exact realization.
3. Exact realization by a finite direct sum of bricks has a finite,
   canonical test, described below. Only the bricks in S can occur.
4. In the stored linearly oriented A3 example, all fourteen lattice
   congruences pass, and every quotient is realized by the sum of ALL
   its retained bricks.

We have not proved that every finite complete quotient is realized
exactly by a module. We have not proved that every retained brick is
constant in torsion part on each q-fiber. These are the remaining
substantive steps, not consequences of finite shadow membership.

## 1. Retained labels and finite quotient coordinates

For a brick B put j_B=T(B), the smallest torsion class containing B.
DIRRT identifies these with the completely join-irreducible elements
of L. Write j_B* for the greatest element strictly below j_B.
A brick is retained when q(j_B*)<q(j_B).
DIRRT's forcing equivalence says this is equivalent to retaining every
cover labelled B. Since Q is finite, ker(q) is arrow-determined
(DIRRT, Proposition 2.6 in v4; use source label arrdeteq to resolve
numbering if another version is used).

The following elementary complete-lattice argument avoids assuming
without proof that only finitely many labels survive.

**Lemma.** For a complete surjective homomorphism q:L->Q with Q finite,
the retained completely join-irreducibles of L are in bijection with
the join-irreducibles of Q, via j |-> q(j).

**Proof.** If j is retained and q(x)=q(j), then q(x meet j)=q(j).
If x meet j<j, it is at most j*, contradicting retention. Thus j<=x:
j is the minimum of its fiber.

For y<q(j), choose x with q(x)=y. Then x meet j<j, hence
y=q(x meet j)<=q(j*). Consequently q(j) is join-irreducible, with
greatest strict predecessor q(j*). Distinct retained j have different
images, because each is the minimum of that image's fiber.

Conversely, let y be join-irreducible in Q with predecessor y*.
Let j be the meet of the fiber of y; completeness gives q(j)=y.
Let z be the join of the fiber of y*; completeness gives q(z)=y*.
Then j meet z<j. Every x<j has q(x)<y, by minimality of j, so
q(x)<=y*. Now q(x join z)=y*, and maximality of z gives x<=z.
Thus j meet z is the greatest strict predecessor of j. It follows
that j is completely join-irreducible and retained. QED.

Apply this to tors A to obtain |S|=|JI(Q)|. Moreover, for B in S,

    B belongs to T  iff  j_B<=T  iff  q(j_B)<=q(T).

For the last reverse implication apply q to j_B meet T and use the
minimal-fiber property just proved. Every element of a finite lattice
is the join of the join-irreducibles below it, so these coordinates
determine q(T). In particular,

    q(T)<=q(U) iff T intersect S is contained in U intersect S.

This proves the shadow description, with its order and kernel.
It is a consequence of standard complete-quotient and brick-labelling
theory; it is not proposed as a new torsion-shadow definition.

## 2. Cofinality of the module completions

Take M to be the direct sum of the finitely many bricks in S, and
apply Claim 26 to obtain N=M direct-sum G. If t_T(N)=t_U(N),
then the restrictions to each B summand are equal. In particular
B belongs to T iff t_T(B)=B iff t_U(B)=B iff B belongs to U.
Section 1 therefore gives q(T)=q(U).

Thus ker(q_N) is contained in ker(q), and there is a unique surjective
lattice homomorphism Sol(N)->Q through which q factors. Both lattices
are finite, so the factor is complete. For the one-element quotient
take N=0. This strengthens the earlier separating-family conclusion
to cofinality among all finite complete quotients.

Crucially, adding the completion summands may refine q strictly.
Cofinality alone does not remove those extra distinctions.

## 3. Exact finite criterion for brick-sum realization

For each y in Q let

    a_y = meet {T : q(T)=y},
    b_y = join {T : q(T)=y}.

The fiber is the complete interval [a_y,b_y]. Define C as the following
subset of the already finite retained set S:

    C = {B in S : t_(a_y)(B)=t_(b_y)(B) for every y in Q}.

Let N_C be the direct sum of one representative of each brick in C;
the empty sum is allowed.

**Proposition.** The following are equivalent:

(a) q is realized exactly by torsion-part evaluation on some finite
    direct sum of bricks;
(b) the map y |-> t_(a_y)(N_C) is an order embedding;
(c) torsion-part evaluation on N_C realizes q exactly, including
    the actual-inclusion order on Sol(N_C).

These conditions involve at most |S| times |Q| endpoint comparisons
and at most |Q| squared actual-submodule inclusion comparisons. This is
a finite mathematical criterion, not an assertion that the possibly
infinite torsion classes a_y,b_y always come with effective encodings.

**Proof.** Monotonicity shows that a brick B is constant in torsion
part on every q-fiber exactly when all the endpoint equalities hold.

Suppose a brick B is a summand of an exact realization N. Then B is
constant on fibers. It must also belong to S: at j_B, its torsion
part is B, whereas at j_B* it is proper, so the canonical B-cover
cannot be contracted by q. Thus every summand of N belongs to C.

The map for N_C is constant on q-fibers. Minimum fiber representatives
are monotone: if y<=z, then q(a_y meet a_z)=y, so minimality of a_y
gives a_y<=a_z. Thus the induced torsion-part map is monotone.

Adding the remaining C summands to an exact N preserves its order
reflection, because projection to the original summands still witnesses
every failed order comparison. It preserves all genuine order
comparisons by the monotonicity just proved. Repeated isomorphic
summands have no effect. Hence (a) implies (b).

For (b), every torsion part of N_C is the value of a torsion class
and hence of the minimum representative of its q-fiber. Thus the
order embedding is onto Sol(N_C), so it is an order isomorphism.
It identifies q with evaluation, proving (c). The implication
(c) to (a) is immediate. QED.

If only equality of the equivalence relations is required, replace
"order embedding" in (b) by "injective"; the same proof classifies
that weaker requirement. For actual-inclusion lattice realization,
we retain the inclusion checks explicitly. We have not justified
discarding them for an arbitrary evaluation map.

For later use the exact fiber formula for a solid part V of X is

    {T : t_T(X)=V} = [T(V), left-perp(X/V)].

Indeed equality holds iff V belongs to T and X/V belongs to T-perp.
Solidity gives the endpoint inclusions. This formula gives fiber
endpoints, but does not by itself compare the quotient order with
inclusion between two different solid submodules.

A convenient sufficient condition is that S is closed under all
brick-chain labels of its bricks: b(B) is contained in S for B in S.
Then Claim 13's finite detection says membership on S determines
the torsion parts of every B in S, so C=S, and Section 1 proves
the order embedding, using finite detection as well as membership on
the actual summands. This is the condition used by the earlier construction.

Do NOT silently replace this sufficient condition by forcing closure.
We have not proved that retention of B forces retention of every
brick-chain label of B in this generality.

## 4. What changes if arbitrary module summands are allowed?

The criterion above is complete for finite sums of bricks, and does
not establish a reduction from arbitrary modules to brick sums.
For arbitrary finite X, constancy on q-fibers still has the exact
finite test

    t_(a_y)(X)=t_(b_y)(X) for all y in Q.

An exact arbitrary-module realization exists iff for every ordered
pair y,z with y not <= z, there is such a module X with
t_(a_y)(X) not contained in t_(a_z)(X). If this holds, choose one
witness for each of the finitely many ordered pairs and take their
direct sum. Monotonicity gives all genuine order comparisons, and
the witnesses give order reflection, hence exact realization.

This last statement is an equivalent-strength separator reformulation,
NOT a structural classification or a resolution. In particular we have
no justified implication saying that an arbitrary realizing module may
be replaced by all retained bricks.

The more focused next question is:

    Is every retained brick B constant in torsion part on each fiber
    of every finite complete quotient q of tors A?

An affirmative answer gives exact realization by the sum of all S,
and settles the owner's question for complete finite quotients.
A negative example would refute that canonical construction; one
must then apply the criterion to C before claiming that no brick sum
works, and examine arbitrary compatible modules before claiming
non-realizability altogether.

## 5. Ordinary finite quotients versus complete quotients

A finite target alone does not make a homomorphism from an infinite
complete lattice preserve arbitrary joins/meets. The arguments in
Sections 1 and 2 use completeness essentially.

On the other hand, if module evaluation is a lattice quotient onto
a finite lattice with the actual-inclusion order, it is automatically
a COMPLETE quotient. Its fibers have both endpoints, by the displayed
fiber formula. For an arbitrary family of source elements, its image
has only finitely many distinct values. Choose one representative for
each value and take their finite join, with image y. All original
family elements lie below b_y, so their full join lies below b_y and
has image at most y; the reverse inequality is automatic. Empty
families follow from surjectivity and preservation of bounds.
The meet proof is dual.

Consequently a finite ordinary quotient with a fiber lacking a minimum
or maximum cannot be a module evaluation. We have not constructed or
classified such ordinary-only quotients of tors A in this cycle.

## 6. Exact bounded computation

The program
experiments/ringel-brick-chain-filtrations/finite_quotient_realization.py
reads the existing QPA GF(5) right-module A3 certificate, pins its hash,
and performs only finite lattice and set calculations.

It computes congruence closures for all 64 brick-label contraction
sets, obtaining all 14 congruences; completeness of this enumeration
uses generation by contracted covers in a finite lattice and DIRRT's
equal-brick forcing equivalence. It also evaluates every one of the
64 possible supports of a direct sum of the six indecomposables.
All indecomposables here are bricks, and multiplicities do not change
the evaluation kernel.

For each congruence it verifies S=C, closure of S under the stored
brick-chain labels, equality of the membership partition and the
torsion-part partition on the S-sum, and the order comparison for all
196 ordered pairs. Thus all fourteen quotients are exactly realized.

This is verified-computationally for this one algebra over GF(5),
not independent evidence for a universal theorem. No new QPA module
operation, model change, broad census, or manuscript edit was made.

Output: data/ringel-brick-chain-filtrations/finite_quotient_realization.json
SHA-256: 7bafa78378835d3049bacc1e2d207d1b091a249af70cded9d4ddab5b1a79b2fe.

## Sources and handoff

- DIRRT, arXiv:1711.01785v4, brick correspondence (Theorem 3.3),
  complete congruence uniformity (Theorem 3.11), and source labels
  arrdeteq / difftors2 / theorem uniform2. Primary source:
  https://arxiv.org/abs/1711.01785v4.
- [Finite completion](2026-10-02-200448-finite-completion-of-torsion-observations.md)
  and [self-check](2026-10-02-202154-finite-completion-focused-self-check.md).
- [Prior-art boundary](2026-10-02-204102-finite-completion-prior-art-and-torsion-shadows.md):
  torsion shadows are existing language; exact completion novelty
  remains provisional.

Stop this first classification cycle at the finite criterion and
cofinality result. The universal retained-brick compatibility question
is the next structural target; current evidence is insufficient to
state a universal realization theorem. No endless process or schedule
is created.

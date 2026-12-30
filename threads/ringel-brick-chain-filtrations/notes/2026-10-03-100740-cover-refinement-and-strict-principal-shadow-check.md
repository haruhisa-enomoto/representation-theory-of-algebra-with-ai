# Cover refinement and strict principal-shadow containment

Date: 2026-10-03T10:07:40+09:00
Agent: Codex (GPT-6)

Status: constructing-agent clarification/check of Claim 36.
No independent-review upgrade, new family, or new novelty claim.
Finite-dimensional algebras and finite right modules are the programme
scope; the cited Ringel input works over Artin algebras with finite-length
left modules, and applies here through the opposite algebra.

## 1. Where the add(M) hypothesis is used

Assume every solid submodule of M belongs to C=add(M).
Let U<=V be solid and put T_U=T(U), T_V=T(V).
Their actual radicals on M are U,V.

If t_T(M)<=t_S(M), then T intersect C <= S intersect C:
write any X in C as a direct summand of M^r, and use
t_T(M^r)=t_T(M)^r and additivity on this decomposition.
The inclusion therefore holds on X. If X belongs to T, its entire
torsion part X lies in t_S(X), hence X belongs to S.

Apply this with T_U,T_V. Since U ITSELF belongs to C and T_U, shadow
inclusion gives U in T_V. Solidity of V implies

    T_V subset left-perp(M/V),

so Hom(U,M/V)=0. This is not obtained by assuming that Hom(U,M/U)=0
descends along the quotient M/U -> M/V.

For a chain U_1<...<U_s, this proves the cross-Hom condition for every
i<=j (with i=j given by solidity). Thus it is exactly the admissibility
condition in existing Claim 3. Equivalently the T(U_i) form a chain
and evaluate to these prescribed actual submodules.

## 2. Exact Ringel input and preservation of the prescribed cuts

Primary source: Ringel, *Brick chain filtrations*,
https://arxiv.org/abs/2411.18427v4 .
Local source: references/items/arxiv/2411.18427v4/source/bricks5.tex.

- Section 1.1, around lines 158--164: Artin algebra; finite-length left
  modules. No algebraic-closure, hereditaryness, or tau-tilting-finiteness
  assumption enters the results used here.
- Section 11.1(2), lines 1607--1618: complete chains of torsion classes
  correspond to complete brick chains by their neighboring-cover labels;
  Ringel attributes this result to Demonet.
- Theorem 11.2, lines 1629--1655: for a COMPLETE brick chain, every module
  has a unique brick chain filtration whose finite type is an ordered
  subsequence of that complete chain.
- Lemma 9.7, lines 1446--1462: a nonzero module in Filt(B) has a unique
  homogeneous brick type.

Extend the finite torsion chain T(U_i), together with 0 and mod A, to
a maximal (complete) chain. Apply Section 11.1(2) and Theorem 11.2.

To verify that U_i is retained, consider any neighboring pair L<H in
that complete torsion chain, with brick label B. Because T(U_i) is a
member of the chain, either H<=T(U_i) or T(U_i)<=L.
In the first case B belongs to T(U_i); in the second
Hom(T(U_i),B)=0 by the defining property of the cover label.
The ordered filtration factors consequently divide into an initial
group in T(U_i) and a final group in its torsion-free class.
Their boundary is exactly t_{T(U_i)}(M)=U_i.

Hence a cover U<V in Sol(M) occurs in a brick chain filtration.
Every term of that filtration is solid in M. No term can lie strictly
between U and V, so V/U is a single nonzero homogeneous factor,
in Filt(B). Lemma 9.7 supplies uniqueness of B.
The same proof applies when U=0 or V=M.

This proves the cover-label claim. It does not identify Sol(M) with a
torsion lattice or imply semidistributivity.

## 3. Why strict shadow containment equals strict generator containment

Let C be any full additive subcategory and X,Y nonzero objects OF C.
Write J_X=T(X) intersect C and J_Y=T(Y) intersect C. Then

    J_Y subset J_X  iff  T(Y) subset T(X).               (1)

For the forward implication, Y belongs to J_Y, hence to T(X).
Torsion generation gives T(Y) subset T(X). The reverse implication is
restriction. Applying (1) in both directions also gives equality on one
side iff equality on the other. Therefore strict containment is equivalent
as well.

The assumption X,Y in C is essential. This statement is NOT about arbitrary
torsion classes used as representatives of shadows.

For C=add(M) there are finitely many indecomposable types. Let D_X be the
sum of the observed indecomposable Y with T(Y) PROPERLY contained in T(X).
Every proper shadow below J_X contains only such Y: if it contained a
Y with J_Y=J_X it would contain all of J_X. Conversely each such Y gives
a proper principal shadow below J_X.

The join of those proper principal shadows is

    K_X=T(D_X) intersect C.

If X is not in T(D_X), K_X is proper and contains every proper shadow
below J_X, so is its unique lower cover.
If X is in T(D_X), then T(D_X)=T(X) and J_X is a finite join of proper
principal shadows. Thus

    J_X join-irreducible iff X not in T(D_X).

No correction to D_X is required.

## 4. Three different modules

Under the solid-parts-in-add(M) assumption, for a join-irreducible J_X:

- X is an observed indecomposable GENERATOR, not necessarily a brick;
- U=t_{T(X)}(M) is the ACTUAL solid submodule;
- the brick B is the unique homogeneous type of U/U_*, where U_* is
  the intrinsic lower cover.

Neither X=U nor X=B is asserted. The preceding Nakayama example has
X=(1,2,1), U=X direct-sum S1^2, and U/U_*=B=(1,2), with B outside C.

## Canonical implications

Add this explicit proof clarification as evidence for Claim 36.
Its statement and evidence level are unchanged. No new family is pursued.

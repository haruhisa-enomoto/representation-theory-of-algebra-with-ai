# Bounded interval counts and one-sided equality transfer

Date: 2026-09-19T20:48:04+09:00
Agent: Codex (GPT-6)
Status: proved/agent; independent mathematical audit pending

Two shortenings of the general magnitude proof are implemented in
[SIMPLIFIED-PROOF.md](../SIMPLIFIED-PROOF.md), Sections 11--12. The
directed proof and the classification of graded indecomposables are
unchanged. The interval estimate and its application below are agent
proofs; the one-sided biseriality criterion is a checked literature input.

## 1. Only the slope of the interval surplus is needed

Let A be basic and representation-finite over an algebraically closed
field k, and let S be its standard form. Retain the nonnegative mesh
grading and canonical graded indecomposables M_X. Fix h>=1 such that
all homogeneous Hom spaces vanish in degrees above h. Every M_X is
supported in [0,h], and

    Hom_gr(M_X<s>,M_Y<t>)=Hom^(s-t)(X,Y).

Let S_m be the finite interval algebra whose modules are graded
S-modules supported in [0,m]. All graded indecomposables are uniquely
the shifts M_X<t>, so S_m is representation-finite and directed.
Write N, n, and a for numbers of indecomposables, simples, and arrows
with multiplicity, and sigma=2(N-n)-a.

For each X, shifts fitting in [0,m] are exactly
-l_X<=t<=m-u_X, where l_X,u_X in [0,h] are its support endpoints.
Thus, with constants independent of m,

    N(S_m)=(m+1)N(S)+O(1),       n(S_m)=(m+1)n(S).

A source mapping to M_Y<t> has shift s in [t,t+h]. If
0<=t<=m-2h, every such source is supported in [t,t+2h]. Every
intermediate object in a nonzero radical-square factorization also
maps to the target, so it satisfies the same condition. The whole
incoming radical quotient therefore occurs inside S_m, and its
dimension is indeg_S(Y).

For m>=2h, the remaining targets occupy at most 3h shifts and number
at most 3h N(S). Each receives maps from at most (h+1)N(S) possible
indecomposables. Their Hom dimensions are bounded by the fixed
ungraded Hom dimensions over S; irreducible dimensions are no
larger. Hence all boundary arrows together contribute O(1), even
when deleting outside objects creates new irreducibles. It follows that

    a(S_m)=(m-2h+1)a(S)+O(1)=(m+1)a(S)+O(1),
    sigma(S_m)=(m+1)sigma(S)+O(1).                       (1.1)

All errors here are bounded with S and h fixed. Since sigma(S_m)>=0
by the directed theorem, division by m+1 proves sigma(S)>=0.

The same estimate suffices for equality. For fixed r, retain q copies
of [0,r], separated by h-degree gaps, in [0,M], where
M=q(r+h+1)-h-1. The quotient by the gap vertices is S_r^q, so
directed deletion gives

    q sigma(S_r)<=sigma(S_M)
      =(q(r+h+1)-h)sigma(S)+O(1).

The error is independent of q. Divide by q and let q grow to obtain
0<=sigma(S_r)<=(r+h+1)sigma(S). Thus sigma(A)=sigma(S)=0 still
forces every S_r to have zero surplus, hence to have only thin
indecomposables and to be biserial by the directed equality result
and the thin-module criterion.

The stronger eventually affine formula in the
[earlier count note](2026-09-19-184623-exact-graded-counts-and-ar-transfer.md)
remains valid. Its separate lower- and upper-boundary stabilization
arguments are unnecessary for either of these two applications.

## 2. The precise one-sided literature input

**Status: proved/literature.** For a representation-finite algebra C
over an algebraically closed field, define beta_R(C) as the maximum
number of nonprojective indecomposable middle summands in a right-module
almost split sequence, counting multiplicities and setting the empty
maximum to zero. Then C is biserial if and only if beta_R(C)<=2.

The source is A. Skowroński and J. Waschbüsch, *Representation-finite
biserial algebras*, J. Reine Angew. Math. **345** (1983), 172--181.
On p. 172 it defines beta_R and beta_L using right and left modules,
respectively, and beta=max{beta_R,beta_L}. It states that beta_R=beta_L
whenever either is at least three, attributing this observation to
Gabriel through a private communication. Consequently beta_R<=2,
beta_L<=2, and beta<=2 are equivalent. The Corollary to Theorem 1,
p. 173, gives biseriality if and only if beta<=2 in finite
representation type. These two statements give the input above.

This uses the published observation on p. 172 as a literature input;
the corollary on p. 173 alone is formulated using the maximum of both
bounds. No assertion that beta_R and beta_L always agree is needed.
The empty case is semisimple and satisfies the criterion directly.

Both printed pages were checked against their rendered images. The
local source is the Benson item recorded under
`external:skowronski-waschbuesch-representation-finite-biserial`.
The reusable text is
`references/derived/text/skowronski-waschbuesch-representation-finite-biserial.txt`;
the images are `representation-finite-biserial-algebras_p1.png` and
`representation-finite-biserial-algebras_p2.png` in
`references/derived/pages/skowronski-waschbuesch-two-sided-criterion/`.

## 3. Transfer only nonprojective middle summands

Put C=S_(h+2). For a nonprojective S-module X, homogeneous incoming
irreducible bases give the graded almost split sequence

    0 -> K_X -> direct_sum_Y M_Y<1>^(dim Irr_S(Y,X))
      -> M_X -> 0.

Its target is supported in [0,h], and its middle and kernel in
[1,h+1], so the sequence lies in C. It remains almost split:
a degree-zero retraction over S has a degree-zero section, and an
ungraded factorization of a degree-zero map can be replaced by its
degree-zero component. Thus right almost splitness passes to C.
Right minimality passes as well, since the inverse of an invertible
degree-zero endomorphism has degree zero.

If a middle summand Y is nonprojective over S, its own such sequence,
shifted once, has middle and kernel supported in [2,h+2]. It gives
a nonsplit epimorphism in C onto M_Y<1>, so this summand is still
nonprojective in C. Consequently

    beta_R(S)<=beta_R(C).

When sigma(A)=0, Section 1 makes C biserial. The criterion in
Section 2 gives beta_R(C)<=2. Standard-form AR correspondence
preserves projective vertices and middle multiplicities, so
beta_R(A)=beta_R(S)<=2. The same criterion makes A biserial, and
the existing finite-type biserial-to-special-biserial input finishes.

This needs only the implication that nonprojective middle summands
remain nonprojective. Neither the reverse projectivity implication
nor the injectivity comparison is used. The stronger two-sided
transfer in the earlier note remains valid.

## Canonical implications

These are proof-internal shortenings of Claim 21, with no change to
its statement or evidence status. The consolidated proof now uses
(1.1) and the one-sided criterion, with the exact literature scope
stated in its preliminaries and bibliography. The full poset
equivalence and Sections 2--10 are retained.

The comparison version is commit `953d878b2`. The live TeX manuscript,
frozen F1, and Lean source are unchanged. No new research direction,
subagent, computation, or data output is involved. Independent audit
of the revised assembly remains pending.

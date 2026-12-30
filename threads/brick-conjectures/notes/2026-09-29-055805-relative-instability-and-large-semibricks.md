# Relative instability and finiteness of large semibricks

Date: 2026-09-29T05:58:05+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

Let A be a nonzero finite-dimensional algebra over an algebraically
closed field of arbitrary characteristic. Use finite left modules
and composition-multiplicity dimension vectors. For a finite
semibrick S put

    T_A(S)=Filt Fac S,       F_A(S)=Filt Sub S.

Call S two-sided finite when both these classes are functorially
finite. This is stronger than merely asking that Filt(S) be
functorially finite. Write U(A) for uniqueness of the n ordinary
simples as an n-element semibrick, where n is the number of simple
classes. Stability uses theta(B)=0 and theta(N)<0 for every
proper nonzero submodule N of B.

## Results

Suppose n>=2 and U(A) holds. If an (n-1)-element semibrick S
has a two-sided finite (n-2)-element subset, then S is two-sided
finite and its members are stable for a common integral weight.
If S has a nonsimple member, it is maximal and the full
[maximal-semibrick stability criterion](2026-09-29-052403-stability-certificates-for-maximal-semibricks.md)
applies. If all its members are ordinary simples, its generated
torsion and torsionfree classes are the same finite-module Serre
category.

Consequently, every one-element deletion of an (n-1)-element
semibrick failing two-sided finiteness under U(A) fails left
finiteness or right finiteness. In rank three, a failing pair
has no ordinary simple member and both its singleton subsets
fail two-sided finiteness.

The proof uses the following statement without U(A) or a rank
restriction. Let S_0 be two-sided finite, and let B be a brick
Hom-orthogonal to every member of S_0 in both directions. Then
either S_0 union {B} is stable for a common integral weight, or
there are proper nonzero bricks C subset B and B ->> Q such that
S_0 union {C,Q} is a semibrick. In particular, if there is no
two-element semibrick Hom-orthogonal to S_0, every such B gives
a maximal, two-sided finite semibrick S_0 union {B}.

## Refinement preserving stable members

Let theta make every member of S_0 stable and satisfy theta(B)=0.
Suppose B is not theta-stable. Apply the
[extremal-slope extraction](2026-09-29-053153-rank-two-uniqueness-forces-stability-and-wide-approximation.md#a-proper-semibrick-pair-from-failure-of-stability)
to B, with slope mu(X)=theta(X)/length_A(X). It supplies
a proper nonzero submodule C and proper nonzero quotient Q,
both slope-stable, with

    mu(C)>=0>=mu(Q),       Hom_A(C,Q)=Hom_A(Q,C)=0.       (1)

For X in S_0, the injection C -> B and surjection B -> Q give

    Hom_A(X,C)=0,          Hom_A(Q,X)=0.                  (2)

Since X is slope-stable of slope zero, slope stability gives
Hom_A(C,X)=0 when mu(C)>0. If mu(C)=0, a nonzero map between
these stable objects would be an isomorphism, contradicting (2).
Similarly Hom_A(X,Q)=0, using mu(Q)<=0 and (2). Thus

    S_0 union {C,Q} is a semibrick.                      (3)

This retains all stable members of S_0; it does not claim that
arbitrarily many unstable members can be refined simultaneously.

## Endpoint weights and interpolation

For every left finite semibrick S_0, there is an integral weight
theta_- with the following two properties:

    the theta_--stable modules are precisely S_0;
    theta_-(M)<0 for every nonzero M in S_0^perp.        (4)

Here S_0^perp means Hom_A(S_0,M)=0. To check the strict sign,
not just the semistable category, take the basic two-term silting
complex T corresponding to T_A(S_0). Write T=T_lambda+T_rho
using Yurikusa's decomposition. His semistability theorem takes
theta_- to be a positive integral combination of the Euler
weights of the indecomposable summands of T_rho and gives

    W_{theta_-}=Filt(S_0).

His torsion-pair identities also give

    F^+_{T_rho}=Sub H^(-1)(nu T_rho)
                =T_A(S_0)^perp=S_0^perp.

The strict part of his weight-sign proposition is negative on
every nonzero object of this class, proving (4). The equality of
the two perpendiculars also follows directly from closure of
Hom_A(-,M)=0 under quotients and extensions. Stable objects are
the simple objects of W_{theta_-}, hence exactly S_0.

If S_0 is right finite, apply (4) to D S_0 over A^op and negate
the resulting weight under duality. This gives an integral
theta_+ making precisely S_0 stable and satisfying

    theta_+(M)>0 for every nonzero M in ^perp S_0.       (5)

For a two-sided finite S_0 and a brick B orthogonal to it, put
a=theta_+(B)>0 and b=-theta_-(B)>0. The integral weight

    theta=a theta_- + b theta_+                         (6)

vanishes on B and keeps every member of S_0 stable, because
positive linear combinations preserve all the strict submodule
inequalities. If B is not stable for (6), (3) proves the second
alternative in the general result. If the perpendicular contains
no semibrick pair, that alternative is impossible. The resulting
S_0 union {B} is then maximal, so the maximal-semibrick stability
criterion gives two-sided finiteness.

This argument includes S_0 empty; one may take theta_- to be
minus length and theta_+ to be length. There is no appeal to
functorial finiteness of arbitrary subsets of a left finite or
right finite semibrick.

## The (n-1)-element consequence under uniqueness

Write S=S_0 union {B}, where S_0 has n-2 elements and is
two-sided finite. First suppose S_0 contains a nonsimple brick.
Use (6). If B fails stability, (3) has n elements and contains
that nonsimple brick, contradicting U(A). Therefore S is stable
for a common integral weight. It is maximal: any extra member
would again give a forbidden n-element semibrick. The maximal
stability criterion proves that S is two-sided finite.

Next suppose S_0 consists of ordinary simples and B is nonsimple.
Pass to a basic algebra by Morita equivalence. Let e retain the
two vertices outside S_0. Orthogonality says that B has neither
a top nor a socle constituent among the deleted simples. By the
[corner theorem](2026-09-10-215114-corners-and-top-socle-supports.md),
B is the intermediate extension c(eB), restriction identifies
its endomorphism ring with that of eB, and U(eAe) holds. The
brick eB is nonsimple, since intermediate extension takes corner
simples to the corresponding ambient ordinary simples.

The rank-two theorem makes eB stable for its natural integral
weight. Extend that weight by zero on the deleted vertices.
For every proper nonzero N subset B, eN is nonzero and proper
in eB: the contrary would give a submodule or quotient of B
killed by e. Thus the extended weight makes B stable. It also
makes the ordinary simples in S_0 stable. Maximality and the
criterion again give two-sided finiteness.

Finally, if all members of S are ordinary simples, T_A(S) and
F_A(S) both equal the modules supported on their vertices.
This is mod(A/I) for the ideal killing the other vertices;
its inclusion has the finite-module adjoints M -> M/IM and
M -> {m in M : Im=0}. It is therefore functorially finite, and
the zero weight makes S stable. This also covers the ordinary
simple case when n=2.

The deletion consequence is the contrapositive of the theorem.
In rank three, an ordinary-simple singleton is two-sided finite
by the preceding Serre-category argument, so a failing pair
has no ordinary simple member.

## Source and dependency locators

Toshiya Yurikusa, *Wide subcategories are semistable*,
arXiv:1705.07636v1, local `source/arxiv-source.tex`:

- lines 102--120: T_lambda/T_rho decomposition, the corresponding
  left finite wide subcategory, and its stability weight;
- lines 124--147: the two torsion pairs of a presilting complex;
- lines 811--823: Proposition `thetavalue`, including strict signs;
- lines 849--877: Lemmas `trivial` and `2wide`, which identify the
  required endpoint and semistable category.

The source treats finite-dimensional algebras over an arbitrary
field, so its use here places no restriction on characteristic.
Right finite input is transported to left modules over A^op by
the finite-dimensional duality and the sign of the weight is
reversed as in (5). The other dependencies are the linked
constructing-agent rank-two, maximal-stability and corner proofs.

## Canonical implications

Strengthen Claim 60 by the (n-1)-element consequence. A remaining
failure of the all-wide implication in higher rank may occur in
a smaller maximal semibrick, or in an (n-1)-element semibrick
whose every one-element deletion fails two-sided finiteness.
In rank three a failing maximal pair must consist of two
nonsimple bricks, neither with a two-sided finite singleton.
Neither this result nor the rank-two result proves the separate
implication from all-wide approximation to brick-finiteness.

The exact campaign goal remains active and open. This proof has
not been independently audited. No QPA computation was run and
no data file was produced.

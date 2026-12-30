# Rank-two uniqueness forces stability and wide approximation

Date: 2026-09-29T05:31:53+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

Let A be a finite-dimensional algebra over an algebraically closed
field k, of arbitrary characteristic. Use finite left modules and
composition-multiplicity dimension vectors. Write U(A) for the
assertion that the ordinary simples form the unique semibrick of
their cardinality, and P(A) for functorial finiteness of every wide
subcategory of mod A.

## Result

If A has exactly two simple classes and satisfies U(A), then every
brick is stable for an integral weight and P(A) holds. More explicitly,
let B be a nonsimple brick, with top supported at S_1 and socle
supported at S_2, and write dimvec B=(d_1,d_2). Then B is stable
for

    theta=(d_2,-d_1).                                     (1)

Both d_i are positive. Its singleton is a maximal semibrick, so the
[maximal-semibrick stability criterion](2026-09-29-052403-stability-certificates-for-maximal-semibricks.md)
also gives functorial finiteness of T_A(B), F_A(B) and Filt_A(B).
The case with the two top/socle roles exchanged uses the exchanged
weight. Ordinary simple modules are stable for the zero weight.

For one simple class every brick is simple, so both brick-finiteness
and P(A) already hold. Thus U(A) implies P(A) in rank at most two.
The implication P(A) => brick-finiteness is not proved here, even
in rank two. This result does not complete the full campaign target.

## A proper semibrick pair from failure of stability

The following extraction works in any rank. Let B be a brick and
theta a real weight satisfying theta(B)=0. Put

    mu(X)=theta(X)/length_A(X)       for X nonzero.

A nonzero module X is slope-stable if every nonzero proper
submodule Y satisfies mu(Y)<mu(X). This is ordinary King stability
for the weight theta-mu(X) length_A. For fixed B there are only
finitely many slopes of submodules or quotients, since their
dimension vectors lie in a finite box.

Suppose B is not theta-stable. Among its nonzero submodules choose
C of largest slope and, within that slope, smallest length.
Among its nonzero quotients choose Q of smallest slope and, within
that slope, smallest length. Then C and Q are slope-stable: a
proper submodule of C of the same maximal slope contradicts its
minimal length, and the dual quotient argument applies to Q.
For the latter, the strict inequality on proper quotients implies
the strict inequality on proper submodules by additivity and the
weighted-average formula for slopes.

One has mu(C)>=0>=mu(Q), and both C and Q are proper relative
to B. Indeed, if some submodule has positive slope, its complementary
quotient has negative slope. The extremal choices are then both
proper. Otherwise failure of stability supplies a proper submodule
of slope zero and a proper quotient of slope zero, so minimal
length again makes both choices proper.

Slope-stable modules are bricks. A nonzero endomorphism with proper
nonzero image would make that image both a proper quotient of
strictly larger slope and a proper submodule of strictly smaller
slope. Thus every nonzero endomorphism is invertible; algebraic
closedness makes its division endomorphism algebra k.

There is no nonzero map Q -> C. Such a map, composed with the
surjection B -> Q and injection C -> B, would give a nonzero
endomorphism of B with proper image. In particular C and Q are
not isomorphic.

There is also no nonzero map C -> Q. If I is the image of such
a map, stability gives

    mu(C) <= mu(I) <= mu(Q),

with equality on the first side only if C -> I is an isomorphism,
and on the second only if I=Q. Since mu(C)>=mu(Q), this would
make C and Q isomorphic, a contradiction. Consequently

    {C,Q} is a two-element semibrick,
    C is a proper submodule of B,
    Q is a proper quotient of B,
    mu(C)>=0>=mu(Q).                                      (2)

This is an elementary finite-length argument; no assumption on
rigidity, E-finiteness, or functorial finiteness is involved.

## Applying uniqueness in rank two

First observe that a nonsimple brick cannot have the same ordinary
simple S in both its top and socle. A simple quotient B -> S
composed with a simple embedding S -> B would be a nonzero
noninvertible endomorphism. With exactly two ordinary simples,
the nonempty top and socle supports must therefore be distinct
singletons. Relabel them S_1 and S_2 as in the statement.
Both composition multiplicities d_1,d_2 are positive.

For theta in (1), theta(B)=0, while

    theta(S_1)=d_2>0,       theta(S_2)=-d_1<0.

If B were not theta-stable, apply (2). The module C cannot be
ordinary simple: every simple submodule of B is S_2 and has
negative slope, whereas mu(C)>=0. Similarly Q cannot be ordinary
simple: every simple quotient of B is S_1 and has positive slope,
whereas mu(Q)<=0. Thus (2) gives a two-element semibrick of
nonsimple bricks, contradicting U(A). This proves (1).

Any singleton {B} with B nonsimple is maximal under U(A), since
adjoining a second brick would produce a two-element semibrick
different from {S_1,S_2}. The maximal-semibrick stability criterion
now applies and makes Filt(B), T_A(B) and F_A(B) functorially finite.

Finally, the only possible semibricks under U(A) are the empty
one, singletons, and {S_1,S_2}. A larger one would contain a
forbidden two-element subset. By the semibrick--wide correspondence,
every wide category is therefore zero, mod A, Filt(S_i), or Filt(B)
for a nonsimple brick B. The first two are functorially finite.
Filt(S_i) is a Serre subcategory equivalent to modules over the
finite quotient retaining only vertex i, and has finite ambient
left and right adjoints. The nonsimple case was just proved.
Hence P(A) holds.

The one-simple assertion follows from the same top-to-socle
endomorphism argument: every nonsimple module has a nonzero
noninvertible endomorphism. The only semibricks are then the
empty one and the singleton ordinary simple.

## Remaining scope and canonical implications

The proof establishes the generator/approximation part of the
finite-size campaign in rank at most two, without ordinary rigidity.
Any counterexample to U(A) => P(A) has at least three ordinary
simple classes. A counterexample to U(A) => brick-finiteness could
still have rank two, because P(A) has not been shown to imply
brick-finiteness there. Excluding finite numerical stability
certificates remains open in higher rank.

Record this as a consequence of the maximal-semibrick stability
criterion, with this constructing-agent proof as separate evidence.
No QPA computation was run and no data file was produced.

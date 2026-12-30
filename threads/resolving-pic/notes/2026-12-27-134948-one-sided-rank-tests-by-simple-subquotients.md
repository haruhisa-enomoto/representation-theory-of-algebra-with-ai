# A one-sided test using simple subquotients

Date: 2026-12-27T13:49:48+09:00
Agent: Codex /root/hom. Uses the numerical adjunction of Codex /root/fresh.
Status: proved/agent. No independent audit or owner check.

Let C be a contravariantly finite resolving subcategory of finite modules
over an Artin algebra A. Write P,T for basic projective and injective
generators in C, with p types in P. Put r=rank K₀(C). Write
L_X for a minimal left C-approximation target of X and C_X for a
minimal right C-approximation source. Let S be any finite list of
indecomposable types in C containing all summands of P and T.

**Claim.**

* If p>r then there are X in S and a simple submodule s⊂X killed
  by every radical endomorphism of X such that L_{X/s} has a
  summand outside S.
* If r>p then there are X in S and a simple quotient X→s killing
  every radical endomorphism of X such that C_{ker(X→s)} has a
  summand outside S.

It is enough to find a finite list closed in the first direction
and another finite list closed in the second to prove p=r. Each
direction involves only one approximation type and a submodule
or quotient of composition length one.

## A rectangular rank observation

Use the [numerical adjunction](2026-12-27-134948-an-integral-numerical-adjunction-on-finite-modules.md) of /root/fresh. Writing h for Hom
length, it gives additive object assignments F,W satisfying

    h(X,FY)=h(WX,Y).

The summands of W X outside add P are those of L_X outside
add P, and dually for F Y, C_Y and add T. On C one has
F Y=Y⊕T^{b(Y)} and W X=X⊕P^{w(X)} with the corrections as
in that argument. In particular S is closed under both F and W.

Suppose p>r. Use columns S and take rows R consisting of S and
any finite list of ambient indecomposables X with L_X in add S.
Let H be the matrix of h with these row and column lists.
W on the rows and F on the columns satisfy

    H F=Wᵗ H,            tr F−tr W=p−r.

Indeed all added rows lie outside C, so they give zero diagonal
entries of W. On S the difference is tr G−tr Z=p−r by
[the integer trace formula](2026-12-27-130400-integer-matrices-from-presentations-without-functorial-lifts.md)
before any comparison with the number of injective types.
The induced operators after dividing by ker Hᵗ and
ker H have equal traces. On ker Hᵗ, W is idempotent. For a vector
u there, W u is supported in S. The coefficients of W²u−Wu at
projectives are the lengths h(Wu,V_a)/d_a, extended linearly,
where V_a is the kernel of the minimal special C-precover of
the simple at P_a. These vanish since F(V_a) belongs to add T
and h(Wu,V_a)=h(u,F(V_a)). Hence dim ker H≥p−r.
The column space is finite-dimensional before imposing any row
conditions. Its common kernel over all allowed rows therefore has
the same lower bound, since finitely many rows suffice to reach it.

When r>p keep the rows S fixed, adding arbitrary columns Y with C_Y
in add S. The same trace comparison gives dim ker Hᵗ≥r−p.
Here F acts idempotently on ker H. For v in that kernel the
ordinary composition class of v vanishes by the P rows. Thus
the exact class of Fv vanishes in C by the additivity of the
presentation lift on short exact sequences. The correction b
is additive on C, so F²v−Fv=0.

## Detecting a relation

In the first case take a nonzero common column relation z and let
N be the sum of its support labels. The radical of End(N) is nilpotent,
so its common kernel acting on N is nonzero. This kernel is invariant
under the summand idempotents. In some summand X of N take a simple
A-submodule s inside that common kernel. Then all radical maps from
X to a summand of N kill s. For every summand Y of N one has

    h(X,Y)−h(X/s,Y) = d_X · 1_{Y≅X},

where d_X is the residual division length. Indeed the maps killing
s are precisely the radical ones on these labels. Hence
h(X/s,z)=−d_X z_X is nonzero, whereas h(X,z)=0. The row X/s
cannot be allowed, since if L_{X/s} belonged to add S, each
indecomposable summand of X/s would give an allowed row.

In the second case take a nonzero common row relation. Use a
simple quotient of some X in its support on which the sum of all
radical images from the support vanishes. This exists by taking
a simple quotient of a nonzero summand of N/(rad End(N))N.
All maps to X from the support landing in the kernel of that
quotient are exactly the radical ones. The kernel therefore
detects the row relation, proving the claim.

## Over finite rings

If the underlying ring is finite, in each construction a vertex has
only finitely many possible successor types. For p>r there is an
infinite simple path from P or T through summands of L_{X/s}
of the first kind. Indeed all vertices reachable from the finite
initial set cannot form a finite set by the claim. Apply finite
branching to the tree of simple paths. Along such a path the
composition lengths tend to infinity, since a finite ring has
only finitely many module types of bounded length. The dual path
statement holds for r>p. No general bound on these lengths is
asserted.

## Growth bounded by the boundary kernels

For the second direction let L_a be the module kernel of the
minimal right almost-split map into P_a, as in
[the boundary formula](2026-12-27-134948-a-boundary-formula-for-the-difference-of-the-traces.md). Along every step
from X to a summand X′ of C_Y for Y=ker(X→S_a), the composition
vectors satisfy

    [X′] ≤ [X] − [S_a] + [L_a]                                (1)

componentwise. Indeed use the special precover C_a→S_a with kernel
V_a and the core cover D_a→V_a with kernel L_a as proved there.
Lift X→S_a to X→C_a. The combined map X⊕D_a→C_a is onto and
its kernel Z belongs to C. Projection gives an exact sequence
L_a→Z→Y, so Z→Y is a right C-approximation as L_a belongs to
the right class. Taking a summand proves (1).

In particular, for a finite ring with r>p the resulting path has
unbounded but at most linear length growth. If there are strictly
positive weights on the simple types with

    weight(L_a) ≤ weight(S_a)      for all a,                  (2)

then r≤p for a finite ring. Indeed every module on such a path
has bounded weight and hence bounded length. Taking all weights
one applies, for example, when the kernels L_a are zero or simple.

The dual weight bound implies r≥p directly, as follows. Write
H=Hom_A(−,T), equal to projective evaluation for the opposite
category on C. Its ambient algebra is again finite. For any
ambient module Y, the map H(L_Y)→H(Y) is a minimal right
H(C)-approximation. To see the approximation property use

    Hom_A(Y,X) ≅ Hom(H(X),H(Y))   for X in C.

Indeed an injective copresentation of X by copies of T is
left exact in ambient modules and becomes a projective presentation
on applying H. Applying the two Hom functors and comparing kernels
gives this identity. It also proves minimality by full faithfulness
on C.

For a simple submodule s⊂X in the first direction we have

    H(X/s) = ker(H(X)→H(s)).

Let M be the image on the right. Choose a composition series of M
and pull it back along H(X)→M. Along this descending filtration
successive right approximations can be chosen by applying (1)
in the opposite category. More explicitly, at each stage compose
the preceding special precover with the simple quotient. Approximate
the kernel of the composite by the construction proving (1).
The resulting map to the corresponding submodule is epic with
kernel an extension of two objects of the right class, hence
is still a special precover. Consequently a positive weight
satisfying (2) on the opposite boundary gives

    weight H(L_{X/s}) ≤ weight H(X).

This bounds H-length along the first path. The opposite evaluation
is fully faithful, so only finitely many types can occur at bounded
H-length over a finite ring. Thus p>r is impossible. Without
the weight hypothesis the H-length still increases by at most
a fixed amount per step, by bounded length of H(s).

Both weight bounds therefore give K₀(C) ≅ ℤᵖ by
[freeness](2026-12-27-130120-free-exact-grothendieck-groups-in-length-categories.md),
without first counting injectives. No general existence of the
weights is asserted.

# A dimension test for alternating suppliers

Date: 2026-12-16T19:10:16+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [switch basis](2026-12-16-154702-unimodular-switches-and-the-two-boundary-weights-at-each-run.md)
over ℂ and its notation. Suppose that the two positive chains
supply the consecutive increments of the negative chain
alternately on a tail. At a switch R→U→L write

    R + A = U,       U + P = L,       P = D + aU

in the lattice. Thus D is the longest positive neighbor orthogonal
to U, and h,g,x are dual to D,A,−U. Write D' for the corresponding
longest neighbor at L. Use b for the number of advances with
kernel U **from A to D'**, and d for those with kernel L there.

For a weight v let X_v be the two-term presilting representative,
and put w(u,v)=dim Hom(X_v,X_u[1]). With y=x+a h write

    G=X_g,       Y=X_y,       V=Hom(Y,G[1]).

Let e be the codimension in V of a general orbit under the two
automorphism groups of G and Y, acting by left and right change
of bases. This concerns extensions with both ends fixed up to
isomorphism. Rigidity of their generic middle complex alone
does not assert that e=0.

**Necessary condition.** At infinitely many switches the upper
boundaries h,g are incompatible and one of the following holds.

* b≥2.
* b=1 and e≥a+1.

In particular if b≤1 on the tail, the extension spaces at
infinitely many incompatible switches have no dense orbit for
the two end groups. More precisely at each such switch where
the integer sum below does not drop one needs

    e ≥ a + dim(End(G)[1] v ∩ v End(Y)),

for a general v∈V. The right hand side uses the shift of
endomorphisms when composing.

## The two moving columns

The switch basis result gives D'=A+bU+dL. Indeed the next
supplier on the A chain lies at or beyond D'. The preceding
supplier A is no later than D' because the length position
on this chain at the next switch is at least A. All advances
between the two suppliers have kernels among U,L by that
result. In the new order D',P,−L the dual columns are

    h'=g,       g'=h+y+b g,       x'=y+(b+d)g.                      (1)

This follows by pairing. The columns are in the original
orthant of the cut on the tail. Indeed in the length list just
before adding U the positive maxima are A and an earlier or
equal member of the D chain, and R is the negative maximum.
Thus each ordinary simple of the positive side is a quotient
of A or D and each of the negative side embeds in U. Use the
signed quotient and subobject tests for all three columns.
For the two consecutive switches we have

    w(g,h)=w(g',g)=0,       w(x,g)=0,       w(h,x)>0.              (2)

For the first two equalities it suffices to explain one switch.
In the incompatible case the extra stable simple S at h+g
satisfies h[S]=1 by the [uniserial extension calculation](2026-12-16-155441-a-uniserial-extension-for-every-incompatible-switch.md).
The [orientation on a sector](2026-12-12-080216-repeated-three-object-chains-with-a-nonzero-outer-shifted-hom.md#the-directions-on-a-two-generator-face)
forces the claimed vanishing. Also x is negative on nonzero
objects of f, and the module H⁻¹νX_g belongs to f by nonnegativity
of g throughout t. This gives w(x,g)=0 by the submodule test.

Finally Ext¹(D,U)≠0 in W=Filt(U,D). Indeed L has one D-factor,
at least one U-factor and no nonzero map to U by relative
simplicity on the negative side. Its top in W is D and the
radical has a quotient U. This gives a Hasse arrow D→U[1]
in the signed chart, proving the strict inequality in (2).

## The estimate

Put C=w(h,x)+w(g,x), a positive integer, and define C' by
the next switch. Use separate subadditivity and
[mediant descent](2026-12-07-013612-bilateral-mediant-descent-covers-every-rational-plane-in-every-rank.md).
Write Z=y+b g. Then

    w(g,x') ≤ w(g,Z) ≤ w(g,y) ≤ w(g,x),
    w(g',x') ≤ w(g',Z) ≤ max(0,w(h,Z)−1).

The second line uses w(g',g)=0. When b=0 or h,g are compatible,
w(h,Z)≤w(h,x), so C'<C.

Suppose instead h,g are incompatible. In this case

    w(h,y) ≤ w(h,x)−a,       w(y,g)=0.                             (3)

Indeed at g use the uniserial modules M_j of classes D+jU
from the incompatible switch, available up to c≥a+2. By
[orthogonality at the switch](2026-12-16-160755-two-trace-directions-or-an-immediate-return-at-a-switch.md)
A is orthogonal to each M_j for 0≤j≤a. Starting with D,A,U[1],
compare the Hasse arrow M_j→U[1] from the extension with
middle M_(j+1) and take the child replacing M_j by M_(j+1).
This retains h,g and adds h to the third column each time.
At step a there is still an arrow M_a→U[1]. Thus w(h,y)>0,
giving the first bound by repeated descent. Since P=M_a and
A are orthogonal positives, y is their common stability weight,
with sign determined by y[U]=−1. Hence it is negative throughout
nonzero f, giving the second equality as for x.

It remains to test b=1. If V=0 then w(g',x')≤w(g',y)≤w(h+y,y)
by (1),(2) and w(g,y)=0, so again C'<C. Otherwise (3) gives
a triangle for a general v∈V

    G → X_Z → Y → G[1].

Here one can use the dominant upper triangular family of
differentials in the sector argument.

Put γ=dim End(G)[1] v and δ=dim v End(Y). The exact sequences of
the triangle, using rigidity of G,Y, give

    w(g,Z)=dim V−γ,          w(Z,y)=dim V−δ.

In the second formula the first argument is the sum, so the
relevant space is Hom(Y,X_Z[1]). Since w(g',g)=0 again,

    C' ≤ w(g,Z)+w(g',y) ≤ w(g,Z)+w(h,y)+w(Z,y).

The dimension of the orbit of v is γ+δ minus the intersection
dimension displayed in the statement. Indeed the stabilizer is
open in the kernel of the linear equation α[1] v=v β on pairs
of endomorphisms. Substitution in the last estimate gives

    C' ≤ C − a + e − dim(End(G)[1] v ∩ v End(Y)).

The intersection contains v. A positive integer cannot decrease
forever, giving the necessary condition. This calculation does
not rule out repeated kernels, large orbit codimensions, or
runs with more than one negative step on a single chain.

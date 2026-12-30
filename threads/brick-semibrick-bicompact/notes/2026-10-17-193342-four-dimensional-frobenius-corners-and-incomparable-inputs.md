# Four-dimensional Frobenius corners and incomparable inputs

Date: 2026-10-17T19:33:42+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

## Result

Let k be algebraically closed of arbitrary characteristic. A triangular
algebra with commutative local corners and arbitrary finite-dimensional
input is brick-finite if it is E-finite and one corner is Frobenius of
dimension four.

Together with the [cubic-corner theorem](2026-10-17-191014-conductor-bounds-and-the-cubic-corner.md)
and the [one-square-zero-corner theorem](2026-10-17-184557-one-square-zero-corner-and-localized-cone-covers.md),
this closes every corner of dimension at most four except

    R_*=k[x,z]/(x^3,xz,z^2).

The exception means an unresolved class, not an asserted counterexample.
The same class conclusions hold under finite-size semibrick uniqueness.
The unrestricted target remains open.

The proof uses the two necessary dimension rows from the cubic-corner
note, but replaces coefficient searches with an invariant-submodule
obstruction. No new computation is used.

## 1. The remaining Frobenius input has one simple excess summand

Choose a least-dimensional counterexample to the stated theorem, adjoining
the already settled corner-dimension-at-most-three class when taking
quotients. Thus every proper quotient is brick-finite. Apply the standing
stable-spectrum, cyclic-sum and faithful-branch reductions:

    C=R+B,       R intersection B=k,
    H=(B,C/R) faithful.

If the four-dimensional corner were the source B, its faithful old
restriction would have dimension three. The commutative matrix bound in
note 191014 would force dim R<=3, already settled. Thus the old R is
four-dimensional and Frobenius.

Section 5 of that note gives exactly

    dim B=6,       dim C=9,
    (C/R)_R=R direct-sum k,       C_R=R^2 direct-sum k,
    C/(rad R)C=k[y]/y^3.                                  (1)

The cases with cyclic faithful old restriction have already been excluded
by the actual rank-two relative Frobenius reflection. Choose y in rad B
lifting the generator in (1). Then C=R[y].

Let pi:C->rad B be projection with kernel R. On W=rad B, the source B
acts by multiplication and R acts by r:v->pi(rv). Their combined image E
is local, and W is a uniserial E-module of dimension five, by Claim 147.
This is a statement about the actual input and its ordinary module actions.

## 2. A uniform algebra description

Write J_R=rad R and choose a nonzero generator sigma of soc R. Faithfulness
implies sigma*y is nonzero and not in R. Indeed, if it belonged to R,
it would be a scalar multiple of sigma; nilpotence of y would make that
scalar zero, and then sigma would annihilate C/R.

The map R->C/R sending r to the class of ry is injective: a nonzero
annihilator ideal would contain the simple socle and contradict the preceding
paragraph. Thus R+Ry is a direct sum of two regular R-modules. By (1) and
injectivity of R it has a simple R-module complement. Choose its generator
in the form

    z=y^2-a-b*y,       J_R z=0.                           (2)

The ideal sigma C has basis sigma,sigma*y. Multiplication by y is nilpotent
and cyclic on this two-dimensional space, so

    sigma*y^2=0.                                         (3)

Applying sigma to (2) shows that a,b belong to J_R. The R-socle of C has
basis sigma,sigma*y,z. Multiplication by y induces a nilpotent operator on
its one-dimensional quotient by sigma C, hence

    yz=alpha*sigma+beta*sigma*y,       z^2=alpha*sigma*y.  (4)

The second identity follows by multiplying (2) by z. In particular
sigma*y belongs to soc C.

A useful consequence of locality of E is

    sigma*y belongs to B.                                (5)

To prove it, write sigma*y=r+u with r in R and u=pi(sigma*y) in rad B.
Here u!=0. If r!=0, the Frobenius property supplies r' in R with r'r=sigma.
Using (3), multiplication Y by y and the projected R-action A_{r'} satisfy

    A_{r'} Y(u)=-pi(r'r*y)=-u.

But Y belongs to rad E, so A_{r'}Y belongs to the nilpotent radical of E.
It cannot act by -1 on a nonzero vector, in any characteristic. Therefore
r=0, proving (5).

These facts do not assert that C_R is projective: its simple summand in
(1) is retained throughout.

## 3. The old corner C4

First suppose R=k[t]/t^4 and sigma=t^3. Expanding (2)--(4) gives

    y^3=ba+alpha*sigma+(a+b^2+beta*sigma)y,
    y^4=a^2+ab^2+(2ab+b^3+alpha*sigma)y,
    y^5=2a^2b+(a^2+3ab^2)y,
    y^6=a^3+3a^2b*y.                                    (6)

These identities use J_R^4=0, not division by 2 or 3. Since a^2b is a
multiple of sigma, (5), y^6 in B and R intersection B=k imply a^3=0.
Therefore a belongs to t^2R.

Eliminating z gives a presentation by

    t^4=0,
    t(y^2-a-by)=0,
    y(y^2-a-by)=alpha*t^3+beta*t^3y.                     (7)

The nine words 1,t,t^2,t^3,y,ty,t^2y,t^3y,y^2 span this presentation:
reduce every ty^2 and every y^3. Their images form the basis in (1), so
(7) is the actual algebra C. All its defining relations have order at
least three in (t,y). For J=rad C this gives

    dim J/J^2=2,       dim J^2/J^3=3,       dim J^3=3.

The proper subalgebra B contains y and has image exactly k*y in J/J^2;
a two-dimensional image would generate C. Projection pi consequently
preserves J^2. Every radical operator on W sends W into J^2, and every
product of two such operators sends W into pi(J^3). However

    dim pi(J^3)<=dim J^3-dim(k*t^3)=2.

A uniserial E-module of dimension five has second radical of dimension
three. This contradicts rad(E)^2 W being contained in pi(J^3), excluding
R=C4.

## 4. The old Frobenius corner with Hilbert function (1,2,1)

The other possibility has

    dim J_R=3,       J_R^2=k*sigma,       J_R^3=0.

This includes every characteristic-two form; no classification of
symmetric forms or normalization requiring division by 2 is used.

For r in J_R, write

    k_r=pi(ry)=ry-f_r,       f_r in J_R,
    K={k_r:r in J_R}.

The map r->k_r is injective, so dim K=3, and

    W=k*y direct-sum k*y^2 direct-sum K.                 (8)

Here sigma*y belongs to K, by (5). Relations (2)--(4) imply

    r y^2 in k*sigma+k*sigma*y,
    r y^3 in k*sigma*y,
    y^4=a^2+(2ab+alpha*sigma)y.

Since y^4 and sigma*y belong to B, a^2=0 and y^4 is a multiple of sigma*y.

We exhibit two incomparable E-submodules. First, K is invariant. Its
R-radical image lies in k*sigma*y. Also

    y k_r=pi(r y^2-f_r y) belongs to K.

For products k_r k_s, expand using J_R^2=k*sigma and (3). The result lies
in k*sigma+k*sigma*y. It belongs to B, so its sigma component vanishes.
Thus K^2 is contained in k*sigma*y. Since B is spanned by 1,y,y^2,K,
these statements prove B-invariance and hence E-invariance of K.

Second, put

    L=span(y^2,y^3,sigma*y).

Its projected R-radical image lies in k*sigma*y. Multiplication by y
preserves L, since y^4 belongs to k*sigma*y and y*sigma*y=0. Finally

    k_r y^2=r y^3-f_r y^2

lies in k*sigma+k*sigma*y and belongs to B; hence it lies in k*sigma*y.
Multiplication by y then shows k_r y^3=0, and sigma*y is a C-socle element.
It follows that K L is contained in k*sigma*y. Thus L is also an E-submodule.

But y^2 is not in K, whereas y^3 is in K by the first formula of (6).
Consequently L is not contained in K, and

    dim(L intersection K)<=2<dim K.

So K is not contained in L either. This contradicts uniseriality of W.
It excludes the remaining four-dimensional Frobenius corners and proves
the theorem.

## Canonical implications and the remaining boundary

The class criterion now covers a square-zero radical in either commutative
corner, a corner of dimension at most three, or a Frobenius corner of
dimension four. Input dimensions remain unrestricted, and all characteristics
are included. These are proved/agent class results, not resolutions of any
unrestricted named conjecture.

In the dimension-four test, the faithful old corner can now only be
`R_*=k[x,z]/(x^3,xz,z^2)`. Indeed the remaining Hilbert function (1,2,1)
has a rank-one multiplication form, giving exactly this non-Frobenius
algebra. The source B can have dimension five or six, and C dimension
eight or nine. Its old restriction has two top generators and is faithful,
but no regular summand or splitting is asserted for this non-Frobenius R_*.
The conductor bound and actual interval obstructions remain available.

The proof retains the constructing-agent provenance of the reductions and
embedding in its dependencies. It uses no new computation, data output,
independent proof audit or owner-check.

# Conductor bounds and the cubic corner

Date: 2026-10-17T19:10:14+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

## Results

For triangular algebras with finite-dimensional commutative local corners,
arbitrary finite-dimensional input, and an algebraically closed field of
arbitrary characteristic, E-finiteness implies brick-finiteness whenever
one corner has dimension at most three.

The only new corner is k[t]/t^3. Corners of dimension at most three other
than this one have square-zero radical and are covered by the
[one-square-zero-corner theorem](2026-10-17-184557-one-square-zero-corner-and-localized-cone-covers.md).
As in that theorem, the rank-two finite-size uniqueness implication follows.
No unrestricted target is settled.

There is also a general conductor bound in the nontrivial commutative
cyclic sum normalization. It reduces a hypothetical minimal counterexample with a
four-dimensional corner to two necessary dimension rows, 17 and 19. Those
new rows are not the previously closed square-zero-old families.

## 1. Conductors have length at most three

Use a commutative local sum model with both corner dimensions greater
than one:

    C=R+B,       R intersection B=k.

Thus both corners are proper subalgebras of C.

The conductor of B in C is

    L_B={b in B : bC is contained in B}=ann_B(C/B).

It is a C-ideal contained in rad B. On this ideal the combined
arrow-inversion action is actual multiplication by C: projection along R
is unnecessary because C L_B is already contained in B. Its action is
therefore commutative.

Under E-finiteness, Claim 147 makes rad B uniserial under the combined
local action and excludes every commutative length-four input interval.
The invariant submodule L_B must consequently have dimension at most three.
The same argument after ordinary opposition gives dim L_R<=3 for the
conductor of R. This argument uses the actual embedded input interval;
it does not assume that every subcategory of modules inherits E-finiteness.

The faithful action of B/L_B on C/B gives useful small bounds. If dim R=3,
then dim(C/B)=2. A local algebra acting faithfully on a two-dimensional
module over the algebraically closed field has dimension at most two:
in a composition-series basis its radical consists of scalar multiples
of the sole strict upper matrix unit. Thus

    dim R=3  =>  dim B<=dim L_B+2<=5.                     (1)

Similarly a commutative local algebra acting faithfully on a three-dimensional
module has dimension at most three. Indeed its radical matrices have the
form a E12+b E23+c E13. Commutativity says a b'-a' b=0 for every pair.
The projection to the (a,b)-plane has dimension at most one, and its kernel
has dimension at most one. This proof also works in characteristic two.
Hence

    dim R=4  =>  dim B<=dim L_B+3<=6.                     (2)

The field and commutativity hypotheses are retained throughout.

## 2. Orient a hypothetical cubic-corner counterexample

Suppose the dimension-at-most-three theorem fails and choose a
least-dimensional counterexample within this quotient-closed class.
The stable-spectrum bridge and commutative normalization give the sum
model above and an orientation with

    H=(B,C/R) faithful,

infinitely many stable lower-branch bricks, and a finite upper branch.
This is the same minimal-counterexample setup as
[note 151332, Section 2](2026-10-17-151332-stable-dimension-rays-and-e-finite-corner-classes.md#2-minimal-e-finite-counterexamples-and-the-faithful-branch).

The small corner must be C3=k[t]/t^3, by the preceding square-zero theorem.
If it were the faithful source B, its old restriction C/R would have
dimension two. Faithfulness would make R a local algebra acting faithfully
in dimension two, so R itself would have square-zero radical. That is
already excluded. Therefore the faithful old corner is

    R=k[t]/t^3.

By (1), dim B<=5.

The quotient step of
[note 153030, Section 2](2026-10-17-153030-small-corners-and-four-square-zero-old-models.md#2-set-up-a-square-zero-old-corner)
does not use the square-zero assumption: the canonical local one-point
quotient with regular commutative input C/(rad R)C forces

    C/tC=k[y]/y^d,       d<=3.

Here y may be chosen in rad B. Nakayama's lemma over R gives C=R[y], and

    dim top_R(C/R)=d-1.                                   (3)

If d=1, C=R, contradicting faithfulness of C/R.

If d=2, C/R is cyclic and faithful over the commutative R, hence is R
itself. The exact sequence R->C->C/R splits and C_R=R^2. This is the
actual rank-two relative Frobenius case, not an inference from faithfulness
alone. A basis 1,z lifting the closed fibre C2 has z^2=a+bz; the functional
sending 1 to zero and z to one has pairing matrix [[0,1],[1,b]], of
determinant -1. It gives C=Hom_R(C,R) as the required bimodule.

The stable self-reflection used in note 151332, Section 3, applies using
this free module and perfect pairing. Its calculation after those inputs
does not require B to be truncated-polynomial. It sends dimensions
(u,v) to (2v-u,v), taking infinitely many stable lower-branch bricks into
the finite upper branch, apart from a corner-simple boundary. This is
impossible, just as in the d=2 step of note 153030, Section 3.

Thus d=3. A faithful R-module with two top generators has a C3 summand
and at least one further nonzero Jordan block. From dim B<=5 and
C/R=rad B we get exactly

    dim B=5,       (C/R)_R=C3 direct-sum C1,
    C_R=R^2 direct-sum C1,       dim C=7.                 (4)

For the splitting in (4), R is self-injective, as a truncated-polynomial
Frobenius algebra.

## 3. Nilpotent-adic filtration of the seven-dimensional input

Let J=rad C. Since C=R[y], J is generated by t,y. Their images in J/J^2
are independent: any linear dependence would make C generated by y as
a k-algebra, whereas y belongs to the proper subalgebra B. In particular

    dim J/J^2=2,       dim J^2=4.

The image of rad B in J/J^2 is exactly k*y. It cannot have dimension two,
since a subalgebra surjecting onto the radical modulo its square generates
C. Thus K=B intersection J^2 has dimension three and codimension one in J^2.
Multiplication by y preserves K. The induced nilpotent operator on the
one-dimensional quotient J^2/K is zero, so y J^2 is contained in K.

Since t^3=0 and J=(t,y), every degree-three monomial is divisible by y.
Consequently

    J^3=y J^2 is contained in B.                          (5)

In particular t^2 is not in J^3, because R intersection B=k.

We next show that J^3 has dimension only one. Faithfulness of C/R implies
that t^2 y is nonzero and not in R. Otherwise t^2 y would equal a*t^2;
nilpotence of y forces a=0, and then t^2 would annihilate C/R, since C=R[y].
It follows that R+Ry is the direct sum of two free R-submodules.
By (4) its quotient in C has dimension one. Hence ty^2 belongs to R+Ry.

The C-ideal t^2C has basis t^2,t^2y, by (4). Multiplication by y on it
is nilpotent and cyclic of length two, so t^2 y^2=0. Write ty^2 in R+Ry.
Its annihilation by t^2, followed by multiplication by t, shows that

    ty^2=alpha*t^2+eta*t^2y.

Both ty^2 and t^2y belong to J^3 and therefore to B by (5). The intersection
condition forces alpha=0:

    ty^2=eta*t^2y.                                        (6)

Because C/tC=C3 and C=R+Ry+k*y^2 as a vector space, one can write

    y^3=a*t+b*t^2+c*ty+e*t^2y.

Reduction modulo J^2 gives a=0. Multiplication by t and (6) give
c*t^2y=t y^3=eta*t^2y^2=0, hence c=0. Finally y^3,t^2y belong to B,
so b=0. Thus

    y^3=e*t^2y.                                          (7)

Equations (6)--(7), t^3=0 and t^2y^2=0 show that

    J^3=k*t^2y,       dim J^3=1.                          (8)

No division by a characteristic-dependent integer has been used.

## 4. Contradiction with the combined uniserial action

Identify W=C/R with rad B by projection pi along R. Let E be the combined
local action algebra on W. Its radical is generated by multiplication
operators from rad B and the projected rad R-operators.

Projection pi preserves J^2: the t component of an element of J^2 cannot
cancel against the image k*y of rad B in J/J^2, so its R component is a
multiple of t^2. Thus every radical operator sends W into K=B intersection J^2.
Every such operator sends K into J^3, where projection is the identity
by (5). Therefore

    rad(E)W is contained in K,
    rad(E)^2 W is contained in J^3.

But W is uniserial of dimension four. Its first radical has dimension
three and its second has dimension two. Since dim K=3, the first
inclusion is an equality; the second is impossible by (8).

This contradiction proves the cubic-corner theorem and hence the
stated dimension-at-most-three result.

## 5. The next small-corner boundary

The conductor argument supplies a concrete next reduction, not a finiteness
claim. Consider a minimal counterexample with a corner of dimension four.
The square-zero and dimension-at-most-three classes are now excluded.
If that corner were the faithful source B, the old corner would act
faithfully on the three-dimensional C/R. The elementary commutative
matrix bound above would force dim R<=3, again excluded.

Thus the four-dimensional corner is old R. Bound (2) gives dim B<=6,
while faithful action of R on C/R excludes dim B<=4 by the same matrix
bound. Only the following necessary rows remain:

| dim R | dim B | dim C | dim Lambda |
|---:|---:|---:|---:|
| 4 | 5 | 8 | 17 |
| 4 | 6 | 9 | 19 |

Here rad R has nonzero square. Besides C4, its only possible Hilbert
function is (1,2,1). The same quotient and rank-two reflection steps force
C/(rad R)C=C3 and dim top_R(C/R)=2.

If R is Frobenius, only the dimension-19 row remains and
`(C/R)_R=R direct-sum k`, `C_R=R^2 direct-sum k`.
Indeed a faithful module over a commutative local Frobenius algebra contains
a copy of R: choose a vector not annihilated by the simple socle; its
annihilator is zero because every nonzero ideal contains that socle.
The copy splits by injectivity of R. The dimension and top bounds then
give the asserted remaining simple summand. This does not make C_R
projective. It includes the old corner C4 and the (1,2,1) corners with
one-dimensional socle.

The non-Frobenius (1,2,1) corner, with two-dimensional socle, can still
occupy either row. These are new coefficient-model boundaries, not the
already closed square-zero-old rows of the same total dimensions.
No representative, E-finite family or counterexample is asserted.

## Evidence and canonical consequences

This note uses no new computation or data output. It retains the
proved/agent provenance of the stable-spectrum bridge, sum normalization,
faithful-branch decomposition, projective-source self-reflection and
monic local-framing obstruction. No independent audit is claimed.

The finite-size implication is now established for commutative local
corners when either one radical has square zero or one corner has dimension
at most three. The general commutative-corner case, noncommutative corners,
nontriangular algebras and the unrestricted campaign target remain open.

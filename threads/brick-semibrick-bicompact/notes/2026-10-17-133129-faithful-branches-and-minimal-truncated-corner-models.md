# Faithful branches and minimal truncated-corner models

Date: 2026-10-17T13:31:29+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

This uses the exceptional-branch description of Claim 144 to restrict a
quotient-minimal counterexample to finite-size uniqueness with two
truncated-polynomial corners. It does not assert that the remaining models
are counterexamples, or settle nontriangular/general-corner cases.

## 1. Setup and the surviving configurations

Suppose Lambda is a quotient-minimal U-counterexample in this triangular
class: it satisfies U, is brick-infinite, and all proper quotients are
brick-finite. Its corners are truncated polynomial algebras. This is the
minimality one may impose when investigating the finite-size implication
inside this quotient-closed class; one-vertex quotients are local and
already brick-finite.

Claim 143 applies. Central reduction cannot be nontrivial, because it
preserves all bricks. Thus write

    Lambda=[[B,0],[C,R]],
    R=k[t]/t^r,       B=k[y]/y^b,
    C=R+B,       R intersection B=k,       dim C=r+b-1.

After possibly passing to the reordered opposite algebra, the only
remaining input types as an R-module are:

    (I)  r=3, b=7,       C_R=R^3;

    (II) r in {3,4,5}, b=2r,
         C_R=R^2 direct-sum R/(t^(r-1)).

Here C_R denotes the R-module underlying C; commutativity removes the
left/right distinction for this notation. The field has arbitrary
characteristic. The possible algebra dimensions are therefore 17,19,23,29.
The reduction is necessary only.

## 2. At most one exceptional branch can be faithful

Put H=(B,C/R) and H^+=(D(C/B),DR) as in Claim 144. Under U every mixed
brick except the dimension-(1,1) object lies in Fac H or Sub H^+.
If H has a nonzero annihilator, all modules in Fac H factor through the
proper quotient by that annihilator, and only finitely many of them are
bricks. The same argument applies to Sub H^+.

Thus at least one of H,H^+ must be faithful in a minimal counterexample.
They cannot both be faithful. Faithfulness of H would require a faithful
R-module C/R of dimension b-1, hence b-1>=r. Faithfulness of H^+ would
require a faithful B-module D(C/B) of dimension r-1, hence r-1>=b. These
inequalities are incompatible. The dimension bound uses the fact that a
faithful module over k[t]/t^r has a length-r Jordan block.

Choose the opposite orientation if necessary so H is faithful. Then

    b>=r+1,

and H^+ is not faithful; its entire brick-containing branch is finite.
All but finitely many bricks of a hypothetical counterexample must belong
to Fac H and have source dimension strictly larger than old dimension.

Algebraically the annihilator of H is controlled by the conductor

    I_R={c in C : c C subset R} subset R.

Its old-corner and off-diagonal blocks are both I_R, with zero source block.
Indeed an old scalar annihilates C/R precisely when it multiplies C into R,
and an off-diagonal c annihilates H precisely when cB subset R; the latter
condition already forces c in R and hence cC subset R. There is a dual
conductor I_B for H^+. Thus the chosen orientation has I_R=0 and I_B!=0.

### 2a. The conductor alternative holds for arbitrary commutative corners

The conclusion that both conductors cannot vanish does not require
truncated corners. For any commutative local sum C=R+B with intersection k,
suppose both conductors vanish. Then the C-socle meets each corner in zero:
a nonzero pure-corner socle element would span a C-ideal inside that corner.
Choose a nonzero socle element s_0=r_0+b_0 in the direct sum
rad R direct-sum rad B. Both components are nonzero.

The nonzero ideal r_0 C has a nonzero socle element s_1=r_1+b_1. For any
c in C, its rad B component c_B satisfies

    r_0 c_B=-b_0 c_B,

because s_0 is a socle element. The rad B component of r_0 C is therefore
contained in b_0 rad B. Hence b_1 lies in b_0 rad B and is nonzero, since
the socle has no pure-R element. Likewise r_1 is nonzero, since there is no
pure-B socle element. Repeating with r_1 C gives nonzero elements

    b_j in b_0 (rad B)^j

for every j, contradicting nilpotence of rad B. Thus at least one conductor
is nonzero. Combining this with Claim 144's two branches shows that a
quotient-minimal U-counterexample with arbitrary commutative local corners
has exactly one faithful exceptional generator. This does not make that
corner monogenic, its input projective, or its kernel category finite.

## 3. Only two or three Jordan blocks can occur

The inclusion R->C splits as R-modules, since R is self-injective.
Faithfulness of C/R gives another length-r block. Hence C_R contains R^2.

On the other hand, its number of Jordan blocks is dim C/tC. This quotient
is cyclic over B, since C=R+B, so is a truncated-polynomial B-module.
Quotienting the source radical in the reordered opposite algebra gives
precisely the local framing with input C/tC. E-finiteness descends to this
quotient. A commutative uniserial input of length at least four has an
infinite stable family by Claims 137--139. Therefore

    dim C/tC<=3.

The only possibilities are R^2, R^3, or R^2 direct-sum R/(t^s), 1<=s<r.
Together with dim C=r+b-1, these give b=r+1, b=2r+1, or b=r+s+1,
respectively. Claim 35's strict presentation inequality

    (dim C)^2<4rb

gives r<4 in the free-rank-three case and s^2<4r in the nonfree case.
No generic scalar-stabilizer assumption is used.

## 4. Free rank two is excluded by an actual self-reflection

Suppose C_R=R^2, so b=r+1. The quotient C/tC is a two-dimensional local
commutative algebra, hence Frobenius. Lift a Frobenius functional on that
quotient to an R-linear functional tau:C->R using an R-basis. Its pairing
matrix tau(c_i c_j) is invertible modulo rad R and hence over R. Thus

    C -> Hom_R(C,R),       c |-> (x |-> tau(cx))

is an isomorphism of C-modules and, in particular, of the required corner
bimodules. This is a relative Frobenius argument, not an assumption that
an arbitrary faithful input is projective.

Apply the projective-source kernel duality of Claim 138 to the reordered
opposite algebra, whose source is R and whose input is R-free of rank two.
The preceding bimodule isomorphism makes that reflection a self-duality.
Returning to the original corner order transforms dimensions by

    (u,v) |-> (2v-u,v).

It preserves ordinary bricks and their isomorphism classes on the generated
categories, with only the stated corner-simple exceptions. Consequently
an infinite family in the lower branch u>v would give infinitely many
bricks in the upper branch u'<v, apart from at most the single old-simple
exception u'=0. But the upper branch factors through a proper quotient and
is finite by Section 2. This contradiction excludes free rank two.

In particular, no invariance under an arbitrary tilting equivalence has
been invoked: the bimodule is genuinely projective and the projective dual
has explicitly been identified with the original input.

## 5. The local inversion action balances the two remaining blocks

Assume r>1 here; the remaining r=1 case is handled in Section 6.
Both corners are then nontrivial. The tangent classes of t,y in rad C/(rad C)^2
are independent: otherwise one of them would generate C as a local algebra,
contradicting R intersection B=k. Thus the unique sum decomposition gives

    ty=f(t)+g(y),       f in t^2 R, g in y^2 B.

Identify W=C/R with rad B as a vector space. Let T be its R-action and let
Y be multiplication by y on rad B. These are representations of the two
corners and satisfy all cross relations of the finite local arrow-inversion
algebra from note 130455, Section 3. For example, projecting
r_0 b_0 x=a_R x+a_B x to C/R proves the cross relation on x in rad B.
In particular

    TY=f(T)+g(Y),       T(y)=g(y).                         (4)

Since Y is a regular nilpotent on W, it has a unique invariant subspace of
each dimension. A composition series for W over the local inversion algebra
must therefore be its Y-adic flag. T strictly lowers this flag.

If g=0, (4) successively gives T(y^j)=0 for every j, contradicting
faithfulness of W over R. Write d=ord_y g>=2 and let gamma!=0 be its leading
coefficient. If d=2, let a_j be the coefficient of y^(j+1) in T(y^j),
1<=j<=b-2. Then a_1=gamma. If alpha is the coefficient of t^2 in f,
comparison of the next flag layer in (4) gives

    a_(j+1)(1-alpha a_j)=gamma.

Every a_j is therefore nonzero, so T is regular nilpotent on W. Faithfulness
forces b-1=r, making C_R=R^2, already excluded in Section 4.

For d>=3, the same first-layer recurrence has right side zero and starts
with a_1=0, so T raises y-degree by at least two. Inductively, if T raises
degree by m>=2 and m<d-1, the terms f(T) and g(Y) in (4) raise it by at least
m+2; comparison forces the degree-m coefficients of T to vanish. At
m=d-1, comparison instead gives the constant leading coefficient gamma
in every position, starting with T(y)=g(y). Thus T has a nonzero constant
leading shift of length d-1. Consequently

    rank T^j=max(b-1-(d-1)j,0).

These are flag calculations over k; no division by an integer or
characteristic-zero assumption occurs. In particular W has d-1 Jordan
blocks and C_R has d blocks. Section 3 forces d<=3, so only d=3 remains.
The two blocks of W have lengths ceil((b-1)/2), floor((b-1)/2). Faithfulness
makes the larger length r. Thus b-1 is either 2r or 2r-1: C_R is either
R^3 or R^2 direct-sum R/(t^(r-1)).

In the latter case Section 3's inequality becomes (r-1)^2<4r, giving
r<=5. The next section excludes r=2 and the small free cases.

## 6. The small remaining cases

For C_R=R^3, the inequality r<4 leaves r=1,2,3. At r=1 the input is the
regular length-three module over B and the length-three framing theorem
already gives brick-finiteness. At r=2 one has b=5 and dim C=6. The inclusion
B->C splits, so C_B=B direct-sum k. The layer matrix has rows

    (1,1), (1,0), (1,0), (0,1), (0,1).

Indeed its first row is determined by the length-two B-top, its first
column by the length-three R-top, and the full row and column sums fix the
remaining entries. Its tree is affine D_6. Claim 142 therefore gives the
finite-size implication, excluding this case. Only r=3,b=7 survives.
Here C_B is necessarily B direct-sum C_2 or B direct-sum k^2, since B is
self-injective and the complementary dimension is two.

For the nonfree case r=2 forces s=1, b=4, dim C=5, and C_B=B direct-sum k.
The corresponding rows are

    (1,1), (1,0), (1,0), (0,1).

Its tree is Dynkin D_6, so the positive-form criterion excludes it. Thus
r>=3 as claimed in configuration (II).

## 7. Explicit nodal models for the four remaining sizes

The reduction can be made into concrete finite-jet families without
assuming characteristic zero. Because g has order three, the plane equation

    F(t,y)=ty-f(t)-g(y)

has two transverse formal branches. Explicitly the equations

    h(u)=f(u)/u+g(h(u))/u,
    k(v)=g(v)/v+f(k(v))/v

have unique solutions h in u k[[u]] and k in v^2 k[[v]], by iteration:
each correction raises order. Their leading coefficients require no
integer divisions. The formal maps t=u+k(v), y=h(u)+v have invertible
linear part. Substituting into F gives a series divisible by uv with unit
coefficient, since the restrictions to both branches vanish. Thus the
complete local plane-curve ring is k[[u,v]]/(uv), with these embedded
corner generators. Here ord k=2.

A finite-colength ideal in this nodal ring either gives

    k[u,v]/(uv,u^a,v^c),

or additionally identifies the two last nonzero pure powers, giving

    k[u,v]/(uv,u^A+lambda v^L),       lambda!=0.

To see completeness, take the least pure powers u^a,v^c in the ideal.
Any extra mixed relation, multiplied by u and v, must be supported modulo
those powers in the two last degrees a-1,c-1. At most one independent such
relation exists, since otherwise the least pure powers would be smaller.
The second displayed quotient also implies u^(A+1)=v^(L+1)=0.
One-dimensional tangent quotients are excluded by R intersection B=k.

In the first case r>=a and b>=c. Equality of the sum-model dimension gives
r=a,b=c. Since ord k=2, one has c<=2a. If c<=2a-1, the element t^(a-1)
would lie in the C-socle and in R, contradicting the zero conductor I_R.
Hence c=2a. This is the nonfree model with a=r and b=2r.

In the second case, if 2A>L then t^A is a nonzero socle element in R,
again impossible. If 2A<L, the y-corner has length L+1, while the t-corner
has length at least A+1, contradicting dim C=r+b-1=A+L. Thus L=2A.
The same dimension equation forces t^A=0, so the two coefficients at that
socle degree cancel: lambda equals the A-th power of the leading coefficient
of k. Rescaling u and the t-generator normalizes that coefficient to one.
This gives the free-rank-three model with A=r, b=2r+1.

Consequently the residual families can be written as follows:

- r=3,4,5: `C=k[u,v]/(uv,u^r,v^(2r))`,
  `t=u+k(v)`, `y=v+h(u)`, with k(v)=v^2+O(v^3);
- r=3: `C=k[u,v]/(uv,u^r+v^(2r))`, with the same generator shape.

Only finitely many coefficients survive in these Artin quotients. These
are families, not four isolated algebras. The permitted h,k are still
subject to the original U/E-finiteness restrictions; the description does
not assert finiteness or infinitude for arbitrary coefficients. No root
extraction, division by two or three, or classification of inseparable jets
has been used.

## Remaining task

The nonfree configuration has exactly two full blocks and a block shorter
by one, with r in {3,4,5}; there is no right-projectivity assertion there.
The free-rank-three case has only the three/seven-dimensional corner sizes,
but its layer trees can be wild. The subsequent [uniform stable-pencil construction](2026-10-17-135318-truncated-corner-uniqueness-and-uniform-stable-pencils.md)
eliminates all four residual families, completing the finite-size implication
for triangular algebras with two truncated-polynomial corners. The full
unrestricted target is still open. No computation or data output is involved.

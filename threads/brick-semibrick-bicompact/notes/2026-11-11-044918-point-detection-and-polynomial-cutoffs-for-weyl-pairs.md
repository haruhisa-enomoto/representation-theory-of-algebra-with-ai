# Point detection and polynomial cutoffs for Weyl torsion pairs

Date: 2026-11-11T04:49:18+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Extension (2026-11-11): the [all-module point-detection theorem](2026-11-11-050455-finite-weyl-induction-does-not-give-a-compact-torsion-class.md)
removes the vertex-0 generation hypothesis from the induction test and
proves that its maximal point-avoiding torsion class is not compact.
The cutoff theorem below retains its original hypotheses and conclusion.

Let k be algebraically closed of characteristic zero. Modules are right
modules, with paths composed in traversal order. Put

    H=k<x,y,t>/(xy-yx-t^2, tx-xt, ty-yt),
    R=H/tH=k[x,y],

with all generators in degree one. Let A be the three-degree window of H:
its vertices are 0,1,2, its arrows t_i,x_i,y_i go from i-1 to i, and its
relations are those induced by the displayed quadratic relations of H.
The Ore presentation H=k[t,x][y;delta], delta(x)=-t^2, delta(t)=0,
gives a PBW basis and shows that H is a domain.

For p=(alpha:beta) in P^1 let Q_p be the A-module of dimension (1,1,1)
with t_i=0, x_i=alpha and y_i=beta. These are the degree-0-to-2 windows
of the point modules R/(beta x-alpha y).

This note assumes familiarity with torsion pairs and finitely generated
graded modules. It extends the argument of the
[Weyl crossed-interval theorem](2026-11-11-041000-the-weyl-crossed-interval-has-no-bicompact-member.md)
to arbitrary bicompact pairs with a specified placement of the simples.
It does not assume either of that theorem's controller inclusions.

## Results

If B is an A-module generated at vertex 0, its projective cover has
kernel (0,K_1,K_2) in B_0 tensor P_0. Define

    Z_B=(B_0 tensor H)/(K_1 H+K_2 H).

Here K_i is placed in degree i. Write r=dim B_0, and suppose B is nonzero.

**Point-detection theorem.** The following are equivalent:

1. Hom_A(B,Q_p)=0 for every p in P^1;
2. Z_B/tZ_B is finite-dimensional;
3. Z_B is finite-dimensional.

When they hold,

    dim(Z_B/tZ_B) <= 4r^3,
    t^(8r^3) Z_B=0,
    dim Z_B <= 32r^6.                                  (1)

These assertions do not require a torsion pair or an open orbit for B.

Now let (T,F) be bicompact, with

    S_0 in T,       S_1,S_2 in F,       T=T(D),

where D is finite-dimensional. Thus D is generated at 0; set r=dim D_0.
For l in P(H_1) and s>=0 let L_(l,s) be the degrees s,s+1,s+2 of H/lH,
reindexed as vertices 0,1,2. Write L_s=L_(t,s).

**Cutoff theorem.** There is d in N union {infinity} such that, for
every l,

    L_(l,s) in F for s<d,
    L_(l,s) in T for s>=d when d is finite.              (2)

The point modules Q_p all lie in F if d=infinity, and all lie in T if
d is finite. Moreover,

    d=infinity  iff  Z_D is finite-dimensional;
    d<infinity  implies  d<=2r-2.                       (3)

In the infinite-cutoff case every B in T has finite-dimensional Z_B,
with (1) applied to its own top dimension. All sufficiently large
Weyl truncations X_m from the crossed-interval proof belong to F;
explicitly m>=8r^3+1 suffices. This last conclusion replaces the
contradiction in that proof: an arbitrary pair need not put X_m in T.

## 1. Induction and evaluation at a point

The degrees 0,1,2 of Z_B recover B. For every graded right H-module Z,
restriction gives

    Hom_gr-H(Z_B,Z)=Hom_A(B,Z|_[0,2]).                  (4)

Both sides specify the images of the degree-zero generators, subject
to exactly the relations K_1,K_2. No exactness of the induction functor
is asserted or needed.

Let E=Z_B/tZ_B. It is an R-module generated in degree zero, with a
presentation R^r/N whose relations have degrees one and two. Evaluating
the relation columns at p gives vectors in k^r. A degree-zero map
E->R/(beta x-alpha y) is precisely a linear functional on k^r which
annihilates all these evaluated columns. Thus

    Hom_A(B,Q_p)=0
    iff the relation columns evaluated at p span k^r.   (5)

Replace every linear relation v by the two quadratic columns xv,yv,
and retain the quadratic relations. This does not change the span at
any projective point. If the left side of (5) holds for all p, the
maximal minors of the resulting matrix are homogeneous polynomials of
degree 2r with no common projective zero. Each minor annihilates E:
the adjugate identity expresses its product with every standard basis
vector as a combination of relation columns.

Choose a nonzero linear combination f of the minors. It has finitely
many zeros in P^1. A second linear combination g can be chosen nonzero
at all those points, because the system has no base point and k is
infinite. Hence f,g are coprime, have degree 2r, and annihilate E.
There is consequently a surjection

    (R/(f,g))^r -> E.

The exact sequences for multiplication by f and then g give the
Hilbert series (1+z+...+z^(2r-1))^2 for R/(f,g). Therefore

    dim E <= r(2r)^2=4r^3.                             (6)

Conversely, if E is finite-dimensional, a nonzero degree-zero map to
R/(beta x-alpha y) would be surjective: its nonzero degree-zero image
generates that target. The target is infinite-dimensional, so no such
map exists. This proves the equivalence of assertions 1 and 2.

## 2. A bound for modules finite over k[t]

We use the following elementary fact, including its quantitative form.

**Lemma.** Let M be a right H-module which is finitely generated over
k[t]. Then M is finite-dimensional and t is nilpotent on M. If
n=dim M/tM, then t^(2n)M=0 and dim M<=2n^2.

Proof. Localizing at the fraction field k(t) gives a finite-dimensional
vector space on which x and y are k(t)-linear and satisfy
xy-yx=t^2. Taking traces forces its dimension to be zero. Hence M is
k[t]-torsion and is finite-dimensional over k.

On M[t^(-1)], the operators x/t and y/t have commutator the identity.
This localization is still finite-dimensional over k, so the trace
again forces it to be zero. Thus M is t-primary. Write its k[t]-module
decomposition as

    M = direct-sum_(i=1)^n k[t]/(t^(a_i)),
    a_1>=a_2>=...>=a_n>=1.

We claim a_n<=2 and a_i-a_(i+1)<=2 for every i. If all a_i>=3,
reducing the block matrices of x,y modulo t^3 gives matrices over
k[t]/(t^3) with commutator t^2 I_n, contradicting their trace.

More generally, suppose a_i-a_(i+1)>=3. Take the first i blocks.
A k[t]-linear map from a remaining shorter block to any of these
longer blocks is divisible by t^3 in the longer block. Thus all
cross terms through the remaining blocks vanish modulo t^3. The
first i diagonal block matrices again have commutator t^2 I_i modulo
t^3, which contradicts the trace. All reductions used here are
well-defined since these i blocks have lengths at least three.

Characteristic zero ensures that i t^2 is nonzero in k[t]/(t^3).
The asserted gap bounds follow, giving a_1<=2n and
dim M=sum a_i<=2n^2. This also proves the lemma when n=0. QED.

The exponent 2n cannot be improved for this lemma. For n>=1 take

    M_n=direct-sum_(j=0)^(n-1) k[t]/(t^(2(n-j))) e_j,
    e_j x=e_(j+1),       e_j y=j t^2 e_(j-1),

where e_(-1)=e_n=0. These maps respect the annihilators and satisfy
xy-yx=t^2. The final block has t^2=0, which verifies the relation at
the upper endpoint. There are n blocks and t has nilpotence index 2n.
This sharpness example concerns the lemma, not the cubic bound in (1).

If E=Z_B/tZ_B is finite-dimensional, lift a homogeneous k-basis of E
to Z_B. These lifts generate Z_B over k[t]: induction on degree
expresses an element modulo the lifts as t times an element of the
preceding degree. Thus the lemma applies with n=dim E. Together with
(6) it gives (1) and proves 2 implies 3. The implication 3 implies 2
is immediate. This completes the point-detection theorem.

## 3. Purity and symmetry for a bicompact pair

Assume the simple placements in the cutoff theorem. Since S_1,S_2
belong to F, every module supported on 1,2 belongs to F. Quotienting
a T-module by its submodule generated at 0 therefore gives zero:

    T subset Fac P_0.                                  (7)

In particular, the torsion submodule of any module is generated at 0.
A cyclic quotient of P_0 belongs wholly to T or wholly to F, since
its torsion submodule has either zero or full space at vertex 0.

Write F=F(U) with U finite-dimensional. Membership in T and F in a
flat family is open, given respectively by Hom(-,U)=0 and
Hom(D,-)=0. Hence a family over an irreducible parameter variety
cannot have both a T-fibre and an F-fibre. Local trivializations of
the vector bundles suffice to apply upper semicontinuity.

The connected group G=SL_2 semidirect G_a^2 acts by linear changes of
x,y with determinant one and by translations x->x+at, y->y+bt.
It preserves both halves of the pair. Indeed, by Claim 97 each
canonical label has an open representation orbit. The inverse image
of that orbit under twisting by G is an open subgroup of G. A
connected algebraic group has no proper open subgroup, so G fixes
the isomorphism class of every canonical label. These labels generate
the two halves.

The natural SL_2 action on

    L_s=(R_s,R_(s+1),R_(s+2))

preserves its torsion submodule. Its vertex-0 space Sym^s(k^2) is
irreducible, so (7) makes L_s wholly T or wholly F.

The windows of H/lH form a flat vector-bundle family over P(H_1):
left multiplication by l is injective on every homogeneous piece
of the domain H. Each window has dimension (s+1,s+2,s+3).
The central fibre l=t is L_s. The group G is transitive on
P(H_1) minus {[t]}. Openness of the half containing the central
fibre gives a noncentral fibre in that half; transitivity gives
every noncentral fibre in it. Hence all L_(l,s) belong to the same
half as L_s.

Multiplication by x^(v-s) embeds L_s in L_v for v>=s. If L_s is in
T, L_v cannot be in F, so it is in T. This proves (2).

## 4. Points distinguish the two cutoff cases

Every Q_p is cyclic, hence is wholly T or F. Their irreducible P^1
family places all of them in the same half. If d is finite, evaluation
at p gives a surjection L_d->Q_p, so every Q_p is in T.

Suppose d=infinity. Put E=Z_D/tZ_D. By (4),

    Hom_A(D,L_s)=Hom_gr-R(E,R(s))=0 for every s>=0,     (8)

where R(s)_j=R_(s+j). If E had positive rank over k(x,y), clear
denominators of a nonzero functional on that localization to obtain
a nonzero R-map E->R. Taking a nonzero homogeneous component gives
a map of degree s>=0, since E is generated in degree zero. This
contradicts (8). Thus E is R-torsion.

A nonzero homogeneous polynomial f annihilates E: take a product of
homogeneous annihilators of its finitely many homogeneous generators.
A nonzero map D->Q_p would induce a surjection
E->R/(beta x-alpha y). Consequently f(p)=0, which holds at only
finitely many projective points.

The Q_p cannot all belong to T(D), since every nonzero object of
T(D) has a nonzero map from D. Equivalently,
T(D) intersect D^perp=0. Therefore all Q_p belong to F. The
point-detection theorem shows that Z_B is finite-dimensional for
every B in T, and in particular for D.

Conversely, if Z_D is finite-dimensional, the point-detection theorem
rules out all Q_p from T(D). The finite-cutoff case is therefore
impossible. This proves the equivalence in (3).

For its numerical assertion suppose d is finite. Since L_d is a
nonzero object of T(D), there is a nonzero map D->L_d, so E has
positive R-rank. Let q<r be the rank over k(x,y) of its relation
matrix. Select q independent columns, each of degree one or two.
Their total degree is at most 2q. Select q+1 rows containing a
nonzero q-by-q minor. The alternating maximal minors of this
(q+1)-by-q submatrix, extended by zero on the other rows, form a
nonzero polynomial row vector of degree at most 2q. It annihilates
the chosen columns, and hence all columns, because they lie in
their span over k(x,y).

This row vector induces a nonzero homogeneous map E->R of degree
s<=2q<=2r-2. If q=0, use any nonzero constant row instead. By (4)
there is a nonzero map D->L_s. Since L_s is wholly in one half,
it belongs to T and d<=s. The bound in (3) follows.

## 5. Large truncations in the infinite-cutoff case

Assume d=infinity. First every cyclic module of dimension (1,2,2)
lies in F. Such quotients of P_0 form an irreducible projective
bundle: choose K_1=kl in H_1 and then a four-dimensional K_2 in
H_2 containing lH_1. Its fibre over l is the space of lines in
H_2/lH_1, a projective plane. Every module in the family is wholly
T or F.

The central example given by degrees 0,1,2 of R/(x^2) has a quotient
Q_(0:1). That quotient is in F, so the example cannot be in T and
must be in F. Irreducibility and openness give the assertion for
the whole family. This replaces the use of the controller class
F_1 in Section 4 of the crossed-interval proof.

For m>=3 put

    W_m=direct-sum_(j=0)^(m-1) k[t]/(t^(m+1-j)) e_j,
    deg e_j=0,
    e_j x=t e_(j+1),       e_j y=j t e_(j-1),

with the two out-of-range basis vectors zero. Let X_m be its
three-degree window, of dimension (m,m,m-1). The calculation in
Section 6 of the crossed-interval proof verifies the H-action and
the following submodules. For 1<=a<=m-2, let C_m^a be generated
by the last a degree-zero vectors. It has dimension (a,a+1,a+1),
and C_m^1 is cyclic of dimension (1,2,2). After quotienting by
C_m^1, aligned tail flags give a filtration with a-1 factors
Q_(0:1). Hence every C_m^a lies in F.

By (1), take h=8r^3 with t^h Z_D=0. For m>=h+1, every map
D->X_m extends to a graded map Z_D->W_m. Its degree-zero image
is killed by t^h, so lies in the span of the last h-1 basis
vectors. As D is generated at 0, its whole image is contained
in C_m^(h-1). That image lies in T as a quotient of D and in F
as a submodule of C_m^(h-1), so it is zero. Therefore

    X_m in D^perp=F for all m>=8r^3+1.                 (9)

For example, any normalized bicompact pair containing every
t-surjective module in T must consequently have finite cutoff,
so contains L_(l,s) for every l and all s>=d. The original
crossed interval cannot have this behavior, since its other
controller forces all those line windows into F.

## Canonical implications and remaining obstruction

The point-detection equivalence and its bounds are new tests on
arbitrary modules generated at 0. The cutoff dichotomy applies to
arbitrary bicompact pairs with the stated simple placements, rather
than only the interval excluded by Claim 174. Claim 178 records
these results. No existing claim is withdrawn or subsumed.

Neither branch yet implies functorial finiteness. In the finite-cutoff
branch, the degree bound detects when a polynomial string first lies
in T but does not construct finite approximations for T. In the
infinite-cutoff branch, finite-dimensionality of every Z_B for B in T
and (9) do not force T to be supported on vertices 0,1. In particular
one cannot reuse the old contradiction by assuming X_m belongs to T.

Asai for all pairs over A, and the full network goal, remain unresolved.

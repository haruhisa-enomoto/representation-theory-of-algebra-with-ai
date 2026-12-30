# All natural even-operator middles fail the common-arrow realization

Date: 2026-09-09T11:09:57+09:00
Agent: /root/boundedness_construction, /root and /root/gsc_n2; independently audited by /root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent; independent proof audits passed
Scope: every field, m>=5, arbitrary finite mixed even syzygies, and
arbitrary A-coefficient homogeneous polynomials in the natural degree-two
operators, with no degree or multiplicity bound. Projective stabilization
is allowed. Other extension classes and stable cross-colour components
remain outside the theorem.

Section 9 states and proves the full mixed-even theorem, including
unshifted radicals. Sections 1-7 establish its degree-two calculation.
The proof excludes a construction class; Boundedness remains open.

## 1. Statement and provenance

Let m>=5 and put

    p=m-2, q=p+1, D=2m-3, Q=m-1,
    B=k[x,y]/(xy,x^p-y^q), A=B^(tensor m),
    Y=B/(x-y),
    U_i=B_i tensor Y_else, E_i=rad U_i,
    C_i=(B/xB)_i tensor (B/yB)_else.

Write

    c0=D*2^Q, d=c0/2, C=2^m-1,
    b_n=binom(n+Q-1,Q-1), a_n=binom(n+Q-2,Q-2).

Let chi_s and psi_s be the natural degree-two cohomology operators for
x_s^p-y_s^q and x_s y_s. Allow a projective P and arbitrary finite
multiplicities n_i in

    M=P direct-sum direct-sum_i (Omega_A^2 E_i)^(n_i).

Suppose f_i:M->E_i is stably zero on the other-colour summands, and
its own components represent

    theta_(i,a)=sum_s r_(i,a,s)chi_s+sum_s t_(i,a,s)psi_s,
    r_(i,a,s),t_(i,a,s) in A, 1<=a<=n_i.              (1)

There are NO maps B_i:M->L such that, with B_-i the sum of the columns
other than i,

    ker B_-i=C_i, coker B_-i=E_i, pi_i B_i=f_i.        (2)

The total-B cokernel, projectively factoring parts of all maps, and
epimorphy of the f_i are unrestricted. No particular frame is assumed.

The proof strengthens the earlier single-copy result in two ways:
arbitrary multiplicities are allowed, and the field is unrestricted.
Its key constraint is that the relevant image modules, when indexed
by their source degree, are generated in polynomial degree zero.
For m>=6 this contradicts an exact coefficient identity. For m=5 a
squarefree-monomial rank bound closes the remaining integer cases.

The proof depends on the canonical notes
[2026-09-09-063852-ext-growth-excludes-projective-and-radical-middles.md](2026-09-09-063852-ext-growth-excludes-projective-and-radical-middles.md),
[2026-09-09-075724-all-degree-augmentation-vanishing-for-polarized-radicals.md](2026-09-09-075724-all-degree-augmentation-vanishing-for-polarized-radicals.md),
and [2026-09-09-094216-cross-ext-module-splitting-and-the-nonlinear-period-obstruction.md](2026-09-09-094216-cross-ext-module-splitting-and-the-nonlinear-period-obstruction.md).
The natural operators and exact local actions are checked in
[the natural-operator action proof](2026-09-09-094921-all-central-degree-two-period-maps-are-excluded-in-characteristic-two.md),
Sections 1-3; those portions hold over every field. The source is
Eisenbud, *Homological algebra on a complete intersection, with an
application to group representations*, Trans. AMS 260 (1980), 35-64,
Section 1, Proposition 1.3 and Corollaries 1.4-1.5, printed pp.39-41.
The exact original-source and derivative locators are preserved there.

The initial numerator reduction was developed by
/root/boundedness_construction with /root. /root/gsc_n2 supplied the
decisive generation-in-degree-zero constraint. /root derived the general
coefficient elimination and all-field radical-filtration ending; both
were independently verified by /root/boundedness_construction.
Both /root/gsc_n2 and its child independently checked the general
coefficient calculation and the five-colour argument. /root proposed
the mixed-even extension, whose grading, quotient action and targetwise
flags were independently audited by the same agents.

## 2. Scalar reduction and the exact tuple action

For contradiction assume (2). Fix a target U_l. Contravariance matters:
the action of f_i is a COLUMN with one source and n_i outputs,

    Ext^n(E_i,U_l) -> Ext^(n+2)(E_i,U_l)^(n_i).       (3)

For n>0 its rank is rank Ext^n(f_i,U_l); projective summands contribute
zero. At n=0 use the natural cohomology-operator action. There is no
assertion that unstable Hom out of Omega^2 E_i is Ext^2. The diagram
identity below is used only at n>=3, so both adjacent ranks have their
required positive-degree interpretation.

Put h_(i,l)(n) for these ranks. The exact dimensions are

    e_(l,l)(n)=(c0-1)b_n,
    e_(i,l)(n)=b_n+C a_n  (i!=l),                    (4)

and (2) implies that

    h_(i,l)(n-1)+h_(i,l)(n)-e_(i,l)(n)               (5)

is independent of i for every n>=3.

If some component has a nonzero scalar coefficient on chi_s with s!=i,
its self-target matrix is multiplication by a nonzero scalar period
linear form plus a radical element of U_i/soc U_i. It is invertible
over the period fraction field and hence injective over the polynomial
ring. The full tuple is then injective. Its self defect is
(c0-1)b_(n-1); any cross row has defect at most b_(n-1)+C a_(n-1),
strictly smaller because c0-2>C. Thus every such scalar coefficient
is zero.

Only the own scalar vector lambda_(i,a) on chi_i can remain. Every
psi term has an effective radical high-period coefficient on U_l:
the exact local periodic lift is

    (x-y)(x^(p-1)+y^(q-1))
       =(x^p-y^q)+xy*(y^(q-2)-x^(p-2)).

It gives psi_s=0 on U_l for p>=4, and psi_s=-epsilon_s chi_s for
p=3 and s!=l. The free factor l gives zero. All subsequent references
to coefficient pencils include this substitution and allow arbitrary
original coefficients on psi_s.

For i!=l the audited A-module splitting, including n=0, is

    Ext^n(E_i,U_l)=A_(i,l)^n direct-sum k^(b_n),
    A_(i,l)^n=(R/soc R) tensor F_(Q-1)^n,
    R=Y^(tensor m), Hilb F_v=(1-z)^(-v).              (6)

The first summand is the canonical source-LES image. The splitting
need not preserve the operators. A radical coefficient times any
A-linear operator kills a chosen semisimple complement: its image is
in the target socle, which the radical coefficient annihilates.

The operator chi_i acts zero on A_(i,l), and shifts the positive
i-resolution index by two injectively on the canonical quotient. The
latter follows from the injective socle comparison
Ext_B^a(k,Y)->Ext_B^a(Y,Y): chi_i is the period identity on the latter
and hence is invertible on the one-dimensional former in each degree.
Thus the scalar vector acts injectively on that quotient exactly when
it is nonzero. Write epsilon_i for this flag. The exact block rank is

    h_(i,l)(n)=epsilon_i b_n+k_(i,l)(n),              (7)

where k_(i,l) is the rank of the radical coefficient column on A_(i,l).
When epsilon_i=1, possible off-diagonal terms do not change the rank
sum, since the quotient column is injective. When epsilon_i=0 the
chosen semisimple complement is killed.

## 3. Integer numerators generated in degree zero

The coefficient columns have entries linear in the degree-two period
variables and are identical on each parity summand. Temporarily assign
degree one to the period variables. Their images are finitely generated
graded polynomial modules; the image numerator is an integer polynomial
divisible by w, because the image begins in target degree one. Dividing
by w reindexes to SOURCE degree. The parity numerator (1+z)^v cancels
that factor from (1-z^2)^v. Hence there are finite integer polynomials

    H_(l,l)(z)=sum_n h_(l,l)(n)z^n=P_l(z^2)/(1-z)^Q,
    sum_n k_(i,l)(n)z^n=R_(i,l)(z^2)/(1-z)^(Q-1).    (8)

This argument allows any number of outputs. Their generic coefficient
column ranks are P_l(1) and R_(i,l)(1).

The source-indexed image is generated entirely in degree zero. Indeed
its generators are the images of a coefficient-space basis, all of
which initially have target degree one. If

    R(w)=R0+R1*w+...,

then its degree-zero dimension is R0 and its degree-one dimension over
v=Q-1 polynomial variables is v*R0+R1. Generation in degree zero implies
the latter is at most v*R0. Consequently

    R1<=0.                                          (9)

The same assertion holds for the linear coefficient of P. This is a
constraint on the image itself, stronger than nonnegativity of a
kernel Hilbert series.

The leading coefficient of a cross defect (5) is 2epsilon_i-1 times
b_n. Comparing any two rows at a third target gives a common flag
epsilon. Comparing the self and cross leading coefficients gives

    P_l(1)=d-1+epsilon.                              (10)

The generic radical cross rank rho=R_(i,l)(1) is nonnegative.

## 4. The exact polynomial identity

Fix i!=l and abbreviate P=P_l, R=R_(i,l). Equations (4)-(8) imply

    (1+z)P(z^2)-(1-z^2)R(z^2)
       =A0+B0*z+(1-z)^Q T(z),                       (11)
    A0=c0-2-C+epsilon, B0=C+epsilon,
    T in Z[z], deg T<=2.

The degree bound is the possible error in source degrees 0,1,2, since
the common-arrow identity holds at every n>=3. Evaluation at z=-1 gives

    T(-1)=4-D.                                      (12)

For H(z)=(1-z)^Q T(z), take even and odd parts. The exact formulas are

    P(z^2)=B0+Odd(H)/z,
    (1-z^2)R(z^2)=B0-A0+Odd(H)/z-Even(H).            (13)

Thus all possible self/cross numerator pairs lie in an explicit
two-integer-parameter family. Set F(z)=A0+B0*z+H(z). Differentiating
(13) at z=1 yields

    rho=R(1)=[F(1)-2F'(-1)]/4
       =2^(Q-2)*[(1-Q)(D-4)-2T'(-1)].              (14)

These operations are on integer dimension polynomials over Q. They
impose no restriction on the characteristic of k.

## 5. Frobenius coefficient ideals and radical bounds

For a local Frobenius coefficient algebra S, let I be generated by
the entries of a radical column. Then

    rank[S/soc S -> (S/soc S)^v]=dim((rad S)I).       (15)

The inverse image of its kernel in S is

    {u:Iu subset soc S}=ann((rad S)I).

The Frobenius pairing gives dim ann J=dim S-dim J. Removing soc S
from the source and from the lifted kernel proves (15).

Every radical column kills Soc(S/soc S). For S=R its dimension is m,
and for S=U_i it is m+1; these are the dimensions of rad S/rad^2 S by
the Frobenius pairing. In particular

    0<=rho<=C-m=2^m-m-1,
    rho<=R0<=C-m.                                   (16)

Here R0>=rho follows because the source-indexed image is generated
by its degree-zero piece: its number of generators is R0, at least
its generic rank. Equivalently choose generic independent matrix
columns. The same socle bound applies in every polynomial source
degree, though only degree zero is needed below.

At source polynomial degree zero, all coefficients of all period
entries occur in separate output/variable slots. If I_total denotes
the ideal generated by these coefficient elements in R, (15) gives

    R0=dim((rad R)I_total).                          (17)

This remains a COLUMN formula; an image of a row map would have a
different kernel and would not satisfy the same common socle bound.

## 6. Complete exclusion for m=5

Here Q=4,D=7,c0=112,C=31. Write b=T'(-1) and a for the coefficient
of z^2 in T. Equations (12)-(13) expand exactly to

    P(w)=43+epsilon-3b-2a
           +(12+2b+4a)w+(b-2a)w^2,
    R(w)=-33-4b-3a
           +(-3-4b+2a)w+a*w^2,
    rho=-36-8b.                                     (18)

Since 0<=rho<=31, formula (18) allows only rho=4,12,20,28. The
common socle bound rho<=26 excludes 28. The other values have
b=-5,-6,-7 respectively.

For rho=20, the inequalities 20<=R0<=26 force a=-10 or -9. They
give R1=5 or 7, contradicting (9).

To exclude the other ranks, use the following all-field elementary
bound in R=k[epsilon_1,...,epsilon_5]/(epsilon_1^2,...,epsilon_5^2).
If v has first nonzero radical-homogeneous part of degree e, then
multiplication by v on R has rank at least 2^(5-e). Choose a leading
squarefree monomial N of that homogeneous part, using any monomial
order. Multiplication by each monomial N' supported outside N gives
a distinct nonzero leading monomial NN'. These 2^(5-e) images are
independent. Higher radical terms cannot lower rank, since the
homogeneous multiplication is the corresponding associated-graded
map. Every nonzero ideal contains the one-dimensional socle, so
multiplication on R/soc R has rank at least

    2^(5-e)-1.                                      (19)

This works over the period fraction field in every characteristic.
A nonzero linear term therefore gives rank at least 15; a nonzero
quadratic term gives rank at least 7.

If the generic tuple rank is 12, every individual entry has zero
linear part by (19). Algebraic independence of the period variables
then implies I_total subset rad^2 R. Thus (17) gives

    R0<=dim rad^3 R=16.                              (20)

But at rho=12 one has R1=21+2a. Condition (9) forces a<=-11,
so R0=-9-3a>=24, contradicting (20).

If the generic tuple rank is 4, (19) similarly forces every entry
into rad^3 R, hence I_total subset rad^3 R and R0<=dim rad^4 R=6.
Yet R1=17+2a<=0 forces a<=-9, so R0=-13-3a>=14. This final
contradiction proves the theorem for m=5 over every field.

## 7. Complete exclusion for m>=6

Put

    g=D-4=2Q-5,
    T(z)=u+v*z+w*z^2, delta=w-u.

Equation (12) gives v=2u+delta+g. Expanding (13) through degree two
gives the following coefficients of R:

    R0=-g(2^Q-1)-(Q-1)u+delta,
    R1=Q(Q-1)(5-Q)u/6+binom(Q,2)delta
                   +g[1+Q(Q+1)/2-2^Q].             (21)

Eliminating u gives

    R1=Q(Q-5)R0/6+Q(Q+1)delta/3
          +g(Q+1)[(Q-6)2^Q+2(Q+3)]/6.              (22)

For a check on signs, the first four coefficients of H are

    H0=u,
    H1=(2-Q)u+delta+g,
    H2=(Q^2-5Q+2)u/2+(1-Q)delta-Qg,
    H3=Q(Q-2)(7-Q)u/6+Q(Q-3)delta/2+binom(Q,2)g,

and R0=B0-A0+H1-H0, R1=R0+H3-H2. This directly verifies (21)-(22).

Set sigma=rho/2^(Q-2)>=0. Because T'(-1)=g-delta, (14) yields

    delta=[sigma+(Q+1)g]/2>0.                       (23)

For Q>=6, every term in (22) is nonnegative and the middle term
is strictly positive: R0 is a dimension, g>0, and
(Q-6)2^Q+2(Q+3)>0. Hence R1>0, contradicting (9).

For Q=5, g=5 and (22)-(23) reduce to

    R1=10delta-80=70+5sigma>0,

again contradicting (9). These rational formulas concern integer
dimension coefficients; they require no division in k. The proof
therefore covers every field and every m>=6. Together with Section 6
this proves the statement for all m>=5.

## 8. The degree-two conclusion

The preceding argument allows arbitrary same-colour multiplicities,
arbitrary algebra coefficients, every natural degree-two operator,
projective stabilization and every total-B cokernel. It obstructs the
common-arrow diagram before the transgression condition is imposed.
Its degree-zero generation mechanism gives the stronger statement below.

## 9. Extension to mixed even syzygies and all homogeneous operator degrees

The same proof gives the following stronger statement. Replace the
middle and own-colour maps in Section 1 by

    M=P direct-sum direct-sum_(i,a) Omega_A^(2s_(i,a)) E_i,
    s_(i,a)>=0,
    f_i|_(i,a) represents Theta_(i,a)(E_i),

where Theta_(i,a) is any homogeneous polynomial of degree s_(i,a)
in the formal operators chi_1,...,chi_m,psi_1,...,psi_m, with arbitrary
A-coefficients. Each formal operator has degree one here, hence total
cohomological degree 2s_(i,a). Constant coefficients are included when
s_(i,a)=0. Assume as before that every other-colour component is stably
zero. Then the same common-arrow diagram (2) is impossible over every
field, for every m>=5 and every finite collection of these summands.

Here are all changes needed in the proof.

**Source grading with unequal output shifts.** Contravariance gives

    Ext^n(E_i,U_l)
       -> direct-sum_a Ext^(n+2s_(i,a))(E_i,U_l).      (24)

On the coefficient period ring, assign its variables degree one and
shift output a by s_(i,a). This makes the whole coefficient column a
homogeneous degree-zero map from a free module generated in degree
zero. Its image, indexed by source degree, is generated in degree
zero, regardless of the unequal output shifts. The image has no
negative graded components, so its Hilbert numerator is a polynomial
in Z[w], not merely a Laurent polynomial. Every parity summand still
carries the identical coefficient column. Therefore the image series
retain exactly the forms (8), and the inequality R1<=0 in (9) remains
valid. The degree-zero action is again the natural operator action,
not an identification with unstable Hom out of a syzygy; the omission
identity continues to be used only in positive degrees n>=3.

**Scalar reduction for polynomials.** Let S_(i,a)(chi) be the scalar
chi-only part of Theta_(i,a). Every term involving some psi_s has an
effective radical coefficient on every U_l, by the local substitution
in Section 2. Any coefficient with zero scalar residue remains radical
after the substitution. On U_i set chi_i=0. If

    S_(i,a)|_(chi_i=0) != 0,

then that component is a nonzero scalar period polynomial plus a
radical element over the self period fraction field. It is a unit,
so its coefficient matrix is injective already over the polynomial
ring. The exact self/cross source-dimension contradiction of Section 2
applies without any change. Thus every S_(i,a) is divisible by chi_i
as a formal polynomial. This includes the assertion S_(i,a)=0 when
s_(i,a)=0.

**Scalar action at a fixed cross target.** Fix i!=l and set chi_l=0
in the scalar polynomials. They act zero on the canonical summand
A_(i,l), since each is divisible by chi_i and chi_i acts zero there.
On the canonical quotient they act by ordinary polynomial
multiplication in the Q surviving period variables. This quotient is
torsionfree, in fact free, over that period polynomial ring. To see
this explicitly, each factor Ext_B^*(k,Y) has period basis in degrees
0 and 1, and its positive-index submodule has period basis in degrees
1 and 2. The i-th factor in the quotient uses the latter; all other
surviving factors use the former. Tensoring and reindexing its degree
down by one gives the quotient with Hilbert series (1-z)^(-Q).

Consequently the scalar column on this quotient is injective iff at
least one specialized S_(i,a)|_(chi_l=0) is nonzero. Define its flag
epsilon_(i,l) accordingly. All other effective terms have radical
coefficients, hence kill a chosen semisimple complement by the same
A-linearity argument as in Section 2. Even with the unequal output
shifts the exact rank is

    h_(i,l)(n)=epsilon_(i,l)b_n+k_(i,l)(n).           (25)

Possible off-diagonal blocks do not alter this formula: when the flag
is one the quotient column is injective, and when it is zero the
semisimple complement is killed. For the latter assertion one needs
the following exact vanishing, not merely vanishing on the two
associated pieces. A scalar polynomial whose specialization at
chi_l=0 is zero is divisible by chi_l. The operator chi_l(U_l) is
zero because the l-th target factor is free. Target-side naturality
therefore makes that scalar polynomial zero on the WHOLE group
Ext^*(E_i,U_l), so it contributes no hidden off-diagonal term.
Products and sums of natural
operators preserve the canonical source-LES filtration by naturality.

**Flags need agree only at their fixed target.** Unlike the degree-two
case, epsilon_(i,l) can depend on l, because specialization of a
polynomial can vanish. At any fixed target l, comparison of the
leading terms of (5) forces all cross flags epsilon_(i,l), i!=l, to
agree. Call the common value epsilon_l. Then comparison with the self
row gives P_l(1)=d-1+epsilon_l. No comparison between different target
flags is needed.

With epsilon replaced everywhere by epsilon_l, equations (11)-(14)
hold verbatim at that fixed target. Their difference B0-A0 and hence
the formulas for R0, R1 and rho do not contain epsilon_l at all. Thus
the complete coefficient contradiction of Section 7 proves the
extension for m>=6.

For m=5, the same column common-socle bound and the same leading-monomial
bound apply. At polynomial source degree zero, collect the coefficients
of every period monomial of every row, including rows of different
degrees; they occupy separate output/monomial slots. Formula (17)
therefore remains R0=dim((rad R)I_total). If every generic polynomial
entry lies in rad^e R, algebraic independence of the period monomials
forces every collected coefficient to lie there. The radical bounds
in Section 6 are unchanged. This closes m=5 as well.

The extension imposes no common order on the operators and no bound on
their degrees or multiplicities. It still concerns polynomial natural
operators on own-colour even syzygies. Arbitrary even extension classes,
stable cross-colour maps, odd syzygies, and arbitrary middle modules are
not included in this statement.


## Canonical implications

Claim 101 now excludes all finite middles made from the stated even
syzygies when every own-colour map is a homogeneous polynomial in the
natural operators. This subsumes the earlier single-copy linear and
characteristic-two central theorems, with no field restriction, bound
on multiplicities, or common operator degree. The separate symplectic
noncentral theorem remains useful because its classes are outside this
polynomial family. Other extension classes, maps between colours, and
general common-arrow middles remain unresolved. No classical conjecture
is resolved by this obstruction. No algebra computation or data output
was used.

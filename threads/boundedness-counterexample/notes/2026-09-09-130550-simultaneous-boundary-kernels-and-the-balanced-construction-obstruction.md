# Simultaneous boundary kernels and the full balanced construction obstruction

Date: 2026-09-09T13:05:50+09:00
Agent: /root/boundedness_construction, with /root; independently audited by /root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent; independently audited and finalized by /root.
Scope: the simultaneous-kernel formula holds over every field for m>=5.
The construction obstruction has characteristic two and m>=6, inherited from
its specified own-colour classes. No common-arrow realization is obtained.

## 1. A finite formula for all simultaneous degree-two boundary kernels

Use the notation and exact actual-map normal form of
[the complete boundary-action normal form](2026-09-09-124529-all-degree-two-boundary-actions-and-exact-column-ranks.md). Fix a row i
and a cross target U_l, l!=i. Write

    I={1,...,m}\{l}, Q=m-1,
    E=Lambda(alpha_s:s in I), P=k[t_s:s in I],
    Gamma=E tensor P, J_s=(alpha_s,t_s),
    deg alpha_s=1, deg t_s=2.

The common source of all boundary actions is J_i with its degree shifted
down by one. Its Hilbert series is V=(1-z)^(-Q). Arbitrary finite
multiplicities of source colours are allowed; each component has degree
two. Own-colour components may be arbitrary degree-two classes, with
their compatible effective simple ends. The previously proved fixed
cross-Ext splitting gives their actual action on J_i.

For each source j distinct from i,l, its boundary components have quotient
operators

    h_(j,a)t_j+ell_(j,a) alpha_j,

and canonical operators q_r pi_j^0 L_(j,a,r), where pi_j^0 sets
alpha_j=t_j=0. At source j=l, only the coefficient-linear column remains;
let W_l span all its ell and L forms. All variables at l are deleted.
For each j distinct from i,l put

    W_j=span{L_(j,a,r):all a,r},

in the degree-one space excluding j,l. These are the canonical constraints
at source j; its ell forms are handled by the quotient operators.

If one effective own simple end contains a nonzero scalar linear period
form, or one h_(j,a) with j!=i,l is nonzero, the quotient column is
injective. A nonzero period polynomial plus an exterior nilpotent is
injective over P: localize at the polynomial and invert by the finite
geometric expansion; the source is P-torsionfree. Its exact source-rank
series is therefore V. A high coefficient at source j=l is not included
in this test, since it acts zero at that particular target.

Otherwise all quotient operators are exterior quadratics. Let T be their
span: it includes every effective own simple-end two-form and every
ell_(j,a) alpha_j. For a linear subspace W write omega_W for the product
of a basis, defined up to a nonzero scalar; set omega_0=1. Then the exact
simultaneous kernel in Gamma is

    K = J_i
        intersect Ann_Gamma(T,W_l)
        intersect intersection_(j!=i,l)
                    (J_j + omega_(W_j) Gamma).                 (1)

Here Ann means the common annihilator for right multiplication. The
formula is independent of choices of bases of W_j. It describes ACTUAL
actions: the normal form separates their canonical and quotient outputs,
including null-simple-end classes with nonzero canonical action.

To prove (1), the quotient and source-j=l linear columns give exactly
the common-annihilator constraint. The canonical column at another
source j vanishes precisely when pi_j^0 x is killed by every element
of W_j. In the exterior algebra with j deleted, that common annihilator
is omega_(W_j) times the exterior algebra on a complement, tensored
with the remaining periods. Its inverse image in Gamma is
J_j+omega_(W_j)Gamma. Intersecting these conditions proves (1).

## 2. At most 2^Q exterior linear intersections determine the whole tail

Formula (1) admits a finite coefficientwise decomposition. For every
subset S of I, let K_S be the following subspace of the finite exterior
algebra E:

    K_S = (E if i in S, otherwise alpha_i E)
          intersect Ann_E(T,W_l)
          intersect intersection_(j!=i,l, j notin S)
                         (alpha_j E + omega_(W_j)E).             (2)

Let k_S(z) be its exterior Hilbert polynomial. Then the exact source-kernel
Hilbert series, with the required downshift by one, is

    Hilb(K[-1];z)
       = z^(-1) sum_(S subset I)
                     [z^2/(1-z^2)]^|S| k_S(z).                  (3)

Indeed a period monomial has a unique support S consisting of the indices
with positive exponent. For j in S, membership in J_j is automatic;
otherwise it means divisibility by alpha_j in the exterior coefficient.
The quotient constraints contain no period variables in this case, so
all conditions act separately on each period monomial. Positive powers
of each supported period contribute z^2/(1-z^2), giving (3).
The displayed downshift causes no negative term: if i is not in S,
K_S is divisible by alpha_i; if i is in S, the period factor already
has degree at least two.

Thus the exact quotient-image series is V minus (3). No truncation in
Ext degree or finite-cutoff inference enters. All required intersections
are in an explicitly given finite exterior algebra; the proof does not
run or reimplement a module engine.

The full cross-Ext rank is obtained by adding the own-colour canonical
image rank. The own-colour fixed splitting is diagonal, and every
off-colour map factors on this target through J_i by the three-part
decomposition. Therefore that canonical output is independent of the
quotient-column image. Source-factor and socle-factor parts of off-colour
maps have zero action here.

## 3. The entire boundary repair of the balanced construction

We now apply the simultaneous constraints to the previously explicit
balanced construction. Assume characteristic two and m>=6. For every row i
choose four different colours a,b,c,d other than i and an e outside
{i,a,b,c,d}. Put

    v_i=alpha_a alpha_b+alpha_c alpha_d,
    L_i=sum_(s!=i)t_s,
    xi_i=y_e L_i+v_i.

Keep one own-colour class phi_i lifting xi_i, with the selected compatible
simple end eta_i=v_i. Keep the single socle component

    s_i chi_a kappa_a

in one output of source colour a. Other own-colour components are zero.
ALLOW every off-colour output to have an arbitrary degree-two boundary
term delta_i beta_(i,j,a), with arbitrary finite multiplicities, and an
arbitrary source-factor term t_(i,j,a)u_j. In particular the former three
boundary choices are not fixed; all parameters in the exhaustive normal
form may vary. The socle component may share its output with these terms.
Projective stabilization is arbitrary.

No such maps satisfy the common-arrow rank identities for omitted
kernels C_i and cokernels E_i. The proof below does not assume epimorphy,
a particular frame, or a condition on the total cokernel.

This statement fixes the own-colour and socle parts. It does not allow
new own-colour classes or additional socle-factor parts. Those changes
can alter the leading self rank and are outside this theorem.

## 4. Leading balance reduces every boundary network to four colours

Put c0=(2m-3)2^Q. The fixed own-plus-socle self rank has leading
coefficient c0/2-1/2 at the pole (1-z)^(-Q). Source-factor additions
can increase that rank but only in lower pole order: their images lie
in canonical A_(j,i) outputs, each of dimension C a_(n+2), where
C=2^m-1 and a_n=binom(n+Q-2,Q-2). This remains lower order for
every finite multiplicity. Boundary components act zero at U_i.

Moreover the self rank cannot decrease, even in a shared output: project
onto the unchanged own output and the K_(a,i) component that detects the
original socle image injectively. Every source-factor image is canonical
and is killed by this projection. These facts were proved in
[the balanced-network calculation](2026-09-09-120822-a-mixed-colour-network-matches-leading-ranks-but-fails.md),
Section 7.

Hence every self adjacent-rank defect still has leading coefficient
zero. A common-arrow diagram would force each cross quotient column
to have leading rank fraction exactly 1/2. Its own canonical image is
one lower order and does not change this requirement.

First every high h coefficient must vanish. Any such coefficient is
injective on the quotient at every third target, giving fraction one.

Now fix an off-colour source j and examine the target U_j. Its boundary
components give a linear column W_j^self=span{ell,L_r}; a nonzero
r-dimensional space has leading image fraction 1-2^(-r). Therefore
r<=1. If r=1 with generator w, the full column can retain fraction
1/2 only if the deleted own quadratic v_i^(j) kills Ann(w). This
requires

    v_i^(j) w=0.                                             (4)

If j is outside {a,b,c,d}, wedge multiplication by the rank-four form
v_i is injective on exterior degree one, including the unused variables.
Equation (4) is impossible. Thus W_j^self=0. The exhaustive normal form,
together with h=0, says that every boundary component at this source
is an all-target ghost. Only the four source colours a,b,c,d can remain.

If j belongs to the four-colour support, v_i^(j) is the product of the
opposite pair. Equation (4) forces w into the span of that pair. Thus
every surviving ell and canonical L form at source j is either zero
or a multiple of a single linear form in the opposite pair. This
also holds simultaneously for all copies of that source colour.

These arguments use only leading pole coefficients, not a pointwise
asymptotic formula in individual degrees.

## 5. The quotient series is forced; the remaining canonical gain is small

Choose l outside {i,a,b,c,d}; it exists. At this target every active
source lies in the four-colour support, and the quotient operators lie
in Lambda^2(a,b,c,d). Let

    T=span{v_i, alpha_j ell_(i,j,a): all active j,a}.

The order of the last product is immaterial in characteristic two.
Since T contains the rank-four form v_i, its joint wedge-column
source-rank polynomial on this four-variable exterior algebra is

    1+4z+(dim T)z^2.                                        (5)

Degree zero has rank one. In degree one v_i is already injective, so
the rank is four. In degree two the wedge pairing is perfect, and
the rank is dim T. Higher source degrees are killed. Leading fraction
1/2 therefore forces dim T=3. The exact quotient image series is
unavoidably

    H_K=(1+4z+3z^2)/(1+z)^4 V.                            (6)

It is exactly the series of the original balanced network, regardless
of the boundary choices or their finite multiplicities.

The canonical corrections can change this rank, but their extra rank
R_(i,l)(n) satisfies the coefficientwise bound

    0 <= R_(i,l)(n) <= 4 a_n.                             (7)

For one active source j, every canonical output factors through the
same projection pi_j^0 on J_i. In source degree n its image has
dimension a_n. No number of output rows or copies can increase that
source dimension. There are at most four active source colours.
Projecting the full column onto its quotient outputs recovers (6),
so its excess image rank is nonnegative and at most the total
canonical-column rank. This proves (7) without assuming rank additivity
inside a component.

## 6. The exact next coefficient still contradicts the common-arrow identity

For the fixed own-plus-socle self series and (6), the preceding balanced
network proof gives a defect with coefficient

    c0/4-3/8

at the pole of order Q-1 at z=1. Denote it by Delta_base. For the new
network, let R_l^self have the nonnegative coefficients measuring its
source-factor self-rank increase. At our outside target the exact defect
is

    Delta_new=Delta_base+(1+z)(R_l^self-R_(i,l)).

By (7), for real 0<=z<1,

    Delta_new >= Delta_base-4(1+z)(1-z)V.                   (8)

Every series here converges on this interval, being bounded by the
known polynomial-growth Ext dimensions of finitely many fixed sources.
The right side has positive coefficient

    c0/4-3/8-8 > 0                                       (9)

at its pole of order Q-1; already m=6 gives c0=288. It therefore
tends to positive infinity as z increases to one. The left side
cannot be a polynomial of degree at most two. But the common-arrow
identity requires its coefficients to vanish for all n>=3. This is
the contradiction.

Thus neither arbitrary canonical boundary corrections, nor simultaneous
changes of all quotient boundary parameters, nor arbitrary source-factor
perturbations can repair the fixed balanced construction. The argument covers
the entire degree-two boundary space, rather than another selected list
of extension directions.

## 7. Remaining mathematical boundary

The fixed own-colour and socle parts are still the restriction in the
obstruction theorem. Varying them, changing the middle, or using other
degrees remains open. The general formulas (1)--(3) remain available
when the exterior simple ends change: they express all simultaneous
degree-two boundary kernels by finite exterior linear intersections.
They do not by themselves supply the actual omitted kernels, cokernels,
or transgression maps needed for a Boundedness counterexample.

## Canonical implications

This strengthens boundedness-counterexample:102 from one ordered pair to
simultaneous different-colour degree-two columns, with the exact finite
period-support formula. It strengthens claim 101 by excluding every
boundary and source-factor repair of the fixed balanced own-plus-socle
construction, including arbitrary finite copies. Its own and socle maps
remain fixed. No common-arrow realization or Boundedness resolution follows.
No literature search, algebra computation, or data output was used.

# First self-extensions survive every positive filtered mixed construction

Date: 2026-10-27 16:26:44 JST
Agent: /root/structural_route; recorded by /root.
Root supplied the half-shift application to the new signed cross-block
construction of /root/dg_realization. Existing tensor-complex and fiber
calculations retain their named provenance below.
Status: proved/agent; not independently audited or owner-checked.
No new native computation or data file is used.

## 1. Result and exact scope

Work over Q, or a field extension of Q, with the recorded A-direction
ring R_A over D=Q[eps]/eps^2, its module U, and B=B8. Put

    R=R_A tensor_D B,          eps maps to v_B,
    M0=U tensor_D (B^p direct_sum L^q),

where p,q are nonnegative integers with p+q>0. All ring variables have
degree one. Initially all coefficient generators are in degree zero.
For any positive filtered algebra/module pair (R',M') whose associated
graded pair is (R,M0),

    dim Ext_(R')^1(M',M') >=43p^2+90pq+227q^2+1.          (1)

The ring may remain R; the assertion also permits a filtered change of
the ring. Every correction to multiplication and module action must
strictly increase the specified internal weights. There is no restriction
on the ranks, on the number of successive corrections, or on free/nonfree
cross blocks.

There is a second version adapted to genuine bidirectional coupling.
Shift the free coefficient generators to degree -theta, leave the L
generators in degree zero, and take any rational 0<theta<1. For any
positive filtered pair with this shifted associated graded module,

    dim Ext_(R')^1(M',M') >=43p^2+44pq+227q^2+1.          (2)

Rescaling weights makes the filtration integer-valued. In particular
theta=1/2 and p=q=1 gives the bound 315. The case p=0,q=1 gives 228,
and the displayed formula gives 227q^2+1 for arbitrary q when p=0;
no free summand is needed for positivity.

These are restrictions on associated graded pairs and a direction of
filtration. They do not assert that every rigid module over R admits
such a filtration, or that arbitrary changes of module preserve it.
Weight-zero, negative-weight, or mixed-sign changes are outside the
conclusion unless a specified filtration makes every correction positive.

## 2. The graded tensor-complex input

Let C=Hom_(R_A)(P_U,U), and let E be a graded complex representing
RHom_B(N,N), where N is the chosen coefficient module. The existing
construction gives a graded D-linear chain homotopy model

    RHom_R(U tensor_D N,U tensor_D N)=C tensor_D E.       (3)

Only its additive complex is used here, not an assertion of multiplicative
formality. The recorded minimal D-complex splits into

    C_free^0: generator polynomial 1+11t+4t^2,
    C_free^n: generator polynomial 8t^(1-n), n>=1,
    K: D*H --eps--> D*tau in cohomological degrees 0,1,
       internal degrees deg H=1, deg tau=0.              (4)

The free summands have zero differential. The grading in (4) follows
from the recorded fiber profile End_G(U)=(1,12,4) in degrees 0,1,2,
Ext_G^1(U,U)=k^9 in degree zero, and Ext_G^n(U,U)=k^8 in degree 1-n
for n>=2. The unique nonzero minimal differential removes one weight-one
generator in degree zero and one weight-zero generator in degree one.
Its explicit homogeneous chain equation is dH=eps*tau.

Thus this is an actual graded homotopy splitting of complexes of free
D-modules. It remains valid after tensoring with a nonflat E: tensoring
a chain homotopy equivalence preserves its explicit homotopies. No
replacement of K by its cohomology, and no flatness assumption on E,
is made.

For K tensor E, the long exact sequence gives, in each internal degree,
an exact sequence whose outside terms are

    coker(v_B: H^(n-1)(E) -> H^(n-1)(E)),
    t*ker(v_B: H^n(E) -> H^n(E)).                       (5)

Here the cokernel retains the ordinary internal grading, and t shifts
the kernel up by one, from the generator H. Formula (5) is a statement
about graded vector-space dimensions, not a chosen splitting of modules.

## 3. Coefficient End, Ext, and multiplication by v_B

Write P(t)=H_End_B(N)(t). Without shifts, the established coefficient
maps give

    P(t)=a+b*t+c*t^2,
    a=(p+q)^2,
    b=4p^2+8pq+12q^2,
    c=3p^2+6pq.                                       (6)

The four blocks contributing to (6) are

    Hom(B^p,B^p): p^2(1+4t+3t^2),
    Hom(B^p,L^q): pq(2+6t),
    Hom(L^q,B^p): pq(2t+6t^2),
    Hom(L^q,L^q): q^2(1+12t).

The regular-target Ext and projective-source terms vanish, so

    H_Ext_B^1(N,N)=9q^2,
    H_Ext_B^n(N,N)=8q^2*t^(1-n), n>=2.                 (7)

Multiplication by v_B kills every positive Ext group in (7). On End_B(N)
its ranks from degrees zero and one are respectively

    a,                 3p^2+2pq.                      (8)

For clarity, (8) follows directly from the existing map formulas.
On B_1, multiplication by v has rank three, with values vx,vy,vz.
On the two-dimensional top of L it is injective, with images
-alpha*w4 and w3, and it kills rad L. On Hom(L,B)_1 the basis
f=(v,y), h=(x,z) has images vf=(0,vy), vh=(vx,vz), which are
independent. Finally v times the scalar identity of L is nonzero,
while v kills the radical of End(L). These statements also show
that End_B(N) has no degree-zero v-annihilator.

Let A(t)=H_ann(v,End_B(N))(t) and Q(t)=H_(End_B(N)/v End_B(N))(t).
Combining (3)--(8) gives

    H_End_R(M0)=(1+11t+4t^2)P(t)+t*A(t),                (9)
    H_Ext_R^1(M0,M0)
       =9q^2(1+11t+4t^2)+8P(t)+Q(t)+9q^2*t.          (10)

In degree two, all summands come from

    8q^2*t^(-1)(1+11t+4t^2),
    72q^2,
    8t^(-1)*P(t),
    17q^2.                                            (11)

The last term is the combined cokernel/kernel contribution of K.
In particular Ext_R^2(M0,M0) has maximum internal degree one.

## 4. Unshifted dimensions

Equations (6)--(11) give the following exact table.

| Internal degree | dim Ext_R^1(M0,M0) |
|---|---:|
| 0 | 9p^2+18pq+18q^2 |
| 1 | 35p^2+70pq+215q^2 |
| 2 | 24p^2+52pq+36q^2 |

There are no other first-Ext weights. Also

    sum_(j<2) dim End_R(M0)_j=16p^2+32pq+24q^2.         (12)

Indeed its degree-zero part has dimension a and its degree-one part
has dimension b+11a; the possible t*A term starts in degree two.
The combined first-Ext dimensions in weights at least one are

    59p^2+122pq+251q^2.                               (13)

The total first-Ext dimension is 68p^2+140pq+269q^2. This agrees with
the existing pure free and pure nonfree specializations at p=1,q=0
and p=0,q=1, but no new finite computation is used as evidence here.

## 5. The shifted coefficient module

With free generators in degree -theta and L generators in degree zero,
the diagonal blocks in (6) are unchanged. The cross terms become

    pq*(2t^theta+6t^(1+theta)
         +2t^(1-theta)+6t^(2-theta)).                  (14)

At theta=1/2 these combine to 4pq*t^(1/2)+12pq*t^(3/2).
On each orientation of a cross block, multiplication by v has rank
2pq from its lower weight to its upper weight. The same formulas
(9)--(11) therefore still apply, with the modified P,A,Q.

The diagonal first-Ext terms have weights and dimensions

    0: 9p^2+18q^2,
    1: 35p^2+215q^2,
    2: 24p^2+36q^2.

The cross terms in first Ext are

    18pq at weight theta,
    18pq at weight 1-theta,
    52pq at weight 1+theta,
    52pq at weight 2-theta.                            (15)

Coincident weights are added. For 0<theta<1, the last two are strictly
between one and two, and the first two are strictly between zero and
one. The second-Ext maximum remains one: the cross contributions in
(11) have weights theta-1,-theta,theta,1-theta, all below one.

The sum of first-Ext dimensions in weights at least one is now

    59p^2+104pq+251q^2.                               (16)

The End contribution in weights strictly below two is

    16p^2+60pq+24q^2.                                (17)

To see the cross coefficient 60pq, the lower cross weights contribute
2pq each and their upper weights contribute (6+11*2)pq=28pq each
to (9). The shifted annihilator term has cross weights 2+theta and
3-theta, so it contributes nothing below two.

At theta=1/2, the full useful tables are particularly simple:

| Internal degree | dim Ext_R^1(M0,M0) |
|---|---:|
| 0 | 9p^2+18q^2 |
| 1/2 | 36pq |
| 1 | 35p^2+215q^2 |
| 3/2 | 104pq |
| 2 | 24p^2+36q^2 |

| Internal degree below 2 | dim End_R(M0) |
|---|---:|
| 0 | p^2+q^2 |
| 1/2 | 4pq |
| 1 | 15p^2+23q^2 |
| 3/2 | 56pq |

## 6. The finite-filtration argument

Use the normalized bar cochain filtration from the existing filtered
Ext theorem. For a pair whose multiplication and action corrections
strictly increase weight, its spectral sequence starts at

    E_1^(n,j)=Ext_R^n(M0,M0)_j

and every differential raises cohomological degree by one and strictly
raises internal weight. After clearing denominators, this is the usual
integer filtered-complex spectral sequence. Each cochain degree has a
finite filtration, so it converges to the associated graded of
Ext_(R')^n(M',M'). No uniform finite bound in n is needed.

Every first-Ext class of weight at least one has no possible outgoing
differential on any page: its target would have degree two and internal
weight strictly greater than one, where the initial page is zero by
(11) and its shifted version.

An incoming differential into these selected first-Ext pieces must
start in End of weight strictly less than two, since two is the largest
first-Ext weight. The total dimension that all such differentials can
remove is at most the initial dimension of these End pieces minus one.
The excluded dimension is the identity, which lifts to the actual
identity and is a permanent nonzero cycle. Each other source dimension
can be lost only once; summing over pages does not multiply this budget.

Subtracting (12) minus one from (13) proves (1). Subtracting (17) minus
one from (16) proves (2). The argument includes arbitrary positive-weight
cross corrections, including nonlinear interactions and simultaneous
ring corrections, because it depends only on the associated graded
Ext groups and the direction of the filtration.

## 7. Application to the new signed mixed family

/root/dg_realization has constructed an exact bidirectional perturbation

    Delta=s*Z+s^2*W+r*tau tensor (F+G),

where tau=C6 has internal degree zero, F is one of the maps f,h from L
to B, and G is a top-valued map B->L. This construction, its identities,
and its exactness retain that agent's provenance and are not audited here.
The [complete construction](2026-10-27-162644-two-sided-torsion-couplings.md) is recorded separately. Root observed that assigning the free coefficient generator degree -1/2
and the L generators degree zero makes

    deg F=deg G=1/2,
    deg Z=1, deg W=2.

Consequently every term of Delta strictly raises weight. Whenever the
reported construction has the specified associated graded seed, (2)
applies at every specialization of its parameters. For p=q=1 it gives

    dim Ext_R^1(M_(s,r),M_(s,r))>=315.

This is an all-parameter obstruction to rigidity for that filtered
family. It does not depend on evaluating its large presentation matrices
or on restricting to a pure-cone subfamily. The same bound applies to
arbitrary additional corrections of strictly positive weight.

There is a useful consequence for the full cross-extension spaces,
not just the displayed tau classes. Put A=U tensor_D B, with generators
shifted by -theta, and V=U tensor_D L normalized. Formula (15), with its
two orientations separated, says

    H_Ext_R^1(A,V)=18t^theta+52t^(1+theta),
    H_Ext_R^1(V,A)=18t^(1-theta)+52t^(2-theta).          (18)

Every weight here is positive. Suppose V_s is any positive filtered
deformation of V, including the previously constructed pure-cone
specialization. The cross filtered Ext spectral sequences imply that
Ext_R^1(A,V_s) and Ext_R^1(V_s,A), with their induced filtrations,
remain supported in the respective positive weights of (18). Their
dimensions may drop, but no new nonpositive weight can appear as a
subquotient of the initial page. Thus the entire cross first-Ext spaces
admit representatives in positive bar-cochain filtration. This is
compatible with /root/canonical_engineering's newly reported dimensions
69 in each orientation at the nonzero pure-cone specialization; those
finite dimensions are not needed for the implication from (18).

This first-order assertion does not say that an arbitrary integration
of those tangent directions must keep every higher correction positive.
If it does, the uniform bound (2) applies. If it changes the leading
graded module or uses nonpositive higher corrections, that new step
requires a separate argument.

## Canonical implications and remaining scope

The positive direction is essential. For the unshifted seed, the highest
first-Ext weight two has dimension 24p^2+52pq+36q^2, and second Ext in
weight one has dimension 24p^2+48pq+32q^2. A weight-minus-one differential
could connect these spaces. With the half shift, the corresponding
second-Ext weight-one dimension is 24p^2+32q^2. Thus the previously
protected upper first-Ext piece has an immediate possible target once
negative corrections are allowed. This is a statement of available
source and target spaces, not a claim that a nonzero differential or a
rigid module has been constructed.

Weight-zero changes also alter the leading graded module and hence the
initial page. A hypothetical rigid module need not have the displayed
associated graded module under any of these filtrations. The theorem
closes the entire specified positive filtered route, including the new
signed mixed family, but does not settle every module over R.

## Provenance of the inputs

* The coefficient End/Hom and all-degree Ext formulas are in
  [the recorded input](2026-10-27-135032-endomorphisms-and-self-extensions-of-the-nonreflexive-input.md)
  and `2026-10-27-145619-free-and-nonreflexive-coefficient-summands.md`.
* The fiber End profile (1,12,4), first Ext, and high Ext weights are
  in [the isotypic and cross-Ext note](2026-10-27-142129-bounded-fiber-extensions-and-isotypic-lifts.md),
  especially the complete cross-Ext profile. These retain
  /root/canonical_engineering provenance.
* The exact C decomposition, tensor-resolution comparison, and homogeneous
  equation dH=eps*tau are in
  [the recorded input](2026-10-27-152939-nonsplit-products-and-the-nonflat-coefficient-complex.md).
* The spectral-sequence setup is the root constructing proof in
  [the recorded input](2026-10-27-131022-first-ext-under-filtered-deformations.md).
  Section 6 extends its choice of protected weight to all first-Ext
  weights at least one, using the sharper actual second-Ext support.
* Root supplied the half-shift assignment for the new bidirectional
  family, constructed by /root/dg_realization. Section 7 uses those
  construction facts conditionally as stated and adds the new uniform
  obstruction; it does not supply or audit their chain identities.

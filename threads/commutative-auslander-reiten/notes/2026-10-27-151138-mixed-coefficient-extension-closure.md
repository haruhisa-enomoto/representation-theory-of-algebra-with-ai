# Mixed extensions of the positive JS syzygy family

Date: 2026-10-27 15:11:38 JST
Agent: /root/structural_route; recorded by /root
Status: proved/agent; not independently audited or owner-checked.
No new computation is used.

## 1. The coefficient family and the result

Let k contain alpha of infinite multiplicative order, and put

    B=k[v,x,y,z]/(v^2,z^2,xy,vx+alpha*xz,vy+yz,
                 vx+y^2,vy-x^2).

For s>=1 write L_s=L_(alpha^s), using the column presentation

    L_a=coker [[v,y],[a*x,z]].

The following source inputs are used at their existing status,
without a new audit:

* B has Hilbert function (1,4,3), with m^3=0.
* L_s is normalized to degrees zero and one, with dimensions (2,6),
  and rad L_s=soc L_s=(L_s)_1.
* Omega L_s=L_(s+1)(-1), and each positive minimal resolution is
  linear of rank two in every degree.
* Ext_B^i(L_s,B)=0 for every i>0.
* Hom_gr(L_s,L_t)=k if s=t, and is zero otherwise.

Their complete proofs/provenance are in
[the mixed-syzygy calculation](2026-10-27-135743-mixed-syzygy-extensions-and-obstructed-coefficient-lifts.md)
and the underlying JS source identified there. They apply over any
field with the infinite-order parameter, including F2(alpha).

Let W be the class of graded modules obtained by finite degree-zero
extensions of the normalized L_s. Its objects have a grading in
degrees zero and one. Forgetting the grading is understood when
writing an ordinary module isomorphism.

**Classification theorem.** If X has a finite ordinary filtration
with n factors drawn from {L_s:s>=1}, then

    X = B^(2f) direct_sum W_0,                       (1)

where W_0 belongs to W and has filtration length n-2f. In particular
every nonprojective indecomposable summand of X is annihilated by
m^2. There is no genuinely nonfree three-layer module obtained by
arbitrary finite mixing of these syzygies through extensions.

Moreover W is closed under ordinary direct summands up to
isomorphism. Hence the additive closure of the entire extension
family is precisely the modules B^p direct_sum W_0 with p>=0 and
W_0 in W. The even free rank in (1) concerns the unsplit filtration
class itself; allowing direct summands permits arbitrary p.

## 2. The normalized family behaves as simple objects under degree-zero maps

We first prove the only filtration lemma needed in the classification.
For W_0 in W, every nonzero degree-zero map

    f:L_s -> W_0

is injective and has cokernel in W.

Induct on the filtration length of W_0. Choose an exact graded
sequence 0->W'->W_0->L_t->0. If the composite L_s->L_t is nonzero,
the source Hom formula makes it an isomorphism. Thus f splits,
and its cokernel is isomorphic to W'. If the composite is zero,
f factors through W'. Induction gives its injectivity and a
cokernel W'/f(L_s) in W. The exact sequence

    0 -> W'/f(L_s) -> W_0/f(L_s) -> L_t -> 0

then proves the result. This is the elementary graded-semibrick
argument; no claim that the L_s are simple in the whole ambient
module category is being made.

Each W_0 of filtration length h has

    H_(W_0)=2h+6h*t,       rad W_0=soc W_0=(W_0)_1.   (2)

The radical assertion follows by induction from the old radical
and the quotient radical. A degree-zero socle vector would project
to one in the quotient L_t, hence lie in the previous stage, where
it is zero. Regular-target Ext vanishing is also preserved by
extensions, so Ext_B^{>0}(W_0,B)=0.

## 3. A single extension by a filtered two-layer module

Consider an arbitrary ordinary extension

    0 -> W_0 -> X -> L_s -> 0.                       (3)

Represent it as the pushout of the free cover

    0 -> Omega L_s -> B^2 -> L_s -> 0

along a map psi:Omega L_s->W_0. Identifying Omega L_s with
L_(s+1)(-1), the possible internal degrees of psi are only -1
and zero: its source is generated in degree one and its target
is supported in degrees zero and one. In terms of the normalized
ungraded L_(s+1), write

    psi=phi+eta,

where phi has degree zero and eta has degree one. The map eta
takes the top into (W_0)_1 and kills the source radical.

If phi=0, the original map Omega L_s->W_0 has degree zero.
Its pushout is a homogeneous degree-zero extension of the
normalized modules, so X belongs to W.

Suppose phi is nonzero. By Section 2 it is injective, with
Q=coker phi in W. Its map on degree-zero parts is injective.
Choose a k-linear map theta:(W_0)_0->(W_0)_1 whose restriction
to phi((L_(s+1))_0) is eta composed with the inverse of that
restriction of phi. Extend theta by zero on (W_0)_1.

Every such top-to-socle map is B-linear, since m kills (W_0)_1.
Also theta^2=0. Therefore id+theta is an automorphism and

    psi=(id+theta) phi.

Changing the identification of the extension kernel by this
automorphism does not change the middle module. We may therefore
use phi alone in the pushout. Since phi is injective, the same
pushout gives an exact sequence

    0 -> B^2 -> X -> Q -> 0.

It splits because Ext_B^1(Q,B)=0. Consequently

    X = B^2 direct_sum Q.                           (4)

This proves the complete dichotomy for (3): either it is a
normalized two-layer extension, or it splits off B^2 and removes
one normalized L-factor from W_0. The argument includes every
addition of the degree-one map eta, not just homogeneous extension
classes.

## 4. Induction for arbitrary mixed filtrations

Suppose a preceding filtration stage is B^(2f) direct_sum W_0.
In an extension by the next factor L_s, the component with kernel
B^(2f) splits because Ext_B^1(L_s,B)=0. It remains to analyze
(3). Its first alternative adds one normalized factor to W_0;
its second alternative is (4), adding two free summands while
removing one factor from W_0. In both cases the total factor count
satisfies n=2f+length_W(W_0). This proves (1).

The two-layer summand cannot contain a nonzero free B-summand,
since m^2 W_0=0 but m^2 B is nonzero. Thus the free part in (1)
is the maximal projective summand. In particular no unrecognized
free piece is needed to state the nonfree three-layer exclusion.

## 5. Ordinary summand extraction does not escape the class

First, the graded filtration class W is closed under kernels,
images and cokernels of degree-zero maps between its objects.
One can prove this directly by induction on the source filtration.
For its first factor S=L_s, the restriction of a map f either
vanishes, or is injective with filtered cokernel by Section 2.
In the first case descend f to the quotient by S. In the second
case descend it to the quotients by S and f(S). The elementary
kernel/image/cokernel exact sequences, together with induction,
give the assertion. In particular graded idempotent images lie
in W.

For an ordinary endomorphism of W_0, the only possible internal
degrees are zero and one. The degree-one part I consists of
top-to-socle maps and satisfies I^2=0. Write an ordinary idempotent
as e=e_0+h, with h in I. Then e_0 is a graded idempotent and

    e_0 h+h e_0=h,
    e_0 h e_0=0=(1-e_0)h(1-e_0).

Set u=(1-e_0)h e_0-e_0h(1-e_0). A direct multiplication, using
I^2=0, gives

    (1+u)e_0(1-u)=e.

Hence the ordinary image of e is isomorphic to the graded image
of e_0, and belongs to W. This proof works in characteristic two
as well. Combining it with Krull--Schmidt and the absence of free
summands in W proves the summand assertion after (1).

## 6. Constant linear resolutions and uniform cross-Ext

An object W_0 of normalized filtration length h has a linear
minimal resolution of rank 2h in every degree. This follows from
the graded horseshoe construction. Each factor's ith free term
is B(-i)^2; degree-zero extensions give horseshoe terms B(-i)^(2h).
All differential entries have degree one, so the resulting
resolution is minimal. No cancellation or extrapolation from a
finite prefix is used.

Let W_0,V_0 in W have respective filtration lengths h,l>0.
Each term of Hom_B(P(W_0),V_0) has dimension

    (2h)(8l)=16hl.

Every differential kills radical-valued maps, since the source
differential has entries in m and m^2 V_0=0. Its image is
therefore controlled by the top-valued subspace of dimension
(2h)(2l)=4hl. Consequently, for every n>=1,

    dim_k Ext_B^n(W_0,V_0) >=16hl-4hl-4hl=8hl.       (5)

The same formula applies to the nonfree parts after adjoining
arbitrary free summands: Ext_B^{>0}(W_0,B)=0 and projective sources
contribute no positive Ext. Thus every two modules in the additive
extension class with nonzero nonfree parts have nonzero cross-Ext
in every positive degree.

These bounds are parameter-uniform and include F2(alpha). No
finite-field specialization or native calculation is needed.

## Canonical implications

The proposed extension engineering does not produce a genuinely
new nonfree three-layer regular-Ext-zero coefficient module.
All positive-syzygy extensions, including arbitrary mixtures,
ordinary nongraded extension classes and subsequent summand
extraction, remain free plus the normalized two-layer family above.

Equation (5), together with [eventual Ext descent](2026-10-27-151045-eventual-ext-descent-without-coefficient-freeness.md), excludes self-orthogonal outputs with a nonzero nonfree coefficient part over every finite B-free nonnegatively graded commutative R with R_0=B. Ordinary rigid modules become gradable after extending the field, and the same filtration class and bound persist under that extension. The separate descent argument keeps its own constructing provenance.

More explicitly, root's subsequent eventual-self-Ext descent says
that for a finite B-free nonnegatively graded algebra R with
R_0=B and a finite graded R-module M,

    Ext_R^{>>0}(M,M)=0 implies Ext_B^{>>0}(M,M)=0.

Using that constructing-agent result, every such M whose
B-restriction is B^p direct_sum W with W nonzero in our class is
excluded even from eventual self-orthogonality: (5) supplies a
positive lower bound in every degree. The pure B-free endpoint
W=0 requires the separate coefficient-free/fiber arguments and
is not excluded by this cross-Ext calculation alone.

This does not classify every B-module with regular-target Ext
vanishing. A new coefficient input must leave the additive
extension closure of these positive L_s, or a coupled-ring attack
must use an operation outside the particular graded setting of
the relative-bar obstruction. No universal ARC conclusion follows.

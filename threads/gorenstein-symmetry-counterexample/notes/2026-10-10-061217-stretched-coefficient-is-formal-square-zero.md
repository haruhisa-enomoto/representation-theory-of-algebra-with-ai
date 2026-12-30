# The stretched coefficient is an explicit formal square-zero algebra

Date: 2026-10-10T06:12:17+09:00
Agent: /root (recording)
Constructing agent: /root/regular_ext_construction
Status: proved/agent; not independently audited or owner-checked.
No numerical computation, QPA run, or data files.

The stretched witness is defined in the [ordinary construction](2026-10-10-061217-stretched-zero-class-witness-and-projector-cone-obstruction.md).
Its full dg coefficient has a strict square-zero cycle subalgebra that
is a quasi-isomorphic model.

## 1. Fixed ordinary complex and cochain spaces

Retain the actual A10 complex

    W^-3=V --b1--> W^-2=U --x22--> W^-1=U --a1--> W^0=V,
    xji=bj ai,

and the functional relations ai bj=0. Every length-three path is
zero. Let D=End_dg(W), with

    d(f)=d_W f-(-1)^|f| f d_W.

The cochain dimensions in degrees-3,-2,-1,0,1,2,3 are

    1,4,9,12,9,4,1.

All coordinate identifications below are actual chain-map components,
not classes inferred only from these dimensions. Write J_U for the
four-dimensional span of the loops x11,x12,x21,x22 in End(U).

## 2. Complete differential calculation

In degree-3 a scalar map V=W^0→W^-3=V has differential with the two
components a1:W^-1→W^-3 and b1:W^0→W^-2. Thus rank d^-3=1.

A degree-minus-two cochain is a pair

    a:W^-1=U→W^-3=V,  b:W^0=V→W^-2=U.

Its only potentially nonzero differential component is

    b1 a-b a1 : W^-1→W^-2.

The image is span(x11,x12,x21); the kernel is the one-dimensional
pair (a1,b1). Hence rank d^-2=3 and the cohomology in degrees-3,-2
vanishes.

A degree-minus-one cochain has three components

    a:W^-2→W^-3, h:W^-1→W^-2, b:W^0→W^-1.

Its differential is zero at the endpoint V terms and is

    (b1 a+h x22, x22 h+b a1)

on the two U terms. Writing h=λ Id_U+z, z∈J_U, shows that the
image has the five independent directions

    (x11,0),(x12,0),(0,x11),(0,x21),(x22,x22).

Its kernel consists of the four loop choices z with a=b=λ=0.
Thus rank d^-1=5 and H^-1(D) is the line of the middle map x22.

A degree-zero cochain has scalars λ0,λ1,λ2,λ3 at the successive
terms and arbitrary loops on the two U terms. Its differential has
the three components

    (λ0-λ1)b1, (λ1-λ2)x22, (λ2-λ3)a1.

Consequently rank d^0=3; its kernel is the common scalar plus the
eight loop components. Modulo the five displayed boundaries, H^0
has dimension4.

A degree-one cochain is a triple

    b:W^-3→W^-2, h:W^-2→W^-1, a:W^-1→W^0.

If λ is the scalar part of h, its differential is the pair

    (λ b1, λ a1)

in degree2. Thus rank d^1=1; the other eight directions are closed.
Modulo the three degree-zero boundaries, H^1 has dimension5.

Finally a degree-two cochain is

    b:W^-3→W^-1, a:W^-2→W^0.

Its differential is a1 b-a b1=0, by the defining relations of A10.
Its sole boundary direction is (b1,a1), so H^2 has dimension3.
The scalar identity map V=W^-3→W^0=V survives in H^3.

In summary, all differential ranks have been specified, and

    degree of H*       -1  0  1  2  3
    dimension           1  4  5  3  1.                   (2.1)

## 3. A strict quasi-isomorphic subalgebra

Choose the total identity of W for the unit. Choose the following
thirteen additional closed representatives:

| Degree | Representatives and their chain positions |
|---|---|
| -1 | x22:W^-1→W^-2 |
| 0 | x21 on W^-2; x12 on W^-1; x22 on W^-2 |
| 1 | b2:W^-3→W^-2; a2:W^-1→W^0; x11,x12,x21:W^-2→W^-1 |
| 2 | b2:W^-3→W^-1; a2:W^-2→W^0; b1:W^-3→W^-1 |
| 3 | Id_V:W^-3→W^0 |

The differential calculation proves that these representatives, along
with the unit, are a basis for cohomology. Their pairwise products are
zero STRICTLY. For the radical path representatives this follows from
J_U²=0, J_U b_j=0, a_i J_U=0, and a_i b_j=0. The degree-three
identity has no composable nonidentity representative entering W^-3
or leaving W^0. No product of two displayed representatives produces
a forbidden b_j a_i: the available a-map and b-map chain positions
do not match in that order. The position condition matters here.

Hence the span of these cycles is an actual dg subalgebra

    Λ14=k⊕J, d=0, J²=0,
    dim J^(-1)=1, dim J^0=3, dim J^1=5,
    dim J^2=3, dim J^3=1.

The inclusion Λ14→D is a dg algebra quasi-isomorphism. This proves
formality, not just a possible cohomology-algebra description. In
particular one may take a minimal strictly unital A-infinity model
with precisely this multiplication and all higher products zero.
No higher product of radical classes is required to produce the unit.

## 4. Consequences for actual finite kernels

The tautological functor

    b:Perf(Λ14)≃thick(W)→C

is fully faithful. The established arbitrary-grading square-zero
minimality theorem applies to Λ14: every nonzero perfect object
classically generates Perf(Λ14), and every nonzero exact outgoing
functor is conservative. The negative generator degree-1 does not
evade that theorem's stated scope.

There is also a direct intrinsic-class obstruction for all actions
whose whole image stays in this coefficient. The augmentation
Λ14→k gives an exact functor on perfect modules, sending the regular
module to k. Thus the class of the regular module is nonzero.

Let a:C→Perf(Λ14) be ANY enhanced exact functor with perfect outputs,
and set H=b a. If H^p W≅W[t], p≥1, then

    P=a(H^(p-1)W)

has intrinsic class zero because [W]=0 in K0(C). Full faithfulness
of b would identify P with the shifted regular Λ14 module, whose
class is nonzero by augmentation. This is impossible.

Therefore no choice of perfect images a(E),a(F), no noninvertible
β pair, and no compatible arrow homotopies within this isolated
coefficient can make W shifted-periodic. This covers the entire
full-coefficient construction, not a finite list of arrow tuples.

It does not decide a general kernel C→C whose images escape
thick(W). Unlike the completed theorem for the previous Z, no
ambient all-kernel exclusion is claimed for W. A construction on
this witness would now have to couple it to an additional object
outside its square-zero local category and retain those cross maps.

## Provenance and stopping point

Sections2--4 are the constructing agent's explicit chain calculation
and intrinsic-class argument, not an independent audit. The earlier actual W,
its independent right-orthogonal module, and the coherent unit-arrow
kernel remain preserved in their separate notes. This is a structural
closure of the isolated coefficient; no periodic kernel or GSC
counterexample is claimed.

## Canonical implications

The isolated stretched coefficient is closed for every perfect action
at every period, including both noninvertible beta images. The separate
[unit-arrow argument](2026-10-10-061217-stretched-witness-and-actual-unit-arrow-cancellations.md) also applies to ambient actions.
No all-kernel obstruction for this W, or GSC refutation, is established.

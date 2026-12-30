# A compact Koszul object meeting the degree-four detector

Date: 2026-10-10T02:01:51+09:00
Agent: /root/regular_ext_construction; record assembled by /root
Status: `proved/agent`; not independently audited or owner-checked.
There is no expanded cone, endomorphism algebra, or QPA allocation.

There is an explicit nonzero compact object Z in the proper subcategory
thick(rE) of the Liu–Shen phantom on which every degree-four Hochschild
class acts by zero. Thus the new characteristic-action condition can be
met without generating the whole phantom.

The same construction cannot supply a second-Serre periodic witness:
it still generates thick(rE), and S²(rE) does not belong to that
subcategory. This latter statement follows from a minimal-free-model
lemma, not a new endpoint computation. Odd-degree classes require
different treatment: a finite cone need not annihilate their actions.

## 1. The explicit small dg coefficient

Use the original right-orthogonal phantom P, its intrinsic Serre functor
S, and X=rE. The existing exact self-Hom calculation is

    End*(X)=k⊕V_3⊕V_4⊕V_5,
    dim(V_3,V_4,V_5)=(100,239,140),       k=Q.

All products of two positive-degree elements are zero by degree. A
strictly unital minimal A-infinity model has no higher products either:
an n-ary product of radical inputs would have degree at least
3n+2−n=2n+2>5 for n≥2. Consequently the dg endomorphism algebra is
formal, with model

    A_X=k⊕V,       V=V_3⊕V_4⊕V_5,       V²=0,       d=0.    (1)

This is a 480-dimensional graded-commutative dg algebra. Derived Morita
identifies Perf(A_X) with C=thick_P(X), sending A_X to X. A chosen
formality quasi-equivalence specifies this embedding; all maps below
are defined in the explicit model (1) and then transported by it.

C is a proper subcategory of P. Indeed its augmentation A_X→k gives an
exact functor Perf(A_X)→Perf(k) sending A_X to k. Thus [A_X] is nonzero
in K_0(Perf(A_X)), whereas K_0(P)=0. If C were P this would be a
contradiction. The argument does not assume injectivity of the K_0 map
for an arbitrary proper inclusion.

The X self-Hom calculation and its nonperiodicity are existing inputs
from canonical note
[the projected-seed note](2026-10-10-010700-projected-seed-has-no-shifted-second-serre-period.md).
The present formality argument and constructions retain that provenance.

## 2. What a nilpotent Koszul cone does

Let η:Id→[d] be a central enhanced natural transformation and assume
η^n=0. For every compact Y,

    thick(Cone(η_Y))=thick(Y).                          (2)

One inclusion is immediate. The octahedral filtration of Cone(η_Y^n)
has factors which are shifts of Cone(η_Y). Since η_Y^n=0, this iterated
cone is Y[1]⊕Y[nd], and gives the reverse inclusion. Finite iteration
of such cones continues to preserve exactly the same thick category.

Action annihilation is a separate issue. The triangle of η and
naturality imply η_(Cone η)²=0, but not in general η_(Cone η)=0.
For example, writing the triangle Y→Y[d]→C→Y[1], naturality makes
η_C vanish after precomposition with Y[d]→C and after postcomposition
with C[d]→Y[d+1]. The first vanishing factors η_C through C→Y[1],
and the second makes its square zero. Section5 gives an odd-degree
example where the original action remains nonzero on every nonzero
perfect object.

## 3. An actual compact object annihilating HH^4

For the normalized Hochschild cochains of (1), a cochain of arity n
and total degree q has output degree at least q+2n on radical inputs.
For q=4 or5 and n≥1 this exceeds the highest algebra degree5. Therefore

    HH^4(A_X)=V_4,       HH^5(A_X)=V_5.                 (3)

These identifications are by arity-zero multiplication classes. Their
Hochschild differentials and boundaries vanish: the algebra differential
is zero, arity-zero elements are graded central, and no positive-arity
cochains of these total degrees exist.

Choose a basis v_1,...,v_239 of V_4. Define the finite dg A_X-module

    K=A_X⊗Λ(e_1,...,e_239),
    |e_i|=3,       d(e_i)=v_i,       d|_(A_X)=0,          (4)

with differential extended as a graded derivation. The e_i are odd and
the v_i even, so the exterior relations are preserved. This defines
the actual differential and multiplication operators; no rank or
existence-only extension is substituted for a map.

K is finite semifree, of rank2^239 over A_X, and is not expanded in
memory. Multiplication by e_i is a degree-three A_X-linear homotopy
with graded sign convention, and satisfies

    d m_(e_i)+m_(e_i) d=m_(v_i).                        (5)

Thus each v_i acts by zero in the derived category of A_X. The
restriction of any class in HH^4(P) to C is a class in HH^4(A_X)=V_4,
so every such global class has zero characteristic component on the
image Z of K in P.

K is nonzero: its derived base change to k is the nonzero finite complex
Λ(e_1,...,e_239) with zero differential. It is an iteration of the
mapping cones of v_i:Y[−4]→Y. Since v_i²=0, (2) gives

    thick_(Perf A_X)(K)=Perf(A_X),
    thick_P(Z)=C,       Z≠0.                            (6)

This is a positive finite construction meeting the q=4 characteristic
detector. It does not construct an α:Id→S²[−4] that is invertible on Z.

## 4. A minimal-free lemma and the second-Serre obstruction

Lemma. Let A=k⊕V be a finite-dimensional graded dg algebra with zero
differential, V²=0, and V supported in degrees at least2. If a nonzero
T in Perf(A) satisfies

    Hom(T,T[j])=0 for j<0,       End(T)=k,

then T is a shift of the regular module A.

Here is a finite minimal-model proof, including retracts. A finite
semifree model can have its scalar unit differential entries cancelled,
leaving a finite graded-free model whose differential has entries in V.
For a perfect retract, represent its homotopy idempotent on such a
model. Modulo matrices with entries in V it is a genuine idempotent.
The defect of the original idempotent is a boundary and belongs to
that square-zero ideal. Idempotent lifting in a square-zero ideal
corrects it polynomially to an actual chain idempotent; the correction
is homotopic to zero. Its image is a finite graded projective module,
hence graded free over the graded-local algebra A. Its differential
still has entries in V. Thus T has a finite minimal graded-free dg
model.

Let a_min,a_max be the smallest and largest degrees of its free
generators. Every differential entry of positive algebra degree at
least2 strictly lowers the degree of the free generator to which it
points. If a_min<a_max, the A-linear map that sends one generator of
degree a_max to one of degree a_min by the scalar1, and all other
generators to zero, is a closed endomorphism of negative degree
a_min−a_max. It is closed because no differential leaves a smallest
generator or enters a largest generator. It is not a boundary: every
boundary has all matrix entries in V. This contradicts negative-Hom
vanishing.

All generator degrees therefore coincide. The minimal differential is
zero, and the degree-zero endomorphism ring is Mat_s(k), where s is the
number of generators. End(T)=k forces s=1, proving the lemma.

Apply this to A_X. If S²X belonged to C, its corresponding perfect
A_X-module would have the same graded self-Homs as X: no negative
self-Homs and End^0=k. The lemma would force S²X=X[t] for some t.
The existing nonperiodicity theorem excludes every such t. Therefore

    S²X does not belong to thick(X).                    (7)

In particular C is not even forward invariant under S². Since Z in
(4) generates C, an inclusion S²Z∈C would imply S²C⊂C and contradict
(7). Consequently

    S²Z∉C,

and Z cannot be a second-Serre periodic witness of any shift. The same
conclusion holds for every finite nilpotent-Koszul modification of X
which retains thick(X), not merely for the explicit degree-four K.

## 5. The odd-degree action cannot be killed this way

There is a sharper distinction for degree5 over k=Q. Fix a nonzero
v∈V_5. Its multiplication class acts nontrivially on every nonzero
perfect A_X-module.

Choose a linear complement of kv in V and quotient A_X onto

    B=k⊕kv=Λ(v),       |v|=5.

A nonzero perfect A_X-module has a finite minimal free model as in
section4. Base change gives a finite minimal free B-module with the
same nonzero number N of free generators. It is semifree because its
differential strictly lowers generator degrees, and remains nonzero
after derived tensor with k. If v acted null-homotopically before
base change, it would do so on this B-model.

Write the B differential as vD, where D is a scalar matrix between
generator degrees differing by4. A null-homotopy for multiplication
by v would have degree4. Let H be its scalar part. Its v-valued part
does not contribute because v²=0. Since the homotopy degree is even,
the homotopy equation is

    DH−HD=Id_N.

Taking the ordinary matrix trace gives 0=N in Q, a contradiction.
This proof concerns actual homotopies, not merely the induced action
on cohomology. A single cone of multiplication by this odd v is already
an example where v acts by zero on cohomology but not by zero in the
derived category.

By (3), a nonzero value of the characteristic restriction

    HH^5(P) → Ext^5_P(X,X)=V_5                          (8)

would represent precisely one of these multiplication classes on C.
It would therefore act nontrivially on every nonzero object of C.
The previous characteristic-action detector would then exclude every
nonzero object of C from being a point where any α:Id→S²[−5] is
invertible, without requiring that object to generate C.

This last conclusion is conditional on a nonzero map (8). The two
140-dimensional spaces are not identified by their dimensions. The
actual restriction/evaluation map remains to be computed from the
ambient projector or the normal Hochschild complex. No nonvanishing
claim about (8) is made here.

## 6. Construction scope and the next missing ingredient

The explicit object (4) answers the limited action-annihilation question
positively and stays in a proper compact subcategory. Equations(6)–(7)
show why that operation alone cannot repair Serre closure. A successful
finite closure starting from X must add a compact object outside C,
such as an actual Serre translate, with its full mixed Hom data retained.

The adjoint strand's separate70-dimensional NF/F calculation illustrates
why simply adjoining its restricted coefficient module is insufficient:
restriction need not remain fully faithful on an enlarged compact
subcategory. No argument from that strand is used as a proof of (7),
and no global nonexistence theorem for finite Serre-stable closures is
asserted.

All constructions here use finite formulas over the 480-dimensional
formal coefficient, not an expansion of the whole phantom generator or
of the2^239-dimensional free-basis set. The fixed exact projection maps
and formality equivalence determine their images in the phantom.

## Canonical implications

Claim41 records the finite minimal-free rigidity theorem and its consequence
S²(rE)∉thick(rE). The displayed rank2^239 Koszul object is nonzero and
satisfies the degree-four characteristic-action condition, but cannot
supply a Serre-periodic witness. The degree-five restriction map remains
uncomputed; its stated implication is conditional, not an established
nonvanishing result. No GSC counterexample is obtained.

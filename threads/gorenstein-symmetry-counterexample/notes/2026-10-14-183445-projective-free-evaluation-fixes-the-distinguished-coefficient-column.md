# Projective-free evaluation fixes the distinguished coefficient column

Date: 2026-10-14T18:34:45+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: LEFT modules in the evaluated source over F₂(q). This determines
one column of the coefficient's projective-free class, not the whole
bimodule or any finite regular dimension.

## 1. Result and retained source

Use the [controlled coefficient](2026-10-14-113757-controlled-tachikawa-coefficients-and-projective-free-bounds.md)
F_* over E=T_0⊗T_0, where T_0=C⋉DC and C is the ten-dimensional seed over
k=F₂(q). Set B=C⊗C, X=s⊗s, and p=(f,f). The actual dimension class is

    dimmat F_*=6T+T H_*T,
    H_*=[[1,1,1,0],[1,0,0,2],[1,0,0,2],[0,2,2,-2]],

with T=Cartan(E)=16K in vertex order (e,e),(e,f),(f,e),(f,f).
The source's actual two twist maps and their evaluated classes are retained.
We prove:

    F_*⊗_E X is projective-free as a LEFT E-module,
    dimvec(F_*⊗_E X)=(96,64,64,38)^t.                 (1)

Consequently, if F_*=F_min⊕P_P is its decomposition into the
projective-free E-bimodule part and projective bimodules, then

    P_(i,p)=0 for every i,
    H_min(-,p)=(0,2,2,-2)^t.                         (2)

The statements are over F₂(q), not extrapolations from a finite-field run.
The full matrix H_min and its other columns remain undetermined.

## 2. An induction test for projective summands

For this paragraph C may be any split basic finite-dimensional algebra.
Put B=C⊗C and E=(C⋉DC)⊗(C⋉DC), with the natural inclusion B⊂E.
For any finite left B-module V,

    V has no projective B-summand
    ==> E⊗_B V has no projective E-summand.            (3)

Indeed E has a B-bimodule summand DC⊗DC=DB. Its symmetric socle is exactly
D(B/rad B) inside that summand. The natural vector-space duality

    D(DB⊗_B V)=Hom_B(V,B)

pairs an element ε_i*⊗v, with ε_i* a primitive-vertex functional, with a
map h by evaluating ε_i*(h(v)). If h(V) were not contained in rad B, some
projection h:V→Bε_i would be onto its simple top and therefore onto Bε_i.
That surjection splits, contradicting the projective-freeness of V.
Thus every ε_i*⊗v is zero.

The socle of E consequently annihilates E⊗_B V. Over the symmetric algebra
E this is equivalent to projective-freeness: a map from an indecomposable
projective nonzero on its essential simple socle is injective and splits.
This proves (3). Applying it to the projective-free part of V also shows
that induction creates no additional projective summands beyond those
induced from projective summands of V itself.

This is induction of an ACTUAL module over the full tensor algebra. It
is not tensor product of two independently compressed stable modules.

## 3. The small evaluated complex, with its maps

Use the left-simple resolution from the
[signed seed](../../auslander-reiten-counterexample/notes/2026-10-07-202606-signed-seed-and-lifting-obstruction.md).
In characteristic two, write ℓ_i=x-q^i y. Its projectives are

    P_0=Cf,       P_i=Ce for i≥1,
    d_1=right multiplication by u,
    d_(i+2)=right multiplication by ℓ_i.

Tensor the two ACTUAL resolutions to obtain P_•^B→X. Inducing gives

    K_i=E⊗_B P_i^B,       I_X=E⊗_B^L X.

The inherited source calculation, or the displayed one-factor resolution
and Künneth, gives

    H_0(I_X)=X, H_2(I_X)=X², H_4(I_X)=X,
    H_i(I_X)=0 otherwise.

There are no signs to insert in the tensor differential in characteristic
two. The terms needed below have types

    K_2: (2,0),(1,1),(0,2),
    K_3: (3,0),(2,1),(1,2),(0,3),

where (a,b) labels the factor resolution degrees, not E-vertices.
For example K_2 has one projective of each type (e,f),(e,e),(f,e).

Set I^0=Ep, and let

    I^1=E(e,f)⊕E(f,e),
    w:I^0→I^1,       w=(right(t⊗1), right(1⊗t)).

This is the first injective differential for X: in one factor the map
T_0 f→T_0 e given by right t has kernel the f-socle, and its image is
essential. Tensoring these actual maps shows ker w=X and that I^1 is
the injective envelope of I^0/X.

Define a:K_4→I^0 to be right multiplication by v⊗v on its (2,2) summand
and zero elsewhere. The seed identities give ℓ_1v=0, so a d_5=0.
This map is nonzero on H_4: in one factor its degree-two class is
represented in DC by v*, and v* v=f*. Thus it sends the tensor class to
the socle generator f*⊗f* of I^0.

Define b:K_3→I^1 by the two components

    (1,2)→E(e,f): right(y⊗v),
    (2,1)→E(f,e): right(v⊗y),

and zero on the other components. The identities

    ℓ_0 y=qz=vt,       ℓ_1v=0

give b d_4=w a, where composition here means the indicated maps applied
from right to left. Hence the matrix

    D:K_3⊕I^0→K_2⊕I^1,
    D(x,y)=(d_3x,bx-wy)                              (4)

is the third controlled cosyzygy map. More explicitly, starting with
N_0=im d_5⊂K_4, set N_1=K_4/N_0. The map (d_4,a) embeds N_1 into
K_3⊕I^0 because its only possible kernel is H_4, on which a is injective.
The kernel of (4) is exactly that image: H_3(I_X)=0 permits lifting its
first component through d_4, after which ker w=X removes the remaining
error. Therefore

    N_3=coker D

represents I_X[-2] in the stable category of E. These are the same
controlled-cosyzygy operations as before, now on an evaluated complex,
with all entries specified.

## 4. Projective-freeness of N_3

Every entry of (4) belongs to B. Let D_B be that matrix between the
corresponding B-projectives and put V=coker D_B. Right exactness gives
an actual identification

    N_3=E⊗_B V.                                     (5)

We show that every B-map V→B has radical image. Lift such a map to the
projective target P_2^B⊕I_B^1 of D_B and reduce the equation hD_B=0
modulo rad² B.

The components b have radical degree at least three. On the K_2 side:

- the (2,0) target has a nonzero linear ℓ_1 entry coming from (3,0);
- the (0,2) target has a nonzero linear ℓ_1 entry coming from (0,3);
- the (1,1) target has a nonzero linear ℓ_0 entry coming from (2,1).

For a fixed target indecomposable B-projective, maps from a different
vertex have radical entries, so their products with D_B vanish modulo
rad² B. The listed entries therefore force the constant coefficient of
h on every K_2 summand to vanish. In fact

    y≡q x (mod rad² C),
    ℓ_0≡(1-q)x,       ℓ_1≡(1-q²)x,

and both displayed scalars are nonzero in F₂(q).

It remains to test the two I_B^1 summands. The source I_B^0 contributes
the nonzero linear arrows t⊗1 and 1⊗t in w. They similarly force the
constant coefficients on those two summands to vanish. Thus h has no
nonzero top coefficient anywhere, proving the claimed radical image.
Consequently V has no projective summand. Equations (3) and (5) prove
that N_3 is projective-free over E.

Its dimension vector follows without a decomposition calculation. The
controlled sequences give

    [N_3]=4[X]-[K_0]+[K_1]-[I^0]+[I^1]
         =4[X]+2[E(e,f)]+2[E(f,e)]-2[Ep],

hence dimvec N_3=(96,64,64,36)^t.

## 5. Passing from N_3 to the evaluated coefficient

The inherited evaluated source profile is

    stable Hom_E(X,Y_X[a])=k for a=-3,0,
    stable Hom_E(X,Y_X[a])=0 otherwise,
    Y_X=I_X[-1].

It is used with its existing agent-proof provenance. Since N_3 represents
Y_X[-1], stable Hom_E(X,N_3)=0. Moreover any map from the simple X through
a projective into the projective-free N_3 is zero: the first map lands in
the projective socle, and the second kills that socle. Thus

    Hom_E(X,N_3)=0.                                  (6)

Embed N_3 into a finite E-projective Q and set Y'=Q/N_3. Transport the
actual evaluated twist classes to maps X²→Y', and let F' be the kernel
of their sum with the quotient Q→Y'. There is an actual exact sequence

    0→N_3→F'→X²→0.                                  (7)

A projective summand Eε_i of F' with i≠p maps to zero in X², so would be
a projective summand of N_3. A summand Ep either does the same, or maps
onto a copy of X; in the latter case its radical, including its p-socle,
embeds in N_3, contradicting (6). Therefore F' is projective-free.

The defining bimodule sequence for F_* splits on its right E-side, so
its evaluation at X is exact; projective bimodules evaluate to E-projectives.
Thus this kernel is the stable fiber of the SAME evaluated twist maps as
F_*⊗_E X. Separate right projectivity gives
 dimvec(F_*⊗_E X)=(6T+T H_*T)T^(-1)p=6p+T H_*p,
so both fibers have dimension vector (96,64,64,38)^t. Krull--Schmidt over
the self-injective algebra E identifies their projective-free parts; the
equality of dimensions leaves no additional projective summand in
F_*⊗_E X. This proves (1).

This argument only identifies the evaluated E-module. It does not replace
the full coefficient bimodule, its right action, or either branch map by
an independently chosen E-module.

## 6. The fixed column and a required projective addition

Evaluate the actual bimodule decomposition F_*=F_min⊕P_P at X. The
projective bimodule Eε_i⊗ε_j E evaluates to Eε_i if j=p and to zero
otherwise. Equation (1) therefore forces P_(i,p)=0 for every i. This
proves (2).

More generally, a coefficient with the same stable fiber has the form
F_min⊕P_Q for some nonnegative projective-multiplicity matrix Q. Its
actual correction column is

    H(-,p)=(0,2,2,-2)^t+Q(-,p).

The [mixed finite-side congruence](2026-10-14-114336-a-two-adic-mixed-test-closes-projective-free-flags.md)
requires 4|H_(p,p). Hence, in this fixed stable-fiber route, a coefficient
supporting finite augmentation pd and finite left regular id must have

    Q_(p,p)≡2 (mod 4).                               (8)

It must contain at least two copies of Ep⊗pE as actual projective bimodule
summands. This is necessary, not sufficient. The independent
[Euler-coefficient residue condition](2026-10-14-182024-augmentation-euler-coefficients-and-regular-flag-residues.md)
and the actual finite-resolution requirements remain in force.

## Canonical implications

The distinguished column of H_min is now determined exactly. Its remaining
columns are not. The evaluated coefficient has an explicit small
projective-free model, and any further fixed-fiber construction must retain
the projective additions required by (8) rather than remove all of them.

The finite-field diagnostic suggested this calculation but is not evidence
for this proof over F₂(q). No finite regular side or GSC counterexample is
established.

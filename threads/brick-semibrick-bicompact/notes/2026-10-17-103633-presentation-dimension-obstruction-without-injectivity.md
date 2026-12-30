# A presentation-dimension obstruction without injectivity

Date: 2026-10-17T10:36:33+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

Let A be finite-dimensional over an algebraically closed field k of arbitrary
characteristic. Use finite left modules. E-finite means that every integral
g-vector belongs to the two-term silting fan; no real-completeness assumption
is being substituted for that definition.

## 1. The presentation-space inequality

For finite projectives P_0,P_1, not both zero, put

    delta(P_1,P_0)=dim End(P_0)+dim End(P_1)-dim Hom(P_1,P_0).

If A is E-finite, then

    delta(P_1,P_0)>=1.                                     (1)

This does not require an injective map P_1 -> P_0 or a module of projective
dimension at most one.

The first part of the existing [presentation deformation proof](2026-09-05-105120-euler-gap-for-projective-dimension-one.md#the-passage-from-arbitrary-presentations-to-rigid-ones)
already supplies the needed fact. The integral vector [P_0]-[P_1] is the
class of a two-term presilting complex: the generators of a maximal silting
cone form an integral basis, so its multiplicities are nonnegative integers.
Its minimal terms have disjoint indecomposable projective supports. Add back
the common projective terms as contractible summands to obtain a differential
f_0:P_1 -> P_0 with an open orbit in the entire presentation space.
None of these steps uses injectivity of a map with these terms.

For completeness, the acting group has dimension

    dim Aut(P_0)+dim Aut(P_1)=dim End(P_0)+dim End(P_1).

Every differential is fixed by simultaneous scalar automorphisms, a
one-dimensional subgroup. Consequently every orbit has dimension at most
that group dimension minus one. An open orbit has dimension
 dim Hom(P_1,P_0), proving (1). Equivalently, for any differential f the
linear map (a,b) |-> b f-f a has the scalar pair in its kernel, so

    dim Hom_K(f,f[1]) >= 1-delta(P_1,P_0).

Thus delta<=0 is a finite numerical certificate that the integral class
[P_0]-[P_1] is missing from the fan. The scalar-kernel argument and the
presilting construction work in arbitrary characteristic.

By [brick-conjectures:5](../../brick-conjectures/CLAIMS.md#5-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family),
such a certificate implies a fixed-dimension infinite stable brick family,
and hence an infinite semibrick. This final existence inference retains the
recorded source theorem and is not an explicit formula for that family.

## 2. An ordered projective Hom bound

For any two nonzero finite projectives P,Q write

    p=dim End(P),    r=dim End(Q),    h=dim Hom(Q,P).

Apply (1) to Q^v -> P^u. E-finiteness implies

    p u^2-huv+r v^2>0

for every nonzero integral pair u,v>=0. In particular it forces

    h^2<4pr.                                               (2)

If h^2>=4pr, choose u=h and v=2p. Then the presentation-space difference
is p(4pr-h^2)<=0. This supplies an actual integral witness; there is no
appeal to an irrational zero or to density of rational points in the fan.
The ordered Hom space matters. The same test may be applied with P,Q
reversed, but their two Hom dimensions must not be conflated.

## 3. Local framings: the unconditional bound l^2<4r

Let R be basic local and M a nonzero finite left R-module. Set

    Lambda=[[k,0],[M,R]],     l=dim M,     r=dim R,
    P=(k,M,id),              Q=(0,R,0).

Then End(P)=k, dim End(Q)=r and dim Hom(Q,P)=l. Therefore E-finiteness,
and in particular finite-size uniqueness U(Lambda), requires

    l^2<4r.                                                (3)

No uniseriality, faithfulness, or socle-size condition is needed for this
necessary inequality. When l^2>=4r, the missing integral vector is

    l[P]-2[Q],

with delta=4r-l^2. For a faithful uniserial input, this strengthens the
[socle injection-cone discriminator](2026-10-17-094532-socle-injection-cone-for-local-framings.md):
the bound r>l^2/4 now applies also when 2 dim soc(_R R)>l, rather than only
on the branch where the quadratic minimum lies in the injection cone.
That note's exact injection criterion remains unchanged.

For a nonfaithful input the same argument can be applied to the triangular
quotient with R replaced by its faithful image in End_k(M). U descends to
that quotient. Positive values in (1) or (3) are not sufficient for
E-finiteness or brick-finiteness; the length-five family already shows this.

## 4. A family where all the pure injection tests miss the obstruction

For each l>=2 let T be the regular nilpotent upper-shift matrix on k^l,
and put

    F_l=span(E12,E13,...,E1l),
    R_l=k[T]+F_l,            M_l=k^l.

This is a local matrix algebra. Since T F_l=0, F_l^2=0, and F_l T is
contained in F_l, it is closed under multiplication. Its dimension is

    r=2l-2,

because k[T] intersects F_l in k T^(l-1). Its left socle is F_l, of
dimension s=l-1: the kernel of left multiplication by T inside R_l is
exactly F_l, and every radical element kills F_l on the left. The natural
module M_l is faithful and uniserial, since it is so upon restriction to
k[T].

For the associated triangular algebra Lambda_l, the exact injection cone
is u>=s v=(l-1)v. On that cone the earlier Euler expression is positive
for every nonzero pair. Indeed, for v>0 write t=u/v>=l-1. The polynomial

    t^2-lt+2l-2

is increasing there and its value at t=l-1 is l-1>0. For v=0 the expression
is u^2>0. Thus none of these pure projective injections yields a nonpositive
Euler witness, for any l.

Nevertheless, for every l>=7, the new presentation test gives

    delta(Q^2,P^l)=8l-8-l^2<0.

Hence Lambda_l is E-infinite and has an infinite stable semibrick, over every
algebraically closed field. These differentials cannot be injective: their
terms violate l>=2(l-1). This is an explicit class where allowing nonzero
presentation kernels is essential to the numerical obstruction. Nothing
about finiteness for 2<=l<=6 is asserted here.

## Canonical implications

Add the projective presentation-space obstruction to Claim 35 and use (3)
in the local-framing route. It strengthens a necessary test beyond the
projective-kernel cone without claiming to bound all remaining brick kernels.
The row-action family demonstrates a genuine difference between the two
tests. It is not a counterexample to any of the four authorized conjectures:
its infinitude has the expected stable-family witness supplied by E-infinitude.
No computation or data file was needed, and all full targets remain open.

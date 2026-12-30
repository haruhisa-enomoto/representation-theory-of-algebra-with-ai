# The approximated ADR generator: a positive test and a failed layer filtration

Date: 2026-10-21T04:34:49+09:00
Agent: /root/tensor_goodness (construction); /root (integration).
Status: proved/agent; not independently audited or owner-checked.
Scope: the example works over every field; the general setup is Artin.

## General setup and the boundary being tested

Let (C,V) be a finite complete hereditary pair over an Artin algebra A,
with core add T. Write J=rad A and J^ell=0. The explicit ordinary
resolution generator constructed by /root/ar_boundary is

    E_ADR = T direct-sum C_(A/J) direct-sum ... direct-sum C_(A/J^ell),

where C_Y -> Y is a minimal special right C-approximation. Every
C-object has an ordinary add E_ADR-resolution of length at most
ell-1. We use the [ordinary-resolution theorem](2026-10-21-043127-loewy-ordinary-resolution-generators.md)
as established input, without an independent audit.

The ambient ADR object M_ADR=direct-sum A/J^s has finite endomorphism
global dimension. The question is whether the special approximations
retain enough of its nested quotient structure to make the simples of
End(E_ADR)^op modulo the ambient-projective idempotent have finite
projective dimension.

The example below is positive for that finite-pd question. It nevertheless
shows that the first approximated Loewy layer need not be semisimple,
even after quotienting by all maps through the core. Thus the ambient
ADR filtration cannot simply be transported with the same layers.

## Established example used as input

Let k be any field, R=k[epsilon]/(epsilon^2), S=R/(epsilon), and put
i:S->R, i(1)=epsilon, and pi:R->S for the quotient. Let

    A = [ R  0 ]
        [ R  R ].

Finite left A-modules are arrows of R-modules. Let C be the category
of monomorphisms. The following facts, including completeness, the
classification, and the Frobenius structure, are established in

    threads/resolving-pic/notes/
    2026-10-21-025129-periodic-cover-obstruction-to-wide-tails.md.

We use them without an independent audit. The five indecomposables are

    a=(0->S),   b=(0->R),   c=(S --1--> S),
    d=(R --1--> R),         e=(S --i--> R).

The ambient projectives and relative injectives are add(b direct-sum d).
Thus T=b direct-sum d, and b,d belong to V. In particular C is a
finite-type Frobenius resolving category and satisfies PIC.

## The actual Loewy quotients and their minimal approximations

For an arrow f:X->Y, its A-radical is the subrepresentation

    (epsilon X -> f(X)+epsilon Y).

Consequently d has radical layers

    d,  e,  a,  0,

and b has radical layers b,a,0. Thus ell=3, and, up to repeated
indecomposable summands, the ambient ADR object has summands

    x=(S->0),  z=(R --pi--> S),  d,  a,  b.

The special C-approximation of x is

    p_x:e->x,       (1_S,0).

Its kernel is b. Since Ext^1(C,b)=0, applying Hom(C,-) shows that
p_x is a right C-approximation. If an endomorphism of e fixes p_x,
its first component is 1 and its second component is 1+lambda epsilon;
it is invertible. Thus this approximation is minimal.

Identify d direct-sum a with the arrow

    R -> R direct-sum S,       r |-> (r,0).

The special approximation of z is

    p_z:d direct-sum a -> z,
    first component 1_R,
    second component (r,s) |-> pi(r)+s.

Its kernel is b, embedded at the second vertex by
r |-> (r,-pi(r)). Hence it is again a special right approximation.
To check minimality, an endomorphism of d direct-sum a has components

    f:R->R,
    g = [ f  alpha i ]
        [ 0   beta   ]

for alpha,beta in k. The equality p_z(f,g)=p_z forces f=1 and
beta=1, so this endomorphism is invertible.

The approximations of a,b,d are their identities. Therefore

    C_(A/J)       = e direct-sum a,
    C_(A/J^2)     = d direct-sum a direct-sum b,
    C_(A/J^3)     = d direct-sum b,

and

    add E_ADR = add(a direct-sum b direct-sum d direct-sum e).       (1)

In particular c is its only missing C-indecomposable. Notice that e
is not an ambient ADR summand: the sufficient ambient closure condition
T direct-sum C_(M_ADR) in add M_ADR does not hold in this example.

## A proper resolution of the missing object

There is a short exact sequence in C

    0 -> e -> d direct-sum a --h--> c -> 0,                       (2)

where h has first component pi:R->S and second component

    (r,s) |-> pi(r)+s.

The kernel has source epsilon R and codomain
{(r,s):pi(r)+s=0}, identified respectively with S and R. Its arrow
is i, so it is e. Explicitly the inflation has first component i and
second component r |-> (r,-pi(r)).

The map h is a right add E_ADR-approximation. This can be checked on
the four summands in (1):

* A map a->c is a scalar multiple of (0,1_S), the a-component of h.
* A map b->c has second component a scalar multiple of pi and factors
  through a->c.
* A map d->c is a scalar multiple of (pi,pi), the d-component of h.
* A map e->c has first component zero: if its components are
  (alpha,beta pi), commutativity gives alpha=beta pi i=0. Hence it
  too factors through a->c.

Thus (2) is Hom(E_ADR,-)-exact. Every C-object is a direct sum of
the five listed indecomposables, so every C-object has a proper
add E_ADR-resolution of length at most one.

Put Gamma=End_A(E_ADR)^op, using a basic E_ADR, and let q be the
idempotent selecting b direct-sum d. Every simple of Gamma/Gamma q Gamma
has Gamma-projective dimension at most three. Indeed, for either
nonprojective vertex Z=a or e, an internal right almost-split map
E_1->Z in add E_ADR is an ambient epimorphism, since it receives a
factorization of the ambient projective cover of Z. Its kernel K
belongs to C. There is an exact sequence

    0 -> Hom(E_ADR,K) -> Hom(E_ADR,E_1)
      -> Hom(E_ADR,Z) -> S_Z -> 0.

By (2) and the decomposition of C, Hom(E_ADR,K) has projective
dimension at most one. This gives the stated bound. No claim is
made that the bound three is sharp.

## The first layer acquires a radical arrow modulo the core

The ambient first-layer targets x=(S->0) and a=(0->S) are distinct
simples, so

    Hom_A(x,a)=0.

Their minimal special approximations are e and a. There is a map

    u:e->a,       (0,pi),                                      (3)

which is nonzero even in C/[add(b direct-sum d)]. To see this,
every map e->b has second component a scalar multiple of epsilon:
commutativity forces it to kill i(S). Every map b->a has second
component a scalar multiple of pi. Their composites vanish because
pi epsilon=0. Also every map d->a is zero. Thus every map e->a
factoring through b or d is zero, whereas u is nonzero.

For completeness the full stable Hom calculation in this first layer is

    stable End(a)=k,        stable End(e)=k,
    stable Hom(e,a)=k u,    stable Hom(a,e)=0.

Here a->e is a scalar multiple of (0,i), and factors through b.
The radical endomorphisms of e have components (0,lambda epsilon)
and likewise factor through b. Neither identity factors through
the core; otherwise that indecomposable would be a core summand.
Thus the endomorphism algebra of the first approximated layer
a direct-sum e in the core quotient is the path algebra of one arrow.
In particular it is not semisimple.

This also gives a concrete failure of fullness for the approximation
functor mod A -> C/[T] on the ADR objects themselves. A morphism of
targets lifts because the target approximation is a right C-approximation.
Two lifts differ by a map from a C-object into a V-object. Such a map
factors through its T-preenvelope: for a conflation
0->C_0->T_0->C_1->0, Ext^1(C_1,V)=0 extends the map across T_0.
Hence lifts define an additive functor modulo T. But the nonzero
class (3) cannot come from any x->a, since that Hom group is zero.

The original ADR left-rejective factorization is established for
morphisms among the ambient Loewy quotients. It therefore misses
(3), even after passage to the core quotient. An argument that treats
the first approximated layer as semisimple, or transports the ADR
chain solely by lifting its ambient factorization maps, has a genuine
missing step.

The new arrow in this example is directed, and the explicit proper
resolution above resolves the finite-pd question positively. It does
not show that every approximated ADR first layer admits a suitable
finite refinement. No universal selective enlargement, rejective
filtration, or termination mechanism is proved here.

## Checked literature scope

The ambient ADR assertions used to motivate the construction are
available in the local primary sources:

* Mayu Tsukamoto, *On an upper bound for the global dimension of
  Auslander-Dlab-Ringel algebras*, arXiv:1805.08085v2. The local TeX
  `references/items/arxiv/1805.08085v2/source/arxiv-source.tex`
  defines the semilocal ADR object at lines 360-377, constructs its
  A-total left-rejective chain at lines 386-479, and states the finite
  global-dimension bound at lines 509-523. This has Artin-algebra scope;
  the source uses right modules, so applying it to the opposite algebra
  gives the left-module convention used here.
* Teresa Conde, *The quasihereditary structure of the Auslander-Dlab-Ringel
  algebra*, arXiv:1506.07923v2. The local TeX
  `references/items/arxiv/1506.07923v2/source/QH_Struc_EndG.tex`
  defines M_ADR and End(M_ADR)^op at lines 139-167, and proves
  quasiheredity at lines 302-350. Its stated scope is finite-dimensional
  algebras over an arbitrary field, with finite left modules.

Neither source is being cited for approximation transport or for a
relative ADR theorem. Those conclusions are not present in the checked
statements. The positive example and stable-arrow obstruction above
are the constructing agent's argument, using the established monomorphism
category only as input. No computation package was used.

## Canonical implications

The explicit Loewy generator succeeds in this finite Frobenius example,
but its first approximated layer has extra stable maps. This is a precise
obstruction to transferring the ambient ADR filtration with its existing
layers, not a counterexample to the quotient-simple criterion or PIC.
The ledger retains this distinction for the selective-enlargement route.

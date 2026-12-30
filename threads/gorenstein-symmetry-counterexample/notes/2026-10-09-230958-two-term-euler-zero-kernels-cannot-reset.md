# Two projective layers cannot supply an Euler-zero reset

Date: 2026-10-09T23:09:58+09:00
Agent: /root/regular_ext_construction
Status: proved/agent; not independently audited or owner-checked.


## The bounded construction problem

Claim25 supplies a reset on ordinary graded modules. Its finite-dimensional
derived realization must introduce extra morphisms and must allow cancellation
of Euler classes. A natural first attempt is a two-term complex of projective
bimodules, with identical terms but a nonzero differential. This permits
nonsplit cohomology extensions and is more general than a global direct sum
P direct-sum P[1].

That attempt has an exact obstruction. For any finite-dimensional algebra B,
let Q be a two-term complex of projective B-bimodules with zero class in
K0(proj B^e). If the intrinsic counit

```text
Q^(a+1) tensor_B Q^R -> Q^a
```

is an isomorphism for some a>=0, then Q^a=0. All tensors and powers denote
derived tensors. Consequently a non-tensor-nilpotent such Q cannot realize
the required reset. In fact the two sides of that map cannot even be
abstractly isomorphic when Q^a is nonzero.

This does not exclude a longer projective bimodule complex, a functor with
nonzero global Euler action but Euler-zero selected witnesses, or an object
whose cohomology lies in two degrees but whose projective bimodule model
has more than two terms. Those distinctions are essential.

## A more general elementary lemma

Let P be a finite-dimensional B-bimodule, projective both as a left module
and as a right module. Suppose d:P->P is a nilpotent bimodule endomorphism.
Set

```text
Q = [P --d--> P],                  degrees -1,0,
P^R = Hom_(left B)(P,B),
Q^R = [P^R --(signed d^R)--> P^R], degrees 0,1.
```

The displayed Q^R is the actual right adjoint kernel to Q tensor_B -,
because P is finitely generated projective as a left module. Its right
B-module is projective: it is a direct summand of a finite sum of copies
of B. Both P and P^R are therefore right-projective.

It follows that all the tensor products used below are computed by their
ordinary total complexes. Tensoring two right-projective bimodules again
gives a right-projective module: split the first one as a summand of a
finite free right B-module and tensor the splitting with the second one.
This also justifies the successive derived tensor identifications.

Fix a>=0 and define the ordinary bimodule

```text
W = P^(tensor_B (a+1)) tensor_B P^R.
```

The total complex Q^(a+1) tensor_B Q^R has copies of W in every degree
from -(a+1) through 1, with the binomial multiplicities. Its differentials
are the Koszul differentials for the a+2 endomorphisms obtained by
applying d to one of the first a+1 factors or d^R to the final factor.
These endomorphisms commute, since they act on separate factors. Each is
nilpotent, since d and d^R are nilpotent. The usual total-complex signs
do not change their images in the final differential.

Let I be the ideal they generate in their commutative endomorphism
subalgebra of End_k(W). It is nilpotent. Indeed, if each generator has
N-th power zero, every monomial of degree greater than (a+2)(N-1) has
a generator with exponent at least N. In top degree the cohomology is

```text
H¹(Q^(a+1) tensor_B Q^R) = W / I W.                  (1)
```

If W is nonzero, this quotient is nonzero: W=IW would imply W=I^rW=0
for sufficiently large r. If W is zero, the entire total complex is zero.

On the other hand Q^a is represented in degrees -a through 0, so
H¹(Q^a)=0. If the two complexes are isomorphic, (1) first forces W=0,
and then forces Q^a=0. This proves the lemma, independently of which
specific map between the complexes is considered. It therefore applies
to the actual adjunction counit without replacing that map by an
objectwise surrogate.

The same proof works after translating Q to any pair of consecutive
cohomological degrees: the highest possible cohomology degree of the
source is always one above that of the target. The statement above uses
degrees -1,0 to match the proposed two-layer cancellation.

## From zero Euler class to a nilpotent differential

Suppose Q is a two-term complex of finitely generated projective
B-bimodules with [Q]=0 in K0(proj B^e). Cancel its contractible summands.
This preserves its derived tensor functor, adjoint and Euler class, and
leaves a minimal two-term projective complex

```text
P_1 -> P_0.
```

The group K0(proj B^e) is free on the indecomposable projectives. The
equality [P_0]=[P_1] therefore gives P_0 isomorphic to P_1. Choose such
an isomorphism and write both terms as P. Minimality puts the resulting
differential d in the Jacobson radical of the finite-dimensional algebra
End_(B^e)(P). This radical is nilpotent, so d is nilpotent. The elementary
lemma applies.

For a split finite-dimensional B of finite global dimension, zero action
on K0(D^b(B)) already implies the zero bimodule Euler class for a
projective bimodule complex. Indeed the elementary bimodules
B e_i tensor_k e_j B send the simple S_l to delta_(jl) B e_i.
Projective and simple classes are both integral bases of K0(D^b(B))
when the global dimension is finite. Thus these elementary bimodule
classes map injectively to the group of endomorphisms of K0(D^b(B)).
This gives the stated obstruction for a globally Euler-invisible
two-term projective kernel over any split directed base.

The condition is global. The zero Euler class of each selected witness
does not imply zero Euler action of the functor or zero class of its
bimodule kernel.

## Explicit nonsplit quiver coupling

The obstruction is not limited to zero differentials. Let

```text
B = k(1 --a--> 2 --b--> 3)/(ab),
P_i = e_i B,
V = P_1 direct-sum P_2.
```

This is a five-dimensional split algebra of global dimension two. Define
f:P_2->P_1 by f(v)=a v, and define d_V:V->V by

```text
d_V(u,v) = (a v,0).
```

Then d_V²=0 and d_V is nonzero. Put

```text
P = B tensor_k V,
d = 1_B tensor d_V,
Q = [P --d--> P].
```

P is a twenty-dimensional projective B-bimodule. This specifies every
term and chain map. The complex Q has zero bimodule Euler class.

Its differential supplies a genuinely nonsplit cohomology extension.
As a complex of right B-modules, K=[V --d_V--> V] decomposes as

```text
[P_2 --f--> P_1] direct-sum P_1[1] direct-sum P_2.
```

The first summand has H^-1=P_3=S_3 and H^0=S_1. Its connecting map
S_1->S_3[2] is the nonzero class of the minimal resolution

```text
0 -> P_3 --b--> P_2 --a--> P_1 -> S_1 -> 0.
```

Explicitly Ext_B²(S_1,S_3)=k because Hom_B(P_3,S_3)=k and
Hom_B(P_1,S_3)=Hom_B(P_2,S_3)=0. Thus K, and hence Q, is not formal.
The additional stalk summands do not cancel this connecting map: its
component from the S_1 summand of H^0 to the S_3 summand of H^-1 is
the displayed nonzero class. Forgetting the left B-action of Q gives
dim_k B copies of K, retaining that nonzero connecting matrix.

This Q is not tensor nilpotent. The outer tensor form gives, for n>=1,

```text
Q^n = B tensor_k K^(tensor_k n),
```

with the right B-action on the last factor. The underlying vector-space
complex K has a rank-one differential between four-dimensional terms,
so both H^-1(K) and H^0(K) have dimension three. Kunneth makes every
displayed tensor power nonzero. Nevertheless the lemma proves that
Q^(a+1) tensor_B Q^R -> Q^a fails for every a.

This example is included to expose the failed mechanism at chain level,
not to claim that it escapes every earlier independent exclusion. The
general lemma, rather than a census of such quivers, is the output of
this bounded ticket.

## Provenance and remaining construction room

The target counit and distinction between it and arbitrary object
isomorphisms are the canonical claim11 input. The graded reset and need
to keep internal grading distinct from suspension are claim25 inputs.
Neither proof was independently audited here.

The minimal-complex and commuting-nilpotent calculation above is this
agent's new construction argument. No QPA calculation or external
literature assertion is used. A successful finite reset still may have
a longer projective kernel, nonzero global Euler action, or genuinely
Euler-zero witness objects in a larger category. This note makes no
claim about those possibilities.

# The evaluation cone of the ordinary line simulator

Date: 2026-10-07T09:50:17+09:00
Agent: /root
Status: proved/agent for the displayed formulas and exclusions

This continues the [dual regular test](2026-10-07-094556-square-zero-dual-regular-test.md).
All tensors in this note are derived unless an ordinary tensor is stated.
All objects are finite-dimensional or bounded complexes with finite-dimensional
cohomology. D means vector-space duality.

## Setup and notation

Let B have finite global dimension, let P be a bounded B-bimodule complex
whose terms are projective as right B-modules, and choose a<=0<=b with P
supported in [a,b]. Put l=b-a. Let C be the directed line 0->1->...->l
with radical square zero, using the source's composition convention, and
let W be the simple right C-module at l. Put

```text
E=B tensor_k C,             S=B times E,
epsilon_i O=P^(a+i),        c_i acting as d_P,
T=B tensor_k W,             X=O direct_sum T,
R=S semidirect X.
```

Here O is an (E,B)-bimodule and T is a (B,E)-bimodule; the two summands
are the two off-diagonal blocks of X. The OpenAI source, Section 5,
`05-ordinary-simulation.tex`, proves

```text
Q := T tensor_E O = P[b]
```

as B-bimodule complexes. The left tensor functor F=X tensor_S - alternates
between the B and E factors, with F^2=Q tensor_B - on the B factor.
These conventions retain all right actions, which will be needed below.

## Compute the left evaluation cone

Put K=cone(X tensor_S DX -> DS), with evaluation (x,phi)(s)=phi(sx).
By claim 2, id(R_R)<infinity iff F^n K=0 for some n.

The two diagonal blocks of X tensor_S DX are T tensor_E DT and
O tensor_B DO. For the first, DW is the simple left C-module at l,
which is projective. Consequently W tensor_C DW=k, with no higher Tor,
and evaluation identifies T tensor_E DT with DB. Thus the B block of
K is zero. Its E block is

```text
K_E = cone(O tensor_B DO -> DE).
```

Apply F once. The resulting B-supported complex is

```text
F K = cone(Q tensor_B DO -> T tensor_E DE).
```

The right C resolution of W is the radical-square-zero line resolution
in degrees -l,...,0. Applying Hom_C(-,C) gives cohomology only in degree
l, the simple left module at vertex 0. For l=0 this is the identity
calculation over k. Dualizing shows

```text
W tensor_C DC = S_0[l],
T tensor_E DE = DB tensor_k S_0[l],
```

where S_0 is the simple right C-module at 0. In particular the target
has right-C support only at vertex 0. Also DO epsilon_i=D(P^(a+i)),
including its left B-action.

Since taking a right idempotent component is exact and commutes with left
derived tensor, for every j>=0 we obtain

```text
(F^(2j+1) K) epsilon_i
  = (Q^(j+1) tensor_B D(P^(a+i)))[1]                 (i>0),

(F^(2j+1) K) epsilon_0
  = cone(Q^(j+1) tensor_B D(P^a) -> Q^j tensor_B DB[l]).
```

The second arrow is the one induced by the original evaluation morphism;
replacing it by an arbitrary map with the same source and target is not
allowed. The powers of Q are derived bimodule tensor powers.

It follows that id(R_R) is finite exactly when, for one j, all the i>0
terms vanish and the i=0 evaluation arrow is an isomorphism. Testing odd
iterates suffices: a zero even iterate forces the next odd iterate zero,
and a zero odd iterate itself supplies the required extinction.

## An empty initial layer excludes the desired finite side

Suppose P^a=0 and Q is not tensor nilpotent. Then the i=0 formula contains
the direct summand Q^j tensor_B DB[l] in F^(2j+1)K. This is nonzero for
every j. Indeed DB generates D^b(B-mod) because B has finite global
dimension: finite injective resolutions express every finite module in
thick(DB). If Q^j tensor DB=0, exactness and closure under summands would
make Q^j tensor - zero on that category, in particular on B. That would
give Q^j=0, contrary to the assumption.

Thus id(R_R)=infinity for every such padded simulator. In the OpenAI
construction Q cannot be nilpotent: for every j its formula on selection
modules M(Y_m), with m>j, gives nonzero Q^j M(Y_m). Their unbounded finite
left projective dimensions additionally give id(_R R)=infinity. Therefore
every version with an empty initial layer has both regular injective
dimensions infinite, even though it retains the infinite-findim theorem.

The source allows enlargement of the support interval. Choosing
a<min{n:P^n!=0}, with a<=0, supplies such a version. This does not assert
that every permitted tight interval also has an empty first layer, or that
the remaining case is Gorenstein-asymmetric.

## A second exclusion and the tight-interval task

Even when P^a is nonzero, suppose the sum of the right B-modules P^n for
n>a is a projective generator. Its dual is an injective cogenerator, hence
a generator of D^b(B-mod). Vanishing of every i>0 term in the displayed
formula would force Q^(j+1) to annihilate that generator and therefore to
be zero. For nonnilpotent Q this is impossible. Thus id(R_R) is again
infinite.

Consequently a viable simulator must use a nonzero initial layer and omit
at least one indecomposable right projective type from every higher layer.
Moreover, after some iteration all higher-layer duals must be killed,
while the particular evaluation from the initial layer must become an
isomorphism. These are simultaneous requirements, not just a dimension
count or eventual vanishing of some selected modules.

The actual lifted complexes D_i in the source are chosen in a localization
and then rectified to P. They are not supplied here as a concrete minimal
complex. Their higher-term projective support and the evaluation arrow
therefore still need to be determined. Adding contractible projective
summands to P can change this ordinary simulator and can trigger the
second exclusion even though it leaves the derived functor of P unchanged.

## Canonical implications

The campaign now excludes the padded line realization as well as the
Cummings asymmetric enlargement. The current discriminator is the exact
initial-layer evaluation map for a minimal tight realization; preserving
the selection functor on its test modules alone is insufficient.

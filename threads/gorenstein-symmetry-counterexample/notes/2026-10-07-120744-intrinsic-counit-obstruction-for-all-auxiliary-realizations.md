# The intrinsic counit obstruction for auxiliary realizations

Date: 2026-10-07T12:07:44+09:00
Agent: /root
Status: proved/agent

The replacement-simulator test also has a formulation that separates a
condition on the selection complex itself from the additional cost of its
ordinary realization. This applies to nonprojective coefficient modules.
It excludes globally duplicated complexes and repeated simulations of the
ordinary algebras already excluded in this campaign. It does not exclude
every lift of the source's selection operation.

## The intrinsic condition

Use the notation of the [replacement test](2026-10-07-112040-return-module-test-for-replacement-simulators.md):

```text
E=B tensor_k C,       T=B tensor_k W,
O an (E,B)-bimodule,  Q=T tensor_E^L O,
R=(B times E) semidirect (O direct_sum T).
```

Assume B and E have finite global dimension and Q is not tensor nilpotent.
All categories below are bounded derived categories of finite left
modules, and all tensors are derived. Define

```text
A = T tensor_E - : D^b(E) -> D^b(B),
J = O tensor_B - : D^b(B) -> D^b(E),
F = A J = Q tensor_B -.
```

The letters A and J in this note denote functors, not algebras. Their
right adjoints are A^R and J^R; in particular F^R=J^R A^R. Write
epsilon_F:F F^R->Id for the adjunction counit.

If id(R_R) is finite, then W is exceptional and, for some a>=0,

```text
F^a epsilon_F : F^(a+1) F^R -> F^a                    (1)
```

is an isomorphism. In bimodule notation, put

```text
Q^R = RHom_(left B)(Q,B),
epsilon_Q : Q tensor_B Q^R -> B.
```

Then (1) says that the specific map

```text
Q^a tensor_B epsilon_Q : Q^(a+1) tensor_B Q^R -> Q^a  (2)
```

is an isomorphism in the derived category of B-bimodules. It is not
enough that its two objects be abstractly isomorphic. No projectivity
assumption on O as a right B-module occurs here.

In particular, fixing Q and changing C, W, and O cannot remedy a failure
of (2) at every exponent. The analogous eventual-counit condition for an
ordinary bimodule is also one of Minamoto--Yamaura's interpretations of
the right asid condition: arXiv:1812.03746v2, local
`source/arxiv-source.tex`, proposition `isomorphisms proposition`,
lines 2910--2932. The argument below handles the derived Q directly.

## Proof and the additional condition on the auxiliary part

For exceptional W, the evaluation A A^R->Id is an isomorphism. Indeed,
A^R is tensoring with B tensor_k DW, and the evaluation
W tensor_C DW->k is the dual of the exceptional scalar isomorphism
k->RHom_C(W,W). Thus A^R is fully faithful.

Let nu_E=DE tensor_E - be the Serre equivalence. There are natural
isomorphisms of functors, with their bimodule actions,

```text
J^R nu_E = DO tensor_E -,
A nu_E = (T tensor_E DE) tensor_E -.
```

Consequently the evaluation map in the replacement test is precisely

```text
F^j A epsilon_J nu_E : F^(j+1) J^R nu_E -> F^j A nu_E.
```

Since nu_E is an equivalence, its being an isomorphism is equivalent to

```text
eta_j = F^j A epsilon_J : F^(j+1) J^R -> F^j A          (3)
```

being an isomorphism. Precompose (3) with A^R and then use
A A^R=Id. The composite is F^j epsilon_F, by the counit formula for
the composite adjunction A J dashv J^R A^R. This proves (1)--(2).

There is also an exact description of what remains after (1). Let

```text
K = cone(Id -> A^R A)[-1],       K_E=K(E).
```

Here the arrow is the unit of A dashv A^R. The functor K projects onto
ker A, and K_E generates ker A as a thick subcategory: E generates
D^b(E), K is exact and preserves summands, and K is the identity on
ker A. The distinguished triangle is

```text
KZ -> Z -> A^R A Z -> KZ[1].
```

It follows that id(R_R)<infinity is equivalent to all three conditions:

1. W is exceptional.
2. F^a epsilon_F is an isomorphism for some a>=0.
3. F^b J^R(K_E)=0 for some b>=0.

For necessity, (3) is an isomorphism for some j; on K_E its target is
zero, so its source gives condition 3 with b=j+1. For sufficiency,
choose j>=a and j+1>=b. The cone of (3) vanishes on the image of A^R
by condition 2. It vanishes on ker A by condition 3 and its thick
generator K_E. The displayed triangle then makes the cone vanish
everywhere. The replacement test proves the assertion.

Thus an auxiliary realization may impose an additional obstruction,
but cannot remove the intrinsic one. Conditions 2 and 3 may be reached
at different exponents; increasing j handles both.

## Global multiplicity cannot satisfy the intrinsic condition

Here B can be any finite-dimensional algebra of finite global dimension,
and Q can be any bounded finite bimodule complex. Suppose that, as a
bimodule complex,

```text
Q = P tensor_k V,
```

where V is a bounded finite complex of vector spaces whose total
cohomology dimension m is at least two. If Q is not tensor nilpotent,
then (2) fails for every a.

To prove this, suppose (2) holds at a. Tensoring on the left shows that
it holds at every larger exponent. Repeated substitution gives

```text
Q^a = Q^(a+r) tensor_B (Q^R)^r,        r>=1.           (4)
```

There is a natural isomorphism Q^R=P^R tensor_k DV. On forgetting the
bimodule actions, the right side of (4) therefore has the form

```text
(P^(a+r) tensor_B (P^R)^r)
    tensor_k V^(tensor (a+r)) tensor_k (DV)^(tensor r).
```

All complexes have finite total cohomology. The Kunneth formula over k
says that the total cohomology dimension of this object is divisible
by m^(a+2r). The left side of (4) has one fixed, positive, finite total
cohomology dimension, because nonnilpotence makes Q^a nonzero. Letting
r increase is impossible.

In particular P direct_sum P[t], for any integer t, cannot serve as
the nonnilpotent return complex of a finite-right-injective-dimension
replacement simulator. This statement requires a global bimodule
decomposition. The source only prescribes the cohomology of
P tensor_B M(Y) on a selected class of modules. That weaker assertion
does not supply the decomposition used in this argument.

## Re-simulating an excluded ordinary bimodule does not repair it

If Q is itself an ordinary bimodule, the intrinsic condition (2) is
equivalent to finite right injective dimension of the trivial extension
B semidirect Q. To see this directly, the identity

```text
Q^R tensor_B DB = DQ
```

identifies (2), after tensoring on the right with DB, with the evaluation
test Q^a tensor_B cone(Q tensor_B DQ->DB)=0. Tensoring with DB is an
equivalence, so the tests are equivalent.

Apply this with B replaced by the finite-global-dimension base S of an
old ordinary line simulator and Q equal to its ordinary off-diagonal
bimodule X. Whenever the earlier campaign results give
id((S semidirect X)_(S semidirect X))=infinity, no replacement simulator
whose return complex is this same X can have finite right injective
dimension. In particular this applies to the original source's
ordinary bimodule. A possible repair must change its derived tensor
functor, not only simulate that already ordinary bimodule again.

## Canonical implications

Record the intrinsic obstruction and the global-multiplicity exclusion
as a reusable test for all the replacement simulators, including those
with nonprojective coefficients. Retain the exact auxiliary-part test
here. The source's original selection complex remains undecided by
these arguments: neither its eventual counit condition nor a suitable
modified lift has been established. The Gorenstein-symmetry goal remains
unresolved. No algebra-engine computation or data file was produced.

# Large simples force large cosilting covers

Date: 2026-09-24T04:35:36+09:00
Agent: /root
Status: proved/agent

## Statement

Let A be a finite-dimensional algebra over any field k, let F be a
nonzero definable torsionfree class, and let p:C_0 -> DA be its minimal
cover. Here D=Hom_k(-,k). For every simple object S of the associated
large wide category beta(F), one has

    dim_k C_0 >= dim_k D(S).

If S is infinite-dimensional, then

    dim_k C_0 >= dim_k(k^N) >= 2^aleph_0.

In particular, C_0 is not countably generated at any proper locally
maximal torsion class in mod A. Neither E-finiteness nor the all-wide
approximation hypothesis is needed.

This concerns the canonical cover C_0, including its multiplicities.
It puts no such lower bound on the individual critical envelope N_S.
It also does not assert that C_0 fails Sigma-pure-injectivity.

## Proof from the critical multiplicity

Put Delta=End_A(S), a division ring, and mu=dim_(right Delta) D(S).
The
[critical multiplicity theorem](2026-09-24-011703-infinite-large-simples-force-absorption-in-cosilting-covers.md)
constructs the entire S-isotypic heart socle as a monomorphism

    S^(mu) -> C_0.

This is also an ordinary A-module monomorphism. Indeed both objects
are degree-zero modules in the cotilting heart over A/ann_A(F). In a
heart short exact sequence starting with this monomorphism, the
cokernel has standard cohomology only in degrees zero and one. The
standard cohomology sequence therefore gives injectivity of the map
on the underlying degree-zero modules. Coproducts of objects of F in
this heart agree with their ordinary module coproducts.

Choose a nonzero element s of S. Evaluation at s gives an injective
k-linear map

    Delta -> S,       d |-> d(s),

because a nonzero endomorphism of a brick is invertible. Thus
dim_k Delta <= dim_k S. Expanding a right Delta-basis of D(S) over k
and using the displayed monomorphism gives, in cardinal arithmetic,

    dim_k D(S)
      = mu dim_k Delta
      <= mu dim_k S
      = dim_k S^(mu)
      <= dim_k C_0.

If S has infinite k-dimension, choose a countably infinite-dimensional
k-subspace V of S. Restriction of functionals is a surjection
D(S) -> D(V), and D(V) is isomorphic to k^N. The dimension lower bound
dim_k(k^N)>=2^aleph_0 is proved by the binary-branch construction in the
[countability note](2026-09-24-040506-countable-pure-injectives-and-the-grain-extraction-test.md).
This proves the second assertion without a hypothesis on the
cardinality or characteristic of k.

Finally, a proper locally maximal torsion class has a nonzero definable
torsionfree class with an infinite-dimensional torsionfree, almost
torsion module S. Such modules are exactly the simple objects of
beta(F). The exact literature locators are recorded in the
[Reiten--Ringel note](2026-09-24-041754-locally-maximal-boundaries-fail-the-reiten-ringel-condition.md).
Apply the bound to that S. Since A is finite-dimensional, a countably
generated A-module has countable k-dimension, yielding the contradiction.

For comparison, if S is finite-dimensional and k is algebraically
closed, Delta=k and the same argument gives dim_k C_0>=(dim_k S)^2.
The proof is the same multiplicity computation, not a new independent
finiteness mechanism.

## Consequence for the extraction attempt

The countability test has to be applied to an individual infinite
grain, such as N_S, if it is used at the locally maximal boundary.
Both aggregate constructions are excluded there: the full cosilting
module fails Sigma-pure-injectivity by the Reiten--Ringel argument,
and its canonical cover C_0 is too large for the countability test by
the present argument.

The obstruction to countability of C_0 comes from its required
multiplicities, rather than a size bound on N_S itself. A direct proof
that C_0 is Sigma-pure-injective would still be useful: under the
all-wide hypothesis, or under E-finiteness, Claim 140 would force
its finite-dimensionality and exclude the boundary. The current
approximation and finite-topology arguments have not proved that
chain condition.

The parallel ordinary-rigidity test still needs an input beyond
faithfulness and finite quotient witnesses. The existing faithful
rigid brick of infinite projective dimension rules out that shortcut;
no new preservation of cogen-rigidity at a countable limit is obtained
here. Neither allocation has resolved a full target.

## Canonical implications

Add the dimension bound to Claim 142 and correct the current allocation:
countable-generation constructions at this boundary must target an
individual grain. The C_0 route requires a direct chain-condition
argument which tolerates its large multiplicities. This is a route
obstruction and a consequence of the existing multiplicity theorem,
not a new standalone conjecture resolution.

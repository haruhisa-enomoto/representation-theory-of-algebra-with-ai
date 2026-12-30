# Configuration equations as invertible mesh relations

Date: 2026-09-11T12:58:03.355422+09:00
Agent: /root
Status: proved/agent; an equivalent-strength reduction, not a resolution

Let A be a basic finite-dimensional representation-finite C-algebra, with
right modules throughout. Let S_i, P_i, I_i be its simple, indecomposable
projective and indecomposable injective modules, indexed compatibly.
For each indecomposable module X, write u_X for the coordinate of its minimal
projective presentation and u_(P_i[1]) for the shifted-projective coordinate.
The conjecture and its exact source are in the
[allocation note](2026-09-11-122651-configuration-space-equality-allocation.md).
As in the source's quiver convention, a general algebra is treated through
its basic Morita representative. Morita equivalence preserves the two-term
projective category and the submodule functors, with dimension vectors
indexed by simple multiplicities, so this normalization does not change
the question.

The main reduction below applies over arbitrary nonzero complex parameters,
and to coordinate rings, not just to positive real solutions. It provides a
sparser way to attack allocation 53. It does not prove uniqueness of the new
solutions, which is precisely the missing step.

## Coordinate theorem

Put h(X,M)=dim_C Hom_A(X,M), and let g(X) be the g-vector of the minimal
projective presentation. On the torus where every u-coordinate is nonzero set

    y_i = u_(P_i[1]) product_X u_X^(-g(X)_i),
    t_M = product_X u_X^(-h(X,M)).

The products here run over indecomposable modules, not shifted projectives.
For a direct sum E, set t_E equal to the product of its indecomposable
coordinates, with multiplicities; t_0=1. Use the same convention for F_E.
For a dimension vector d, write y^d=product_i y_i^(d_i).

This is an isomorphism of Laurent polynomial rings between the u-coordinates
and the coordinates (y_i,t_M). Under it, the u-equations become exactly

1. t_X t_(tau X) = t_E + y^(dim X), for each almost split sequence
   0 -> tau X -> E -> X -> 0;
2. t_(P_i) = t_(rad P_i) + y^(dim P_i), for each projective P_i;
3. t_(I_i) = 1 + y_i t_(I_i/S_i), for each injective I_i.

All y_i and t_M are invertible in this statement. Moreover,

    Fhat_M = F_M(y) / t_M.

Consequently the torus version of configuration-space equality asks exactly
whether t_M=F_M(y) holds in the universal Laurent quotient ring of these
mesh relations, for every indecomposable M. Equivalently these identities
must hold for invertible solutions over every commutative C-algebra.
Uniqueness of complex points alone would not exclude nilpotents. Knowing
only the simple-module equations t_(S_i)=1+y_i also does not complete the
argument.

### Proof of the integral coordinate change

Order the indecomposable modules and let H_(X,M)=h(X,M). For a nonprojective
indecomposable M put r_M=[M]+[tau M]-[E_M] in the split Grothendieck group;
for projective P put r_P=[P]-[rad P]. Right almost splitness gives
h(X,r_M)=delta_(X,M): the cokernel is zero unless X=M, when it is
End(M)/rad End(M)=C. Thus, if B has these r_M as its columns, H B=1.
Both matrices are integral and square, so B=H^(-1) is integral. This proves
that the monomial change from module u-coordinates to t-coordinates is
invertible over the integers. The y_i then recover all shifted coordinates.
This also follows from the source's dual-bases lemma, lines 1018–1054.

The inverse change is

    u_X = t_(E_X)/(t_X t_(tau X))                 (X nonprojective),
    u_(P_i) = t_(rad P_i)/t_(P_i),
    u_(P_i[1]) = y_i t_(I_i/S_i)/t_(I_i).

For the last identity, apply Hom_A(X,-) to
0 -> S_i -> I_i -> I_i/S_i -> 0. It gives

    h(X,I_i)-h(X,I_i/S_i) = h(X,S_i)-dim Ext^1_A(X,S_i) = g(X)_i.

The last equality follows from a minimal projective presentation: its
restriction maps into a simple vanish, so the dimensions count the
projective multiplicities in degrees zero and minus one. Therefore
H([I_i]-[I_i/S_i]) is the i-th column of the g-matrix, giving the asserted
shifted-coordinate formula.

### Proof of the equations

For an indecomposable nonprojective module X, the compatibility identity is

    c(W,X)=h(H^0 W,X)+h(H^0 W,tau X)-g(W) dot dim X.

Multiplying its monomials over W, including the shifted projectives, gives
product_W u_W^c(W,X)=y^(dim X)/(t_X t_(tau X)). For projective X the same
formula omits tau X. For a shifted projective P_i[1], its monomial is
product_X u_X^(dim X_i)=1/t_(I_i). Substituting the inverse coordinate
formulas into the u-equations proves all three displayed mesh relations.
The identity Fhat_M=F_M(y)/t_M follows directly from the definition of Fhat.
These calculations identify ideals under a Laurent-ring isomorphism, so they
also preserve nonreduced scheme structure.

## Nonzero parameter fibers in the original coordinates

Fix y_i in C* and append the denominator-cleared parameter equations to the
original u-equations. Every point of this polynomial system automatically
has all u-coordinates nonzero. Hence its coordinate ring already has all
u-coordinates invertible; no additional saturation is needed in these
original coordinates.

To prove this, suppose some coordinates vanish and let Z be their indices.
The u-equation for each X in Z forces c(X,X)=0. If X,Y are both in Z, it
also forces c(X,Y)=0. Thus the direct sum of their minimal two-term
complexes is presilting. In a minimal presilting complex, the same
indecomposable projective cannot occur in both degrees: its identity would
give a map to the shift which cannot be null-homotopic, since both minimal
differentials have radical entries. It follows that, in each component i,
the nonzero integers g(X)_i for X in Z all have the same sign. At least one
such component exists because a nonzero minimal presilting complex has a
nonzero g-vector.

Using g(P_i[1])=-e_i, the cleared parameter equation is

    product_X u_X^max(-g(X)_i,0)
      = y_i product_X u_X^max(g(X)_i,0),

where X now runs over all indecomposable two-term complexes. In the chosen
component exactly one side vanishes, a contradiction. Finally, the
Nullstellensatz shows that a coordinate lying in no maximal ideal is a unit,
which proves the assertion for the coordinate ring as well as its points.

This fact must not be transferred to denominator-cleared mesh coordinates.
For example, at y=1 the dual-number algebra C[x]/(x^2) has mesh equations

    t_S^2=t_P+1,    t_P=t_S+1.

Besides (t_S,t_P)=(2,3), the cleared equations have (-1,0). The latter is
invalid because t_P must be invertible; it gives no u-point. A mesh search
must impose a saturation or an equation w product_M t_M=1.

## Recovering the full conjecture from the torus problem

For all representation-finite C-algebras simultaneously, solving the torus
mesh problem as an identity of schemes is sufficient to solve the original
scheme conjecture.
This uses the checked source statements that both zero-coordinate strata
are described by Jasso reduction, and that the Fhat ideal is prime.
Here is the commutative-algebra argument, including the possible boundary
scheme structure.

Induct on the number of simples. Write R=C[u], let I be the u-ideal, and J
the Fhat ideal. The source proves I is contained in J. Assume their
localizations at product u agree. At a maximal ideal containing I, either
all u are units, in which case equality is already known, or some u_X
vanishes. Its u-equation implies that X is rigid. Jasso reduction and
induction for the smaller representation-finite algebra then give

    I+(u_X) = J+(u_X).

The ideal J is prime, and u_X is not in J since the Fhat variety has a
nonempty torus part. Consequently J intersect (u_X)=u_X J. The displayed
identity implies J=I+u_X J. After localizing at the chosen maximal ideal,
Nakayama's lemma applied to the finite module J/I gives J/I=0 there.
Doing this at every maximal ideal proves I=J. The converse restriction to
the torus is immediate. Thus this is an equivalent-strength reduction;
it is not a weaker criterion being counted as a resolution.

## Source audit and proof checks

The identified source is Arkani-Hamed–Frost–Plamondon–Salvatori–Thomas,
*Configuration Spaces of Finite Representation Type Algebras*,
[arXiv:2512.24870v2](https://arxiv.org/abs/2512.24870v2).
All locators refer to `source/uplusu-new.tex` in its local item:

- definitions of Fhat, u and compatibility: 611–619, 721–777;
- the almost split and projective/injective F-relations: 853–937;
- the integral dual-bases statement: 1018–1054;
- the Fhat Jasso-stratum statement and proof: 1419–1480;
- the u Jasso-stratum statement and proof: 1488–1509;
- primality of the Fhat ideal: theorem at 1541–1543.

The source's field, representation-finiteness and two-term-complex conventions
match the assertions above. Primality and Jasso reduction are literature
inputs to the full-scheme reduction; the coordinate and fiber arguments
are proved above. No publication-priority assertion is made. Acyclic AR
quivers are already covered by the source; the cyclic case remains open.

The small maintained compiler `lib/configuration_mesh.py` performs the integer
matrix and monomial change on certified Hom/g/dimension input. Its tests use
C[x]/(x^2) and the nonsymmetric Hom matrix of the quiver 0 -> 1. They check
both boundary equations, the transpose convention, and the zero-coordinate
artifact. They pass with

    PYTHONPATH=. uv run pytest tests/test_configuration_mesh.py -q

The mathematical proof does not depend on these tests or the exploratory
computations below. It has an authoring-agent audit and is not owner-checked.

## Exploratory handoff

The following are scratch observations, not promoted computational claims.
All programs and logs are under
`.research-scratch/brick-conjectures/configuration/`.

- `singular_probe.py` completed the previously unfinished Kupisch (3,4)
  check and the cases (2,2,2), (2,2,3), (2,3,3). Every Fhat remainder was
  zero. The unconditioned cases (4,4) and (3,3,3) timed out.
- `fiber_probe.py` obtained a single reduced point in eight selected
  Nakayama fibers at y=(1,...,1). It used QPA over Q.
- `gentle_fiber.py` made 522 fiber attempts on the 174 old gentle-catalog
  entries with at most 24 indecomposables, at three fixed parameter vectors.
  Of these, 98 timed out. The mesh-coordinate retry
  `close_fiber_timeouts.py` finished 87 of those 98; 11 remain unfinished.
  The 511 completed fibers supplied no candidate. The inputs here are the
  F5 catalog's exponents; characteristic transfer is not certified by this
  exploratory run.
- `mesh_parameter_probe.py` finished 30 fibers for Kupisch (L,L), L=3,...,7,
  with y_1=2 and six selected rational y_2 values. They were either empty
  or a single reduced point, giving no counterexample. QPA used Q.
- `dynkin_trivial_mesh.py` tested the unit-parameter fibers for four
  orientations of trivial extensions of D4. All gave a single reduced
  point. The orientation pairs include isomorphic/opposite cases. QPA's
  nonmonomial decomposition over Q was unavailable; the actual module
  census and exponents used F5. No complex-algebra certification is claimed.
- Symbolic-parameter elimination on the first cyclic gentle examples still
  timed out, including in the mesh coordinates. No generic-fiber theorem
  follows. Direct and inverse-Hom cleared systems can have spurious points
  unless the Laurent condition is imposed.

All jobs from this continuation are stopped or complete. The useful next
choice is structural uniqueness for invertible cyclic mesh relations,
or a pivot to a different eligible target. Increasing the same successful
finite fiber list has diminishing expected value.

## Canonical implications

Claim 35 records the torus-coordinate theorem, the nonzero-parameter fiber
property, and the reduction of the full scheme conjecture to the torus
problem. Allocation 53 remains open. Totals remain 53 allocations and
37 resolutions (16 positive, 21 negative). The goal is active and unachieved;
all exclusions and free pivots remain in force.

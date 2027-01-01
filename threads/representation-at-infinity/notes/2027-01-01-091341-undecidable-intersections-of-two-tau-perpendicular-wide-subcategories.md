# Undecidable intersections of two τ-perpendicular wide subcategories

Date: 2027-01-01T09:13:41+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

Use finite left modules over a field k. For a τ-rigid module T
write

    J(T) = { X : Hom(T,X)=0=Hom(X,τT) }.

We use the convention that a King-semistable X at weight θ
has θ(X)=0 and θ(U)≤0 on all submodules. For stability use
strict inequality on nonzero proper submodules.

## Results

For **any finitely presented unital algebra H** one can
realize its entire category of finite-dimensional modules as

    J(C) ∩ J(D)                                                   (1)

on an ordinary finite-dimensional algebra A. The two
τ-perpendicular subcategories individually are functorially
finite wide subcategories. More precisely:

* A is connected split basic on five vertices, with global
  dimension two and radical cube zero. It is given by
  homogeneous quadratic relations on a directed quiver.
* C and D are τ-rigid of projective dimension one, each
  the sum of two exceptional modules. Each J is the entire
  semistable category of its own fixed integral weight and is
  equivalent to the finite module category of a directed
  three-vertex algebra of global dimension at most two.
* The equivalence onto (1) is exact, with a module of dimension
  n over H giving dimension n at **every** vertex. Each simple
  in (1) is stable at the sum of the two fixed weights.
* All data can be given by free tables with constant ranks
  for integral presentations, also over polynomial parameter
  rings, compatibly with specialization to every field.

Consequently each of the following problems is undecidable,
even on data as above, and this works over **every field with
the same integral inputs**.

1. Is (1) nonzero? Equivalently, do the two specified weights
   admit a common nonzero semistable module? This is
   Σ⁰₁-complete, even with the promise that (1) is zero or
   equivalent to finite-dimensional vector spaces. In the
   latter case its unique simple is a rigid scalar brick in
   the ambient module category. One can replace vector spaces
   in the promise by modules over any fixed nonzero integral
   finite free algebra of positive rank.
2. Is (1) of finite representation type? Does it have only
   finitely many simple objects? Does it have only finitely
   many bricks? Is it functorially finite, contravariantly
   finite, or covariantly finite? Already on one computable
   family each test is Σ⁰₂-complete in the program index.
   The intersections there are always semisimple. All their
   simple objects are pairwise Hom-orthogonal scalar bricks
   with **all first extensions zero between them**, including
   self-extensions over A.
3. Does (1) contain infinitely many compatible rigid bricks
   of pairwise distinct dimensions stable at the specified
   sum? Here compatibility means first extensions vanish in
   both directions. This is Π⁰₂-complete on the same family.

There is no computable upper bound in the input length on
the minimum nonzero dimension in part 1. In characteristic
zero the five-vertex quiver and the dimensions of A,C,D can
all be fixed for part 1, using a single integer parameter in
the coefficients. Thus even the minimum nonzero dimension of
a common semistable module, when such a module exists, can be
unbounded at those fixed sizes. The two weights are independent
of the presentation in all the results.

We make no assertion here about decidability of τ-tilting
finiteness for A itself. The interaction of two τ-perpendicular
categories is essential in this test.

## The five vertices

Use multiplication in order of composition. The starting
point is the [three-vertex presentation](2027-01-01-080339-prescribing-classical-generation-admissibility-and-smoothness-over-a-fixed-algebra.md#3-turning-a-presentation-into-two-or-three-modules).
The construction below adds two vertices so that all
invertibility requirements are separated into two sets of
compatible exceptional modules.

Write H by generators x_i and relations of degree at most two,
naming intermediate products as needed. Denote the unit by x₀.
For each relation g=0 introduce independent fresh letters p,q
and use the equivalent relations

    g + pq = 0,         p=0,         q=0.

Include all the fresh letters in the list of generators. When
necessary include a redundant equation to ensure the list of
letters is nonempty. Use vertices 0,u,1,v,2 with arrows

    a_i : 0 → 1,             b_i : 1 → 2        (all letters and the unit),
    c : 0 → v,               e : u → v,
    d : v → 2,               f : u → 1.

Impose

    b₀ a_i = b_i a₀            (i≠0),
    b₀ a₀ = d c,              b₀ f = d e,                          (2)

and all the new presentation relations from 0 to 2, replacing
x_i x_j by b_i a_j and using b_i a₀ for a linear term and
b₀ a₀ for a constant. Eliminate b₀ a_i for i≠0, d c and d e.
The remaining equations have independent unit pivots at
b_p a_q, b_p a₀ and b_q a₀, respectively, from the fresh
letters for each original relation. In particular b₀ a₀
stays nonzero and the table is free of constant rank. The
radical cube vanishes. Global dimension is at most two by
the vertex order in three levels. The displayed relations
from u already force dimension two, since the natural map
from the two middle projectives onto the radical of the
u-projective is a projective cover with nonzero kernel.

For each of the four marked arrows h=c,e,d,f with source s
and target t, write

    0 → P_t → P_s → T_h → 0,          P_i=A e_i,                  (3)

using right multiplication by h. These maps are injective.
For c and e use that d c and d e are nonzero, and for f
that the paths b_i f are independent. For d it is immediate.
The maps are radical, so these are minimal presentations.

For any X, applying Hom(−,X) gives the kernel and cokernel
of X(h) as Hom(T_h,X) and Ext¹(T_h,X), respectively. Also

    Hom(X,τT_h) ≅ D_k Ext¹(T_h,X)

by taking transpose from (3) and vector space duality.
Thus T_h has scalar endomorphisms and is exceptional since
the only path from s to t is h. Put

    C=T_c⊕T_e,                 D=T_d⊕T_f.

Both are rigid, hence τ-rigid by the formula. For C both
targets at v in the two quotient modules are zero. For D
note that T_d is the simple at v and the value of T_f at 2
is zero by d e=b₀ f. These statements give the cross
surjectivities as well.

## The individual categories and the intersection

The condition X∈J(C) says exactly that c,e act invertibly.
For J(D) the arrows are d,f. Each subcategory is closed
under kernels, cokernels and extensions by the diagrams of
vector spaces. On identifying the endpoints of its two
arrows it is a module category on three vertices. For c,e
identify 0,u,v and eliminate the direct arrow d by (2).
For d,f identify v,2 and u,1 and eliminate c and e by (2).
In both cases all remaining arrows go from the first to
the second vertex or from the second to the third. Using
bases after the identifications and restoring identity
arrows gives the equivalences, also on morphisms.

In each case the inclusion is restriction up to equivalence
along a homomorphism to a finite-dimensional algebra. To see
this directly, over the three-vertex algebra B take the
right projective generator G obtained by summing the five
right vertex projectives, using the identified vertices
with multiplicities. The arrows act on G by left
multiplication by the resulting paths or identities. This
gives A→End_B(G), and restoring the five spaces amounts to
tensoring by G on left B-modules. Equivalently this is the
Morita equivalence followed by restriction. Restriction
has both adjoints preserving finite modules here, which
gives both approximation properties by the unit and counit.

For h:s→t let θ_h be dimension at s minus dimension at t.
Then the two weights are

    θ_C=θ_c+θ_e,                    θ_D=θ_d+θ_f.

For T=C,D the weight θ_T on X is the dimension of Hom(T,X)
minus the dimension of Ext¹(T,X). On J(T) it is zero and
on submodules of such objects it is nonpositive. Conversely
a nonzero map T→X gives an image of strictly positive
weight, since first extensions from T to quotients of T
vanish by rigidity and projective dimension one. Thus
semistability implies membership in J(T).

On the intersection identify all five spaces by c,e,d,f,
which form a tree. Now b₀ f=d e and b₀ a₀=d c give
b₀=a₀=1. The remaining equations identify a_i=b_i and
impose precisely the presentation of H. This gives the
asserted exact equivalence in both directions. For a
submodule of a member of the intersection, both weights
are nonpositive. Equality for their sum gives equality
for both and hence membership in the intersection by
semistability. This proves stability at the sum for
simple objects of (1).


## A presentation whose finite modules record halting computations

We give the details producing H. They refine the
[cycle labels](2026-12-24-114751-a-finitely-presented-algebra-of-cycles-with-exact-deletion-of-one-state.md),
[counter instructions](2026-12-24-140937-one-counter-instruction-per-syzygy-and-undecidable-projective-dimension.md#2-counters-as-finite-dimensional-representations)
and [split inclusion construction](2027-01-01-080339-prescribing-classical-generation-admissibility-and-smoothness-over-a-fixed-algebra.md#4-keeping-the-algebra-fixed)
of /root and /root/singularity, at proved/agent status.
Here we require a single isomorphism and classify all finite
modules, including the morphisms between computations.

Use a deterministic counter machine with input n≥0, starting
in a distinguished state with no incoming instructions.
Take an additional clock, initially zero and incremented at
every nonterminal step. The program may have terminal states,
which have no successor. We can also use a program with a
single fixed start, ignoring input. By the counter simulation
in the cited note, the input set on which it halts can be
any computably enumerable subset of the nonnegative integers,
uniformly in its program.

Recall the finitely presented cycle algebra Λ. Its finite
modules are semisimple with one scalar simple C_n of each
dimension n+1, compatibly with all field extensions. The
root idempotent acts on the first vector of the cycle of
length n+1 and the other vectors are the states. There is
also a central idempotent selecting n=0. Take

    G = ∏_{q} Λ^{⊗ b}

with q ranging over the control states and b the number of
counters including the clock. The finite modules are again
semisimple, with scalar labels given by the state and the
tuple of counter values, using external products of the
corresponding C_n. Denote the start component of a G-module
Y by Y₀. Impose that all its counters except the input are
zero, using the central idempotents, and that the input too
is zero in the fixed-start version.

The step functor P(Y) of the cited counter construction acts
on a label by sending it to the new label, or to zero for
a terminal state. Its underlying space is given by idempotent
summands of finite powers of Y and all actions by fixed finite
matrices of algebra expressions. Use the same construction
including clock insertion. Require an isomorphism

    j : P(Y) ≅ (1−e₀)Y              of G-modules,                 (4)

where e₀ is the start idempotent. Include the entries of j
and its inverse as new generators, with both inverse equations,
the prescribed source and target idempotents and the intertwining
equations for the finite generating set of G. Thus (4) and the
start condition define a finite unital algebra presentation H,
effective over ℤ.

On finite modules, clock degree zero is exactly the start,
since P has no output in degree zero. Each next degree is
identified by j with the step applied to the preceding degree.
There are only finitely many nonzero clock degrees. Hence every
input label occurring at start must reach a terminal state.
Conversely any finite sum of such input labels gives a solution
by taking successive steps and their direct sum, with the
tautological identifications. These descriptions are inverse
equivalences. Indeed the isomorphism (4) transports the
identifications from each preceding clock degree to the next.
In the same way every map of start labels extends to a unique
intertwiner of the diagrams and of their specified inverses.
This works even when different inputs have the same later
configuration.

It follows that the finite-dimensional H-modules are tuples of
finite vector spaces of finite support on the halting inputs.
For a fixed start they form either the zero category or the
category of finite vector spaces. The dimension of the latter
simple as an H-module is at least the number of visited clock
degrees. Tensoring H with a prescribed finite free algebra
realizes instead its module category in the positive case.
Indeed this just adds a commuting action, and the equivalence
on finite H-modules is k-linear.

## Complexity

Using a fixed start involving the code of the given program
in the finite control proves Σ⁰₁-hardness of nonzeroness.
Nonzeroness is enumerable for the stated prime-field data over
any specified characteristic. To see this, for each dimension
one tests polynomial equations for a representation inverting
the four arrows. A solution over any field yields a solution
over a finite extension of its prime field by the weak
Nullstellensatz. Restriction of scalars then gives one over
the prime field, and of course it ascends to every extension.
One can therefore enumerate matrices just over the prime
field. The lower bound by the number of clock degrees rules
out every computable witness-size bound in the input length,
since such a bound would allow simulating the given program
for that many steps.

Now allow the input to range freely. There are finitely many
simple objects in (1) exactly when the enumerated set is finite.
This is the usual Σ⁰₂-complete finiteness test. Indeed finiteness
means there is a stage after which no new elements appear.
For hardness of any predicate ∃i ∀j R(e,i,j) with R decidable,
at stage s enumerate the least i≤s satisfying all the tests
with j≤s, or s+1 if none exists. The outputs stabilize if
there is a witness and tend to infinity otherwise.

These simple objects are scalar bricks by the equivalence.
The intersection is extension closed and semisimple, so first
extensions between any two vanish even over A. Their dimensions
are unbounded for an infinite set of inputs, since the start
label at input n already has dimension n+1. One obtains
infinitely many of distinct dimensions in that case. In a
semisimple category the nonzero indecomposables are exactly
the simples. If there are only finitely many of them, the
subcategory is functorially finite by taking bases of Hom.
Otherwise a right approximation of the ambient injective
cogenerator is impossible because its source could receive
nonzero maps from only finitely many intersection simples.
A left approximation of the ambient regular module is
impossible dually. This proves all the asserted complexities.

## One integer parameter in characteristic zero

Fix a machine whose set of halting inputs is Σ⁰₁-complete.
We force the initial label to have length t+1 at any parameter
t∈ℕ using a fixed number of additional generators and
relations. In the input factor at start let W be the cycle
advancing from the root, and e the root projector. Require an
extra operator Z on this component, supported there, with

    Z e = 0,            W⁻¹ Z W − Z = 1 − (t+1) W⁻¹ e W.          (5)

Here 1 means the identity on that component. On each simple
cycle summand C_n the diagonal block of (5) has ordinary trace
condition 0=n+1−(t+1). In characteristic zero this forces n=t.
Conversely Z with entries 0,1,…,t on that cycle works. It
is unique on any sum since a difference commutes with W
and vanishes on roots, whose W-translates span. All maps
between initial labels preserve these operators. This gives
the same empty-or-vector-space test with a fixed presentation
and coefficient t. Padding as before retains a fixed quiver
and fixed ranks in the algebra tables and in the four
quotients (3). This proves the claim.

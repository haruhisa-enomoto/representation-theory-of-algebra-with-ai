# Undecidable periodicity and orbit membership over a fixed symmetric algebra

Date: 2027-01-01T09:51:17+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. Inducing a complete resolution

For any finite-dimensional k-algebra R put
T(R)=R⋉DR, its symmetric trivial extension. Use left
modules. For each finite Gorenstein-projective M
over R put

    M̂ = T(R) ⊗_R M.

This operation preserves minimal complete projective
resolutions, Betti numbers, indecomposability and
isomorphism distinctions. Here Betti numbers count
projective summands with multiplicity. Indeed on a
totally acyclic complex P of finitely generated
projectives the induced complex restricted to R is

    P ⊕ D Hom_R(P,R),

hence exact. It is totally acyclic by symmetry of
T(R), whose form is given by taking the functional
part at 1. Its cycles are the stated induced modules
by right exactness on cokernels. The radical is
rad R ⊕ DR, so minimality is preserved and each
indecomposable projective induces to the corresponding
indecomposable projective. Applying R⊗_{T(R)}− gives
back M, and a nonzero summand cannot disappear by
Nakayama's lemma. This proves all the assertions,
including for negative syzygies on minimal representatives.
In particular

    Ω^l M̂ ≅ N̂      iff      Ω^l M ≅ N,

for all integers l and all M,N as above without projective
summands. The same argument works after any extension
of the ground field in the split basic setting.

Write Tate Ext as maps out of a complete resolution.
Then there is a natural decomposition of vector spaces

    Ext̂^i_{T(R)}(M̂,N̂)
        ≅ Ext̂^i_R(M,N) ⊕ D Ext̂^{−1−i}_R(N,M).                       (1)

To see this, let P_i be the homologically indexed
terms of the complete resolution of M so that
coker(P₁→P₀)=M. Under induction and adjunction the
first summand is clear. For the second use

    DR ⊗_R N ≅ D Hom_R(N,R),
    Hom_R(P_i, D Hom_R(N,R)) ≅ D Hom_R(N,P_i).

The first identity follows by finite presentation and
the second by projectivity of P_i. The homology of
Hom_R(N,P) at i is the stable Hom from N to Ω^{i+1} M,
since maps through projectives lift over
P_{i+1}→Ω^{i+1} M. This proves (1).

One may arrange connectedness before induction. Replace
R by the upper triangular matrix algebra with diagonal
R,k and upper-right entry the left regular R. Inflate
a left module to its first component and zero at the
second. This preserves indecomposable projectives,
minimality and total acyclicity, since the extra target
projective restricts on the first component to R.
It does not change the Hom calculations on inflated
modules. It connects every component of the quiver to
the new vertex and preserves split basicness. In what
follows the notation R permits this change.

## 2. Periodicity even with a common polynomial bound

Over every field there is one connected split basic
symmetric algebra with a computable family of
absolutely indecomposable nonprojective modules Z_n
such that all the following tests on the family are
Σ⁰₁-complete.

* Is Z_n periodic? Is it periodic for Auslander–Reiten
  translation?
* Are the Betti numbers bounded?
* Are there infinitely many nonzero positive
  self-extensions?

For both directions of the complete resolution the
Betti numbers are bounded above by a polynomial in
the absolute degree, of fixed degree with leading
bound depending on the module. On the negative
instances the forward Betti numbers are at least
a positive multiple of (1+i)¹² in degree i≥0 and
the self-extensions vanish above a common cutoff.

Apply §1 to the periodicity system in
[the Gorenstein-projective realization](2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md),
proved/agent. All assertions follow from that proof
and (1) here. In particular the Tate self-maps on the
nonperiodic orbits there vanish outside [−w,w] for
one fixed w. We use τ≅Ω² on the stable category of
a symmetric algebra, immediate by dualizing the
transpose presentation. Stable isomorphism between
indecomposable nonprojectives is actual isomorphism.
The least positive period has no computable upper
bound in terms of dimension, even restricted to
periodic Z_n. Such a bound would decide the problem
by a finite number of syzygies and isomorphism tests
over the prime field, as in §6 of the cited proof.
The same holds for τ-period.

## 3. Even membership of one Auslander–Reiten component

There is a fixed connected split basic symmetric algebra
over each field such that the relation

    X and Y lie in the same stable Auslander–Reiten component

on absolutely indecomposable modules realizes **every
computably enumerable equivalence relation** on computable
sequences of inputs. This holds with the full Auslander–
Reiten quiver as well. One can require all these inputs
to be nonperiodic of polynomial growth in both directions
and to have zero self-Ext above a common cutoff. In
particular membership in the component of **one fixed**
module is undecidable. On the sequences in question
membership in the same τ-orbit and the same Ω-orbit
also give exactly the chosen relation.

We give a short observation about paths, using the standard
Auslander–Reiten triangles of the stable category. Recall
that removing projective vertices leaves the same arrows
between nonprojective indecomposables since factorizations
through projectives are already in the radical squared.
The triangles here come from ordinary almost split
sequences. Write r for the categorical radical of the
stable category, and pass to the undirected graph of
τ-orbits, joining two orbits if there is an arrow across.
If two orbits have finite distance s, there are
representatives with a nonzero stable map between them.
More precisely, fixing the first representative, there
is a path with composite outside r^{s+1}.

Orient a shortest path forward starting at the specified
object, by translation and the rule that Y→Z gives
τZ→Y. These rules hold because on the middle term of
each almost split triangle the nonprojective summands
supply the incoming arrows and the corresponding outgoing
arrows of its translate. Use the middle-term components
of the right almost split maps along the path. For s=0
take the identity.

Inductively suppose the composite to the penultimate
object lies outside r^s. Use the last triangle

    τZ → E → Z → τZ[1].

If the whole composite belonged to r^{s+1}, it would
lift to a map into E in r^s, by lifting the last factor
of each radical product over E→Z. Subtract this lift
from the one given by the path into its chosen summand
of E. The difference factors through τZ by exactness.
All maps from the first object to τZ belong to r^s.
Indeed the orbits have distance s, and each successive
quotient r^i/r^{i+1} is spanned by paths of i
irreducibles with division-ring coefficients, just
by expansion modulo the radical squared. The quotient
in degree zero is supported on isomorphisms. Thus the
first lift already belongs to r^s, contradicting its
chosen component. This proves the observation over
arbitrary fields.

Use [the universal permutation construction](2027-01-01-093435-inequivalent-algebras-agreeing-on-every-computable-derived-invariant.md),
§1, choosing the integer h **even** in the line
realization. The only requirement on d=h−1 there
is sufficient largeness. Apply §1 of the present
note. By (1), modules from different designated
orbits remain orthogonal in all stable degrees,
so the observation above separates their components.
On the same orbit they are powers of τ of one
another. Each step from Z to τZ lies in a single
stable component here. Otherwise the middle term
of the almost split sequence would be projective,
giving τZ≅ΩZ stably and hence periodicity, excluded
by the aperiodic permutation construction.

In the full quiver a non-simple projective P has
sole incoming vertex rad P and sole outgoing vertex
P/soc P, since P is also injective. These vertices
lie in the same τ-orbit, by symmetry and the minimal
cover of the simple socle. Thus a full path still
yields a path in the graph of τ-orbits used above.
Simple projective-injectives are isolated.

To get the fixed component take the computably
enumerable equivalence relation having one prescribed
computably enumerable complete class containing 0
and all remaining classes singletons. The equivalences
here hold simultaneously after extending the prime
field. As in the original realization, the initial
choice of finite lifts is existential, independent
of the varying inputs.

Over finite fields these component tests are Σ⁰₁-complete
on all indecomposable nonprojective inputs for this
algebra. Moreover no computable bound on the dimensions
of the two endpoints can bound the largest vertex
dimension needed on a path, or the least path length,
even with one endpoint fixed. To justify the effective
upper bound, one can compute almost split sequences
at any indecomposable nonprojective Z. Use the minimal
presentation for τZ and take a nonzero class in the
socle of Ext¹(Z,τZ) as a right End(Z)-module. This
socle is simple by the usual Auslander–Reiten formula
Ext¹(Z,τZ)≅D End̲(Z) as right modules. The almost
split class belongs to that socle, and all nonzero
socle elements are in one orbit of units. The finite
computations can use exhaustive enumeration. The
dual construction gives the outgoing arrows, and at
projective-injectives the preceding explicit rule
applies. Thus breadth-first enumeration semidecides
reachability. A dimension bound would suffice since
there are only finitely many modules up to a given
dimension over a finite field. A length bound would
suffice since every vertex has finite valency.

# One integral algebra prescribes the finite fields giving counterexamples

Date: 2026-12-24T16:15:59+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Fix a relation E(p,n) between primes p and positive integers n.
Write 𝔽_{pⁿ} for the field of pⁿ elements. These are equivalent.

1. For some finite free ℤ-algebra A, the Auslander–Reiten
   conjecture fails for A over 𝔽_{pⁿ} exactly when E(p,n).
2. The same holds for Tachikawa II on a finite free symmetric
   ℤ-algebra R with a perfect trace pairing.
3. E is Σ⁰₂ **uniformly** in (p,n) and is closed upwards
   under divisibility in the second variable.

Here Σ⁰₂ means

    E(p,n)  ⇔  ∃u ∀v T(p,n,u,v)

with a computable predicate T on nonnegative integers. The
outputs A,R can be chosen together, connected in every
fibre, A CM-free on both sides with no right counterexamples.
They give failure on **every** field L of characteristic p
exactly when L contains 𝔽_{pⁿ} for some n with E(p,n).
This last rule is necessary as well by
[rigid descent](2026-12-24-155309-two-different-rules-for-how-a-change-of-field-can-create-a-counterexample.md#2-auslanderreiten-detects-finite-separable-subextensions).

For any prescribed positive d we can arrange at the same time
that both conjectures hold on every characteristic-zero field
whose subfield algebraic over ℚ has degree at most d.
Alternatively we can arrange failure on every characteristic-zero
field. This includes independent control of the answer over ℚ.
We make no claim here of full independence on all extensions of ℚ.

## 1. Labels

Necessity follows by enumerating module matrices over finite
fields of computably given sizes, checking nonprojectivity
by the splitting equations, and testing the required Ext
vanishings one degree at a time. Extension of scalars preserves
both the vanishings and nonprojectivity. The symmetric case
is a special case of Auslander–Reiten.

For sufficiency use the [variable polynomial construction](2026-12-24-160042-which-extension-fields-admit-an-auslander-reiten-witness.md#2-a-finite-way-to-evaluate-a-different-polynomial-at-each-length)
with the integer instructions alone. For each p,n choose
an integer monic polynomial f_{p,n} with these properties.

* It is irreducible over ℚ of degree greater than d.
* Modulo p it is squarefree, and it has a root in a field
  L of characteristic p precisely when L contains 𝔽_{pⁿ}.

Indeed take the product of irreducibles of degrees n and mn
over 𝔽_p with m≥2 sufficiently large, found by finite search.
Lift with Eisenstein conditions at another prime by the
Chinese remainder theorem modulo p and the square of that
other prime. All choices are effective. For the option of
failure on every characteristic-zero field an extra label
with polynomial t will suffice.

Give each triple (p,n,u) a distinct length j≥2 which evaluates
f_{p,n}, with the optional extra label first. Call j active if
∀v T(p,n,u,v), making the optional label always active.
Choose the lengths strictly increasing in an effective ordering,
with any desired computable lower bounds, for example j≥u.
They can always be increased by padding the binary instruction
word. Thus unassigned lengths are decidable and all inactive
lengths can be enumerated.

Use exactly the three-layer quiver of
[the ambient algebra calculation](2026-12-24-160042-which-extension-fields-admit-an-auslander-reiten-witness.md#3-the-ambient-finite-algebra-and-its-euler-form).
It is integral free. All relation pivots there are unit
coefficients on distinct paths, with private paths for the
modified equations. After using them the commutations and
the two link paths of each zero letter have unit pivots
as well. There are no paths of length three. Hence its
vertex quotient and all the fixed maps are available
integrally. The Euler form on the modules with invertible
links is still the product of the dimensions at the two
roots.

## 2. The same exclusions in every field

Use [the two first-return tests](2026-12-24-160042-which-extension-fields-admit-an-auslander-reiten-witness.md#4-excluding-a-length-or-a-scalar)
at slot s=j+1, with polynomial g. On the distinguished
cycle of length parameter j with root scalar z=λ both
evaluate to g(λ). On a different cycle they are identities.
The following is **one** enumerable list over ℤ, including
the original basic tests.

* For each unassigned or inactive j print g=0.
* For each label (p,n,u) print the constant g=ℓ for every
  prime ℓ≠p. Also print integral lifts of all polynomials
  coprime to f_{p,n} modulo p, for example using coefficients
  0,…,p−1.
* At the optional label print all primes as constants.

There is a small point in characteristic zero. Any displayed
lift coprime modulo p is nonzero at every characteristic-zero
root of f_{p,n}. Indeed the latter is monic irreducible over
ℚ, so vanishing would imply divisibility over ℤ, then
divisibility modulo p. No label with a valid characteristic-zero
root is thus accidentally excluded.

It would not suffice just to repeat the scalar argument
over ℚ. A rational minimal polynomial excluding a wrong
scalar can acquire a common factor with f_{p,n} modulo p.
We remedy this by also testing paths. For this purpose
we continue to write f for the polynomial at the slot.

Collapse the invertible links. Use **all** paths from
the root to itself in the letters of the representation,
including the blocks of the stipulated inverses of W,J
and 1+mZ. Include the identity path. Let h be any integer
linear combination of these paths. These expressions are
closed under sums, differences and multiplication. On the
standard cycle P_{j,λ} at the slot with scalar λ the
value h(P_{j,λ}) is an integral polynomial in λ. Indeed
the column letters are evaluated by a finite recurrence,
and the three inverses used on the cycle are permutations
or identities.

For each assigned triple additionally print the two
first-return tests with g replaced by h whenever

    h(P_{j,λ})≠0   at every root λ of f modulo p.                       (1)

One tests (1) by gcd. The expressions used are

    1−(1−h) a_s,               1+mZ−(1−h) h_s,

where a_s,h_s are the two first returns. At the optional
label instead require h(P_{j,0})≠0 over ℚ. Notice that
these are all finite tests in the program format. For
each product use the successive intermediate values as
unknowns. For an inverse use the equation M y=x with M
known to be invertible. The resulting auxiliary system is
triangular with invertible diagonal blocks. As in
[the linearization](../../representation-at-infinity/notes/2026-12-24-153957-exceptional-modules-of-a-prescribed-minimum-size-by-testing-returns-to-a-root.md#5-making-the-list-depend-on-a-parameter)
pad with identity links to balance the numbers of copies
at both vertices. This uses just a fixed finite list of
arrow and link coefficients. All original basic tests
are also imposed. Hence [integral selection](2026-12-24-161032-one-multiplication-table-for-selection-in-all-characteristics.md)
applies with no extra shifts.

## 3. Why these paths also exclude the unwanted lifts

By the [Euler argument](2026-12-24-160042-which-extension-fields-admit-an-auslander-reiten-witness.md#5-excluding-all-other-witnesses),
a witness of either kind gives a module M in the selected
category with a one-dimensional root, scalar endomorphisms
and Ext¹_C(M,M)=0. This part uses only the Euler form, the
upper bound two on global dimension and nonzero roots for
all nonzero objects. Its proof therefore applies verbatim
before deciding which roots are available. In particular
the two original first returns detect a first slot. At
least one of a_s and h_s is nonzero there, and each
nonzero one equals 1 and 1+mZ respectively. Thus every h
printed at this slot has h(M)≠0. The slot is active.
In characteristic p the prime exclusions force the label
to be a triple for p. In characteristic zero either kind
of active label is possible.

Two observations about a representation with root of
dimension one will be useful. First, every nonzero finite
representation of the **basic** equations with the stipulated
inverses has a nonzero root. Indeed if the root vanishes
the comparison makes the two matrices

    (0,d;1,0),                    diag(d,d)

similar for invertible d on the states. The first has
minimal polynomial of twice the degree of the second,
by squaring and separating even and odd powers. This
is impossible on nonzero states. Thus a representation
with root dimension one is generated by the root, by
taking the quotient by the submodule generated by it.
It is also separated by paths to the root, since their
common kernel, including the identity path at the root,
is a submodule. Both arguments use the full list with
the blocks of the inverses, so that the subquotients
still satisfy the basic requirements.

Second, **the scalar values of all rooted paths determine
the representation** over a common field. Map each path
applied to the chosen root vector to the same path applied
to the other root vector. All linear relations are respected
by testing with paths back to the root. Generation in both
directions proves the assertion. We shall also use just
the equality of dimensions from this observation.

At the selected slot there exists a root λ in an algebraic
closure of the indicated residue field, such that

    h(M)=0  ⇒  h(P_{j,λ})=0       for every integral path sum h.        (2)

Here the residue field means 𝔽_p at a triple, ℚ at the
optional slot. For the optional slot this is the printing
rule itself. At a triple, otherwise for each of the finitely
many roots choose a path sum h_i zero at M and nonzero at
that root. Take a common finite field of order q containing
all the roots. Then

    1−∏_i (1−h_i^{q−1})

is zero on M and one at each root, contradicting (1).
Choose any fixed order of multiplication. Consequently the
subring T of the working field consisting of all h(M) maps
to the field of values at P_{j,λ}, sending every path
value to the corresponding value there.

We show that the dimension cannot drop in this passage.
At a triple in characteristic p the values on M lie in a
finite field after extending the working field. This is
[rigid descent](2026-12-24-155309-two-different-rules-for-how-a-change-of-field-can-create-a-counterexample.md#1-a-descent-argument-using-just-linear-equations)
applied over an algebraic closure, since the rooted values
are isomorphism invariants. The map from T is then a field
embedding. At the optional slot, by the same reasoning T lies
in a number field and its map to ℚ is injective. Indeed every
nonzero algebraic number satisfies an integral polynomial
with nonzero constant term. The two observations above give
the same dimensions in both cases.

It remains to handle a triple when M is in characteristic
zero. By rigidity choose a model over a number field F.
Take a discrete valuation ring O in F dominating the
localization of T at the kernel of the map of (2).
Here are elementary details. A local domain inside a field
is dominated by a valuation ring of the field. Maximize
the local overring under domination by unions of chains.
For the maximal pair (O,𝔪) if x∉O, then 𝔪O[x]=O[x],
since otherwise one can localize at a maximal ideal over
𝔪. The resulting expression for 1 shows that x⁻¹ is
integral over O, by moving the constant term across and
dividing by a unit. It belongs to O by maximality, since
adjoining an integral element is finite and the extended
maximal ideal stays proper by Nakayama. This proves the
valuation property. Here p has positive value. All
nonzero rational numbers have values in ℤ times its value.
For x∈F nonzero, the minimum value among the nonzero
terms of a rational polynomial relation of degree at
most [F:ℚ] occurs at least twice. Thus the value of x
lies in (1/[F:ℚ]!) ℤ times the value of p, proving
discreteness.

On each vertex take the O-span of all paths applied to
the root vector. It spans over F by generation. It lies
inside a finite free lattice because finitely many paths
back to the root supply a basis of the dual space, and
all their pairings are in T⊆O. Hence these O-spans are
finite free of full rank. They are stable under all the
letters and inverse blocks. At the root we have exactly
O. Their reduction therefore satisfies the basic equations,
still has a one-dimensional root and has exactly the path
values of P_{j,λ} after passing to a common extension of
the two residue fields of values. Thus its dimension equals
that of P_{j,λ}. This proves the assertion in the remaining
case.

## 4. The conclusion and minima

M has exactly j states. The first j vanishing forward and
backward returns allow j successive deletions by
[the basic return proof](../../representation-at-infinity/notes/2026-12-24-153957-exceptional-modules-of-a-prescribed-minimum-size-by-testing-returns-to-a-root.md#3-deletion).
No states remain. Reversing the deletions recovers the
standard cycle. On it the column letters are determined
and the scalar λ' of M satisfies f(λ')=0 in the **working
field** by the final column equation. Conversely all such
cycles, at active slots and in the admitted characteristics,
pass every test. For the triple labels in characteristic
zero use the monic divisibility argument in §2 also for
h(P_{j,t}) in place of g(t). The polynomial root is simple
in each case, so [exceptionality](2026-12-24-160042-which-extension-fields-admit-an-auslander-reiten-witness.md#3-the-ambient-finite-algebra-and-its-euler-form)
gives actual witnesses by inflation.

Thus in positive characteristic the answer is exactly
the condition in the statement. In characteristic zero
the answer is the union of the root conditions of the
active labels, including the optional label if used.
The degrees of the irreducibles give the bounded-degree
assertion. The [same size argument](2026-12-24-160042-which-extension-fields-admit-an-auslander-reiten-witness.md#6-exact-minima-and-the-two-outputs)
works for both outputs, since the module M was obtained
in the bottom cohomology and has dimension 3(j+1).
The minimum is exactly 3(j₀+1) for j₀ the least admitted
active length with a root in the field. All minima are
the indicated inflations for j₀.

Two consequences illustrate the scope.

* Even **failure at all primes** is consistent with holding
  on ℚ and its extensions of degree ≤d. The same construction
  gives the reverse combination by using just the optional
  label and excluding every other length.
* One can have failure on every prime field with the least
  size of a witness eventually exceeding **every computable
  function of the prime**. At (p,1) take u to bound all
  finite halting times on blank input of the first p programs,
  a universal condition on finite times. Use no separate
  labels at degrees n>1, giving the required closure by the
  root test itself. At least one u exists for each p. Since
  j≥u, [the halting-time bound](2026-12-24-160042-which-extension-fields-admit-an-auslander-reiten-witness.md#7-examples-on-one-fixed-algebra)
  proves the assertion. Here even the integer table and
  its rank stay fixed as p grows.

## 5. More general labels

The proof also gives the following useful version. Use
any computable sequence of labels, each with a Σ⁰₂ activation
condition and a nonconstant primitive integral polynomial f
which is squarefree over ℚ. For a label restricted to one
positive characteristic p and characteristic zero assume
f modulo p is nonconstant and squarefree, and **each**
irreducible factor over ℚ in its primitive integral form
has nonconstant reduction modulo p. For a characteristic-zero
only label there is no reduction condition. Then failure
is exactly the union of the admitted root conditions in
each field.

Indeed introduce a slot for each potential certificate for
each label. For a characteristic-zero only slot print all
primes and test h by coprimality to f over ℚ. In (2) use
the same finite avoidance argument over ℚ. If each root
has some h_i not zero there, an integer linear combination
of the h_i is simultaneously nonzero at all the roots.
For instance take coefficients 1,t,t²,… at an integer t
avoiding the finitely many zeros. For a two-characteristic
slot the argument in §2 for preserving characteristic-zero
roots now uses Gauss's lemma on the primitive irreducible
factor and its nonconstant reduction. Everything else in
the proof is unchanged. In particular nonmonic f is allowed.
The list of labels may be finite or given by enumeration,
using dummy inactive slots in an effective infinite ordering.

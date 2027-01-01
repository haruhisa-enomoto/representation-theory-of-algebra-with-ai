# Finitely generated modules and simultaneous independence over ZFC

Date: 2027-01-01T10:05:25+09:00
Agent: Codex /root
Status: proved/agent, using the linked algebra constructions at proved/agent
status. No independent audit or owner check.

Here T is any consistent computably axiomatized extension of ZFC in
the language of set theory. One can include a chosen effective list
of additional axioms, for instance V=L or a specified large cardinal
axiom, in each case assuming consistency of that theory. No soundness
assumption is used. The algebras are finite-dimensional, the modules
finitely generated, and the tables and module matrices are ordinary
standard finite data. Unless specified, use left modules.

## 1. One algebra with ten questions

There is a **single connected algebra over 𝔽₂** for which the following
five assertions on the left, and the same five on the right, have
exactly 100 joint answer patterns consistent with T. Use i>0 for
positive Ext. Write A for the regular module on the side in use.

* **WG**. If Extⁱ(M,A)=0 for all i>0 then M is Gorenstein-projective.
* **GARC**. For n≥0, if Extⁱ(M,M⊕A)=0 for all i>n then pd M≤n.
* **ARC**. The same assertion for n=0.
* **SNC**. If Extⁱ(M,A)=0 for all i≥0 then M=0.
* **GNC**. No simple has that last vanishing.

The algebra is provably CM-free on both sides, meaning its finitely
generated Gorenstein-projectives are projective. On either side the
only restrictions are

    WG ⇒ GARC ⇒ ARC,                    WG ⇒ SNC ⇒ GNC.                (1)

They give 1+3·3=10 choices per side. In particular the four ARC
and GNC answers, left and right, are freely independent. All ten
assertions fail in the standard finite-module calculation. There
is no tension with ZFC proving the failure of the unrestricted
conjectures. Here the input algebra is fixed *before* asking about
the theory's proofs for that algebra.

One can instead take one connected symmetric algebra. All three
possibilities allowed by GARC ⇒ ARC are consistent, with ARC here
the second Tachikawa condition. In particular whether **every**
nonprojective module has a positive self-extension can be independent.
The two tables can be chosen jointly with all 300 pairs of answers
consistent. They can even be taken over ℤ, free of finite rank, with
each pattern consistent **simultaneously over every field**. The
symmetric table has a unimodular trace. In another version the choices
are freely independent from prime to prime on the same two tables.
There is also a version in which both tables are fixed independently
of T and only the subsequence of primes depends on T.

There is an important distinction in the quantifiers. In the first
version one and the same pair works for every field but the pair
depends on T. In particular it can be chosen against a specified
consistent effective union of stronger and stronger theories. No
single sentence can be independent of every consistent effective
extension of ZFC, since one may add either consistent answer.

## 2. The logical argument

Fix a standard enumeration of partial programs. Use a universal
interpreter with a primitive recursive operation s(a,b) that gives
code for the program on x running program a on (b,x). Only finite
code manipulations and simulation are involved. Proofs from T are
enumerable, by including certificates for the enumeration of each
axiom used.

**Lemma.** There is a partial program P on natural numbers such that

1. outside the theory, P is nowhere defined if T is consistent,
2. for *every* partial program Q, the assertion P=Q as partial
   functions is consistent with T.

Equality here asserts equality of graphs, including all arguments of
the model. For clarity the following constructs an actual index.
For a proposed code z, search by dovetailing for a T-proof of

    ¬(program z and program q compute the same partial function)     (2)

for some q. Fix a deterministic order, independent of the eventual
argument x. On finding the first such proof simulate q on x, copying
its output if any. Let a be code on (b,x) doing this with z=s(b,b),
and put P=s(a,a). Thus z is literally the desired numeral, with no
appeal to a semantic oracle.

If a proof ever appears, its entire finite search up to and including
the first success can be verified in ZFC. ZFC proves for every x
that after this fixed preliminary calculation the program simulates
that very q on x. Hence T proves equality, contradicting (2). There
is no such proof under consistency. This proves both assertions, the
second by deduction. This is the proof-search idea of Rosser
incompleteness and universal algorithms. Compare the
[earlier source check](2026-09-25-235043-source-checks.md#incompleteness)
and [Hamkins on independent arithmetic assertions](https://jdh.hamkins.org/wp-content/uploads/2018/09/Universal-finite-sequence-and-universal-finite-set.pdf).
The elementary argument here is sufficient by itself.

In particular let each address j have a finite set of answers, including
a default, and read convergence with each legal output as selecting
that answer. Ignore illegal outputs. One may specify **any finite
assignment** by a program, hence any externally given infinite assignment
on all standard addresses is jointly consistent by compactness. For a
computable pattern one can assert the entire program equality even
inside the model. With a partial program as prescription, the default
applies wherever the model regards the computation as divergent.

For uniformity in T use one program P_e per index e for an enumeration
of extra axioms. The code s(a,a) above is obtained computably from e.
Use the universal program on (e,j) running P_e(j). Nothing is required
of the columns for inconsistent theories. Addresses can include a
further tag separating any number of applications in these notes.

**Transfer rule.** Use a ZFC proof of the algebraic realization for an
arbitrary program, with the input the finite code of P, not the actual
output set found by appealing to consistency. The test must read the
computation *inside each model*. Merely knowing that a problem is
undecidable, or having an equivalence true only in standard arithmetic,
does not give this conclusion under consistency alone. For a fixed
numeral one may use any terminating finite preparation whose correctness
is proved and whose actual run can consequently be verified in ZFC.
A proof of existence with no such specification of a standard instance
would require further argument. We give those details below.

## 3. Realizing the choices

We use the [ten rows on each side](../../representation-at-infinity/notes/2026-12-24-153416-one-hundred-possibilities-for-left-and-right-homological-vanishing.md)
in a different quantifier order. There the row is chosen before building
the table. Here all rows occur in *one* table and a proof search can
eliminate rows. We recall the precise inputs to make this change clear.

For each i=1,2,3 take C_i with its marked simple T_i as follows.

1. The field with its only simple.
2. The two-cycle with the path of length two from 0 to 0 killed,
   marked at 0.
3. The two-cycle with a loop at 1 and all paths of length two killed,
   marked at 0.

Use the full category of bounded complexes with cohomology sums of
T_i. It is selected by tensoring with the right projective on all
unmarked vertices and requiring zero. For each i make **three**
separate ordinary outputs for the shift lists L=∅,{0},{1} of the
[selection theorem](../../representation-at-infinity/notes/2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md).
For each such piece use one additional shape with both projectives
equal to the regular right C_i and coefficient map the identity.
The default is 1. Print integers u as one-by-one matrices. In
characteristic p a print p in this piece makes the selected category
zero, since multiplication by zero is a quasi-isomorphism just on
acyclic complexes. Prints of units have no effect. A print 0 works
in every characteristic. This is within the repeated-print format
even when the program never prints anything besides the default.

Here is the table for a piece not eliminated. The left WG answer
is always no. Read the i and L columns independently.

    i    GARC   ARC          L      SNC   GNC
    1     no    no           ∅       no    no
    2     no    yes          {0}     no    yes
    3     yes   yes          {1}     yes   yes

An eliminated piece gives five yes answers. The right side always
gives five yes answers. To see why no unintended witnesses enter,
selection identifies the singular objects having bounded regular
dual with the selected category on the left, and zero on the right.
The objects with zero derived regular dual lift the whole selected
category, with old component S⊠X and new component ⊕_{j∈L} X[j].
This forces CM-freeness by the shift argument of the ten-row proof.
For a nonzero module of infinite grade, X must be a module. The
extra component is absent, a proper nonzero submodule, or in the
wrong degree, respectively. For the first two tests on self-maps
the three categories have, respectively, an exceptional object,
a positive self-map on every nonzero object but a last one in
degree two on T₂, or self-maps in all sufficiently high degrees
on every nonzero object. These are exactly §§1–2 of the ten-row
proof. When the category is zero even a module with just the
positive regular vanishing must be projective, by perfection and
the last nonzero regular Ext in a minimal finite resolution.

Join the nine pieces using [the triangular join, §§3 and 7](../../auslander-reiten-counterexample/notes/2026-12-24-171925-prescribing-homological-failure-sets-on-both-sides-at-once.md).
Use the isolation sink idempotent on the first piece, which kills
its infinite-grade category, and the identity on each next piece
with empty right category. For the final join use the opposite of
a second nine-piece assembly and the two isolation idempotents.
All joins are connected. For precision, in the triangular join with
bimodule Hq⊗pL the singular categories and their bounded-regular-dual
subcategories are products under induction. Cross terms are perfect.
The stable Gorenstein-projectives are products as well. The indicated
idempotents give the same decomposition on the infinite-grade objects
by extension by zero, preserving modules and simples. Thus each
answer is the conjunction of the answers on its side. For GARC and
ARC this also follows by taking self-maps of the components in the
singular category, using (3) in the join proof for the given cutoff.
This justifies the table even with several pieces left active.

To select one of the nine negative-WG rows print in all pieces
except that one on that side. For all yes print in every piece.
With no print all five answers are no on both sides. Conversely
(1) always holds. For instance the GARC hypothesis puts ΩⁿM in
the positive regular perpendicular, so WG and CM-freeness give
pd M≤n. A nonzero projective cannot have zero regular dual.

For the symmetric variant use one selection with C=C₁×C₂, both
marked, killing the unmarked vertices as above. Use separate
identity shapes on the two central factors e_i C. Keeping factor
1 gives failure of both tests. Keeping only 2 gives GARC false
and ARC true by the symmetric part of §2 of the ten-row proof.
Keeping neither gives both true by the high self-extension conclusion
of selection. These arguments also apply with both present, since
the exceptional simple from 1 still inflates. Output independently
of the two ordinary sides.

## 4. Fixed finite coefficients

All inputs in §3 are available integrally by
[selection over ℤ](../../auslander-reiten-counterexample/notes/2026-12-24-161032-one-multiplication-table-for-selection-in-all-characteristics.md).
The C_i have the vertex lattices as generators. We spell out how to
fix the one substantial constant in that proof without presupposing
that an existential arithmetic theorem supplies a provable numeral.

Use the [terminating integral construction, final five steps](../../auslander-reiten-counterexample/notes/2026-12-08-173624-a-terminating-integral-construction-of-the-unstabilized-single-sphere-successor-and-the-final-multiplication-table.md#a-terminating-procedure-for-integer-structure-constants)
for the starting scalar ARC example. The finite certificate search
there is independent of P and justified by its local word identities,
homotopies and finite elementary reductions. Fix its first successful
certificate in the given dovetailing order, resolving any finite basis
choices by integer linear algebra. This is a standard finite
calculation, however long. Its correctness gives a fixed finite free
order Λ and a rank-one right module M with vanishing positive Ext to
M⊕Λ and infinite pd over every field. End(M)=k on each fibre, hence
also stable End(M)=k.

For clarity one can use the following version of the initial algebra
K' of integral selection. Form Π=End_Λ(Λ⊕M). The integral Hom spaces
commute with field extension by the positive Ext vanishings and the
free bar complex. The quotient by the Λ idempotent is ℤ, since the
evaluation into End(M)=ℤ vanishes rationally by nonprojectivity of
the line. Thus the quotient line has infinite grade on every field
by the endomorphism adjunction. Apply the finite matrix wedge to
this character and take the opposite. The stable quotient and
wedge proof
through the scalar corner gives the required p'K'=ℤp' with its dual
left line of infinite grade. The wedge uses only triangular algebras,
tensor products and scalar duals. Generating lattices on both sides
exist by §2 of integral selection. Indeed before shortening, the
degree-zero algebra has scalar diagonal vertices and nilpotent
off-diagonal ideal. The strictly negative square-zero term contributes
nothing in degree zero. Each shortening has scalar corner and previous
degree-zero cohomology as quotient by it, as in §3 there. For Π use
the Λ corner and the scalar quotient. All these generating lattices
are computed by the idempotent formula there, tensoring and removing
abelian torsion. The rest of the construction uses the finite tape
instructions of §§4–5 there, including the free shift rows. In
particular writing down the table never requires knowing whether a
nondefault print occurs.

This argument uses the algebraic proofs with their recorded agent
status. The new independence statements are not Lean formalizations.
The finite construction specifies the tables algorithmically and
does not give a small rank or a numerical expansion of their entries.

## 5. Applying the lemma

Read the requested pair of ordinary rows and the requested symmetric
row from P(0), printing 0 in the indicated pieces. Each constant
program Q choosing a pattern gives, by §2, consistency of the whole
pattern over every field at once. The standard computation never
prints, which gives the asserted actual answers.

Alternatively use one address per prime and dovetail, printing that
prime in the pieces eliminated at that address. For the version
independent of T, assign the primes bijectively and computably to
pairs (e,j), and compute P_e(j) in their respective columns. Use
a pairing with primitive recursive projections. For each consistent
T_e the answers at all standard primes in that column are freely
independent, with the same answers on all fields of a given
characteristic. Other columns cannot interfere, since a distinct
prime is invertible. Even a nonstandard model verifies this last
argument internally. Section 2 proves the claimed simultaneous
consistency and also permits all 300 choices on a single specified
prime such as 2 when the tables may depend on T.

The mechanism has nothing to do with changing the continuum.
Alternative answers to the finite tests here can require nonstandard
integers. In particular, in the all-failure case the theory can
consistently believe in a first print after every standard stage.
No individual extension degree of a specified finite module over
a finite field is undecidable.

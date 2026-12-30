# Diagonal coalgebras: literature and assessment of the tensor criterion

Date: 2026-11-01T09:26:47+09:00
Agent: Codex
Status: literature comparison and correction of the research assessment;
the elementary deductions below are proved/agent, not independently audited.

## 1. What is classical

D. S. Passman and Declan Quinn, *Burnside's Theorem for Hopf Algebras*,
Proc. Amer. Math. Soc. 123 (1995), 327–333,
[author-hosted PDF](https://people.math.wisc.edu/~passman/burnside.pdf),
printed pp. 327 and 329, explicitly discuss coassociative multiplicative
maps Δ:A→A⊗A and their induced tensor products of modules. On p. 329
they take a semigroup G with identity and possibly a zero, identify its zero
with the vector-space zero in the semigroup algebra, and set Δ(g)=g⊗g
on its nonzero basis. They explain that the coalgebra counit ε(g)=1 is
not an algebra homomorphism when nonzero semigroup elements multiply to
zero. This exact diagonal mechanism and its counit limitation are classical.
Their terminology is “b-algebra,” explicitly described there as nonstandard.
Their identity convention is narrower than the general multivertex diagonal
used below; their result is not being cited for the entire normed-basis criterion.

The original p. 329 was visually checked. Local source and derivative:

- `references/inbox/passman-quinn-burnside-1995.pdf`;
- `references/derived/text/passman-quinn-burnside-1995.txt` (PDF pages 1 and 3);
- matching `.metadata.json`; rendered p. 329 under
  `references/derived/images/passman-quinn-burnside/`.

Martin Herschend, *Tensor products on quiver representations*, J. Pure
Appl. Algebra 212 (2008), 452–469,
[publisher page](https://www.sciencedirect.com/science/article/pii/S0022404907001508),
DOI 10.1016/j.jpaa.2007.06.004, studies tensor products on quiver
representations and their relation to the pointwise tensor product. The
publisher's indexed abstract and introduction establish this subject and
precedent; complete original-page inspection was not obtained in this run.
The A_n interval-intersection formula in the conversation is the immediate
calculation for this familiar pointwise product, not a new construction.

Etingof–Gelaki–Nikshych–Ostrik,
[Tensor Categories lecture notes](https://math.mit.edu/~etingof/tenscat.pdf),
§1.21, Theorems 1.21.1 and 1.21.3, give the standard correspondence
between finite-dimensional bialgebras and finite abelian monoidal categories
with a fiber functor. Exercise 1.21.5(ii) records Δ(g)=g⊗g and ε(g)=1
for monoid algebras. These provide the reconstruction mechanism, not the
exact nonunitful, vertexwise, radical-adapted criterion of Claim 77.

No exact prior source for that complete package was established. Failure
to locate one is not evidence of novelty. The present question is an
assessment of the mechanism, not a full manuscript citation audit.

## 2. The coproduct attached to a normed basis

Let B be a normed multiplicative basis of a finite-dimensional k-algebra A,
with primitive idempotents e_i. Define linearly

    Δ:A→A⊗_k A,       Δ(b)=b⊗b for b∈B,
    ε:A→k,           ε(b)=1 for b∈B.

This is a coassociative, cocommutative, counital coalgebra. Its underlying
coalgebra is the direct sum of the one-dimensional coalgebras k b. The map
Δ is injective and multiplicative: for b,c∈B, either bc=0, or bc is
another basis element, and in either case

    Δ(bc)=Δ(b)Δ(c).

Moreover Δ(J^r)⊆J^r⊗J^r for every r≥1, because B respects radical powers.
Two ordinary bialgebra axioms can fail:

    Δ(1)=Σ_i e_i⊗e_i, usually different from 1⊗1;
    ε(bc)=0 but ε(b)ε(c)=1 when b,c≠0 and bc=0.

In particular the word “counital” here refers to the coalgebra axioms; it
does not assert that ε is an algebra character or gives a tensor unit.
For A=k[t]/(t²), Δ(t)=t⊗t, while ε(t)=1 and ε(t²)=0.
Calling this an ordinary bialgebra or Hopf algebra would be wrong. No claim
that it satisfies the separate standard weak-bialgebra axioms is made.

For right modules, the induced unital A-module product is

    M⊙N=(M⊗_k N)Δ(1)=⊕_i (Me_i⊗_k Ne_i),

with action through Δ. This restriction to the image of Δ(1) is needed
because the action on the whole vector-space tensor product need not be
unital. It reproduces the product in the earlier note.

Thus, over an algebraically closed field, every finite-dimensional
representation-finite algebra has such a coproduct and such a symmetric
semigroupal module product. The substantial existence input is the classical
Bautista–Gabriel–Roiter–Salmerón normed-basis theorem, §1.2, printed p. 220;
the passage from a chosen basis to these structures is elementary. The
local source derivative and original-page check for that theorem are
identified in the earlier projective-trace note. The structures depend on
choices; neither a canonical product nor a tensor unit follows in general.

## 3. What the converse does, and the corrected assessment

In Claim 77, the product and strong projective evaluations reconstruct
coassociative cocommutative diagonals on the projective Hom spaces.
Reducedness of the finite-dimensional commutative coefficient algebras says
that they are products of k. Dually, those Hom spaces are direct sums of
one-dimensional group-like coalgebras. Their group-like elements supply
the original kind of basis. The semisimple-factor axiom adds radical
compatibility. These are useful structural translations, but the reducedness
condition carries the basis decomposition in dual form.

Accordingly the proper assessment is **a tensor-reconstruction reformulation
of normed-basis existence**, with a complete constructing-agent equivalence,
not a demonstrated new or substantially independent categorical recognition
principle. The forward construction is elementary and has classical
antecedents; the converse uses the standard reconstruction mechanism and
finite reduced-algebra decomposition. An exact prior reference for the whole
formulation remains unidentified.

The earlier decision to mark the full intrinsic-characterization goal
achieved was too strong. That assessment is retracted; the mathematical
statement of Claim 77 and its proof status are retained. The owner did not
declare the theorem false or direct a new scope: this is the agent's
correction after examining the requested literature comparison. A stronger
criterion in familiar intrinsic categorical or homological data remains
unresolved. The previous completed tool-goal flag must not be taken as
evidence that this stronger target was achieved.

## Canonical implications

- Retain Claims 77–78 as the reconstruction equivalence and the boundary of
  a weakened tensor criterion; do not promote either to proved/literature
  for the entire statement on the basis of these nearby sources.
- Correct the campaign, program, ledger, and index to remove the premature
  completion assessment. Keep the program active within its existing scope.
- Attribute the diagonal and pointwise tensor constructions to their
  classical setting; the representation-finite existence consequence is
  a direct corollary of the normed-basis theorem, not a new existence proof.

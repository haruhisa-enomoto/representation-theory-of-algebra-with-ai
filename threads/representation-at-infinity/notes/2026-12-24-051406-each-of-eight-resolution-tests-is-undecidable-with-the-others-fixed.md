# Each of the eight tests is undecidable with the other seven fixed

Date: 2026-12-24T05:14:06+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Fix k=ℚ or any finite field. In fact we use only input tables over
the prime field, with the same answers after extension to any fixed
field of the given characteristic. Recall the [eight properties](2026-12-24-045846-which-kinds-of-unbounded-finite-resolutions-imply-each-other.md)
of left resolutions, in the order

    Cₑ ⇒ C ⇒ E ⇒ O ⇒ U ⇒ B,
    Cₑ ⇒ Eₑ ⇒ E,             Eₑ ⇒ R ⇒ O.

Here B,U mean infinite big and little finitistic dimension, O means
a nonzero two-sided orbit in the finite-pd profile cone and R means
positive finite-pd radius. E requires such an orbit zero at all
positive times. C asks for an infinite sequence of actual finite
predecessors by Ω from a nonzero projective. The subscript ₑ adds
an exponential upper bound on sizes going backwards.

**Theorem.** Choose any two consistent assignments differing in
one property. There is a computable list of connected split basic
finite-dimensional algebras whose assignments are among these two,
on which deciding between them is undecidable. One can impose all
of the following conditions.

* The number of simples is fixed along the list, the radical has
  eighth power zero, both right finitistic dimensions vanish and
  Δ_A=0.
* Whenever a left finitistic dimension is finite on the list it
  is bounded by a common constant.
* To vary B one can take U false. To vary any other property B
  is always true.

In particular the infinite little finitistic dimension test is
undecidable even with infinite big finitistic dimension, **no**
nonzero two-sided orbit in the finite-pd cone and hence radius
zero. The radius test itself is undecidable at infinite little
finitistic dimension. In that test the positive radius can be
bounded below by a fixed positive constant.

## 1. Fixed presentations and a varying matrix

We use [the two word problems](2026-12-24-023847-three-undecidable-tests-on-periodic-bricks-over-one-fixed-self-injective-algebra.md#2-the-two-group-inputs)
with their specified hypotheses. The group with undecidable word
problem is the torsion-free sofic group of Baumslag, Gildenhuys
and Strebel used by Kühne–Yashfe,
[arXiv:2206.03465v3](https://arxiv.org/abs/2206.03465v3),
Entropic_content.tex lines 430–448. For the fixed group with
undecidable detection of words by finite quotients use Slobodskoi's
construction as in Bridson–Wilton,
[arXiv:1401.2273v3](https://arxiv.org/abs/1401.2273v3),
BridWiltInvent3.tex lines 213–266.

Specifically use the [invertibility test](2026-12-24-023958-virtual-gorensteinness-is-undecidable-even-with-fixed-singularity-categories.md#2-an-invertibility-test-with-three-meanings)
with coefficient algebra E₀ fixed and polynomials p_ω depending
on the word. Write H_ω=E₀⟨p_ω⁻¹⟩ for the presentation adjoining
a two-sided inverse. Only lists I and III of that test are needed.

| List | H_ω nonzero | Nonzero finite H_ω-module |
| --- | --- | --- |
| I | iff the first group word is nontrivial | never |
| III | always | iff the second word survives in a finite quotient |

The statements hold over every field by Section 2 of the cited
test. Its Section 3 also gives a computable square linear pencil
D_ω in the generators of E₀ whose invertibility on any module
is equivalent to that of p_ω. Auxiliary variables compute one
letter or sum at a time and the intermediate equations have
unit triangular matrix.

## 2. Holding the number of vertices fixed

Take any one fixed substitution algebra B₀ of the constructions
in [the eight-test proof](2026-12-24-045846-which-kinds-of-unbounded-finite-resolutions-imply-each-other.md#3-all-assignments)
or [its all-fields forms](2026-12-24-051101-the-same-leading-size-law-with-four-kinds-of-compatibility.md). In the [ordinary
realization](2026-12-24-044820-realizing-a-nonunital-endomorphism-in-finite-projective-resolutions.md) use B₀⊗ₖ E₀, a finitely presented
algebra by pairwise commutation of the generator lists. Use σ⊗1
in both positions for the identical-action version. For [two
actions](2026-12-24-045435-compatible-predecessors-with-and-without-integral-multiplicities.md) use σ⊗1 and

    b⊗r ↦ χ(b)e⊗r

in the second action, where e=σ(1). Thus the second functor L
preserves the coefficient action and TL=LL=0 as before. In either
case the two actions on the E₀ factor are restriction to eV.

All these data are **fixed**, including the three-level Γ, the
lift M, shift, line, auxiliary base G and multiplicity. In the
mark test D add just the two-term complex of right projectives
given by D_ω using arrows at the first step, with z₀ for constants.
It is this enlarged D that is implemented by U' in Sections 4–5
of the realization. The diagram lift for the substitutions is
unchanged. In particular we are not putting more generators into
Γ when the input word length increases.

The old marks force locality on high homologies of the reduction
of a finite-pd module, and then the new mark forces invertibility
of D_ω there. Conversely on a local input with D_ω invertible
all the tests vanish after tensoring. These assertions follow
from the long exact homology sequences of the cones, for arbitrary
modules as well as finite ones. On the left B₀⊗E₀-modules the
new condition means extension to B₀⊗H_ω. Indeed the inverse
commutes with B₀. This full subcategory is closed under extensions
by the invertibility test, and both substitutions preserve it.
Thus the inflation calculations, including iterates and the
isomorphisms (4) for compatible sequences in the two-action
argument, still hold for inputs satisfying the condition. In the
two-action proof use N for the new three-level diagrams and the
same truncation to remove L. The mere presence of extra generators
causes no change of those proofs.

The cutoff for locality is uniform since the new summand is in
degrees 0 and 1. If H_ω=0 there is therefore a common bound on
**big** finite projective dimensions on this list, by (7) in
the realization. If H_ω has no nonzero finite module the bound
works for the **little** dimension. Indeed the local homology at
the first component vanishes past the cutoff, the next component
is one step later and the last has no positive homology. In the
other direction, tensor any witness V for B₀ with any nonzero
H_ω-module Z. Iteration gives T^m V⊗Z, so termination length is
unchanged. This gives infinite big finitistic dimension for each
of our unbounded inputs as soon as H_ω≠0. It gives the corresponding
little assertion when Z is finite.

The remaining transfers all use finite Z. Size ratios and the
bounds on forward and backward growth survive tensoring, and
so do compatible isomorphisms. For upper bounds restrict any
input to B₀. Thus the suprema c_m are the same as for B₀ when
such Z exists. The moment proof for identical actions, divisibility
for two different actions, and the moving-interval inequality in
Section 5 of the all-fields proof apply unchanged. Each uses only
the recurrence, linear tests and the bounds on terminating
B₀-modules. In particular no unwanted orbit or sequence has
been introduced.

## 3. Selecting exactly one property

To vary B, take list I and the constant multiplicity input from
Section 2 of the eight-test proof. Section 2 above proves exactly
the required alternative. For each of the other properties use
list III with the corresponding row of the realization table in
that proof, using the all-fields replacement for the rows U,O,E,C.
If a nonzero finite H_ω-module exists we have exactly that row.
Otherwise only B holds. The positive R row uses constant multiplicity
with ρ≥1/3 and the fixed shift d, so (1) of the realization gives
the claimed positive lower bound. A fixed product below cannot
decrease it or introduce a positive radius on the negative side
when varying R.

For the more general statement take the direct product with a
fixed example for the smaller of the two assignments. The union
of its true properties and the row for the tested property is
exactly the larger assignment. Finally apply the [extra vertex](2026-12-24-045732-one-vertex-preserving-all-long-left-resolutions-and-killing-the-quotient.md)
to this product. It preserves all tests, the radical bound and
the uniformity of bounds when finite. The extra vertex and all
the other vertices are fixed in number. Only the test matrix and
the vector spaces it changes grow. The realization operates over
the prime field by finite constructions as in Section 3 of its
proof. Alternatively the lifts needed here can all be fixed once
and for all. This completes the reduction.

## 4. No size bound for a single fixed degree

There is even an integer n₀ for which the following promise holds
on one list. Either all finite projective dimensions of finite
modules are <n₀ or they are unbounded. There is no computable
function of algebra dimension bounding the least dimension of a
module of pd exactly n₀ in the second cases.

Indeed use the U test with the uniform bound in the negative
cases, and choose n₀ greater. Every finite pd below an attained
one is attained by syzygies. For a finite field a proposed bound
would allow a finite search, deciding list III. The same conclusion
holds for ℚ and for the extension-field formulation. A positive
instance would have a bounded witness over the algebraic closure
of the chosen field, and a negative one has none by the same
reduction after field extension. Existence in a bounded size over
an algebraically closed field is decidable by finite polynomial
systems over the prime field. Specify the action and the ranks
computing Tor at degrees n₀ and n₀+1 against the semisimple right
quotient. These ranks use fixed finite portions of a right
resolution computed by ordinary linear algebra. Nonzero and zero
homology respectively test pd exactly n₀. Split rank conditions
into minors and invert nonzero minors by adding variables. One
can enumerate algebraic points and polynomial certificates of
1 in the ideal in parallel. One search terminates by the weak
Nullstellensatz. A computable bound would again decide list III.

On these lists there are also one-sided obstructions to
semidecision. For B the yes side cannot be semidecided because
trivial words in a fixed finitely presented group can be
enumerated. For each other property its no side cannot be
semidecided because words surviving in a finite quotient can
be enumerated.

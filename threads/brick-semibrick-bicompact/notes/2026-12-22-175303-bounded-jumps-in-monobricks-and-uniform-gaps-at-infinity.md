# Bounded jumps in monobricks and uniform gaps at infinity

Date: 2026-12-22T17:53:03+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be any finite-dimensional algebra over any field k.
Use any positive integer additive size |−| on finite modules,
for example k-dimension or ordinary composition length.
Here positive means strictly positive off zero. A monobrick
is a set of isomorphism types of finite bricks with all
nonzero maps between them monic. The dual is an epibrick.

**Theorem.** The following are equivalent.

1. A is E-finite.
2. No monobrick contains a chain

       N₀ ⊊ N₁ ⊊ N₂ ⊊ …

   with the sizes of the successive cokernels bounded.
3. In each monobrick the list of sizes, counted with
   multiplicities, is a finite union of sequences with
   gaps tending to infinity (allow finite lists).
4. In each monobrick 𝒟 every bounded size range is finite
   and there is a constant C(𝒟) such that for every h

       limsup_{d→∞} #{N∈𝒟 : d≤|N|≤d+h} ≤ C(𝒟).

The same holds using only the full lists of negative labels
of torsion pairs, or dually with epibricks, epimorphisms
and kernels. In particular no infinite monobrick in E-finite
type can have positive upper Banach density even counting
types of the same size separately. The constant in 4 is
independent of the window length. We make no assertion of
uniformity across all monobricks.

In E-infinite type one can make the chain in 2 by adding
one translated copy of a **fixed** finite brick at a time
inside a single generic brick. All cokernels are quotients
of that fixed brick. In particular their sizes are bounded
for every choice of the positive size. Another version
of 2 is that no infinite chain in a monobrick is generated
by images of one fixed member at each step, adjoining only
one such image per step.

## The sparse case

Any monobrick is contained in the negative labels 𝒩(t)
at t={}^⊥𝒟. Indeed all its proper quotients are in t by
monicity, and its members are in t^⊥ by definition. Here
a negative label means a nonzero member of t^⊥ whose
proper quotients are in t. Conversely the whole list
is a monobrick.

Suppose A is E-finite. Use the description of
[maximal directed ideals](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md)
on the negative side. All but finitely many members of 𝒩(t)
belong to the union of the 𝒩(s) for finitely many maximal
intervals I=[u,s] through t avoiding functorially finite
classes. The other ideals consist of sublabels of finitely
many fixed labels, hence have bounded sizes. E-finiteness
gives finiteness of bricks in every bounded size.

Fix one such I. By the [simultaneous label theorem](2026-12-22-063236-relative-simples-at-both-ends-of-a-wide-coatom.md)
there is a real additive weight θ strictly positive on
nonzero u, zero on W=s∩u^⊥ and strictly negative on nonzero
s^⊥. Thus it is nonnegative on s and its zero objects
there are exactly W. We use two further conclusions.

* θ(N) tends to zero on 𝒩(s) as |N| tends to infinity.
* Every sufficiently long M∈𝒩(s) has a submodule M′ with
  Hom(M′,W)=0 and |M/M′|≤c_I for a fixed constant c_I.
  Here the Hom notation tests all members of W.

If N⊆M from this list have |M|−|N|≤h, their quotient
belongs to s and its weight tends to zero when |N| grows.
Only finitely many composition vectors are possible for
this quotient with h fixed. Thus for all sufficiently
large |N| the quotient lies in W. It follows that M′⊆N,
so in fact

    |M|−|N| ≤ c_I.

This holds simultaneously for all such comparable pairs
in a late window of length h. In any chain there are at
most 1+c_I types in that window. Incomparable members are
Hom-orthogonal, so there are at most n per antichain by
E-finiteness, where n counts the simple types. Partition
the finite window by height to get at most n(1+c_I) types.
Summing over the finitely many I proves 4.

For 4⇒3 list all types with repetitions of size in
nondecreasing order. Split by the index modulo an integer
C≥max(1,C(𝒟)). The size difference between positions i
and i+C tends to infinity, by 4. Conversely each sequence
as in 3 contributes at most one in each sufficiently late
window of fixed length. A bounded-jump chain contradicts
4 by taking a window longer than C times the jump bound.

## The chain in E-infinite type

By the [generic simple at a rational pair](2026-12-22-005414-infinite-simple-objects-at-every-non-functorially-finite-pair.md)
there is a generic brick G almost torsion at a finite
torsion pair with torsion class t₀. Write Δ=End_A G
and take t={}^⊥G in finite modules. We have t₀⊆t.

For any specified nonzero finite submodule L⊆G we can
find a finite E⊆G containing L such that

    Hom_A(E,G) = Δ · (E↪G).                                (1)

Indeed G/L∈Gen t₀, so take the directed union of finite
E containing L with E/L∈t₀. The restriction maps into
Hom_A(L,G) are injective. Their images stabilize at the
intersection by finite Δ-dimension and directedness, and
the intersection is exactly the restriction of End_A G
by the uniqueness of extensions on these stages. This
proves (1). In particular E is negative at t, since all
proper quotients have zero Hom to G.

Use a left Δ-basis of G and choose a finite set S⊂Δ
containing 1 and the entries of the action matrices for
a k-basis of A. It generates Δ as a division algebra since
otherwise coordinatewise projections over the proper
division subalgebra would contradict the brick property.
Thus the k-algebra generated by S is infinite dimensional,
as every finite-dimensional domain is a division algebra.
Fix 0≠x∈G and take E as in (1) containing Sx. Start at
E and adjoin aE for every nonzero word a in S, in order
of increasing word length. Each addition meets the space
already built. Indeed if a=bs the vector ax belongs to
bE and is nonzero.

At each step the old module W and the addition aE have
only scalar restrictions as maps into G, meaning restrictions
of elements of Δ. Agreement on their nonzero intersection
forces these scalars equal, so W+aE again satisfies (1).
It is therefore negative for the **same** class t. Infinitely
many steps are strict by evaluation at x, and the successive
cokernels are quotients of E. Delete repetitions to obtain
2's forbidden chain. Applying the result to the opposite
algebra gives the dual by self-duality of E-finiteness.

The argument uses the same overlaps as the
[one-variable growth theorem](2026-12-22-172437-the-generic-brick-at-a-maximal-torsion-class-lives-over-a-curve.md), but needs
no maximality and no prior information on the division ring.

# Embeddings and surjections across a three-simple nonfinite torsion pair

Date: 2026-11-18T18:41:40+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A have three simple classes over an algebraically closed field
and let its two-term silting fan cover every integral weight. Suppose
t is a non-functorially finite torsion class, with f=t^⊥. A relative
simple B of f has all proper quotients in t, and a relative simple
D of t has all proper submodules in f. Nonzero maps from B to an
f-object are monic, and nonzero maps from a t-object to D are epic.
Both sides have filtrations by their own relative simples. [Relative
simples and their filtrations](2026-11-18-123323-large-semibricks-at-maximal-nonfinite-torsion-classes.md#embeddings-of-finite-relative-simples).

**Theorem.** There are relative simples Bᵢ∈f and Dᵢ∈t, indexed
by i≥1, with proper embeddings Bᵢ→Bᵢ₊₁ and proper surjections
Dᵢ₊₁→Dᵢ. Hom(Dⱼ,Bᵢ)=0 throughout. The other direction satisfies

    Hom(Bᵢ,Dⱼ) = 0 precisely when j=i or j=i−1.

For j>i all nonzero maps Bᵢ→Dⱼ are monic. For i>j+1 all are epic.
Writing bᵢ=[Bᵢ], dᵢ=[Dᵢ] in the ordinary simple basis, we have

    dᵢ₊₁ ≥ dᵢ+bᵢ,                 bᵢ₊₂ ≥ bᵢ₊₁+dᵢ

coordinatewise. Thus each sequence grows at least exponentially in
length. The initial terms can have arbitrarily large lengths and
the entire construction can preserve any prescribed finite strict
torsion and torsion-free observations at t.

## The largest orthogonal relative simple on each side

Any nonsimple brick X has only finitely many bricks orthogonal to it
on both sides. Indeed, E-finiteness gives both left and right finiteness
of every semibrick and forces the ordinary simples to be the unique
three-element semibrick. For the latter assertion, a three-element
semibrick has independent ordinary classes and is jointly stable.
Its weight is zero, where the stable objects are the ordinary simples.
Now apply the smaller Hom-perpendicular theorem to the singleton
{X}, of size 3−2. [Equal-class characterization and stability](2026-11-18-182758-stable-brick-families-from-equal-composition-classes-and-one-way-zero-hom.md),
[the two-simple reduced torsion class](2026-11-11-101620-two-simple-torsion-finiteness-and-closed-interval-coverage.md).

Start with a pair of nonsimple orthogonal relative simples on opposite
sides of t. It can be chosen inside R∩L^⊥ for L=T(X)⊆t and
R={}^⊥Y⊇t with arbitrary finite X∈t, Y∈f, and with both lengths as
large as prescribed. [Crossing a non-functorially finite class](2026-11-18-183827-finite-saturated-torsion-chains-and-orthogonal-bricks-at-nonfinite-cuts.md#crossing-a-non-functorially-finite-torsion-class).

For a nonsimple f-relative B in such a pair, its orthogonal
t-relative simples form a finite nonempty set. Any two distinct
members receive a nonzero map in at least one direction: otherwise
they and B would be a three-element semibrick containing B.
Such maps are epic. Thus there is a unique longest member D(B),
and it surjects onto every member. Dually, for a nonsimple t-relative
D with an opposite-side orthogonal, there is a unique longest
f-relative neighbor B(D), into which every such neighbor embeds.

Write T(−) and F(−) for generation as torsion and torsion-free
classes. We have

    t∨T(B) = T(B,D(B)),               f∨F(D) = F(B(D),D),

where the second join is taken among torsion-free classes. For the
first equality, consider a t-relative simple C. If Hom(B,C)=0,
then C is a quotient of D(B). Otherwise the image of a nonzero
map belongs to Fac B, and its cokernel is a shorter t-module.
Induction on length, using the relative-simple filtrations for
t-modules, proves that t⊆T(B,D(B)). The reverse inclusion is
immediate. The second equality is the vector-space dual argument.
This proof uses no maximality of t among nonfinite classes.

## Why the alternating choices never stop

Suppose D=D(B) and B=B(D). The pair S={B,D} is a maximal semibrick,
since a third orthogonal brick would violate uniqueness in size
three. It has a common nonzero integral stability weight. The
interval from {}^⊥S to T(S) is the numerical wide interval at
this weight, with difference Filt(S). By the two generation
equalities its bounds are

    {}^⊥S = t∩{}^⊥D ⊆ t ⊆ t∨T(B) = T(S).

The interval is isomorphic to the torsion lattice of a two-simple
algebra C. The embedding Filt(S)→mod A is full and exact, so
an infinite common-vector semibrick in mod C would give one over A. In
particular C is E-finite, since a missing integral weight gives an
infinite such semibrick. The rank-two theorem makes C brick-finite.
Every vertex in this finite interval is functorially finite: start
at its functorially finite lower bound and use the torsion mutation
theorem along covers. This contradicts the choice of t. [Numerical
bounds for a maximal semibrick](../../brick-conjectures/notes/2026-09-29-052403-stability-certificates-for-maximal-semibricks.md#criterion-and-finite-certificates),
[finite rank-two fan](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md),
[wide interval and mutation arguments](2026-11-18-183827-finite-saturated-torsion-chains-and-orthogonal-bricks-at-nonfinite-cuts.md#refining-each-change-to-covers).

Starting at the chosen B₁, define Dᵢ=D(Bᵢ) and Bᵢ₊₁=B(Dᵢ).
If an embedding Bᵢ→Bᵢ₊₁ or a surjection Dᵢ₊₁→Dᵢ were an isomorphism,
the associated pair would be mutually longest, which we just excluded.
All subsequent modules are nonsimple. Moreover Hom(X,D₁)=0: a
nonzero map X→D₁ would be epic and its composite onto the initial
t-relative neighbor of B₁ would still be epic. The same argument
works along all Dᵢ₊₁→Dᵢ. A nonzero map Bᵢ₊₁→Y is monic, so nonzero
on Bᵢ and eventually on B₁. These observations give
Hom(X,Bᵢ⊕Dᵢ)=Hom(Bᵢ⊕Dᵢ,Y)=0 for all i. Each of the pairs
{Bᵢ,Dᵢ} and {Bᵢ₊₁,Dᵢ} can be jointly stabilized preserving the
strict signs on quotients of X and submodules of Y by the same
finite separation argument as for the initial pair.

## The maps away from the two zero diagonals

If j>i, then Dⱼ is longer than D(Bᵢ). Hence a nonzero Bᵢ→Dⱼ
exists. Every such map is killed by composition with Dⱼ↠Dᵢ.
It cannot be epic; it is monic because the image of a map from
an f-relative to a t-relative simple which is neither monic nor
epic would lie in t∩f. Dually, if i>j+1, then Bᵢ is longer than
B(Dⱼ), so a nonzero Bᵢ→Dⱼ exists. It vanishes on Bⱼ₊₁⊂Bᵢ
and must be epic. This proves the Hom description.

In particular Bᵢ embeds in the kernel of Dᵢ₊₁↠Dᵢ, and the
quotient Bᵢ₊₂/Bᵢ₊₁ surjects onto Dᵢ. These are the claimed
coordinatewise inequalities. Both bᵢ₊₂ and dᵢ₊₂ dominate
bᵢ+dᵢ. Consequently bᵢ₊₂+dᵢ₊₂≥2(bᵢ+dᵢ), which gives the
exponential lower bound for each sequence separately.

There is an obstruction to making both inequalities sharp, which
also locates further extensions. For i≥2 put Kᵢ=ker(Dᵢ₊₁→Dᵢ)
and Qᵢ=Bᵢ₊₁/Bᵢ. Choose a cross embedding Bᵢ→Kᵢ and a cross
surjection Qᵢ→Dᵢ₋₁. Let K′ᵢ be the cokernel of the first and
Q′ᵢ the kernel of the second. Direct subtraction gives

    [K′ᵢ]+[ker(Dᵢ→Dᵢ₋₁)]+[Bᵢ₊₁] = [Q′ᵢ]+[Dᵢ₊₁].

If K′ᵢ belonged to f and Q′ᵢ to t, this would be a nonzero
equal-class pair with zero Hom from right to left. Thus K′ᵢ has
a nonzero t-submodule or Q′ᵢ has a nonzero f-quotient. In the
first case choose a least-length nonzero t-submodule E. Its
preimage in Kᵢ is a nonsplit extension of the t-relative simple
E by Bᵢ inside f. In the second case choose a least-length nonzero
f-quotient F. Quotienting Qᵢ by the kernel of Q′ᵢ→F gives a
nonsplit extension of Dᵢ₋₁ by the f-relative simple F inside t.
This applies to every choice of the two cross maps.

In a least rank-three counterexample, the difference [K′ᵢ]−[Q′ᵢ]
eventually leaves every bounded set of lattice vectors. At its
missing weight θ write δᵢ=θ[Dᵢ]>0 and βᵢ=−θ[Bᵢ]>0. Both tend
to zero by the preceding relative-simple weight theorem.
The kernel of Dᵢ→Dᵢ₋₁ belongs to f and has weight δᵢ−δᵢ₋₁<0.
The displayed equality therefore gives

    θ([K′ᵢ]−[Q′ᵢ]) = δᵢ₊₁+(δᵢ₋₁−δᵢ)+βᵢ₊₁ > 0.

These strictly positive values tend to zero, which is impossible
on a finite set of vectors. In particular at least one of the two
extra layers has unbounded length, with the maximum tending to
infinity. [Vanishing weights on large relative simples](2026-11-18-165624-the-side-of-an-extension-between-relative-simples.md#weights-at-a-non-functorially-finite-torsion-class).

The functorially finite bounds Rᵢ=t∨T(Bᵢ) decrease strictly, while
Lᵢ=t∩{}^⊥Dᵢ increase strictly. For the upper bounds,
Bᵢ₊₁/Bᵢ∈t gives Rᵢ₊₁⊆Rᵢ, whereas Hom(t,Bᵢ)=Hom(Bᵢ₊₁,Bᵢ)=0
excludes Bᵢ from Rᵢ₊₁. The lower bounds follow dually. Their
functorial finiteness follows from the finite generation equalities
and E-finiteness. The two families of rank-one presilting rays
stabilizing {Bᵢ,Dᵢ} and {Bᵢ₊₁,Dᵢ} are distinct: each pair is a
maximal semibrick and is the entire set of stable objects at its
ray. The existence of this configuration is a necessary condition
on a rank-three counterexample. The independent classes of its two
stable bricks still leave open finite equal-class zero-Hom witnesses.

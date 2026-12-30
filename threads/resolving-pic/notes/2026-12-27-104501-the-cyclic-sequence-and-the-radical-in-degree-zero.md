# Passing from positive Hochschild degrees to the radical in degree zero

Date: 2026-12-27T10:45:01+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let R be a finite-dimensional split algebra over a field k. Write
J=rad R and choose ℓ≥1 with J^ℓ=0. Assume characteristic zero,
or positive characteristic at least ℓ. All homology is over k.
Write

    U = ker(HH₀(R) → HH₀(R/J)) = (J+[R,R])/[R,R].

We give a finite filtration argument for the periodicity maps used
here, avoiding a limit of cyclic complexes.

**Lemma.** Suppose a linear endomorphism d of the cyclic bicomplex
commutes with its column shifts by two and preserves U on HH₀.
Suppose d² acts as zero on HHₙ for all n>0. Then d acts nilpotently
on U. More precisely, for 2q≥ℓ one has

    d^{2q} HH₀(R) ⊆ im(S^q : HC_{2q}(R) → HC₀(R)),
    U ∩ im S^q = 0.                                            (1)

In particular its trace on U is zero. The same proof works if d
is specified just on Hochschild and cyclic homology compatibly
with the maps I, S and B of Connes' sequence.

## The cyclic complex

Take the first quadrant cyclic bicomplex with chain spaces
Cₙ=R^{⊗(n+1)}. Its successive columns starting at zero have
vertical differentials b, −b′, b, −b′, … . Here b is the
Hochschild differential, and b′ omits the last cyclic face. The
horizontal arrows point left, from odd columns by 1−t and from
positive even columns by N=1+t+⋯+tⁿ, where

    t(a₀⊗⋯⊗aₙ)=(−1)ⁿ aₙ⊗a₀⊗⋯⊗aₙ₋₁.

Use the sum of the two differentials, which anticommute by the
cyclic identities. Projection off the first two columns induces
S. The kernel has homology HH since the b′ column is contractible
by insertion of the unit in front. This gives the exact sequence

    HHₘ → HCₘ → HC_{m−2} → HH_{m−1},

with maps I,S,B in that order. In particular HC₀=HH₀.
For a Hochschild cycle x, the composite B I is represented by
(1−t)sN x with s the insertion just described. Indeed in the
connecting homomorphism, put x in column two and cancel its
horizontal boundary N x with −b′ s N x in column one.

Now d² HCₙ lies in ker B for every n≥0 by the assumption on HH_{n+1}.
Exactness gives d² HCₙ⊆S HC_{n+2}. Iterating proves the first
inclusion in (1).

## A square-zero calculation

Choose a semisimple section D of R→R/J, possible since R is split.
First consider an algebra D⊕V with V²=0. Its cyclic bicomplex
splits by the number m of V letters. For m>0 with m invertible
in k we claim that

    HCₙ(D⊕V) in the part with m letters vanishes for n≥m.      (2)

For Hochschild homology use normalized chains relative to D. The
comparison sends all entries after the first to their classes
modulo D, balances over D and takes D-commutator quotients. It
preserves m. This computes ordinary Hochschild homology because
the normalized relative bar terms are projective bimodules by
separability of D, the bar resolution is exact by unit insertion,
and the projection from the ordinary bar resolution lifts the
identity.

In the part with m letters the only two nonzero normalized terms,
in degrees m and m−1, are both

    T = V^{⊗_D m}/[D,V^{⊗_D m}].

In degree m the first entry is in D and is absorbed into the next
one. The boundary from degree m to degree m−1 is 1−t, with t the
signed cyclic rotation of the m letters. The map B I from degree
m−1 to degree m on homology is induced by N. Indeed any tensor of
m radical letters represents a cycle already on ordinary chains,
and in (1−t)sN the terms with the inserted unit away from the
first position disappear on normalization. Hence

    B I : T/(1−t)T → ker(1−t)

is an isomorphism by averaging, since t^m=1 and m is invertible.
Connes' sequence gives zero cyclic homology below m−1 in this
part, and I is an isomorphism in degree m−1. Surjectivity and
injectivity of B there give vanishing in degrees m and m+1,
respectively. In higher degrees S is an isomorphism. This proves
(2), also for m=1. If V is graded by positive integers as a
D-bimodule, the assertion holds separately in every total weight.

## The filtration

Take the kernel of the cyclic bicomplex of R mapping to that of D.
The section gives a direct sum decomposition of complexes, preserved
by the column shifts. Filter this kernel by total radical degree.
Thus in each copy of Cₙ the filtration term Fᵃ for a≥1 is the sum
of tensors of J^{a_i} with Σ a_i≥a, taking J⁰=R. This starts at
the entire kernel for a=1. Multiplication respects this decreasing
filtration, as do t and N.

At a fixed total degree 1≤a<ℓ the associated graded complex is the
part of weight a for the radical-graded algebra. Filter it further
by allowing at most m positive-weight letters. Multiplication can
only decrease their number. In the successive quotient for m,
a product of two positive letters gives zero. This quotient is
therefore the part of weight a with m letters of the square-zero
calculation for

    V = ⊕_{j≥1} Jʲ/J^{j+1}.

Here 1≤m≤a<ℓ, so m is invertible. Formula (2) gives vanishing in
degree 2q whenever 2q≥ℓ. The two finite filtrations show that the
kernel complex modulo F^ℓ has zero homology in degree 2q.

It follows that on the kernel every class of degree 2q has a cycle
representative in F^ℓ. Its projection by S^q is zero already on
chains, since in total degree zero F^ℓ is J^ℓ=0. The other summand,
from D, maps under S^q into the section of HH₀(D), disjoint from U.
This proves the second assertion of (1). The argument uses preservation
of U in degree zero only, with no need for d to preserve either
filtration or the section.

## The trace on the two ordinary lattices

Let M be a finite R-bimodule projective on both sides. Assume there
are bimodule maps

    ε:M→R,        Δ:M→M⊗_R M,         (M ε)Δ=1=(ε M)Δ

and that coker Δ is projective over R⊗ₖRᵒᵖ. The maps M ε and ε M
apply ε to the indicated factor and then use the module action.
Write Aₚ and A₀ for the integer matrices of M⊗_R− on the split
Grothendieck group of projective left modules and on the composition
group of finite left modules. We claim

    tr Aₚ = tr A₀    in k.                                    (3)

Use the two [Hochschild transfers](2026-12-27-104348-two-hochschild-transfers-of-a-counital-bimodule.md)
L and R′ from left and right projective coordinates on M. In each
case the complementary projection in that theorem has image
isomorphic to coker Δ. The formulas commute with the cyclic
bicomplex and column shifts. The transfers have equal ordinary
traces on HH₀. In each positive Hochschild degree they are projections
onto the same subspace. In particular d=L−R′ maps into that subspace
and kills it, so d²=0 there on the entire Hochschild group.

To identify their actions modulo U, write D as a product of full
matrix algebras over k. Use ordinary matrix trace on each factor to
identify D/[D,D] with k^r, where r counts the factors. Its basis
is given by the classes of primitive idempotents e_j, one per type.
Take lifts of these idempotents in the chosen section.

For a left projective P with coordinates p_a,f_a, the class
Σ f_a(u p_a) modulo J and commutators of a left-linear endomorphism
u gives the ordinary traces on the multiplicity spaces of P/JP.
Indeed the coordinates exhibit P as a summand of a finite free
module. The indicated sum takes the matrix trace after extending u
by zero on the complement. Modulo J, each regular matrix block is
a sum of its simple columns, and the trace on the multiplicity
space is exactly the sum of the ordinary traces of the diagonal
blocks. The right-module formula follows by transposition.

Apply this to the endomorphism of M given by right multiplication
by a, and then to left multiplication by a on the right module.
For a∈J the endomorphisms are nilpotent, so both transfers preserve
U. For a=e_j they are projections onto M e_j and e_j M. Thus the
two actions on HH₀/U have matrices Aₚ and A₀ᵗ. For the second,
the multiplicity of the right projective e_i R in e_j M equals
dimₖ(e_j M⊗_R S_i), where S_i is the corresponding left simple.
This is the j-th multiplicity in M⊗_R S_i by splitness.

By (1) the trace of d on U is zero. Its trace on the entire HH₀ is
zero by the transfer theorem, giving (3) on the quotient. In
characteristic zero this is equality of the integer traces. In
positive characteristic the conclusion of (3) is only a congruence.

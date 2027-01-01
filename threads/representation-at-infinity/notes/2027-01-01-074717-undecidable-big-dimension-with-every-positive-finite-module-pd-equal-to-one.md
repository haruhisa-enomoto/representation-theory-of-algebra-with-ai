# Undecidable big dimension with every positive finite-module pd equal to one

Date: 2027-01-01T07:47:17+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

On connected split basic algebras with two simples and
radical cube zero, assume

    little left = 1,                 little right = big right = 0.

Over every fixed field, on prime-field multiplication
tables, finiteness of the big left finitistic dimension
B is still Σ⁰₁-complete. A machine halting after h
steps gives B=h+3, and a nonhalting machine gives B=∞.
No computable function of the input length bounds the
finite values. These promises use the minimum possible
little left dimension for positive B, and the minimum
simple count and Loewy length for infinite B.

For parameters over C=ℤ[t₁,…,t_d], every computably
enumerable union of closed sets occurs as {B<∞}
under the same promises, using a single affine-linear
table over C. Every left simple has infinite pd on
every fibre. In particular the primes with finite B
can be any computably enumerable set on a single
integral table with B infinite in characteristic
zero, f=1 in every characteristic and no right
positive finite pd.

## Proof

Use the [two-simple transducer](2027-01-01-063144-the-big-finitistic-dimension-is-undecidable-on-two-simples-with-radical-cube-zero.md),
the [weighted version with its exact time formula](2027-01-01-063409-fixed-multiplication-tables-with-prescribed-jumps-of-the-big-finitistic-dimension.md)
and the [closed-set extension](2027-01-01-064259-exactly-the-finite-big-loci-with-radical-cube-zero-and-no-finite-pd-simple.md),
all at proved/agent status. We modify the tests in
(4) of the first proof. We detail the change because
it affects the bottom possible degrees. Keep all
notation of those proofs, in particular U_i,W_i for
the multiplicities at the two vertices in degree i
and V_i=W_{i−1}.

Before adding the freely prescribed first-step
letters of the weighted proof, add two letters
c,d to the tuple, with polynomials

    P_c=I_s⊗c,                   P_d=I_s⊗d.

They do not appear in any original polynomial. Use
the usual rows (5) for the new letters, with fresh
coordinates. In addition to (4) take one new
z-coordinate y, and **two** new output rows

    A_c y,                       A_d y.

These rows are independent as coefficient arrays
by their own two products z a_c and z a_d. Add the
freely prescribed letters also for the new polynomials
as in §2 of the weighted proof. There is no change
in any of the zero-product requirements, the radical
bound, or the arguments on the left simples and
opposite dimensions.

By the same simple-summand argument as in §5 of
the transducer proof, the new two-row block must
be injective in each positive degree of a minimal
finite-length resolution. Indeed its input lies
on an arrow killed on the left by the radical, and
occurs in no other block. Surjectivity of M_i in
degrees i≥2 forces the block to be an isomorphism
there. The first old block simultaneously forces
A_{i,◦} to be an isomorphism. Thus for i≥2 there
are isomorphisms

    U_i ≃ V_i,                   U_i ≃ V_i ⊕ V_i.

For finite resolutions of finite modules all these
spaces vanish, and (8) there gives W_i=0 as well.
The little dimension is at least one by a direct
injection from P₀ to P₁. Take the coefficients
A_◦, A_t, A_L, A_x, A_R and A_c equal to one,
the unused coefficients zero. This is a map with
U=V=k and W=0 in §4 of that proof. Its first-layer
map is injective by (4), the added pair and the
triangular word rows. Explicitly with W=0 all
α,β positions disappear, so the suffix rows
vanish only on zero inputs by induction, and the
remaining coordinates of (5),(6) have coefficient
A_t=1. Its top map is injective by A_◦. Since
P₀ has zero second layer this proves the assertion.

For arbitrary modules the added block has zero
kernel in the recurrence, so every upper bound
from the weighted proof still holds. For all lower
witnesses of that proof tensor the trajectory spaces
from degree two onward by one further countable
space D. Let the old operators act as before
tensored by the identity. Use as c,d the components
of a fixed isomorphism D→D² on this extra factor.
The formulas for P_c,P_d and compression on the
other factors give exactly these same components
at every subsequent nonzero position. The new
test is therefore invertible throughout. In the
extra first step of §2B of the weighted proof
choose c,d to give any such isomorphism on V₁,
which is countably infinite. The independent
first-step letters still realize the prescribed
operators at degree two. All the remaining kernel
and resolution arguments apply verbatim. This
gives the stated values of B including the exact
time formula. For the finite-big locus use the
same weighted enumeration of simultaneous
polynomial equalities as in the closed-set proof.

The minimality claims follow from the socle test
of [the pd-two proof](2027-01-01-071811-projective-dimension-two-is-already-undecidable-on-three-simples.md)
for f=0 iff B=0, and the one-simple and radical-square
arguments at the end of the two-simple proof.

# Ordinary singular functors and a projective generator cut in two

Date: 2027-01-01T03:20:25+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Let A,B be finite-dimensional algebras over k. Write J=rad A,
S=A/J and T_A for the ordinary singularity category of finite
**right** A-modules. Suppose there is an exact sequence of
finite right modules

    0 → U → P → V → 0,                     P a projective generator.

Put G=S⊕U⊕V. Assume that at least one of these two classes
has only finitely many indecomposables up to isomorphism.

* Submodules of finite sums of G.
* Quotients of finite sums of G.

**Theorem.** Let F:T_A→T_B be a k-linear triangle functor whose
image thickly generates. There are constants c,h such that for
every finite **left** B-module X there is a finite left A-module
W satisfying

    |Ω_B^{n+h} X| ≤ c |Ω_A^n W|,        |Ω_A^n W| ≤ c |Ω_B^n X|        (1)

for all n≥0. Here |−| is k-dimension and syzygies are minimal.
In particular finite little left finitistic dimension passes
from A to B.

Some choices of the sequence give the following sufficient
conditions, each by itself.

* There is a square-zero ideal K with A/K of finite
  representation type. Take U=K and P=A in the first test.
* There is a two-sided ideal K⊆J with KJ=0 and A/K right
  torsionless-finite. The latter means that only finitely many
  indecomposable right modules embed into finite projectives
  over A/K. Again use U=K and P=A. Adding a semisimple
  summand to A/K preserves finiteness on submodules of sums.
  Indeed for a submodule of S^a⊕(A/K)^b the kernel of projection
  to the second factor splits off by a projection inside S^a.
* The quotients of finite sums of J are finite on
  indecomposables. Use U=J and the second test, dualizing the
  same observation about semisimple summands.

These include the
[earlier criterion for a representation-finite quotient](2027-01-01-014707-ordinary-singular-functors-when-a-quotient-has-finite-representation-type.md).
Indeed if A/I has finite representation type with I⊆J and
J²I=JIJ=0, set K=JI. The radical J/K of A/K is annihilated
on the right by I. Thus submodules of sums of J/K are finite
on indecomposables. Any submodule of a finite projective over
A/K not contained in the radical projects onto an indecomposable
projective summand under a coordinate projection. Splitting it
off and repeating proves right torsionless-finiteness.

The proof uses projective covers of functors as in the earlier
criterion. The new feature is a universal quotient depending
on each module. Its kernel need not be semisimple, and one
corrects a preliminary differential by a map into that kernel.
In the second test the direction of the recursion reverses,
so we use simultaneous linear equations.

## 2. Reduction to a category closed under submodules

Use the homological arrays

    H_n(M) = ( H_n(F(q_A M) ⊗ᴸ_B X) )_X

on Dᵇ(mod-A) from the
[ordinary comparison](2027-01-01-005336-ordinary-singularity-comparison-for-tensor-constructions.md#2-homological-functors-with-values-in-arrays).
One uses bounded representatives and roofs over B, working
modulo agreement for all sufficiently large n uniformly over
X. We have H_n(P)=0 there. Let D denote k-dual.

In the first test take Λ=A, G'=G and H'_i=H_i. In the second
take Λ=Aᵒᵖ, G'=DG and

    H'_i(N)=D H_{−i}(DN).

Thus H' is a covariant homological sequence on finite right
Λ-modules. In the second test it is the negative end of the
index i that matters. In either case call the relevant end
a tail. We suppress X in the construction.

Use the category C of submodules of finite sums of G'. It
is finite on indecomposables and contains the semisimples.
Let K=ann_A G, viewed also as an ideal in Λ. Since PK⊆U
and UK=0 we have PK²=0, so K²=0 by the generator hypothesis.

In both tests K as a right Λ-module belongs to C. In the
first, take a finite sum of P containing A as summand and
use PK⊆U. In the second use the pairing

    V ⊗_A K → P,                (p+U)⊗a ↦ p a.

This is well defined since UK=0. It separates the elements
of K because P is faithful. Composing with a basis of DP
embeds the left module K into a finite sum of copies of DV.

For each finite right Λ-module L set

    T(L)=⋂_{f:L→C, C∈C} ker f,      L°=L/T(L).

The quotient belongs to C by taking a basis of maps into a
fixed additive generator of C. Every map from L to an object
of C factors through L°. In particular R=Λ°=Λ/K belongs to C.
Thus if L⊆Q for a finite projective Q, projection of Q onto
Q/QK shows that

    T(L)⊆QK,                   T(L)∈C.                                (2)

The second assertion uses submodule closure and K∈C.

## 3. Exactness for the test sequences

At a single position of a common tail, each fixed finite
collection of maps, equations and exactness conditions holds.
In particular H'_i restricted to C gives a genuine covariant
functor by fixing bases of Hom between indecomposables. Use
the same convention for the finite tables of extension
classes in Ext¹_Λ between the chosen objects. Naturality of
boundaries for arbitrary matrices between their sums follows
by bilinearity from the tables.

We check that the long exact H' sequences hold on a common
tail for **all** short exact sequences in C, even for arbitrary
matrix sizes. Consider finite contravariant functors on C,
equivalently finite right modules over the endomorphism algebra
of its additive generator. The functors vanishing on R form a
Serre subcategory with finitely many simples. Every functor
D' there has a projective resolution

    0 → h_L → h_M → h_N → D' → 0,            h_Y=Hom_Λ(−,Y)|_C,       (3)

where L→M→N is short exact. Indeed a projective presentation
gives a surjection M→N by evaluation at R, and the kernel L
belongs to C. Conversely every short exact sequence in C
yields such a D'.

Use exactness of H' for one such sequence for each simple.
Here Tor over C means Tor over the indicated endomorphism
algebra. By (3) we get Tor₁(D',H'_i)=0 on simples, hence
throughout this Serre subcategory by finite length. This gives
exactness at H'_i(M). Moreover the boundary gives a map

    D'⊗_C H'_i → Tor₂(D',H'_{i−1}),

from the cokernel at N to the kernel at L. It exists by
the two zero composites with the extension class, identities
in the finite tables. It is natural since a map of such
functors lifts to a chain map of (3), hence to a ladder of
short exact sequences. Both sides are exact on the Serre
subcategory by the Tor₁ vanishing and (3). The map is an
isomorphism on its simple objects by construction, so is
one for every D'. This proves the asserted exactness.

## 4. Preliminary lifts

At each position choose a projective cover of H'_i on C,

    Hom_Λ(C_i,−)|_C → H'_i,             f ↦ H'_i(f) z_i.

An endomorphism of C_i fixing z_i is invertible. For every
semisimple M the resulting evaluation

    Hom_Λ(C_i,M) → H'_i(M)                                              (4)

is an isomorphism. For a simple target a nonzero map killing
z_i would be surjective and §3 would lift z_i to the proper
kernel. Surjectivity of the cover on this kernel contradicts
minimality. Use sums for semisimple targets.

Take the projective cover Q_i→C_i over Λ with kernel L_i.
Set p_i:L_i→L_i° and T_i=T(L_i). Thus T_i⊆Q_i K and T_i∈C
by (2). Use fixed covers on the indecomposables of C, then
take sums. The objects Q_i,L_i,T_i,L_i° come from fixed finite
lists since T commutes with direct sums. Use the sequences for
these covers and for T_i in L_i, and the sequence U→P→V
or DV→DP→DU as appropriate. Together with §3 they require
only finitely many Hom and Ext¹ tables for the naturality
of the maps between sums.

Write ∂ for the boundary for the cover of C_i. Choose

    g_i:C_{i−1}→L_i°,         H'_{i−1}(g_i)z_{i−1}=H'_{i−1}(p_i)∂z_i.

Lift the composite from Q_{i−1} to t_i:Q_{i−1}→L_i and view
this also as a map to Q_i. It takes L_{i−1} into T_i.

We need the following fact before imposing any complex
equations. If M belongs to C and f:C_i→M kills z_i then
the composite Q_i→C_i→M factors as b t_{i+1} for some
b:Q_{i+1}→M and **any** chosen lift t_{i+1} as above.

Indeed by (4) the composite of f to the top of M vanishes.
Write f' for the resulting map into the radical of M. The
element H'_i(f')z_i is the boundary for the radical sequence
of M of some element represented by a map from C_{i+1} to
the top of M, by §3 and the functor cover. Lift this last
map from Q_{i+1} to b:Q_{i+1}→M. Its restriction L_{i+1}→rad M
factors through p_{i+1}. Therefore b t_{i+1} is induced by
a map from C_i to rad M whose value on z_i is H'_i(f')z_i
by naturality and the formula for g_{i+1}. Subtract and apply
induction on Loewy length inside rad M, starting with (4).
This proves the fact.

## 5. The complex equations

Suppose t_{i−1} has already been chosen. Take a preliminary
lift t_i. Its restriction L_{i−1}→T_i induces

    u_i:L_{i−1}°→T_i

since T_i belongs to C. The ladder from the cover sequence
of C_{i−1} to the sequence for T_i in L_i gives

    H'_{i−2}(u_i g_{i−1})z_{i−2}
        = ∂' H'_{i−1}(g_i)z_{i−1}
        = ∂' H'_{i−1}(p_i)∂z_i = 0

by naturality and exactness. Apply the fact in §4 to the
map into T_i. Thus t_i t_{i−1}:Q_{i−2}→T_i factors as
b t_{i−1} for some b:Q_{i−1}→T_i. Replace t_i by t_i−b,
using the inclusion T_i⊆L_i. It is still a lift of the
same map and satisfies t_i t_{i−1}=0. This gives a solution
on every finite interval by increasing i. All maps remain
radical since L_i⊆rad Q_i.

This recursion suffices on a positive tail. To include a
negative tail, fix preliminary choices and use all corrections
b_i with image in T_i⊆Q_i K. The equations

    (t_i+b_i)(t_{i−1}+b_{i−1})=0

are linear in all corrections simultaneously since K²=0.
Every finite group of equations is solvable by the preceding
argument. For each X this is a system of scalar linear
equations over k with finitely many coefficients in each
row. A solution on the entire tail exists. Indeed assigning
to each coefficient row its constant term defines a linear
functional on the row span by finite solvability. Extend it
to the full direct sum of coordinate spaces and read off
its values on the basis vectors. Use t_i for the resulting
corrected maps.

## 6. The model on C

For a module M use the model with terms Hom_Λ(Q_i,M) and
differential given by precomposition with t_i. For M in C
its cycles are exactly the maps Q_i→M factoring through C_i.
Indeed let f:Q_i→M kill im t_i. Put D'=f(L_i) and let Y be
the image of the pair of maps from Q_i to M⊕C_i. Both D' and
Y belong to C. The cover sequence of C_i maps to

    0 → D' → Y → C_i → 0.

The boundary of z_i for this sequence is zero. Namely the
restriction L_i→D' factors through p_i. Thus the boundary
is obtained by applying the induced map L_i°→D' to the
image of ∂z_i, and this is zero since ft_i=0. By §3 the
element z_i lifts to H'_i(Y). The projective cover of the
functor gives a map C_i→Y representing this lift. Its
composite back to C_i is invertible, so the sequence splits.
But D'⊆rad Y as L_i⊆rad Q_i, giving D'=0.

Evaluating these cycles at z_i kills boundaries. Indeed for
b:Q_{i+1}→M the restriction to L_{i+1} factors through p_{i+1}
and kills ∂z_{i+1} since it extends across Q_{i+1}. This
gives the assertion by the formula for g_{i+1}. Conversely
the fact in §4 shows that every cycle with zero evaluation
is a boundary. Surjectivity holds by the functor cover.

The resulting natural identifications of homology with H'
respect the boundaries for our fixed sequences with end
terms in C. For a map C_i→N to the last term of such a
sequence lift its composite from Q_i to the middle term.
The restriction from L_i to the first term factors through
p_i. Composition with g_i gives the model boundary, using
the convention of taking the differential of a lift. The
defining equality for g_i gives exactly the H' boundary
by naturality.

## 7. Concluding the estimates

In the first test, apply §6 to U→P→V. Its boundaries are
invertible since H kills P. Hence the model is exact on P,
so also on A by the generator hypothesis. This gives the
complex of finite left projectives Hom_A(Q_n,A), with radical
differentials and exact on a common high tail. The dimension
of the top in degree n is |H_n(S)| since the model on S
has zero differential.

In the second test use DV→DP→DU. Here H' kills DP, so the
model is exact on DP and hence on DA. On DA the model is
the k-dual of the sequence of the Q_i. Thus the sequence
itself is exact on the relevant tail. Reversing indices,
Q_{−n} are finite left projectives with radical differentials
Q_{−n}→Q_{−n+1}, exact on a common high tail in n. The model
on DS has zero differentials, so

    |Q_{−n}/J Q_{−n}| = |Hom_{Aᵒᵖ}(Q_{−n},DS)| = |H_n(S)|,

where the first equality follows by dualizing S⊗_A Q_{−n}.

In either case take W as a cokernel at a fixed high index b.
Its minimal syzygy sizes in degrees j≥0 are comparable by
uniform constants to v(b+j)=|H_{b+j}(S)| by the top
calculation. Put u(n)=|Ω_B^n X|. Since F(q_A S) and
q_B(B/rad B) both thickly generate, there are fixed d,t
with

    v(n) ≤ d ∑_{|i|≤t} u(n+i),      u(n) ≤ d ∑_{|i|≤t} v(n+i)

on a common high tail, by triangles, shifts, summands and
the analogous top calculation over B. Choose b≥t sufficiently
high. Apply the first inequality at b+n and the second at
b+n+t. The one-step syzygy bounds then give (1) with h=b+t.
In particular if X has finite pd then W does also, and
pd W≥pd X−h whenever pd X≥h.

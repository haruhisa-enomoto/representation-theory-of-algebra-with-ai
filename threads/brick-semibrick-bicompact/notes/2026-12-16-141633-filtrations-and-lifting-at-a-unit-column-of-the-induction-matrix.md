# Filtrations and lifting at a unit column of the induction matrix

Date: 2026-12-16T14:16:33+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [two tilting faces](2026-12-16-133602-the-two-tilting-faces-detected-by-induction-at-a-stage.md)
over algebraically closed k. In that notation take a sufficiently
late stage S, X the lower tilting summand and N=τX. The simple
S-modules are U_i negative and T_j positive. As before J and G
are the kernels of induction and coinduction on ordinary B-modules.
The nonnegative unimodular matrix A has entries

    A_ki = ext¹_B(X_k,U_i) = hom_B(U_i,N_k).

Call column i a unit column if it is a standard basis vector.
Write

    ℰ = J^⊥ ∩ {}^⊥G.

## Results

If **every** column of A is a unit column, then

    ℰ = Filt_B(U_i,T_j : all i,j).                                (1)

Thus the S-simples are exactly the simple objects for the induced
exact structure on ℰ. Filtration multiplicities in ℰ are unique
and given by the inverse of the matrix of simple restrictions.
This also holds under the opposite hypothesis on C in Claim 123.
In particular (1) holds whenever one sign has a single simple,
so at every sufficiently late stage in rank three.

Suppose just column i is a unit column. Let L be any negative
label admitting S with U_i in its S-socle. For any **nonsimple**
positive S-label P every B-map L→P is S-linear. Thus under the
hypothesis on A in (1) a failure of linearity between labels
requires simple positive target. Under the opposite hypothesis
it requires simple negative source.

For such a column i and any negative vertex k, pullback is
injective on the following whole sum:

    ⊕_j Hom_B(U_i,T_j) ⊗ₖ Ext¹_S(T_j,U_k) → Ext¹_B(U_i,U_k).      (2)

Consequently for k≠i there is at most one intermediate T_j with
both spaces nonzero. There is an opposite assertion on pushouts.

## The unit test for images

Use

    𝒰 = J * Filt_B(T_j) ⊆ t,       Sub N = 𝒰^⊥.

Every proper quotient of U_i lies in 𝒰 when column i is a unit.
Indeed U_i is in Sub N since f⊆Sub N. The unique map U_i→N up to
scalars must therefore be monic, so a proper quotient cannot map
nontrivially to N.

For Z∈Sub N, any nonzero map a:U_i→Z is now monic, and

    Z/aU_i ∈ J^⊥.                                                  (3)

Indeed Hom_B(X,Z)=0. The map Ext¹_B(X,U_i)→Ext¹_B(X,Z) is monic
since its dual is restriction on maps to N, nonzero by cogeneration
and with one-dimensional target. Use the long exact sequence and
J=Fac X to obtain (3).

Every S-module lies in ℰ by adjunction. For such a
module, membership in Sub N is equivalent to the absence of a
B-submodule isomorphic to a T_j. Every nonzero B-map from T_j is
S-linear by its source sign, and we use the formula for 𝒰.

## Filtration of the interval

Assume A is a permutation matrix and take 0≠Z∈ℰ. By the definition
of G it receives a nonzero map from S, hence a nonzero map from
some S-simple by a composition series. If there is such a map
from T_j then it embeds, since proper quotients of T_j are in J.
Its cokernel belongs to J^⊥ since Ext¹_B(X,T_j)=0. Otherwise
Z∈Sub N by the formula for 𝒰, so we can use (3) for a nonzero
map from U_i. In both cases the cokernel remains in {}^⊥G by
quotient closure. Induct on ordinary length. This proves (1)
since ℰ is extension closed. Independence of the S-simple classes
proves uniqueness of multiplicities and the assertion on simple
objects. In the opposite case dualize the filtration.

## Failure of linearity

Let P be a nonsimple positive S-label. It is in Sub N, since it
has no positive simple S-submodule. Suppose a:U_i→P fails
S-linearity. By (3) its cokernel lies in J^⊥. It cannot be zero
since the two labels have opposite signs. Hence some nonzero
map from the cokernel to an S-simple exists, by the definition of
J. Composing gives a nonzero map q:P→T_j killing a, necessarily
S-linear by the sign. But the span of the deviations

    a(su)−s a(u),       u∈U_i, s∈S,

is a nonzero B-submodule of P in t, as an image of (S/B)⊗_B U_i.
Thus it equals P by relative simplicity, impossible since q kills
it. This proves linearity. If L replaces U_i and a map L→P
fails S-linearity, its restriction to any simple S-submodule
still fails by the [two deviation tests](2026-12-15-233518-lifting-through-the-torsion-radical-and-finiteness-of-the-double-centralizer.md#lifting-a-morphism-between-cones).
This gives the general assertion.

## Independent pullbacks

Each Hom in the sum (2) has dimension at most one by Claim 107.
Take a putative relation, dropping zero terms, and use one nonzero
map a_j:U_i→T_j and one nonzero class ξ_j for each remaining
index. The column a=(a_j)_j pulls the extension

    0 → U_k → W → ⊕ T_j → 0

with components ξ_j back to zero over B, giving a B-lift U_i→W.
There is no positive simple in the S-socle of W by nonsplitting
on each of the distinct simple summands. Thus W∈Sub N. If W lies
in f then the lift is S-linear by the target sign, impossible.
Otherwise its torsion submodule is nonzero and S-stable. It
contains U_k since the latter is the full S-socle. The quotient
by the torsion submodule is now supported on the positives, so
must vanish. Thus W∈t.

Apply (3) to the lift. Its cokernel is nonzero by signs, so again
a nonzero B-map from W to an S-simple must kill the lift. It is
S-linear, hence a scalar projection onto one of the T_j, impossible
since each a_j is nonzero. This proves (2).

For distinct U_i,U_k the target of (2) has dimension at most one.
Indeed distinct lines of extensions have Hom-orthogonal middles
by the semibrick property: a morphism preserves the subobject
and induces scalars on the two factors, which must both vanish
for distinct lines. The remaining map between the factors is
zero as well. This contradicts the equal-class test since the
restrictions lie in K. Dualize for the pushout assertion.

## Canonical implications

These results concern ordinary B-filtrations and B-maps on
modules admitting S. They do not assert that every object of
ℰ admits S, even when (1) holds.

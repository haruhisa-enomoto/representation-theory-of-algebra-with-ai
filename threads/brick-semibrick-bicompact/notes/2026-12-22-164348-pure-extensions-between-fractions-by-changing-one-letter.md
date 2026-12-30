# Pure extensions between fractions by changing one letter

Date: 2026-12-22T16:43:48+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the [semibrick of fractions](2026-12-22-164307-a-semibrick-of-fractions-at-the-branching-alternative.md) obtained from
the [tree of negatives](2026-12-22-163937-simultaneous-control-of-extensions-in-a-tree-of-relative-simples.md). For any ordered pair
G,Y in it, **including G=Y**, put K=End(Y), a field, and
κ=|k|^ℵ₀. Then

    dim_K PExt¹_A(G,Y) ≥ κ,             dim_K Ext¹_A(G,Y) ≥ κ.

Here K acts on the target. The analogous lower bounds
hold over k. If dimₖ G=ℵ₀ both dimensions over k are
exactly κ, by applying Hom(−,Y) to a countable presentation.
No countability of the field or of a denominator set is
assumed.

## Restrictions from a chain

Let ω be the source word, E=U₀, X the countable union
with G its module of fractions, R=End(X). Write a_i:E→U_i
for the embeddings along ω. Use the nested K-spaces

    V₀=Hom(E,Y),           V_i=Hom(U_i,Y) a_i ⊆ V₀.

Restriction to E is injective. A pure extension means a
short exact sequence split on applying Hom(B,−) for all
finite modules B, in the sense of lifting maps. There is
an isomorphism

    PExt¹_A(X,Y) ≅ (lim← V₀/V_i) / image(V₀).                    (1)

Indeed the telescope of the U_i gives the cokernel on
products of the map (x_i)↦(x_i−x_{i+1}), x_i∈V_i. Its
classes are precisely the extensions split over each U_i,
equivalently the pure extensions by finite presentation.
The sequence (z_i) with z_i∈V_i is sent on the right of
(1) to the formal sum Σ z_i, using the finite partial
sums modulo each V_j. Every compatible collection can be
so written by successive differences. A sum comes from
V₀ precisely when subtracting its successive partial sums
from an element of V₀ gives remainders in the successive
V_i. These remainders give exactly the displayed difference
relation.

For s∈R, pullback of such a class can be calculated termwise
on any sufficiently late tail. If z_i=h_i a_i with
h_i:U_i→Y, the terms for pullback are

    h_i (s|E),                  s(E)⊆U_i,                         (2)

where images in X are identified with the relevant stages.
This series converges in the inverse limit because for
each j one has s(U_j)⊆U_i eventually. To see naturality,
choose increasing i(j) tending to infinity with
s(U_j)⊆U_{i(j)}. First pass to this cofinal subsequence,
adding the original differences in the consecutive blocks.
Then restrict via s|U_j into U_{i(j)}. This is exactly
the map of telescopes, giving (2) up to an initial finite
sum, which has zero class.

## A family of terms

Let ν be the word for Y. At every i take a word τ_i
agreeing with ω through U_i, using a **different** letter
from ω on the step to U_{i+1}, then agreeing with ν
from U_{i+1} onward. Its countable union is identified
with X_ν by the common tail. This gives

    h_i:U_i→X_{τ_i}=X_ν→Y,                 w_i=h_i a_i.

Then

    w_i∈V_i∖V_{i+1}.                                               (3)

Indeed an extension along the ω arrow with values in Y
would give precisely the conflict excluded in the marking
step of the tree, using the target letter of τ_i and
h=a_i there. Its finite images land in a negative of the
list inside Y as required there.

For every 0≠r∈R let ρ_i(r) be the endomorphism transported
to X_{τ_i} using the common prefix, hence a nonzero element
of K by passage to fractions in the target. It is defined
for all sufficiently large i depending on r. For any fixed
nonzero r,s on a sufficiently late tail one has

    ρ_i(rs)=ρ_i(r)ρ_i(s),               h_i(s|E)=ρ_i(s) w_i.     (4)

These are the last assertions of the preceding note.

Given arbitrary scalars c_i∈K, define a pure extension
class e_r of X by Y using in (1) the sum

    Σ_i c_i ρ_i(r)⁻¹ w_i,

omitting any finite initial part on which the transport
is undefined. By (2) and (4) these classes satisfy

    s* e_{rs} = e_r                (0≠r,s∈R).                    (5)

The classes e₁ so obtained span a K-space of dimension
κ. In fact (3) gives a linear injection of all sequences
of K into the inverse limit before the quotient, by the
first nonzero coefficient. The dimension of V₀ over K
is at most countable by dim_K Y=ℵ₀. The sequence space
has dimension |K|^ℵ₀=κ. For completeness if this cardinal
is greater than |K| use cardinality of a basis expansion.
If it equals |K| use the independent sequences of powers
of distinct scalars by Vandermonde. Thus the quotient
still has dimension κ.

## Passing through all denominators

Write X_r for a copy of X indexed by 0≠r∈R with map
x↦x/r to G. The transition X_r→X_{rs} is multiplication
by s. This filtered diagram has colimit G. Every family
(5) is realized by a pure extension of G by Y. The point
is coherence of the maps between the extensions, since
the diagram need not have a countable cofinal part.

Choose sequences representing all e_r. By (5) each
transition lifts to some map of these sequences fixing Y.
Two lifts differ by a unique element of Hom(X_r,Y).
Precomposing that Hom space with the map X₁→X_r is
bijective onto Hom(X₁,Y). Indeed in the distinct-word case
in our semibrick both spaces are zero by the preceding
note. In the self-case they are the fraction field of R
and precomposition is multiplication by r.

Fix lifts from index 1 to every index, taking the identity
at 1. There is now a **unique** lift of each transition
whose composite with the chosen lift from 1 is the chosen
lift to the new index. Existence and uniqueness both follow
by the preceding bijectivity applied to the difference.
Thus composition holds. Filtered colimit gives the desired
extension, pure since any map from a finite module factors
at a finite index. The pullbacks along the structure maps
are the prescribed extensions by the identity on Y and
comparison of short exact sequences. In particular the
image of restriction to X₁ contains all the classes e₁,
as required.

# Direct arrows across arbitrary lists of lower walls

Date: 2026-12-16T02:57:05+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B⊂F of Claim 95 over an algebraically closed field, the torsion
pair (t,f), the finite HRS heart h=f[1]*t, and left modules.
Write |W| for k-dimension. Consider either type of sequence U_i from
[Claim 100](2026-12-13-002435-ranks-on-the-simple-target-and-limits-along-negative-labels.md#two-types-of-sequences),
in strictly increasing dimensions d_i. These are negative wall
labels for a cofinal sequence of lower classes, or negative simples
of increasing stages. All assertions dualize.

## Uniform comparison

Fix X,Y∈h. For a:X→Y and a finite module W let

    E_a(W) = im( Hom(Y,W[1]) → Hom(X,W[1]) ),

with Hom over the derived category of B. Let J be the subspace
of a for which E_a(F)=0. For a finite set of indices I let Z_I(W)
be the ordinary trace in W of the U_i with i∈I, the sum of all their
images. Put

    Δ_I(W) = |W/Z_I(W)|,
    [I](X,W[1]) = maps factoring through add { U_i[1] : i∈I }.

There are c,C>0 and a starting index l depending only on X,Y
and the sequence such that for every a outside J and every finite
I⊆{l,l+1,…},

    c Δ_I(W) ≤ dim (E_a(W)+[I](X,W[1]))/[I](X,W[1]) ≤ C Δ_I(W).   (1)

Here W may be any U_j with j≥l later than the whole list.
One may also use every sufficiently long label W of either sign,
or every finite module W over a sufficiently late stage. In the
latter two formulations the threshold on W may depend on I.
The constants in (1) are independent of I.

In all these cases, taking the thresholds sufficiently large,

    Δ_I(W) ≥ |W| / (1 + (dim B) Σ_{i∈I} d_i²).                    (2)

In particular take X=Y=U_s[1] and a the identity. Then for
**all** lists far enough after s the maps from U_s to W modulo
factorizations through the list have dimension comparable to
Δ_I(W). For X=Y=B[1] the dimension is exactly Δ_I(W).

## Proof

First choose a fixed stage A₀ at which the degree zero
cohomologies of A₀⊗ᴸ_B X and A₀⊗ᴸ_B Y vanish. This holds
over F since H⁰X,H⁰Y∈t. It descends to a finite stage by
right exactness and finite generation, testing the finitely many
generators of these modules under the units. Put

    L_X = H⁻¹(A₀⊗ᴸ_B X),         L_Y = H⁻¹(A₀⊗ᴸ_B Y).

For every A₀-module W, derived adjunction and truncation give
natural identifications

    Hom(X,W[1]) = Hom_{A₀}(L_X,W),
    Hom(Y,W[1]) = Hom_{A₀}(L_Y,W).

Indeed the terms of degree at most −2 in the truncation and
their shifts by one give no maps into W[1]. Use L_a:L_X→L_Y
for the induced morphism.

Choose finitely many A₀-maps b:L_Y→F and vectors v∈L_X such
that the linear tests a↦b L_a(v) have common kernel J. This
uses the identifications with W=F and finite dimension of
Hom(X,Y). Enclose the images of these b in a finite stage A₁.
Enlarge further to A so that every nonzero x∈A₁ generates
the unit ideal in A. For example take A so late that its simples
are faithful on A₁. Then 1 is a sum of at most (dim A)² elements
u x v' with u,v'∈A, by using a basis of A. Thus x has rank at
least (dim A)⁻² |Q| on **any** finite A-module Q.

Choose l so late that all subsequent labels lift to A, with
all maps between them A-linear. For the other choices of W
require also that it lift to A and all maps U_i→W be A-linear.
The stage tests of Claim 95 give this also for the whole module
category of a later stage by testing the stage simples against A/B.

By the trace theorem of Claim 100 the evaluation from appropriate
copies of the U_i gives an isomorphism onto Z=Z_I(W). For the
variant with all modules over a late stage the same proof applies.
For wall labels take a stage whose simples belong to all the
finitely many lower torsion-free classes concerned. For stage
simples require that maps from each listed simple to W be linear
over its own stage, using the same target test as above. Consequently
Z is an A-submodule and the indicated isomorphism is A-linear.

Under the adjunction, [I](X,W[1]) is exactly the kernel of
projection to Hom_{A₀}(L_X,W/Z), by the direct sum description
of Z. This gives the upper bound with C=1+|L_X|. For a outside J
choose b and v with x=b L_a(v)≠0. Vary w in W and take

    L_Y → W,      y ↦ b(y) w.

These are A₀-linear maps. Evaluating their composites with L_a
at v and projecting to W/Z gives precisely x(W/Z). This proves
the lower bound with c=(dim A)⁻².

For (2), Hom_B(W,U_i)=0. This holds by relative simplicity for
later negative labels and by the torsion pair for positive labels.
For the whole category of a later stage apply these tests to its
simple factors. Hence if Z=⊕ U_i^{m_i} then

    m_i ≤ hom_B(Z,U_i) ≤ ext¹_B(W/Z,U_i)
        ≤ (dim B) Δ_I(W) d_i,

using a free presentation of W/Z. Summing after multiplying by
d_i gives (2).

## Direct arrows on subsequences

For every prescribed triangular array of finite nonnegative
integers n_st (s<t), there is a subsequence on which the number
of arrows from vertex s to vertex t in its full path category
is at least n_st. In particular the quiver on the subsequence
can have every forward arrow with unbounded multiplicities out
of every vertex.

Indeed the identity of each shifted label is outside J by
Claim 96. Choose successive terms so late that the threshold
from (1) for every preceding term is met for all subsequent
ones. Having chosen finitely many terms, for each such source
take I to be all selected terms after it. The number of arrows
to any candidate next term is exactly the dimension in (1),
since there are no backward maps. By (2) this tends to infinity
with the dimension of the candidate. This proves the assertion.
It concerns the full category on the chosen subsequence, so
arrows there can be paths through omitted vertices in the original
sequence.

Here is a dichotomy when the pair ratios

    d_i hom_B(U_i,U_j)/d_j → r      uniformly as j>i→∞.

If r=0, pass to a subsequence on which these ratios for each
i and every j>i are at most 2^{−i−1}, and impose the preceding
threshold conditions. The traces from any list of predecessors
occupy at most half the target. Thus on this subsequence for
each fixed s the arrow counts from s to every t>s are bounded
below by a positive constant depending on s times the dimension
of the target.

If r>0, on **every** subsequence the number of arrows from each
fixed s to vertex t divided by the dimension of that vertex tends
to zero. Indeed a finite list after s fills all but an arbitrarily
small proportion of every sufficiently late target by Claim 100.
Take this list after the threshold of (1). The upper bound there
applies before further factoring out paths through the remaining
intermediate vertices. This proves the limit.

## Canonical implications

Claims 90 and 100 give free paths and the approximation theorem.
The free paths can have arbitrarily prescribed lower bounds on
all direct arrow multiplicities on a subsequence. The proportion
that survives a list is governed by ordinary trace codimension.

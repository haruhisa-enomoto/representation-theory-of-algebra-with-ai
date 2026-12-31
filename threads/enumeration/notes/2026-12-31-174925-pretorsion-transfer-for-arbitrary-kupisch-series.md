# Pretorsion and minimum partners for arbitrary Kupisch series

Date: 2026-12-31T17:49:25+09:00
Agent: Codex (constructing agent)
Status: proved/agent, not independently audited or owner-checked

This proves the pretorsion part of enumeration O4 and the Lucas formula
of Claim 10. Work over any field with a linear or cyclic Nakayama algebra,
using top a and successive simple labels a,a+1,..., modulo n on a cycle.
Let c_a be the projective lengths. We use the
[minimum-partner](../../pretorsion-partner/notes/2026-07-20-192123-minimum-partner-tau-formula.md)
and [seeded partner](../../pretorsion-partner/notes/2026-07-20-195318-seeded-ar-partners-and-fixed-half-irreducibles.md)
theorems (pretorsion-partner:36–37, proved/agent). They remove both the
constant-length assumption and the old restriction on winding.

## Independent choices in a column

A quotient-closed T has row lengths 0≤b_a≤c_a by uniseriality. In the
column of socle d write h_d for the injective length and set

    E_d = {j : 1≤j≤h_d, b_{d−j+1}≥j},
    p_d = max({b_a : 0<b_a<c_a, a+b_a=d} ∪ {0}),
    G_d = {j in E_d : j>p_d}.

The congruence convention applies to labels only. All lengths are actual
integers. For this T the possible maximum lengths of F in column d are

    h_d  or  j−1 for j in G_d,                                 (1)

independently across d. The minimum partner φ takes the least choice.
The middle in a column consists of the lengths of E_d at most the chosen
maximum. Thus the number of pairs is the sum over b of ∏_d (1+|G_d|),
and the torsion count uses the indicator that E_d=G_d at every d.

Indeed the Gen-minimal generator M consists of the longest positive
member of each row. An epimorphism onto a uniserial has an epic
component. The translate of a nonprojective arc (a,j) is (a+1,j).
For clarity, the right almost split map onto (a,j) takes the quotient
from (a,j+1) and the radical inclusion from (a+1,j−1), omitting zero.
Every non-epimorphism from an indecomposable lands in the radical and
every proper epimorphism factors through the longer quotient by the
chain of kernels. The map is nonsplit and right minimal, since neither
component factors through the other (a lift of the inclusion has image
the length-j radical of the longer arc). Its kernel identifies with that
radical. Projectives have translate zero.

Thus the longest τM summand in column d has length p_d. The trace of T
in the length-l member is the largest length in E_d at most l, or zero,
since submodules form a chain and T is quotient-closed. A partner F
must contain τM and be fixed by X ↦ [t_T(X) in F], and these two
conditions suffice by Claim 37. A proper prefix ending at length f
is fixed precisely if f+1 is in E_d, by testing the first omitted
length. It contains the translate column iff f≥p_d. This proves (1).
The middle can vanish precisely when there is no member of E_d at
most p_d, and then the choice is unique.

## A bounded transfer including distinct outputs

Before processing d, list the lengths alive in column d−1. Each l there
belongs to the unique row a=d−l. If l=c_a it expires. Otherwise drop
it or advance it to l+1. Independently introduce length one or omit it.
The new set is E_d and the largest voluntarily dropped length is p_d,
default zero. These are transitions on subsets of [max c_a]. Use the
weight 1+|G_d| for all pairs, or the torsion indicator above. For the
line sum from the empty initial state over all ends. For the cycle take
the trace of the ordered product of the n transition matrices.

Indeed a row born at a survives exactly b_a steps. Conversely every
positive length in a walk traces back uniquely by decrements to its
birth, including in the periodic lift of a closed walk. The forced
expiration bounds all trajectories. In a periodic lift every copy of a
birth has the same lifetime. Thus closed walks at a fixed cut encode b
without rotation factors, even when a row winds several times.

For |im φ| label each transition by the least value of (1). For each
step and label take its Boolean relation on the states. Start with
weight one on the identity relation. For each current relation R and
each distinct label x add the weight of R to the new weight of R
composed with the step relation for x. At the end retain relations
with a nonempty row at ∅ on the line, or a nonempty intersection with
the diagonal on the cycle. Each output word contributes once, since
the composite records all its possible lifts. This gives a finite
transfer independent of n for a fixed bound on projective lengths,
apart from the local choice of step matrices. The image polynomial
R_I for these same series has a separate decreasing-length transfer
in Claim 18.

## Homogeneous cyclic length two

Write the output as the first omitted length, using ∞ for a full
column. Only the previous newborn can continue. For state 0 or 1
according as it was absent or present, the possibilities are

    0 → 0 : ∞       0 → 1 : 1
    1 → 0 : ∞,2     1 → 1 : ∞,1.

A 2 resets the state to 0. A 1 forces state 1. On ∞ it suffices to
retain the previous state. Indeed, between two consecutive non-∞
letters, a change on ∞ could only decrease the state, and a higher
state permits every next non-∞ letter allowed by a lower state.
Thus this deterministic choice accepts exactly the cyclic output
words, with a unique closed lift if there is a non-∞ letter. The
constant ∞ word has two lifts. Hence for n≥2

    |im φ| = tr([[1,1],[1,2]]^n) − 1 = L_{2n} − 1,

where L_0=2, L_1=1 are the Lucas initial values. The matrix is the
square of the Fibonacci matrix.

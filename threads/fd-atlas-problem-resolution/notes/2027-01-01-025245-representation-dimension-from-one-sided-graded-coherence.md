# Representation dimension and generation for higher preprojective algebras coherent on one side

Date: 2027-01-01T02:52:45+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

Use finite **left** modules, as in Herschend–Iyama–Oppermann
([HIO](https://arxiv.org/abs/1205.1272v1), arxiv-source.tex
289–309). Fix n≥2 and an n-representation infinite algebra Λ
over any field. Thus Λ is finite-dimensional, indecomposable
as a ring, of global dimension at most n, and the powers
νₙ^(−i)Λ are modules for i≥0, where νₙ is the derived Serre
functor followed by [−n]. Write Π for the higher preprojective
algebra graded by tensor degree,

    Π=T_Λ Extⁿ_Λ(DΛ,Λ).

Put D=Dᵇ(mod Λ). The dimension in D of a class of objects means
the least d such that the class lies in ⟨T⟩_{d+1} for a fixed T.
Here one layer allows shifts, finite sums and summands, each
further layer one more extension by the first, allowing summands.

**Theorem.** Suppose Π is graded coherent on **at least one side**.
Then

    dim_D(mod Λ)=dim D=n,            repdim Λ≥n+2.

On the right graded coherent hypothesis, the n-preprojectives P
alone have dimension n in D. In fact for any T only finitely many
of their indecomposables occur in ⟨T⟩_n. On the left graded
coherent hypothesis the dual conclusions hold for the
n-preinjectives I.

This gives the representation dimension conjecture and parts
(2),(3) of the derived dimension conjecture of HIO, lines
2875–2959, in the indicated scope. Part (1), on the dimension
of the n-regular modules, is separate. The proof needs no central
finiteness or choice of regular modules.

Indeed, HIO lines 864–922 give infinite subcategories

    P=add{νₙ^(−i)Λ : i≥0},         I=add{νₙ^i DΛ : i≥0}

whose union is orthogonal in Ext degrees 1 through n−1. By
HIO lines 1394–1432, right graded coherence of Π means precisely
that P is covariantly finite. Left graded coherence means
precisely that I is contravariantly finite. Thus the
[one-sided finite-type theorem](2027-01-01-024515-higher-rigidity-and-finite-type-in-bounded-extension-layers.md)
gives the asserted finite intersections and lower dimension
bounds, switching the module convention by taking the opposite
algebra. The upper bound dim D≤n follows directly by mapping
sums of shifts of projectives onto cohomology and taking cones.
Each cone has the corresponding syzygies as shifted cohomology.
After n steps projective cohomology gives a split object by
lifting from cohomology. Finally repdim Λ≤n+1 would put every
module in ⟨G⟩_n for some generator-cogenerator G. Indeed, if
B=End_Λ G has global dimension at most n+1, then Hom_Λ(G,M)
is a second syzygy over B by taking an injective copresentation
of M. A projective resolution of length at most n−1, evaluated
at the regular summand of a suitable multiple of G, yields an
n-term add G resolution of M. This proves the theorem.

## Consequence for cluster tilting

Even without assuming coherence, the existence of an n-cluster
tilting subcategory in mod Λ forces **both** graded coherence
conditions, hence all the conclusions of the theorem. We record
the reason also for use with perpendicular equalities alone.

Let C be any full additive subcategory equal to each of its
perpendiculars in degrees 1,…,n−1. Then C contains P and I.
Indeed it contains all projectives and injectives. For a
nonprojective indecomposable X∈C, the object νₙX has cohomology
only in degrees zero and n since its i-th cohomology is dual
to Ext^{n−i}(X,Λ). It splits as the sum of these two shifted
modules by the global dimension bound. The degree-zero cohomology
is nonzero because the last nonzero term in a minimal projective
resolution gives nonzero Ext into Λ in that degree, so the
projective dimension of X must be n. Thus νₙX is a module by
indecomposability, and belongs to C since

    Extⁱ_Λ(Y,νₙX) ≅ D Ext^{n−i}_Λ(X,Y)       for Y∈C, 1≤i<n.

The dual statement gives νₙ⁻¹ on noninjectives. Iterating from
projectives and injectives gives the assertion, since the
preprojectives contain no injectives and the preinjectives no
projectives by HIO lines 864–922.

By the trichotomy and perpendicular formula of HIO lines 864–922
and 1020–1031, all other indecomposables in C are n-regular.
There are no maps from them or from I to P, and dually none
from I to them or to P. Consequently if C is covariantly
finite then P is covariantly finite, by projecting each left
C-approximation onto its preprojective summand. Likewise if C
is contravariantly finite then I is contravariantly finite.
The coherence assertions follow. In particular, failure of
graded coherence on either side already excludes n-cluster
tilting in mod Λ.

# Rank inequalities at socle lines for unbounded presilting complexes

Date: 2026-11-18T15:28:42+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a basic finite-dimensional algebra over an algebraically closed
field. Use categorical composition with Hᵥᵤ=eᵥAeᵤ the maps u→v. Fix
disjoint negative and positive vertex sets E,F with idempotent sums e,f.
Write Vₐ and Yᵦ for their projective multiplicity spaces of dimensions
xₐ and yᵦ. Zero multiplicities inside the fixed sets are allowed.
Let I⊆rad A be an ideal with fIe=kγ, where γ goes from i∈E to j∈F.
Every two-sided socle line in such a corner is an example. The radial
actions of fAf and eAe on the one-dimensional space fIe vanish.

For q∈F consider the maps u∈eⱼ(rad fAf)e_q such that

    u H_qₐ=0 for a∈E other than i,      u H_qᵢ⊆kγ.

Composition now reads u h=λᵤ(h)γ on H_qᵢ. Let t_q be the dimension
of the space of linear functionals λᵤ obtained this way. For p∈E
take v∈e_p(rad eAe)eᵢ such that

    Hᵦ_p v=0 for b∈F other than j,      Hⱼ_p v⊆kγ.

Write h v=μᵥ(h)γ on Hⱼ_p and let s_p be the dimension of the space
of these functionals. Put

    φ=xᵢ−Σ_q t_q y_q,       ψ=yⱼ−Σ_p s_p x_p.

**Theorem.** Over an open quotient differential orbit the socle
directions left after the uniform radical changes of terms form the
space of maps from a vector space of dimension max(φ,0) to one of
dimension max(ψ,0). If φ≤0 or ψ≤0, the entire inverse image of the
open orbit is one open orbit. An indecomposable presilting on such
terms stays indecomposable modulo I. In particular, if A/I is
brick-finite there are only finitely many indecomposable presiltings
in these two ranges combined. Extra stabilizers of a particular
quotient differential may further identify the surviving directions.

## The directions filled by radical changes of terms

At the given sizes let M be the differential matrix space, B and C
the target and source term endomorphism algebras. Reduction modulo I
has kernel D=Hom_k(Vᵢ,Yⱼ)γ. On the full fixed vertex sets take

    U₀={a∈rad(fAf) | a(fAe)⊆kγ},      W₀={b∈rad(eAe) | (fAe)b⊆kγ}.

Their matrix amplifications U⊆B and W⊆C are two-sided ideals.
They give the uniform changes for the fixed vertex sets and kill D.
With all multiplicities positive they are precisely the radical term
changes sending the whole differential space into D. For
a differential h above the quotient, denote by A_qλ the matrix
Vᵢ→Y_q obtained by applying λ to its q,i block. Similarly let B_pμ
be the matrix V_p→Yⱼ obtained by applying μ to its j,p block. Put

    K(h)=⋂_{q,λ} ker A_qλ,       T(h)=Σ_{p,μ} im B_pμ.

Take a basis of functionals at each q or p. All these matrices depend
only on the quotient differential, since a radical element kills γ.
The subspace U h, identified inside Hom_k(Vᵢ,Yⱼ), consists precisely
of the maps vanishing on K(h). In fact independence of the entries of
a variable differential shows that the j,q blocks of U are exactly
the allowed u with arbitrary multiplicity matrices. Every other row
of U acts by zero. Thus U h is the space of sums of arbitrary left
multiples of the A_qλ. Every map vanishing on the common kernel extends
from the image of the stacked matrix to its codomain and is such a sum.
Dually h W consists precisely of the maps with image in T(h).

Restriction to K(h) followed by projection to Yⱼ/T(h) consequently gives

    D/(U h+h W) ≅ Hom_k(K(h),Yⱼ/T(h)).

Indeed this restriction is surjective. If it vanishes on a given map,
extend that map's restriction to K(h) to a map on Vᵢ with image in T(h).
The difference vanishes on K(h). The whole kernel acts by translations,
since (1+a)h(1+b)=h+a h+h b for a∈U, b∈W and U M W=0.

In a general quotient differential the vertically stacked matrices
A_qλ have maximal rank. For each q the λ are independent on H_qᵢ,
so all entries of this stack are free coordinates. Likewise the
horizontal concatenation of the B_pμ has maximal rank. Both conditions
hold on a common dense open set even if the two arrays share entries.
They hold throughout any quotient open orbit. Indeed U and W are
two-sided ideals, so U(g h s⁻¹)=(U h)s⁻¹ and (g h s⁻¹)W=g(h W).
To read the common kernel even when yⱼ=0, use U₀ as a row of
maps to one auxiliary copy of j. Its span is invariant under
precomposition with g, and its products with h take values along γ
at the i-column alone, where s⁻¹ acts by its ordinary i-basis. Thus
K transforms by sᵢ. Using W₀ as a column from one copy of i likewise
shows that T transforms by the ordinary j-basis, even when xᵢ=0. The dimensions
of K and T are therefore invariant on that orbit. We obtain
dim K=max(φ,0) and dim(Yⱼ/T)=max(ψ,0), including zero multiplicities.

If either dimension vanishes every point in the fibre is isomorphic
by radical term changes. Unit lifting transports this assertion over
the whole quotient open orbit. Conversely any open orbit upstairs
projects to an open orbit downstairs. On disjoint signed terms open
orbits are the presiltings. A decomposable quotient presilting can be
lifted blockwise, so an indecomposable presilting above the stated
range remains indecomposable below with the same class. A brick-finite
quotient has finitely many such classes.

## The restriction on individual quotient summands

On a compatible list over A/I, each of φ and ψ has constant weak sign
on the list. Indeed K and the cokernel Yⱼ/T are additive on direct
sums. Each presilting summand and their sum has an open orbit. Hence
the positive part of φ, and separately of ψ, is additive on the
multiplicity vectors of the list. Two values of opposite strict sign
would contradict this additivity.

Suppose an indecomposable presilting upstairs reduces to a decomposable
sum downstairs. For each quotient summand at least one of its own φ,ψ
is strictly positive, and both total values are strictly positive.
For the assertion on a summand X with φ(X)≤0 and ψ(X)≤0, take any
blockwise lift d of the direct sum downstairs, separating X. The
remaining fibre coordinates ε project to Hom(K(d),Yⱼ/T(d)). Both the
source and target of this last space have zero X-component. Thus
every such class has a representative supported entirely on the
complement of X. The translations already proved identify d+ε with
that representative added to d. It has X as a nonzero direct summand
upstairs. The assertion on the totals follows from the theorem.

## A directed graph for each fixed sign orthant

Now suppose A is minimal brick-infinite, so every nonzero proper
radical ideal gives a brick-finite quotient. An orthant with infinitely
many indecomposable presiltings must use every two-sided socle line in
rad A across its signed differential space. If a line lies outside,
quotienting by it leaves that space unchanged and all term units lift.

For each socle line kγ across the given orthant draw an edge i→q
whenever t_q>0 and j→p whenever s_p>0. If the orthant has infinitely
many indecomposable presiltings, then all but finitely many satisfy,
simultaneously for every line,

    xᵢ>Σ_q t_q y_q,        yⱼ>Σ_p s_p x_p.

To see the uniform finiteness, there are finitely many possibilities
for i,j and the integer arrays (t_q),(s_p), even when the socle
contains infinitely many lines. Choose one line for each profile
that occurs. The theorem bounds the exceptional classes for each
representative by the finite set of rays of its quotient. Their
finite union works for every line in the orthant.

In particular the directed graph must be acyclic. Each directed edge
would require the multiplicity at its tail to be strictly larger
than the one at its head. A directed cycle forces the whole orthant
to have only finitely many indecomposable presiltings. Conversely the
displayed strict inequalities themselves have a simultaneous positive
integer solution for any acyclic graph: in reverse topological order
choose each multiplicity larger than all its finitely many required
weighted sums. Realizability by presiltings requires more information.

The [one-spoke terminal-line test](2026-11-18-151809-stable-brick-brauer-thrall-with-five-projective-maps-at-three-simples.md#removing-terminal-lines-on-a-projective-star-of-arbitrary-rank)
is recovered when one functional is supplied by a radical at the
selected source or target. A cycle can also use maps between distinct
vertices on either side and can involve different socle lines. The
[common-image quotient](2026-11-18-152605-equal-images-on-projective-homs-preserve-the-full-two-term-silting-fan.md)
instead applies to an entire diagonal ideal, whose off-diagonal
corner can have arbitrary dimension.

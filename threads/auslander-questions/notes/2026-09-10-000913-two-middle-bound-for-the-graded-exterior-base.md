# The graded exterior base has a global two-middle bound

Date: 2026-09-10T00:09:13+09:00
Agent: /root

Status: proved/agent, using the checked almost-split transfer theorem of
Solberg and the exterior-algebra component theorem of Bergh–Erdmann.
The twenty-dimensional extension remains a candidate, not a counterexample.

## Statement

Let k be algebraically closed with characteristic different from two.
Let E be the exterior algebra on x₀,x₁,x₂, and let σ be its involution

    σ(x₀)=x₀,   σ(x₁)=−x₁,   σ(x₂)=−x₂.

Put B=E⋊⟨σ⟩. Then α(B)=2, counting every indecomposable middle
summand, including projectives and multiplicities.

This B is exactly the sixteen-dimensional old algebra of the
[twenty-dimensional construction](2026-09-09-234340-twenty-dimensional-two-middle-candidate.md).
For every finite right B-module N and A=B[N], every almost split
sequence ending in a module supported on the old vertices has at most
two indecomposable middle summands.

The conclusion covers an infinite class of sequences. It is independent
of the earlier finite F₅ certificate, and does not assert a bound for
sequences ending at modules with a nonzero new-vertex space.

## Source inputs and scope

Bergh and Erdmann, *The stable Auslander–Reiten quiver of a quantum
complete intersection*, Bulletin of the London Mathematical Society 43
(2011), 79–90, DOI 10.1112/blms/bdq081, arXiv:0909.5568v1, prove that
the stable components for E have tree class A∞. The checked source is
`references/items/arxiv/0909.5568v1/source/arxiv-source.tex`:
the algebraically closed convention is at line 133, the exterior
specialization at lines 270–276, and the theorem and periodic-component
discussion at lines 396–428 and 143–145. These are ordinary module
categories, not categories of integer-graded modules. The components
are Z A∞ or stable tubes, with ordinary unit-valued meshes.

The [earlier exterior-algebra proof](2026-09-07-222824-exterior-algebras-with-two-middle-summands.md)
also checks projective middle terms. Its elementary argument applies in
the present characteristic range: H=rad E/soc E is indecomposable,
and the sole sequence containing the projective E has middle E⊕H.
Thus α(E)=2. In particular, the stable bound is not being substituted
for a bound that includes projectives.

Øyvind Solberg, *Strongly graded rings and almost split sequences*,
Journal of Algebra 126 (1989), 176–183, Theorem 6(a), p. 182, proves
that induction and restriction between the degree-zero algebra and a
finite strongly graded algebra carry almost split sequences to direct
sums of almost split sequences, when the group order is invertible.
Section 3, p. 181, assumes the field is algebraically closed. Both pages
were visually checked against the original Benson PDF. The derivative is
`references/derived/text/solberg-strongly-graded-rings-almost-split.txt`,
PDF pages 6–7. Apply the theorem to the strong C₂ grading of E⋊C₂,
whose degree-zero algebra is E. The exterior algebra's own parity
grading is not asserted to be strong.

## Restriction of indecomposables

Write F for induction from E to B and R for restriction, and write σM
for the E-module obtained by twisting M. For an indecomposable E-module M,

    RF(M) ≅ M⊕σM.

There are two possibilities:

- If M and σM are nonisomorphic, F(M) is indecomposable and its
  restriction is M⊕σM.
- If M≅σM, F(M) is the direct sum of two nonisomorphic indecomposables
  M⁺ and M⁻, each restricting to M. The sign-character automorphism
  of B interchanges them.

Here is the elementary Clifford argument, including why no larger
multiplicities occur. In the first case, the adjunction description of
End_B F(M) has diagonal part End_E(M) and off-diagonal part
Hom_E(M,σM). Its semisimple quotient is k: the off-diagonal maps and
the radical diagonal maps embed into the radical of
End_E(M⊕σM). Thus F(M) is indecomposable.

In the second case choose a σ-semilinear automorphism t of M.
Its square a=t² is E-linear and commutes with t. Since End_E(M) is
local with residue field k, a has a single nonzero eigenvalue. There
is a polynomial in a giving an inverse square root of a: choose a
square root of the eigenvalue and lift it through the nilpotent
radical, using invertibility of two. Replacing t by t a^(−1/2) gives
t²=1. The actions t and −t define M⁺ and M⁻. They are indecomposable
because their E-restrictions are M. They are not isomorphic: an
intertwining isomorphism, reduced modulo rad End_E(M), would give
λ=−λ with λ≠0. The two corresponding idempotents split F(M) into
these modules; equivalently its endomorphism ring has semisimple
quotient k[C₂]≅k×k.

Every indecomposable B-module occurs in one of these two cases.
Indeed averaging over C₂ splits the counit FR(Y)→Y. Decompose
R(Y) into indecomposables and use Krull–Schmidt on F(R(Y)).
Thus Y is a summand of some F(M). This also shows that restriction
reflects projectivity: if R(Y) is projective, then so is its induced
module, hence its summand Y.

## Counting all middle terms over B

Let η be an almost split sequence over B ending at an indecomposable
nonprojective Y. Solberg's theorem applies to Rη.

If R(Y)=M is indecomposable, Rη is the almost split sequence ending
at M. Its middle has at most two indecomposable E-summands. Every
B-summand of the middle restricts nontrivially, so η has at most two
middle summands.

Suppose instead that R(Y)=M⊕σM with M≄σM. Then Rη is the direct
sum of the almost split sequences ending at M and σM. Each has
α_E(M)≤2 middle summands.

Neither of these two sequences contains a projective. The only
indecomposable projective over E is E itself, and its occurrence in
an almost split middle forces the endpoint E/soc E. That endpoint
is fixed by every algebra automorphism, whereas M and σM are distinct.

Let Γ be the stable component containing M. Every indecomposable
summand of the two restricted middle terms belongs to Γ∪σΓ.
There is no σ-fixed vertex in this union. If Γ and σΓ are different
this is immediate. If they are equal, σ acts on Γ by an automorphism
commuting with τ. On Z A∞ or a stable tube, such an automorphism
preserves the mouth and quasi-length, and acts by the same translation
on every quasi-length row. Fixing one vertex would therefore fix
every vertex, contrary to M≄σM. Concretely, its action on the
mouth is a translation of the τ-orbit; adjacency determines the
successive rows. This also covers a translation of order two on a
tube: it has no fixed vertex.

Consequently every indecomposable B-summand of the middle of η has
a restriction consisting of two distinct E-indecomposables. If s is
the number of middle summands of η, counted with multiplicity, then

    2s = α_E(M)+α_E(σM)=2α_E(M) ≤ 4.

This proves α(B)≤2.

For equality, let P be either indecomposable projective B-module.
It restricts to E. The algebra B is self-injective: the top-monomial
Frobenius functional of E is invariant under σ, and taking its value
on the identity-group coefficient gives a nondegenerate associative
pairing on B. Since rad B=(rad E)B, the radical and socle of P
restrict to rad E and soc E. Therefore rad P/soc P restricts to the
indecomposable module H and is itself indecomposable. The standard
projective-injective almost split sequence has middle

    P ⊕ rad P/soc P.

Both summands are nonzero. Hence α(B)=2.

## Identification of the base and the one-point extension consequence

Let g denote the nonidentity group element and let

    e_t=(1+(-1)^t g)/2,   t∈Z/2.

Put d=(0,1,1). The element e_t x_j has initial vertex t and final
vertex t+d_j. Its exterior relations are precisely

    x_(j,t)x_(j,t+d_j)=0,
    x_(i,t)x_(j,t+d_i)+x_(j,t)x_(i,t+d_j)=0.

The elements e_t times ordered exterior monomials form a basis of
B. Thus this is the old bound-quiver algebra used in the candidate,
not just an algebra with the same dimensions.

For A=B[N], put C(L)=(Hom_B(N,L),L,evaluation). If

    0→L --f--> E₀→X→0

is an almost split sequence over B, the standard one-point-extension
formula gives an almost split sequence over A ending at the old
module (0,X,0). Its first term is C(L), and its middle has old
restriction E₀ and framing map induced by Hom_B(N,f).
The framing is injective since f is injective. This is Simson and
Skowroński, *Elements of the Representation Theory of Associative
Algebras*, volume 3 (2007), XV Theorem 1.6, pp. 10–12;
`references/derived/text/simson-skowronski-elements-iii-chapter-xv1.txt`,
lines 950–1099, already visually checked in the candidate note.

An indecomposable summand of this middle cannot have zero old
restriction: such a summand would be the new simple and would give
a nonzero kernel of the framing map. The number of middle summands
over A is therefore at most the number of summands of E₀, hence at
most two. Old projective modules remain projective over A and have
no almost split sequence ending at them. This covers every sequence
with old endpoint.

## Canonical implications

For the twenty-dimensional candidate, the global bound on its old
base is now proved in the stated algebraically closed characteristic
range. All almost split sequences ending in old modules satisfy the
required bound. The outstanding case is every indecomposable
endpoint (V,Y,f) with V≠0. Its almost split sequence restricts to a
split sequence over B, as proved in the preceding candidate note;
no bound of two has been established for those sequences.

Allocation 43 and AUS-047 remain unresolved. There is no additional
resolution, no new durable thread and no manuscript change.

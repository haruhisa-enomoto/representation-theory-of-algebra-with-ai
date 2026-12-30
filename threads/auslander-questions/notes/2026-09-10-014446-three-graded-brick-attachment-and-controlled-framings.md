# A three-graded brick attachment and its controlled framings

Date: 2026-09-10T01:44:46+09:00
Agent: /root

Status: proved/agent for the construction and structural statements;
verified-computationally over F₅ for the fifteen designated boundary
sequences, followed by the scalar-extension argument below.
The algebra is an unresolved AUS-047 candidate, not a counterexample.

## Construction and local failure

Use right modules and traversal-order path products. Let the old vertices
be a,b,c, indexed by t∈Z/3, and put d=(1,1,2). At each old vertex take
arrows x_(j,t):t→t+d_j, for j=0,1,2, with relations

    x_(j,t)x_(j,t+d_j)=0,
    x_(i,t)x_(j,t+d_i)+x_(j,t)x_(i,t+d_j)=0  (i<j).

Call this algebra B. It is the Z/3-graded cover of the exterior algebra
on three generators. The idempotents times the eight ordered exterior
monomials give a basis, so dim B=24 over every field.

Let N have dimension vector (1,1,1), with bases u at a, w at b, and s at c.
Its only nonzero arrow actions are

    u x_(2,0)=s,    w x_(0,1)=s.

The two nonzero maps force the three scalars of any endomorphism to be
equal. Hence End_B(N)=k: N is a brick and is indecomposable.
Its top is S_a⊕S_b and its socle is S_c.

Set A=B[N]. Its new vertex is o, its new arrows are u:o→a and w:o→b,
and its additional relations are

    u x_(2,0)=w x_(0,1),
    u x_(0,0)=u x_(1,0)=w x_(1,1)=w x_(2,1)=0,
    u x_(2,0)x_(j,2)=0  (j=0,1,2).

Thus dim A=28. The new projective P_o has dimension vector (1,1,1,1)
and radical N. Its simple quotient S_o is injective and nonprojective.
The minimal projective presentation of S_o has first term P_a⊕P_b.
By the simple-injective calculation in
[Claim 17's proof](2026-09-09-232539-simple-quotient-reduction-and-local-extension-obstruction.md),
the almost split sequence ending at S_o has middle I_a⊕I_b.
In particular α(S_o)=2 although rad P_o is indecomposable.
These local assertions hold over every field. The unresolved condition
for a counterexample is α(A)≤2 for all modules.

## Cyclic exterior covers have α=2

The following extends the earlier C₂ argument.
Let k be algebraically closed, let p be prime with char k not dividing 2p,
and let a cyclic group G of order p act by k-algebra automorphisms on
E=Λ_k(x₀,x₁,x₂). Then

    α(E⋊G)=2.

The action is permitted to have a kernel. Moreover, for every finite
right E⋊G-module M, every almost split sequence over (E⋊G)[M]
ending in an old module has at most two middle summands.

Use the exact source inputs checked in the
[C₂ proof](2026-09-10-000913-two-middle-bound-for-the-graded-exterior-base.md):
Bergh–Erdmann gives Z A∞ and tube components for the stable category of E,
and the projective-injective heart calculation gives α(E)=2 including
projective middle terms. Solberg, *Strongly graded rings and almost split
sequences*, Journal of Algebra 126 (1989), 176–183, Theorem 6(a), p. 182,
transfers almost split sequences by restriction and induction, up to
direct sums, when the group order is invertible. Its algebraically closed
convention is on p. 181. The cited pages were visually checked in the
earlier proof. Bergh–Erdmann's versioned source is arXiv:0909.5568v1,
`arxiv-source.tex`, lines 133, 143–145, 270–276 and 396–428.

For an indecomposable E-module X, its orbit under G has size 1 or p.
In the latter case its induction is indecomposable and restricts to the
sum of its p distinct twists. In the former case it has p nonisomorphic
equivariant lifts, each restricting to X. To see the second assertion,
choose a semilinear automorphism t implementing a generator of G.
The E-linear automorphism t^p commutes with t and has a single nonzero
eigenvalue. Since p is invertible, a polynomial in t^p gives its inverse
p-th root; multiply t by this polynomial to arrange t^p=1. Multiplying
t by the p characters gives the distinct lifts. Reduction modulo
rad End_E(X) proves their nonisomorphism. The first assertion follows
from the induction adjunction: maps to nonisomorphic twists lie in the
radical, and the induced endomorphism algebra has residue field k.
Averaging the induction-restriction counit shows that all indecomposable
E⋊G-modules arise in these ways.

If a restricted endpoint is indecomposable, restriction already bounds
the number of middle summands by two. Otherwise its p twists are
distinct. No sequence ending at one of these twists has a projective
middle: that would force the endpoint E/soc E, which is fixed by all
automorphisms. On a stable Z A∞ component or tube, an automorphism
commuting with τ that fixes one vertex fixes every vertex. This follows
by its action on the mouth and then the successive quasi-length rows.
Thus no middle constituent in the union of the twisted components can
have a fixed orbit. Every indecomposable middle summand over E⋊G
therefore restricts to p indecomposables. If the original middle count
is s, Solberg's theorem gives

    ps = Σ_(g∈G) α(gX) = p α(X) ≤ 2p.

This proves the upper bound. The skew group algebra is Frobenius:
if λ is a Frobenius functional on E, taking λ on the identity-group
coefficient defines a nondegenerate associative pairing on E⋊G.
Invariance of λ is unnecessary. Each indecomposable projective restricts
to E, and its radical modulo socle restricts to the indecomposable
heart rad E/soc E. The projective-injective sequence therefore has
two nonzero middle summands, proving equality.

For the one-point extension conclusion, use Simson–Skowroński,
*Elements of the Representation Theory of Associative Algebras*, volume 3
(2007), XV Theorem 1.6, pp. 10–12. The source and diagram are checked
in the C₂ proof. An old almost split sequence 0→L→E₀→X→0 lifts to a
sequence whose first term is C(L)=(Hom(M,L),L,evaluation), and whose
middle restricts to E₀ with injective framing. A nonzero middle summand
cannot have zero old restriction. Hence its middle count is at most
that of E₀, which is at most two.

For the present B, choose a primitive cube root ζ and let a generator
g act on x_j by ζ^(d_j). The idempotents
e_t=(1/3)Σ_(r=0)^2 ζ^(tr)g^r give arrows e_t x_j from t to t+d_j.
They identify B with E⋊C₃. Thus the theorem applies in algebraically
closed characteristic different from two and three.

## The finite boundary, including field extension

The [certificate and computation record](../../../results/auslander-questions/three-graded-two-middle-candidate.md)
check fifteen almost split sequences over F₅: all four starting at a
projective, all four ending at an injective, the four starting at
projective radicals, and three additional sequences ending at summands
of injective socle quotients. All counts are at most two. All projective
radicals are indecomposable, and

    I_o/soc I_o=0,
    I_a/soc I_a=S_o⊕K_a,   dim K_a=(0,2,2,3),
    I_b/soc I_b=S_o⊕K_b,   dim K_b=(0,3,2,2),
    I_c/soc I_c=K_c,       dim K_c=(1,2,3,2).

The listed seeds cover every projective or injective middle occurrence,
by the minimal almost split maps rad P→P and I→I/soc I. The
[earlier boundary proof](2026-09-10-001925-complete-projective-and-injective-middle-checks.md)
applies without alteration to this algebra.

This certificate additionally computes End(X) and its Jacobson radical
for every seed, endpoint and indecomposable middle summand. In every
case dim End(X)−dim rad End(X)=1. Thus all these modules are absolutely
indecomposable, and the boundary statement holds after every extension
K/F₅, not merely over F₅.

Here is the scalar-extension justification. If End(X)/rad End(X)=F₅,
then K⊗rad End(X) is a nilpotent ideal with quotient K in
End(K⊗X)=K⊗End(X); it is therefore the whole radical. In particular
K⊗X remains indecomposable. Minimal projective presentations and
τ=DTr commute with extension of scalars for this split algebra.
Under Auslander–Reiten duality the almost split class is a nonzero
socle element of D End(X) modulo projective factorizations. Its scalar
extension stays nonzero and spans the same one-dimensional socle,
so the extended sequence is almost split. Absolute indecomposability
of the middle constituents preserves its middle count. Projectives,
injectives, radicals and socles also commute with this scalar extension;
the listed boundary remains complete.

Consequently, over every algebraically closed field of characteristic
five, both the old-endpoint bound and all finite boundary bounds hold
simultaneously. The mesh formula from the boundary proof controls all
τ-orbits reaching a projective or injective. This removes the field-scope
mismatch in the previous candidate's separate arguments.

## Coinduced endpoints and all self-extension framings of N

Continue over an algebraically closed field of characteristic five.
Every coinduced indecomposable C(Y) is also controlled. If Y is injective
over B, C(Y) is an A-injective and is covered by the boundary. Otherwise
the lifted almost split sequence ending at the old module τ_B⁻¹Y
starts at C(Y). In particular τ_A⁻¹C(Y) is old. Its middle count is
at most two by the old-endpoint bound. If C(Y) is nonprojective, the
translation identity

    α(τ_A X)=α(X)−p(X)+i(τ_A X)

with X=τ_A⁻¹C(Y) bounds α(C(Y)) too: either its sequence contains
an injective and is one of the certified boundary sequences, or the
last term in the identity is zero. If C(Y) is projective there is no
sequence ending there. Here p and i count projective and injective
middle summands with multiplicity.

There is also an exact numerical test for when one inverse translate
becomes old. Write M=(V,Y,f) for an indecomposable noninjective A-module,
with framing f:V→Hom_B(N,Y). Then f is injective and

    dim (τ_A⁻¹M)_o = dim Hom_B(N,Y)−dim V.

Indeed, 0→N→P_o→S_o→0 identifies Ext¹_A(S_o,M) with coker f.
Auslander–Reiten duality identifies its dual with
Hom_A(τ_A⁻¹M,S_o) modulo projective factorizations. All such projective
factorizations vanish: only P_o maps nontrivially to S_o, and a map from
an indecomposable nonprojective into P_o that is nonzero at o would
surject onto P_o, hence split. Thus this stable Hom space is the full
Hom space, of dimension dim (τ_A⁻¹M)_o. In particular, for these
indecomposables τ_A⁻¹M is old exactly when the framing is full, equivalently
M=C(Y). Proper framings are precisely the ones that survive this test.

There is an exact classification of all A-modules whose old restriction
is filtered by N. This part of the argument works over every field.
Let N_r have r-dimensional spaces at a,b,c, with

    x_(2,0)=1,  x_(0,1)=1,  x_(1,1)=J_r,

where J_r is one nilpotent Jordan block, and every other arrow zero.
Then the indecomposables in this class are exactly

    S_o,   (0,N_r,0),   C(N_r)  (r≥1).

Indeed, in an N-filtered module the maps x_(2,0) and x_(0,1) are
isomorphisms. Identify its three spaces through these maps. The exterior
relations force all arrows except x_(1,1) to have the displayed values:
x_(0,0)=0 follows from x₀²=0, then x_(1,0)=0 follows from x₀x₁+x₁x₀=0;
the analogous equations give x_(0,2)=x_(1,2)=0, and x₂²=0 gives
x_(2,1)=x_(2,2)=0. The remaining operator T=x_(1,1) is nilpotent by
the filtration. Conversely each nilpotent T has such a filtration.
Thus this old category is the category of finite nilpotent k[t]-modules,
with indecomposables N_r.

For an old module Y corresponding to T, Hom_B(N,Y)=ker T. The kernel
of an A-framing V→ker T splits off copies of S_o. The remaining
problem is a subspace U⊂ker T. The image of Aut_(k[t])(Y) on ker T
is the full group preserving the height flag

    ker T ∩ im T^(r−1),   r≥1.

For verification, a map from a Jordan block of length r to one of
length s can be nonzero on socles exactly when r≤s; every allowed
scalar is realized. Diagonal invertible blocks lift to automorphisms.
This gives precisely the group preserving the displayed flag.
A basis adapted to the flag and to U therefore makes U the span of
selected Jordan-block socles. Each block is either unframed or fully
framed, yielding the asserted list. Its endomorphism ring is local
in either case, since End_B(N_r)=k[t]/(t^r).

The old N_r and the coinduced C(N_r) are already controlled, while
S_o is a boundary seed. Hence over algebraically closed characteristic
five, every almost split sequence ending in this entire self-extension
framing class has at most two middle summands. This is an infinite
scope theorem, not an inference from the small Jordan probes.

## Canonical implications and remaining gap

The twenty-eight-dimensional candidate replaces the twenty-dimensional
candidate as the next construction to analyze. It has a brick radical
at the new projective, a local α=2 failure, compatible global old-endpoint
and finite-boundary bounds, and the preceding complete self-extension
framing classification.

An indecomposable endpoint outside the controlled classes has a proper,
nonzero framing V⊊Hom_B(N,Y), with Y outside Filt(N), on a τ-orbit
not yet connected to a controlled endpoint. No bound has been proved
for all such modules. Nothing in the classification asserts that Filt(N)
exhausts the old module category. In particular, the candidate is not
yet a counterexample to AUS-047. Allocation 43, the active goal and the
31-resolution total are unchanged.

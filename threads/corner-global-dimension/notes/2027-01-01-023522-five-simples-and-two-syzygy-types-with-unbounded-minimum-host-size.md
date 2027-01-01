# Five simples and two second syzygy types with unbounded minimum host size

Date: 2027-01-01T02:35:22+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Over every infinite field k, for every positive integer N there is a
split basic directed algebra R over k satisfying

    gl.dim R = 3,     c.gldim R = 2,      n(R) = 5,
    s = 2,           ⌈√(2N)⌉ ≤ n₂(R)−5 ≤ 2N,

where s counts the nonprojective indecomposable summand types of
second syzygies. Even the two modules counted by s come from one
fixed two-vertex quotient and are independent of N. The same bounds
hold over finite fields if the splitting requirement is dropped.

Thus the [monomial bound by s](2027-01-01-021929-monomial-host-size-from-second-syzygy-types.md)
fails completely in general. This concerns CGD-026. The higher
extension matrices with degrees indexed by columns all have
nonnegative integral factorization rank at most two by dimension
shifting.

## Two modules over a hereditary algebra

Start over an infinite field k. Take H the path algebra on seven
arrows from a vertex c to a vertex d. In E=k³ use the seven vectors

    v₁=e₁, v₂=e₂, v₃=e₃, v₄=e₁+e₂, v₅=e₁+e₃, v₆=e₂+e₃,
    v₇=e₁+e₂+e₃.

Use right modules. Let X have E at c, the sum of the seven spaces
E/kvⱼ at d, and the quotient onto summand j as arrow j. Put S=S_c.
We have End(X)=End(S)=k, since preserving the first six lines forces
a scalar on E and the arrow images span the space at d. Both modules
are nonprojective. Every f∈E* defines a map X→S. If f(vⱼ)≠0 for all j,
its kernel is P_c² since every quotient restricts to an isomorphism
on ker f.

Choose N such functionals fᵢ, any three linearly independent and
no two proportional. For instance evaluations with coordinates
(1,t,t²) work for distinct t outside a fixed finite set.

## What goes wrong if all maps lift

The kernels of maps X²→S realize infinitely many isomorphism classes,
even though they have bounded dimension. Here is a direct check in all
characteristics.

Choose a surjection A:E→k² with kernel the line through u=(1,x,y).
Use its two rows for the map X²→S. In E⊗k² at c its kernel is a
hyperplane L. The kernel of arrow j on L is the line through

    vⱼ ⊗ JAvⱼ,       J(a,b)=(−b,a),

provided u avoids the seven lines. An isomorphism between two such
modules gives a linear isomorphism of their hyperplanes preserving
the seven ordered lines.

Let D⊂E⊗E be the six-dimensional space of symmetric tensors. The
map 1⊗JA carries D onto L with kernel k(u⊗u). Indeed each square
v⊗v maps into L, squares span D, and D∩(E⊗ku)=k(u⊗u). Use as basis
the first six squares vⱼ⊗vⱼ. In this basis the coordinates of the
seventh square and of u⊗u are respectively

    s=(−1,−1,−1,1,1,1),
    r=(1−x−y, x(x−1−y), y(y−1−x), x, y, xy).

Avoid zeros in r. In the quotient by the line through r the first
six lines are a projective frame. More explicitly, rescale the first
six vectors by rⱼ so their unique relation has all coefficients one.
Any isomorphism preserving the ordered lines takes these vectors to
the corresponding normalized vectors up to a single common scalar.
The seventh vector now has coefficients zⱼ=sⱼ/rⱼ, well defined up
to adding a constant and scaling. Hence

    (z₄−z₆)/(z₅−z₆) = (y−1)/(x−1)

is an invariant whenever defined. Fixing x outside {0,1} and varying
y outside finitely many values gives the assertion.

## The host

The construction adds sources successively. At each step specifying
the radical M of a new projective means taking the triangular algebra
with one new source, scalar diagonal and outgoing module M over the
algebra so far. The earlier projectives are unchanged. All added
radicals below have projective dimension at most one, so all simple
modules have projective dimension at most two.

First add N vertices Uᵢ with radicals X, supported on H. Then add N
vertices Vᵢ with radicals

    P_{Uᵢ} / ker fᵢ,

where ker fᵢ⊂X⊂P_{Uᵢ}. This kernel is projective. Write
aᵢ:P_{Uᵢ}→P_{Vᵢ} for the resulting map. On H the projectives at Uᵢ
and Vᵢ give X and S and the map is fᵢ.

Next add w with radical ⊕ⱼ P_{Uⱼ} and write uⱼ for the inclusions in
P_w. To add v, take its radical to be the cokernel of the following
monomorphism

    ⊕_{i,j} P_{Uⱼ}  →  (⊕ᵢ P_w) ⊕ (⊕ᵢ P_{Vᵢ}).

On summand (i,j) put uⱼ into copy i of P_w and also, if i=j, put
−aᵢ into P_{Vᵢ}. The first block is injective, so the second target
block still embeds in P_v. Write qᵢ:P_{Vᵢ}→P_v and lᵢ:P_w→P_v for the
induced maps. Thus

    lᵢ uⱼ = 0  for j≠i,       lᵢ uᵢ = qᵢ aᵢ.

Finally add t with radical

    (⊕ᵢ P_w / uᵢ P_{Uᵢ}) ⊕ (⊕ᵢ P_v / qᵢ P_{Vᵢ}),

with each quotient taken inside its own copy. Denote by bᵢ:P_w→P_t
and hᵢ:P_v→P_t the corresponding maps. This gives the asserted host B.
Keep the vertices c,d,w,v,t and let R=eBe be their corner.

## Second syzygies and global dimension

The only extra projectives of B restrict to X and S, considered over
R with support on H. A lifted projective presentation over B has
projective kernel, so all second syzygies over R are sums of these
and projectives. Restricting bᵢ and hᵢ gives kernels exactly X and S.
These indecomposable nonprojective kernels are second syzygies even
for minimal presentations of their cokernels. The maps land in
radicals, and their kernels are contained in radicals of their sources.
The modules X and S still have projective dimension one since H is
closed under successors. This proves the assertions about s and global
dimension. In particular the corner dimension is two, since corners
of hereditary algebras are hereditary.

## Why many labels are necessary

Take the [reduced projective category](2026-12-31-190321-corner-dimension-two-by-torsionless-modules-with-specified-duals.md#proof-from-a-host)
of an arbitrary level-two host for R. It has finitely many
indecomposable types, contains the original projectives with all
their maps, has faithful restriction, and its categorical kernels
restrict to ordinary kernels.

Use the restricted maps bᵢ and hᵢ from the construction. Their
categorical kernels Aᵢ and Cᵢ restrict respectively to X and S.
They are indecomposable by faithfulness and lie outside the original
projective types. The map lᵢ induces a map Aᵢ→Cᵢ by the kernel property
since this holds on restriction. Its restriction is exactly fᵢ under
the indicated identifications.

Suppose three indices use the same ordered pair of isomorphism types
(A,C). Transport to these representatives. The three maps still
restrict to independent functionals, since the only changes in the
identifications of X and S are scalar. Therefore all maps X²→S lift
to maps A²→C. Their ordinary kernels must belong to the additive
closure of the restrictions of finitely many fixed modules. In each
bounded dimension this admits only finitely many isomorphism classes,
contradicting the seven-line calculation.

If there are a distinct types Aᵢ and b distinct types Cᵢ, it follows
that N≤2ab. Since the two sets of types are disjoint this costs at
least a+b≥√(2N) extra labels, as claimed.

## Finite base fields

Over a finite field k choose a sufficiently large finite extension K
to make the same N choices of functionals over K. Form the construction
over K and view all algebras as k-algebras. Their module categories,
simple counts and projective dimensions are unchanged.

For a proposed k-host, the same argument up to the three coincident
ordered pairs works, with the scalar ambiguities now in K. Realize
the reduced category as projectives of the endomorphism algebra of
an additive generator, as in the [pair criterion](2026-12-31-190321-corner-dimension-two-by-torsionless-modules-with-specified-duals.md#proof-from-the-pairs-and-finite-certification).
This is another level-two host. Extend it to an algebraic closure of k.
The global dimension bound survives. Indeed its semisimple quotient
remains semisimple since k is perfect, and the extended resolution of
that quotient bounds the projective dimensions of all simples.

The old corner now splits into a product indexed by the embeddings
of K in the closure. Retain a single factor. The two extended
projectives corresponding to A,C restrict to the scalar extensions
of X,S along this embedding, and the three extended maps restrict
to independent functionals there. Linear combinations over the
closure again give the impossible infinite family of bounded
kernels. The extended host has only finitely many projective types,
which is all the argument needs. This proves the original lower
bound over k.

# An extreme point with neither projectives nor injectives

Date: 2026-12-20T18:17:36+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

**Theorem.** Over any field there is a finite acyclic quiver and an
extreme limit h of indecomposable bricks on which D_h has the
following properties.

1. Every nonzero object decomposes, generates D_h as a Serre
   subcategory, and contains every sufficiently small vertex
   evaluation from the substitution stages as a summand.
2. There are no nonzero projectives or injectives. In particular
   there are nonsplit short exact sequences even though every such
   sequence splits off a split one with arbitrarily small remainder.
3. The center is k and completing morphisms in rank and splitting
   idempotents gives the finite projectives over the algebraic
   continuous factor over k.

Over algebraically closed k, on **every** negative-square stable
ray of a wild quiver as in claim 13 there is an extreme point
approached by stable modules, with the same properties over k(t).
The category there is k-linearly equivalent to the example built
over k(t). On every connected wild acyclic quiver one can instead
keep k and use limits of bricks.

The construction separates two effects. Every arrow in the original
quiver will be recorded once in a matrix. Two selected arrows are
also recorded twice in their own substitutions. This difference in
multiplicities forces failure of splitting by the
[bound for finite equations](2026-12-20-181625-rank-completion-and-a-constraint-on-morphisms-before-completion.md).

## 1. The self-embedding

Use vertices 1,2,3 and the nine arrows

    a,z : 1→2,      b : 2→3,      i,u,v,p,q,c : 1→3.

For X write V=X₁, W=X₂, Z=X₃ and H=V⊕W⊕Z. Set

    FX=(H⁴,H²,H⁴).

Define the six arrows from 1 to 3 as follows. The first i is
identity, u,v are the upper and lower block shifts on the four
copies, and p,q are the projections to V and W on every copy.
In c put each of the nine old arrows in a distinct one of the
sixteen H-by-H positions, extended by zero on the other summands.
Use any fixed injection of the nine names into these positions.
Set z to projection to the first two copies of H.

Number the copies in source and target separately. In the following
table use identity between named identical spaces, the old arrow
where indicated, and zero on all unlisted entries. Use j=1,2.

    F(a) : H⁴ → H²                  F(b) : H² → H⁴

           V_j     → W_j  by a             W_j → Z_j      by b
           V_{j+2} → V_j                   V_j → V_j
           Z_j     → Z_j                   Z_j → Z_{j+2}

On morphisms use the block sums of the three vertex maps. This
is exact. An intertwiner on the new vertices has equal outer
maps by i, repeated on all copies by the shifts, and block diagonal
on H by p,q. Its middle map is forced by z. The arrow c now imposes
exactly all the old intertwining identities, which suffice also
for a,b. Thus F is fully faithful on all modules over every field.

The multiplicity matrix has all columns (4,2,4)ᵗ. Its Perron root
is ten. The [splitting theorem](2026-12-20-181113-a-splitting-criterion-for-tests-on-iterated-embeddings.md) and
[completion theorem](2026-12-20-181625-rank-completion-and-a-constraint-on-morphisms-before-completion.md) apply to the common limiting
profile h. These give all the assertions in 1 and 3 and the small
remainder in 2. Iterating on a simple gives bricks. At h write
U_j for the vertex tests. Their sizes are 2/5, 1/5, 2/5 respectively.

## 2. An epimorphism and a monomorphism

As maps in D_h the following are respectively epic and monic:

    U₁ →ᵃ U₂,             U₂ →ᵇ U₃.

In fact coker F(a)= (coker a)² and ker F(b)=(ker b)² on modules.
Their normalized sizes go to zero. We prove that **neither map
splits**.

Choose a realization M of h in the category of matrix families
modulo negligible dimension, for instance the sequence of iterates
of a simple along a free ultrafilter. Write V,W,Z for its spaces
and use rank normalized at |M|=1. In this realization a is split
surjective and b split injective since sequences of vector spaces
split. The spaces ker a and coker b both have size 1/5. There is
an isomorphism φ:W→ker a, since spaces of equal size are isomorphic
by componentwise partial identifications. Take the tuple

    g=(φa,0,0)

using the inclusion of ker a. This commutes with a and b. We make
no requirement on the other arrows.

Iterate to M_n=Fⁿ M, with size normalized by division by 10ⁿ.
It still realizes h. Iterate g as well by the block sum prescription
on the vertices, giving g_n. For tuples commuting with a,b this
prescription still gives commutation with the new a,b and with
all arrows except possibly c. The new c defect is the matrix of
the old defects, each occurring once. Hence

    δ_{M_n}(g_n) ≤ 10^{−n} δ_M(g).                                    (1)

By the formula for F(a) the map a_n on M_n has as disjoint
diagonal blocks 2ⁿ copies of the original a, with complementary
rows and columns supported away from those blocks. On their input
spaces g_n acts by φa and on their output spaces by zero.
These statements follow by induction, since each of the two
recursive blocks repeats the entire preceding diagram with its
block diagonal tuple.

For **any** section s_n of a_n in the realizing category we obtain

    rk((g_n)₁ s_n − s_n (g_n)₂) ≥ 2ⁿ/(5·10ⁿ).                          (2)

Indeed restrict to the indicated output copies of W and project to
their input copies of V. The compressed section has composite with
the diagonal of a equal to identity, including all off-diagonal
zero conditions. The compressed commutator is therefore the
diagonal of φ. If a section in D_h existed, its evaluations would
satisfy (2) for every n, whereas the bound for finite equations
would give at most C_s times (1). This is impossible.

Dually choose an isomorphism ψ:coker b→W and the tuple with only
third component nonzero, equal to bψπ where π:Z→coker b. This
commutes with a,b and again satisfies (1) on iteration. For any
retraction of b_n compress its commutator to the 2ⁿ copies of
the original b. Up to sign it is diagonal with entries ψπ,
giving the same lower bound. This excludes a retraction in D_h.

Consequently U₂ is neither projective nor injective. Every nonzero
object has a finite power with U₂ as direct summand by strict
comparison in the splitting theorem (or by the next substitution
of a vertex summand). Projectivity and injectivity pass to finite
sums and summands. This proves the claim.

## 3. Transport to wild quivers

For a connected wild acyclic quiver over algebraically closed k,
use a [full exact embedding](2026-12-20-163034-regular-embeddings-separated-by-translation.md)
of the displayed finite quiver algebra into its representations.
The [face theorem](2026-12-20-152504-full-exact-embeddings-and-the-size-of-endomorphism-rings.md)
preserves extremality, the category, and size up to a constant.
It also preserves the approximating bricks.

To prescribe a negative-square stable ray, first extend scalars
to K=k(t). The [generic rank extension](2026-12-20-155401-generic-scalar-extension-gives-a-face.md)
of h is exactly the profile of this construction over K. Indeed
each finite iterate extends to the same iterate over K, matrix
ranks then being measured over K, and generic extension is
continuous. The tests over the ring K⊗A are the same whether one
uses its k- or K-algebra description, by the free abelian model
on finitely presented modules. Thus the category at this extended
rank is the example just proved over K. Extremality persists since
generic extension gives a face. Apply the [ring epimorphism on the
prescribed ray](2026-12-20-155054-universal-faces-on-every-negative-square-stable-ray.md)
as in §3 of the generic extension note. This identifies the extended
rank category with the one at a stable limit and preserves extremality.

## Canonical implications

Even the extreme points approached by stable modules on each wild
ray include examples with no indecomposables and no nonzero
projectives or injectives. The
obstruction to splitting is quantitative and survives every finite
system of auxiliary equations. It disappears upon rank completion.

# A trace formula for evaluation on exact torsion modules

Date: 2026-12-16T12:05:16+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [top detection setting](2026-12-16-120405-top-detection-and-a-complex-at-the-largest-stage.md)
over ℂ, with P the only positive ordinary simple of the basic
algebra B and B the largest stage admitting P. Assume escape,
and let L be any nonzero object of 𝒟∩𝒯, where 𝒯=lim→ t.
Thus L is torsion with pd L≤1 and Ext¹_B(L,t)=0.
Write H=Ind h and Y=Tor₁^B(DB,L).

## Statement

For the simple target F there is a trace λ:F→k restricting to
the character of P on B. Put

    N = { x∈F : λ(Bx)=0 },           I = ann_B P = B∩N.

Both N and I are B-bimodules. There are natural identifications

    I⊗_B L ≅ IL,          N⊗_B L ≅ Y.                               (1)

With these identifications, up to the sign of connecting maps
the inclusion I→N induces the unique map φ_L:IL→Y giving the
factorization in H

    P ⊗ₖ (DP⊗_B L)  ↠  (IL)[1]  ↠  Y[1]                          (2)

of evaluation on all maps from P to Y[1]. The first epimorphism
comes from the ordinary top sequence of L. Consequently φ_L is
nonzero and coker_B φ_L belongs to 𝒯. The second epimorphism
is asserted in H.

There is **no** natural transformation on all Z∈𝒟

    I⊗_B Z → Tor₁^B(DB,Z)

extending these maps, even on underlying vector spaces. Both
functors are given by finite systems of linear equations and
quotients. The nonzero transformation on the torsion modules
uses the restriction to this subclass.

## Evaluation at the union

Recall G_X(L)=H⁰(DX⊗ᴸ_B L). There is a canonical map

    G_X(L) → Hom_H(X,Y[1])                                         (3)

for X∈h by evaluation DX→Hom_B(X,DB) in the derived tensor-Hom
map. Indeed DB⊗ᴸ_B L=Y[1] since B∈f. For bounded complexes of
finite projectives the tensor-Hom map is invertible, degree by
degree on projective terms. This gives (3) as an isomorphism
for the lower tilting generators. It is an isomorphism for all
X by a presentation in h by two finite sums of such generators,
using one cover for X and another for its kernel. Use exactness
of G and left exactness of Hom into Y[1].

For the needed fact Y∈𝓕 take any finite T∈t.
For a projective presentation P₁→P₀→T the complex in
degrees −1,0 is a finite projective complex C. Ordinary truncation
gives Hom(T,Y)⊆Hom(C,Y), and the latter is
H⁻¹(DC⊗ᴸ_B L). This vanishes by pd L≤1 and Tor₁(DT,L)=0, since
the extra cohomology of DC is in degree one. Thus Y[1]∈H as used
above. In particular Y≠0 by faithfulness of G.

Write L as the filtered union of its finite torsion submodules T.
By [Claim 112](2026-12-16-072257-pure-extensions-between-the-countable-torsion-modules-at-escape.md)
every such T is contained in a larger one with inclusion in 𝒫.
Consequently for fixed X∈h

    lim→ D𝒫(T,X) = lim→ D Hom_h(T,X) = G_X(L).

For the first equality the quotient maps induce an isomorphism
since the kernels die along the indicated inclusions. The second
is finite duality and commutation of tensor cohomology with the
colimit. Also

    lim→ 𝕃T = Y[1],

by taking X=B[1] in the last calculation, since
D𝒫(T,B[1])=fτT and 𝕃T=(fτT)[1]. Filtered colimits of these
shifts are computed by ordinary filtered colimits and shift.

The natural maps D𝒫(T,X)→Hom_h(X,𝕃T) induce (3) under this
identification. Indeed they agree at B[1] by construction.
Naturality gives agreement on all U[1] for U∈f, by testing
maps B→U on the target Hom. Every X in h embeds into a finite
sum of upper cogenerators in f[1] by the
[cover calculation](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md).
Agreement on X follows by surjectivity of G from that sum.
Thus the colimit of the second arrows of the complexes in the
[top detection calculation](2026-12-16-120405-top-detection-and-a-complex-at-the-largest-stage.md)
is evaluation in (2), which is therefore epic in H. The first
arrows pass to the ordinary top projection by the same colimit
on D𝒫(T,P). As IL∈𝓕 by top detection, this gives the first
epimorphism in (2) as its heart cokernel. The composites of
the complexes are zero, giving the unique second arrow in (2).

## The trace computation

At each finite stage A the restriction classes of the simples
give an integral basis by [Claim 95](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md).
Take the virtual character there with restriction class [P].
They are compatible by uniqueness and give the required trace
on F. The pairing λ(xy) is nondegenerate since its kernel is
a two-sided ideal of the simple F and λ(1)=1. In particular

    F → DB,           x ↦ (b ↦ λ(bx))

is an epimorphism of B-bimodules with kernel N. On B this map
is the quotient B→P⊗ₖDP followed by the dual inclusion into DB.
We have a map of short exact sequences

    I  →  B  →  P⊗ₖDP
    ↓     ↓        ↓
    N  →  F  →    DB.

Now F⊗_B L=0 and Tor₁^B(F,L)=0. The first follows from L∈𝒯
and the right regular perpendicular. The second follows by
writing F on the right as a union of finite modules in D t
and using Ext¹_B(L,t)=0. Also Tor₁^B(DP,L)=0. Tensoring the
diagram in the derived category gives (1) by the homology
sequences. The map on the right after tensoring is exactly
evaluation as identified by (3), since P⊗ₖDP→DB is the
evaluation pairing for P. Naturality of the connecting maps
now gives the description of φ_L.

Finally I⊗_B Z=G_{DI}(Z), since DI is a quotient of DB in
ordinary modules and belongs to t. The second functor is
G_{B[1]}(Z). By [Claim 120](2026-12-16-113110-the-minimal-definable-category-of-exact-functors-at-the-cut.md)
natural transformations between these functors on 𝒟 are exactly
maps B[1]→DI in h, hence zero. Here one can use the equivalence
with exact functors directly for fullness on all natural maps.
On injectives J of H it is the usual restricted Yoneda argument
with a copresentation by injectives. Any contravariant exact
functor on h is represented on h by an object of Ind h since
it is left exact. Embed that object in an injective to see that
values on the injectives determine the transformation. This
proves the nonextension assertion.

## Canonical implications

The formula applies to every nonzero exact torsion module
from Claim 112 at the indicated largest stage. Its construction
uses F⊗_B L=0. Minimality of the definable category alone
does not extend it beyond torsion modules.

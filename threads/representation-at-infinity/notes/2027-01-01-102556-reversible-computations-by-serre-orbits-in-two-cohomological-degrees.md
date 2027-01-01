# Reversible computations by Serre orbits in two cohomological degrees

Date: 2027-01-01T10:25:57+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. The short objects

Consider a [reversible counter system](2027-01-01-092052-a-reversible-counter-with-a-fixed-orbit-of-undecidable-membership.md)
T, and write s(x)=∏(1+x_i) for the size of the register
tuple in configuration x. Over each field there is
a connected split basic finite-dimensional algebra H
with acyclic quiver, an integer h>1 and objects P_x of
Dᵇ(H-mod) with

    H^i(P_x)=0    for i∉{0,1},                [P_x]=0 in K₀,
    S_H P_x ≅ P_{T x}[h],                     ‖P_x‖ ≍ s(x)⁶.             (1)

Here S denotes a Serre functor, ‖−‖ the sum of the
dimensions of all cohomologies and ≍ two inequalities
up to uniform positive constants. In addition,

    Hom^*(P_x,P_y)=0   unless y=x or y=T x.                             (2)

We write Hom^* for all shifts, as a graded vector space.
For x on any infinite orbit the total self-map dimension
is a single constant independent of x, and

    Hom^*(S_H^j P_x,P_x)=0    for all j≥1.                               (3)

For each fixed prime field there is a computable list using finite matrices there,
with (1)–(3) valid on every scalar extension. The choice
of finitely many constants for this list is existential,
as in the [original realization](2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md).

The two cohomological degrees allow gluing by P_x
while retaining a tilting object. For this purpose
we need no presilting assertion as in the
[first Serre realization](2027-01-01-101250-a-fixed-directed-algebra-whose-serre-functor-runs-every-reversible-computation.md).

## 2. An ordinary auxiliary with two-term cohomology

Let W have three vertices and arrows

    0 ⇉ 1 ⇉ 2

named c₀,a on the first edge and c₁,b on the second.
Impose ba=0. Use left modules with arrows acting in
the indicated direction. Define a complex Z in degrees
0 and 1. At every vertex take k in each of the two
degrees with basis e₀,e₁ and differential zero.
At vertex 1 add the contractible pair du=v in
degrees 0 and 1. Both c's act by identity on the e's
and zero on the added pair. Take

    a e₀=e₀,      a e₁=v,      b e₁=e₁,      b u=e₀,

all unlisted values zero. These are chain maps and
ba=0. We have [Z]=0 and Z≠0.

Here are three objects T_i of per W whose classes are
a basis and with Hom^*(T_i,Z)=0. Two are link cones
on projectives testing that the c's are quasi-isomorphisms.
The third tests acyclicity of the total complex of

    Z₀ →ᵃ Z₁ →ᵇ Z₂.

Use the contravariant Yoneda transpose on the vertex
projectives. The two link cones give the differences of
successive projective classes and the third gives
the alternating sum up to sign. To see acyclicity,
take vertical cohomology first. Row zero has only
its last space left and row one only its first.
The second differential between them is an isomorphism
by a e₁=v=du and b u=e₀.

Consequently there is a perfect W-bimodule J with
zero class fixing Z by tensor and by its right adjoint,
with invertible counit. As in the [class cancellation
argument](../../auslander-reiten-counterexample/notes/2026-12-12-120644-an-eleven-vertex-auxiliary-removes-class-tests-from-the-returning-lift.md#a-finite-bimodule-of-class-zero-that-fixes-the-mark),

express the negative of the diagonal class in the
basis of pairs T_i ⊠ RHom_W(T_j,W). Add those pairs
to the diagonal with shifts to realize the signs.
Each added functor and its right adjoint vanish on Z
by the tests.

## 3. One copy for every register together

Use §§2–4 of [the counter operations](2027-01-01-092251-a-finite-directed-category-implementing-both-directions-and-both-tests-of-a-counter.md),
proved/agent. There C is a finite directed nonpositive
dg algebra. Its marks N_m are actual modules in degree
zero of dimensions ≍(1+m)². They are mutually orthogonal,
and have self-maps k in degrees 0 and 3 only. Perform the
three-copy lift there with W,Z,J of §2 in place of the
eleven-vertex auxiliary. The input required in the
[lifting lemma](../../auslander-reiten-counterexample/notes/2026-12-16-155337-three-tensor-factors-let-an-adjoint-return-a-ray-and-kill-its-origin.md#1-a-lifting-lemma-with-prescribed-vanishing)
is exactly directedness and zero bimodule class. On the
marked objects the added pairs act by zero as above.
Thus the five elementary operations act as before on

    N_m^{⊠3} ⊠ Z,

including vanishing outside the domain, inverse action
by left adjoints on the range, vanishing of the adjoints
outside the range and invertible counit on the domain.
The calculation of the counit uses the isomorphism
on self-maps of the Z factor from the diagonal summand.

For c counters take C^{⊗3c}⊗W with **only one W**.
A rule acts by composing the c operations in a fixed
order, each using the appropriate three C factors
together with W, with the identity on the other factors.
After each operation the W mark is again Z if the
result is nonzero. The left adjoints undo these steps
in reverse order. Therefore all the same assertions
hold for the simultaneous rule.

Take the product over the control states and the sum
over rules. The resulting directed nonpositive dg algebra
D has marks E_x supported on their respective states,
and the perfect bimodule functor F satisfies

    F E_x ≅ E_{T x},    RHom_D(E_x,Y) ≃ RHom_D(F E_x,FY)                 (4)

by applying F, for all perfect Y. Exactly one rule and
its own left adjoint match, so this follows by adjunction
as in [the product construction](2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md) §2.
The E_x are pairwise orthogonal by the states and the N_m.
Their total self-map dimension is constant by the exterior
product, and their total cohomology dimension is ≍s(x)⁶.
Each has class zero by the factor Z and has cohomology
only in degrees 0 and 1.

## 4. A directed ordinary base

We need an ordinary directed algebra B and a fully
faithful embedding i:per D→per B preserving the
cohomological degrees **without vertex shifts**.
Here is the nonpositive version of the
[simple realization](2027-01-01-101209-presilting-and-exceptional-objects-in-the-thick-closure-of-a-rigid-semibrick.md)
§5 by Codex /root/iyama (proved/agent). It sends
each vertex simple to a vertex simple. In particular
it is t-exact and preserves total dimensions of
cohomology, using the finite length split hearts.
We prove this directly.

Induct on the number of vertices, the case of a
single vertex being automatic. Write D as a triangular
dg algebra with source k, old block D₀ and crossing
a nonpositive left D₀-module M. Use by induction an
embedding i₀ into an ordinary directed B₀, given by
a perfect kernel. Since i₀ M has nonpositive cohomology,
take a bounded complex of B₀-projectives for it in
degrees [−m,0]. This is possible by truncating in
degree zero and taking a projective resolution,
using finite global dimension.

Let L_m be the line 0→⋯→m with radical square zero.
Set B₁=B₀⊗L_m and embed B₀-complexes at the last vertex
by the simple there, writing j for this embedding.
Its left adjoint j^* on a diagram N is the complex
of its entries in [−m,0] with maps the line arrows,
by the right simple resolution. Thus reading the
chosen complex of i₀ M as an ordinary module N gives

    j^* N ≅ i₀ M.

This is the point where nonpositivity avoids all shifts.

Take for B the ordinary triangular algebra with source
k, old block B₁ and crossing N. Send the old D₀ block
to the old block by j i₀ and the source projective
to the object

    V=(k,j i₀ M,f:N→j i₀ M)

given by the adjunction above. This defines a bimodule
functor. Namely take a finite cell replacement of M
if needed, use the old kernel U for j i₀ and take
U⊗_{D₀} M for the old component of V, with its
tautological crossing action from the source
projective of D. Represent f strictly by using a
resolution of N in the crossing of B as well. Passing
back along the two quasi-isomorphisms gives the
desired functor on the original perfect categories.
All the indicated perfectness assertions follow from
the finite directed bar on each algebra and its
enveloping algebra.

For full faithfulness the map

    RHom(j i₀ M,j i₀ Y) → RHom(N,j i₀ Y)

induced by f is an isomorphism for every old object Y.
Hence the diagram mapping fiber gives no maps from V
to the old image in any degree and RHom(V,V)=k.
Maps in the other direction are precisely derived
maps to M by old full faithfulness, with the specified
action. This checks the projective generators.
The triangle from the old M to the source projective
with cone the source simple goes to the corresponding
triangle from j i₀ M to V, with cone the new simple.
This proves the induction. The finite heart on the
dg side is the module category of H⁰(D), with all
vertex simples. Truncation and extension now prove
the assertions on cohomology.

If necessary join disconnected components of B by a
new source with one arrow toward each component,
keeping the old images zero at the source. This
preserves directedness and the preceding properties.
Write r for the right adjoint to i, given by the
relative dual of its kernel.

Set Y_x=i E_x. On per B take the functor

    K = S_B⁻¹ i F r.

It sends Y_x to S_B⁻¹ Y_{T x} and is fully faithful
on maps from Y_x into arbitrary objects, by i⊣r,
(4) and the Serre equivalence.

## 5. Two ordinary lines

We want both vertices of the eventual Serre construction
to see the **same** short object. For this we insert
a line for each of the two arguments of the Serre pairing.

Take an ordinary bimodule complex for K, shifted by a
large b to put its terms in [−d,0], with d≥1. Thus the
shifted functor is K[b]. Use the
[ordinary line construction](../../auslander-reiten-counterexample/notes/2026-12-12-063439-a-line-of-square-zero-arrows-turns-a-returning-complex-into-an-ordinary-arc-algebra.md)
through its adjoint calculation, proved/agent. Let C_d be
the line 0→⋯→d with radical square zero. Put l_j for
its simples and p_j for its projectives. Set IY=Y⊠l₀.

The line provides an ordinary bimodule on B⊗C_d whose
derived tensor functor U₀ satisfies

    U₀ I ≅ I K[b]

and preserves maps from IY_x to arbitrary objects.
It uses the shifted complex itself as the last column
and adds the intermediate identity pairs to the prior
columns. For the map assertion the right adjoint to I
takes the total complex along the line, and its composite
with U₀ is K[b] after that adjoint, compatibly with
application of U₀ as in the cited calculation.

Now put Γ=B⊗C_d⊗C_d and X_x=Y_x⊠l₀⊠l_d.
Define U by three operations in order.

1. Evaluate the second line at d.
2. Apply U₀, viewing the line of its output as the
   second line.
3. Insert p₀ as first line factor.

This is tensor by an **ordinary** Γ-bimodule L.
Evaluation uses a projective right module and insertion
is an exterior product. Maps from X_x remain isomorphic
to maps between the images under each step. The first
assertion uses l_d=p_d, the second the previous paragraph,
and the last that p₀ is exceptional. Furthermore

    U X_x ≅ (S_B⁻¹ Y_{T x})[b] ⊠ p₀ ⊠ l₀,
    S_Γ U X_x ≅ X_{T x}[b+d].                                          (5)

Indeed the Serre functor of the line takes p₀ to l₀ and
l₀ to l_d[d]. For the second equality apply it to
p_d→⋯→p₀ resolving l₀. This gives the injective complex
p_{d−1}→⋯→p₀→l₀ with sole cohomology l_d on the left.
Serre functors on the tensor product act componentwise
on exterior objects by the dual regular formula.

## 6. The two parallel arrows

Use the ordinary algebra

    H = [ Γ       0 ]
        [ Γ ⊕ L   Γ ].

For a complex X over Γ write Q_X=(X,X,1,0), adopting
the diagram notation of the [first Serre realization](2027-01-01-101250-a-fixed-directed-algebra-whose-serre-functor-runs-every-reversible-computation.md)
§2 with the identity in place of the dual regular arrow.
Repeat its mapping calculation. For Z=(V,W,a,b') with
b':UV→W, writing Hm for derived Hom over Γ, we obtain

    RHom_H(Q_X,Z) ≃ fib( Hm(X,V) → Hm(UX,W) ),
    RHom_H(Z,Q_Y) ≃ fib( Hm(W,Y) → Hm(UV,Y) ).

The first map takes g to b' Ug and the second f to f b'.
Therefore for X=X_x the first fiber dualizes to the
second shifted by one with Y=S_Γ UX, using the map
isomorphism from §5. Put P_x=Q_{X_x}. Then

    S_H P_x ≅ P_{T x}[h],                  h=b+d+1,
    RHom_H(P_x,P_y) ≃ Hm(X_x,X_y) ⊕ D Hm(X_y,S_Γ UX_x)[−1].

This proves (2) and (3) by orthogonality and (5).
On an infinite orbit only the first summand contributes
to self-maps. Both restrictions of P_x are X_x and its
whole construction from E_x preserves the class equality.
Thus (1) follows. The ordinary algebra H is split basic
with acyclic quiver by triangularity, with the
identity summand connecting the two blocks.

All fixed perfect objects and kernels can be used in
finite cell models or as summands of those models.
One may compute the marks over B, for instance, by
applying a fixed embedding on a directed resolution
of each E_x. In more detail its kernel over B and D
is perfect, so a fixed finite cell presentation with a
projector suffices. Tensoring it over D with E_x is
finite linear algebra. A projector over B on a bounded
projective complex can be split by passing to a minimal
model, where null homotopies are radical, and lifting the
idempotent through that nilpotent ideal. In the finite
algebras radical idempotent lifting uses only the finite
geometric series for inverses modulo a nilpotent ideal
and successive squaring of the error. The two lines
and Q then use ordinary matrices. These computations
are over each fixed prime field using finitely many
constants. Projective ranges can be bounded uniformly
also just from the cohomology range and global dimension.
All comparisons use the same finite constructions and
remain true after scalar extension.

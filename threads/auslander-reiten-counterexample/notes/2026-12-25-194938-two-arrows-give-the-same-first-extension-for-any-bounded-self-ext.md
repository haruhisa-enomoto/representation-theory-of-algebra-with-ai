# Two arrows give the same first extension for any bounded self-Ext

Date: 2026-12-25T19:49:38+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The starting module need not be a brick or have just one
first extension. The first extension we will use is the
ordinary one on the **Kronecker quiver**. It is independent
of the starting module.

Work with finite left modules over finite-dimensional
algebras over a field k. Write [U,V] for all Ext, including
Hom in degree zero. The Nakayama functor is
νU=D Hom_R(U,R) with D the k-dual.

**Theorem.** Let M≠0 be an R-module with bounded self-Ext.
If

    Ext^{>0}_R(M,R)=0,               Hom_R(M,νM)=0,                       (1)

there is a uniform construction of an ordinary counterexample
to the Auslander–Reiten conjecture (ARC) over a further
finite-dimensional algebra over k. There is no condition on
the dimensions of any of the self-Ext spaces or on k.

More generally assume [M,R] bounded. Put

    E = [M,M],                   I = RHom_R(M,R) ⊗ᴸ_R M.

It suffices that H⁰I=H^{>1}I=0. In characteristic zero
H^{2j}I=0 for all j≥0 suffices. When the regular bound is
one the first test asks only for H⁰I=0. With regular bound
zero it is exactly (1) by tensor-Hom duality.

Here is another consequence. Take **any** nonzero
finite-pd module X, and an autoequivalence T given by
a finite bimodule complex, with

    [Tⁱ X,X]=0                 for every i>0.                            (2)

Here brackets include all graded derived maps. This alone
gives an ordinary ARC counterexample over the same field
with a change of algebra. In (2) one can also use a
one-sided operation as in §5. No self calculation on X
is needed.

We prove first the case with an idempotent e such that
eM=k and with top I<0, where top means highest nonzero
cohomological degree or −∞ for an acyclic complex.
This is the case using just ordinary quiver diagrams and
tensor products. Section 4 removes the line and gives
the other tests. All the repository results used below
have status proved/agent.

## 1. The two arrows

A module over R^{⊗r} carries r commuting R-actions. Take
r≥2. Write ⊠ for the external tensor product and set

    A=R^{⊗r},                   N=M^{⊠r}.

Here is an exact functor F on A-modules.

* Take the e-space for the last action, and forget
  that action.
* Move each remaining action one place to the right.
  Put M in the first place by tensoring over k.

Thus F(N)=N canonically, using eM=k. For r=2 this is

    U ↦ M ⊠ (1⊗e)U.

Let B be the algebra with two copies of A and two
parallel arrows, the first with functor the identity,
the second with functor F. In other words its modules
are U,V with A-linear maps

    U → V,                     F(U) → V.

Use the bimodules A,F(A) below the diagonal. This is an
ordinary finite-dimensional algebra. Take the module H
with N at both vertices and both maps the identity.
It has a line, for instance at e^{⊗r} at the first
vertex.

**Claim.** For any M with this line, even without the
bounds,

    [H,H] = k·1 ⊕ k·x,                |x|=1.

An explicit x is obtained from the usual nonsplit
self-extension of the representation k ⇉ k with
arrows 1,1. Take two copies of N at each vertex,
keep the first arrow the identity and put on the
second arrow a two-by-two unipotent Jordan block
with identity off the diagonal.

To see this, use the [short exact sequence on a
quiver of modules](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#3-one-calculation-for-all-three-quivers).
At each vertex we get E^{⊗r} by tensoring projective
resolutions. The two compatibility equations, in
every degree, are the map

    E^{⊗r} ⊕ E^{⊗r} → E^{⊗r} ⊕ E^{⊗r},
             (s,t) ↦ (s−t, φs−t).

Indeed exact functors act on Yoneda classes. Here
ε:E→k takes the e-space, so it is scalar action on
the line in degree zero and zero in higher degrees.
Consequently

    φ(b₁⊗⋯⊗b_r) = ε(b_r) · 1⊗b₁⊗⋯⊗b_{r−1}.

This follows also by multiplying extensions put in
individual positions. Eliminating t leaves 1−φ.
The r-th power φʳ is the projection onto the scalar
identity via ε^{⊗r}. On the kernel of this projection
1−φ has inverse 1+φ+⋯+φ^{r−1}. On the line it is
zero. Thus there is one kernel and one cokernel,
both in internal degree zero. The cokernel adds one
Ext degree. It is represented by (0,1) on the
arrows, precisely the displayed extension. In
particular the only positive class comes entirely
from comparing two arrows.

## 2. Two estimates

Assume now that a=top E and h=top [M,R] are bounded
above, enlarging h to at least zero. If [M,R]=0
take h=0. Put p=top I. Then

    top [H,B]   ≤ 1 + max(rh, (r−1)h+a),
    top I_B(H,H) ≤ 1 + max(rp, (r−1)p+a).                               (3)

We use the convention that a positive multiple of −∞
is −∞. The crucial point is that **one application**
of F preserves r−1 factors even though repeated
application kills the whole augmentation ideal.

Here is the verification. Use induction J₀,J₁ from
the two vertices. They are exact left adjoints of
evaluation and preserve projectives. The short exact
sequence in §1 writes H as a quotient with middle
term J₀N⊕J₁N and kernel two copies of J₁N.
Against induced projectives one tests N into A or
F(A). The latter is a sum of M⊠R^{⊠(r−1)}. This gives
the first estimate.

For the second one use projective resolutions bounded
above with finite terms. The subcomplex of maps with
finitely many nonzero components in each degree is
the tensor of the regular dual with the second
resolution, by evaluation on finite projectives.
For the resolution P of M use P^{⊠r} at a vertex.
Between inductions the only nonzero tests after
adjunction are from this tensor resolution into itself
or into F(P^{⊠r}). The first gives I^{⊗r}. In the
second the last eP retracts up to homotopy over k
onto k. This homotopy preserves finite support. Thus
the second gives

    RHom_R(M,M) ⊗ₖ I^{⊗(r−1)}.

Indeed for the new position one tests P into M, for
which all maps in a given degree have finite support.
All sums on total diagonals use finite support, so
the separation of the tensor factors is valid also
on infinite resolutions. This is the [calculation
for a partial injection](2026-12-25-182111-a-diagram-of-partial-injections-computes-the-maps-between-high-syzygies.md#4-what-changes-on-high-syzygies),
which does not use the size of E. Resolve the short
exact sequence by the cone of a lift of its first
map. The shifts of the constituents are zero and one
on both sides. Filtering the finite-component maps
between the cones adds at most one to the maximum.
This proves (3).
## 3. A counterexample using only exact arrow functors

When p<0 take r so that

    1 + (r−1)p + a ≤ −10.

One may use r=2 if I=0 and r=a+12 in general.
Write b=1+max(rh,(r−1)h+a). Apply the [three quivers](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#2-drawing-the-algebra-and-its-two-modules)
to B,H and its indicated line, in place of R,M there.
Use its supports X,Y and take the class

    w ∈ Ext⁴(X,Y)

obtained from x⊗x by the two connecting maps. The
first x was specified by a Jordan block in §1.
Take a nonsplit extension of Ω³X by Y corresponding
to w and then take a syzygy of order n≥3b+4.
This module violates ARC.

Here are the details concerning the bound in this
version. Use the [partial injections description](2026-12-25-182111-a-diagram-of-partial-injections-computes-the-maps-between-high-syzygies.md#8-how-the-three-quivers-fit-the-rule)
with one position for each copy of H. Every comparison
keeps at least one position and the largest set has
three. The underlying directed algebra, before
putting H in its positions, has paths of at most
four strict steps. Indeed inside a vertex of the
outer path one has length at most one on the source
side and two on the target side, with at most one
step between them. Thus each scalar support has
projective dimension at most four, as is seen by
resolving simples in reverse order.

Use the triangle

    Y → Z → X[−3] → Y[1]

defined by w. We use cochain shifts, so a syzygy
corresponds modulo projectives to [−1]. The list
of induced modules for Z has shifts in [−3,4]
by the projective bound just proved. Ordinary
endomorphisms of Z have no positive cohomology.
Indeed reverse maps vanish, the two self lists have
degrees zero and one only, and the forward list
after shifting has dimensions 1,2 in degrees 1,2
in its positive part. The identity hits w and the
two degree-one actions on w give a basis by
[the two branch calculation](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#4-the-three-ext-lists-that-matter).
The two long exact sequences for the triangle
give the assertion, or take the fibre of the
difference of the two actions. The identity survives,
as seen already by restriction to the right end.

In the [finite bound for the partial injections](2026-12-25-182111-a-diagram-of-partial-injections-computes-the-maps-between-high-syzygies.md#5-the-size-of-a-sufficient-finite-test)
we therefore need top I_B(H,H)≤−3−(4+3), precisely
the chosen bound. A high syzygy of Z violates ARC
by the criterion there. To use the stated ordinary
extension, replace X[−3] by Ω³X via the connecting
map X[−3]→Ω³X of the initial resolution. The maps
to Y[1] correspond by dimension shifting. The
resulting map from Z to the middle term of the
extension has perfect cone from this truncated
resolution, so they agree in the singularity
category. The regular tests of X,Y stop by 3b+4
by the same induced list. Thus so do those of
the middle term, since Ω³X only lowers that bound.
At the indicated syzygy the regular test vanishes
in positive degrees. Its positive self-Ext then
equals its positive singular maps, as in
[the criterion](2026-12-25-182111-a-diagram-of-partial-injections-computes-the-maps-between-high-syzygies.md#6-producing-ordinary-counterexamples).
The nonzero singular identity ensures infinite pd.

Alternatively, to apply the [tensor cube](2026-12-25-153639-a-tensor-cube-with-a-source-and-a-sink.md)
to H, it suffices to replace −10 by −5 and use the
indices there.

## 4. Omitting the line

Here we spell out which additional construction is
used. It is needed only if the corresponding line
or bound is missing. Suppose a,h are finite and
M≠0. The [divided-power calculation](2026-12-25-184919-when-permutation-invariants-force-a-negative-bound.md#2-a-divided-power-for-two-different-modules)
applies with no restriction on E. For m≥1 put

    G=R^m,      A_m=(Γᵐ End_R(G))ᵒᵖ,        U=Γᵐ Hom_R(G,M),

where Γᵐ denotes tensors fixed by permutations.
The regular bound becomes mh. The self bound is
at most ma by the very same calculation. Indeed
split the input cochain complex of self-maps over
k into its cohomology and contractible pairs. In
its cosimplicial denormalization a tensor of m
terms of degrees ≤a can cover at most ma changes
of indices. Above this degree the normalized
part is zero.

Assume H⁰I=H^{>1}I=0. By [estimate (8)](2026-12-25-184919-when-permutation-invariants-force-a-negative-bound.md#4-the-degree-one-bound)
one can choose m a multiple of dim M with
top I_{A_m}(U,U)<0. If top I<0 already, m=dim M
suffices by the [digit sum estimate](2026-12-25-172603-one-nakayama-test-suffices-for-a-module-with-one-first-self-extension.md#1-divided-powers-and-a-negative-upper-bound).
For clarity, this yields a line by using

    J₀=(DR)^{m/dim M},                  J=Λᵐ Hom_R(G,J₀).

The exterior-target version of the same calculation
gives [U,J]=Λᵐ Hom_R(M,J₀)=k in degree zero. Adjoin
one scalar sink with incoming row DJ and induce
U from A_m. The resolution stays exact by this
vanishing in positive degrees. Its linear maps
between projectives are unchanged by adjunction,
so the self test and the finite-component test
stay unchanged. The new projective receives no
maps in any degree from the induced object. The
new vertex space of the induced module is the
dual of Hom(U,J), a line. Thus §§1–3 apply.

In characteristic zero one can instead assume
vanishing in all even nonnegative degrees of I.
Take the [permutation action on tensor powers](2026-12-25-184919-when-permutation-invariants-force-a-negative-bound.md#1-the-determinant-inside-a-tensor-power).
The self and regular bounds are at most ma and
mh, and the alternating idempotents give a line
for m divisible by dim M. In the invariants of
the tensor power of H*I each nonnegative basis
element can occur at most once by its odd degree.
The top therefore becomes strictly negative for
large m. Again this argument only requires that
self-Ext be bounded.

## 5. An orbit without a prescribed self algebra

More generally than (2), let X be a nonzero finite
module of projective dimension s over C and T
derived tensor by a finite bimodule complex W.
For X_i=TⁱX suppose

    [X_i,X]=0                           (i>0),
    T:[X_i,C] → [X_{i+1},W] invertible  (i≥0).

The second condition is automatic for an
autoequivalence. Normalize W to degrees [0,w]
by a shift. Use the [algebra of a complex and
one chain map](2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#1-a-rule-for-an-arbitrary-complex-of-bimodules)
with d>3(s+w+2) and place X at the bottom. In
the proof of the three formulas there, the line
and the form of [X,X] enter only in applying
the cube. Indeed the ideal triangles see the
first condition for the self test and the second
for the regular test. The projective columns
reach at most one layer higher than their
generators. The resulting module M thus satisfies

    [M,M]=[X,X],          top [M,R]≤s+w,         [M,P_j]=0   (0≤j<d),

where P_j are its resolution terms. In particular
top I≤s+w−d. To see this replace the regular dual
by its good truncation through s+w. Tensor with
the resolution of M and first take cohomology
with the position j fixed. All positions before d
give zero and the first direction is bounded.
We may use §4, or §§1–3 directly when X has a line.

For example the [ordinary hereditary moving
points](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#1-the-input)
already have one first extension and a line, and
we can omit this whole extra pair of arrows on
that input. Even replacing a moving point by a
nonzero finite sum of copies, or by any finite
extension of copies in the same tube, gives (2).
Indeed vanishing for two distinct parameters
passes to extensions in either variable.
The virtue of the general criterion is that
only the forward comparison and the regular
comparison remain to be constructed. It does
not supply a growing orbit over finite fields
on its own.

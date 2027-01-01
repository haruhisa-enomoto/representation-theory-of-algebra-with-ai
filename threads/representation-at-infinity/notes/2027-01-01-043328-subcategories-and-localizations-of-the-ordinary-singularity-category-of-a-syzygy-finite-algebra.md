# Subcategories and localizations of the ordinary singularity category of a syzygy-finite algebra

Date: 2027-01-01T04:33:28+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional k-algebra over any field, C_A
the category of finite right modules modulo projectives, Ω
the syzygy functor, and q_A:C_A→T_A the map to the ordinary
singularity category. Say A is syzygy-finite if all Ω^b M
belong to add G for one b≥0 and one fixed finite module G.

## 1. A criterion using simultaneous matrices

For a small k-linear category T consider a finite system of
arrows in T between finitely many specified objects. Applying
Hom_T(W,−) to it gives a diagram of vector spaces, regarded
as a representation of the finite quiver of the system.
The spaces may be infinite-dimensional. Consider the condition

    for each system there is a finite list of finite-dimensional
    diagrams such that for every W∈T the resulting diagram is
    a direct sum of copies of members of this list.                     (D)

The sum is allowed to be arbitrary. We require one finite
list per system, independent of W.

**Theorem 1.** The following are equivalent.

1. A is syzygy-finite.
2. T_A satisfies (D).
3. T_A satisfies (D) just for finitely many parallel arrows
   X→Y at a time, with no bound on their number.

In fact in 2 one may replace Hom_T(W,−) by arbitrary covariant
k-linear homological functors to k-vector spaces, with the
list independent of the functor.

**Theorem 2.** Suppose A is syzygy-finite. Let U be any Verdier
quotient of T_A, allowing also its idempotent completion. If
there is a fully faithful k-linear functor

    T_B → U

for a finite-dimensional k-algebra B, then B is syzygy-finite.
The functor need not preserve shifts or distinguished triangles.

In particular one can take a full k-linear subcategory of
T_A or of any such localization and forget the shift and
the class of distinguished triangles. If the resulting
category is equivalent k-linearly to a singularity category,
its algebra is syzygy-finite. This extends the
[underlying k-linear invariance criterion](2027-01-01-042703-detecting-syzygy-finiteness-in-the-underlying-k-linear-singularity-category.md),
which uses an enlargement of each finite system to a
finite-dimensional algebra acting with flat Hom spaces.

## 2. Necessity and localizations

Use the [restriction formula](2027-01-01-042359-ranks-and-integral-windows-from-the-ordinary-quotient-of-a-syzygy-finite-algebra.md#2-a-fixed-list-for-all-ordinary-homological-functors).
With b,G for syzygy-finiteness and Σ left adjoint to Ω,
put E=Σ^b G and Γ=End_{C_A}(E). For every covariant k-linear
homological functor H:T_A→Vect_k,

    H(q_A X) ≅ Hom_{C_A}(E,X)⊗_Γ H(q_A E),

naturally in X, and H(q_A E) is a flat left Γ-module. Briefly,
a representable restricts to a colimit of representables
from add E by

    Hom_{T_A}(q_A Y[s],q_A X)
      ≅ colim_{r≫0} Hom_{C_A}(Σ^r Ω^{r−s}Y,X).

The representing objects belong to add E since Σ^b Z is a
retract of Σ^b Ω^b Σ^b Z. Pass to filtered colimits for the
general assertion as in the restriction formula.

A flat module over the finite-dimensional algebra Γ is a
sum of finitely generated indecomposable projectives.
For example, lift generators of its semisimple top using
the corresponding projectives. This gives a surjection from
a sum of those projectives by nilpotence of the radical, and
its kernel has zero top by flatness, hence vanishes. Thus
on C_A each such functor is a direct sum of a fixed finite
list of representables.

Any finite system in T_A can be represented in C_A up to a
common shift, by the stable Hom colimit. Absorb that shift
into H. The preceding result gives exactly the strengthened
form of 2 in Theorem 1. The implication 2⇒3 is immediate.

For a finite system in the Verdier quotient choose a finite
system in T_A containing the objects and both legs of roofs
for the arrows. Any homological functor on the quotient
pulls back to a homological functor on T_A. In each occurring
summand of the resulting direct sum the denominator arrows
are invertible, since they are invertible on the sum. Invert
them and compose with the other legs on that finite list.
This gives the same condition on the quotient. For the
idempotent completion include the idempotents in the finite
system, extend arrows by zero on complements and take the
images of the idempotents in each summand. All the requisite
equations hold on every summand because they hold on the
sum. This argument applies in particular to Hom from every
object of the completion, whose restriction to the quotient
is a direct summand of a representable and hence homological.

Finally (D) passes to any full k-linear subcategory by testing
on its objects. Thus Theorem 2 follows once 3⇒1 is proved.

## 3. Lifting finite tests on finitely presented functors

Write C=C_A and T=T_A. For X write h_X=Hom(−,X), with
the category specified by its argument or by context.
For either category V=C,T let mod V denote the category
of finitely presented contravariant k-linear functors to
vector spaces. These categories are abelian with exactness
tested objectwise, since V has weak kernels. In C the
canonical weak kernel of f:X→Y is the projection from

    K(f)=ker((f,p_Y):X⊕P_Y→Y)

where p_Y is a projective cover. In T one may complete f to
a triangle. An additive functor preserving weak kernels
induces an exact functor on the categories of finitely
presented functors, taking h_X to the representable of
the image and using cokernels on presentations. Indeed
the induced functor is right exact by presentations and
takes the projective resolutions formed by successive weak
kernels to resolutions, giving exactness. The needed weak
kernel facts for C are in §2 of the
[stable kernel proof](2027-01-01-040400-ordinary-singular-equivalence-preserves-finite-syzygy-type.md).
In particular Ω preserves weak kernels by horseshoe.
The functor q_A preserves them by the stable Hom colimit.
We therefore have exact functors

    Ω_!:mod C→mod C,        (q_A[n])_!:mod C→mod T.

If M∈mod C maps to zero under (q_A[n])_!, then Ω_!^t M=0
for every sufficiently large t. In fact take a presentation
h_X→h_Y→M→0. Vanishing means that after q_A the arrow X→Y
has a right inverse, by evaluation at q_A Y. Lift this section
and its equation after a common number of syzygies by the
stable Hom colimit. This proves the assertion.

In particular a fixed finite construction with finite sums,
maps between representables, kernels and cokernels on a
system in C commutes with passage to T and with Ω_!. If a
homology object in such a construction vanishes in T, it
vanishes after applying a fixed Ω_!^t. This holds for
finitely many requirements simultaneously and imposes all
their evaluations on **every** object of C at the same stage.

## 4. Testing a finite list of representations

Let Λ be a finite-dimensional k-algebra, let L be a finite
left Λ-module and put Δ=End_Λ(L). For a left Λ-module M
write U(M)=Hom_Λ(L,M), a right Δ-module. If M is a direct
sum of summands of copies of L, the following conditions
hold.

    U(M)⊗_Δ L → M is an isomorphism by evaluation,
    Tor₁^Δ(U(M),S)=0 for every simple left Δ-module S.                   (1)

Indeed they hold for M=L and commute with sums and summands
since L is finitely presented. Conversely for **finite** M
the tests imply that U(M) is projective over Δ, by minimal
resolutions, and evaluation identifies M with the appropriate
summand of a finite sum of copies of L.

Both tests involve only the finite operations of §3 when
M is a finitely presented functor with Λ-action. More
explicitly, for U(M) take a finite presentation of L by
free left Λ-modules and use the resulting kernel between
finite sums of M. Endomorphisms of L act on it by precomposition,
using lifts to the presentation. Evaluation can be formed by
taking a basis of L and dividing by the finitely many tensor
relations for a basis of Δ. For each of the finitely many
simples in (1) use just the first three terms of a finite-rank
free resolution. All these constructions commute with the
exact functors of §3 since they act on the Λ-action and all
fixed scalar matrices. The case L=0 just tests M=0.

## 5. Sufficiency

Assume 3 of Theorem 1. Fix finite right A-modules D,E and
let f₁,…,f_m be a basis of Hom_C(D,E). Use the quiver of
two vertices with m arrows from the first to the second
and let Λ be its path algebra with the convention giving
left modules as representations. It is finite-dimensional
since there are no paths of length two.

Make h_D⊕h_E a left Λ-object of mod C using these arrows.
In mod T its image under (q_A)_! satisfies (1) objectwise
for the direct sum L of the finite list in 3, by that
condition for the parallel arrows q_A f_i. By §§3–4 there
is a single n for which (1) holds on the system represented
by

    X=Ω^n D,       Y=Ω^n E,      a_i=Ω^n f_i

in C. In detail apply §3 to the kernel and cokernel of
evaluation and to the finitely many Tor₁ functors, all zero
after (q_A)_!. Thus with M=h_X⊕h_Y and U=U(M) in mod C,
we have

    M≅U⊗_Δ L,           U(W) projective over Δ for every W∈C.           (2)

Here M(W) is finite-dimensional, so §4 applies. Fix a
surjection h_Z→U in mod C, independent of all matrices below.

Let g:D^u→E^v be any stable map, written as a matrix of
linear combinations of the f_i. On L the same matrix of
arrow combinations gives a map L₁^u→L₂^v between the
spaces at the two vertices. It is a left Δ-module map
by the definition of Δ. Denote its kernel by N_g.
By (2), objectwise exactness of tensor gives

    ker(h_{Ω^n g}) ≅ U⊗_Δ N_g.

Choose a surjection Δ^w→N_g from a finite free left module.
We obtain a surjection

    h_{Z^w} → U^w → ker(h_{Ω^n g}).

By Yoneda the resulting map Z^w→X^u is a stable weak kernel
of Ω^n g. In case L=0 both h_X and h_Y vanish and this
conclusion holds with Z=0.

For any weak kernel L'→X' of p:X'→Y' one has
K(p)∈add(L'⊕Ω Y') in C. Indeed it and the canonical kernel
projection factor through each other, and the difference
of the identity on K(p) and the resulting composite through
L' factors through Ω Y' by the preceding weak kernel.
Since K commutes with syzygy up to stable isomorphism, this
gives

    Ω^n K(g) ∈ add(Z⊕Ω Y)                     stably, for all g.

As in §6 of the stable kernel proof, this for each D,E gives
syzygy-finiteness. The first syzygy of an extension of V by
W is stably K(f) for the class map f:Ω V→W. Apply the last
bound to sums of two fixed modules and use split sequences
for summands. Induction on Loewy length using the radical
sequence and horseshoe now gives a common syzygy order and
a fixed additive closure, adding projectives at the end.
This proves 3⇒1 and completes both theorems.

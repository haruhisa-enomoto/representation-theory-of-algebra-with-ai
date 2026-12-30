# Arbitrary orders of completely irreducible large torsion classes inside one brick

Date: 2026-12-22T04:09:29+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional E-finite over any field k. Fix
a torsion class t in mod A and **one** infinite almost torsion
module G at t. Put j(G)=tors{finite quotients of G} and
m(G)={}^⊥G∩mod A. Thus j(G)⊆t⊆m(G). Write L for the
[center field](2026-12-22-021141-the-field-of-an-infinite-semibrick-and-the-center-of-its-pure-filtrations.md) of its group. In this note put

    J_X=Tors X,          M_X={}^⊥X,           J_X⁻=J_X∩M_X

in **all** modules. For any brick X, J_X is completely
join-irreducible with lower cover J_X⁻ and M_X is completely
meet-irreducible. Indeed a proper submodule of X receives
no maps from X, hence none from J_X. Thus a subclass of J_X
with a nonzero map to X contains X. Dually every proper
quotient of X lies in M_X, so any torsion class properly
above M_X contains X by taking the image of a nonzero map.
The argument is valid also for arbitrary class-indexed
representations whenever these joins and meets are defined.

## The result

Fix an infinite cardinal μ and a set I of cardinality μ.
There are bricks X_S indexed by all S⊆I with

    End_A(X_S) = L,      dimₖ X_S = μ,
    Hom_A(X_S,X_T) ≅ L   for S⊆T,       zero otherwise,
    J_{X_T} ⊆ J_{X_S}   ⇔  S⊆T  ⇔  M_{X_T} ⊆ M_{X_S}.          (1)

Each X_S lies in the [pure filtration category on G](2026-12-22-034557-uniserial-bricks-and-free-algebra-modules-from-one-infinite-simple.md),
in internal Loewy length at most ω+ω. We have

    j(X_S)=j(G),          m(X_S)=m(G),
    U(j(G)) ⊊ J_{X_S} ⊊ J_G⁻,     M_{X_S} ⊊ M_G.              (2)

Here U(c)=Gen c. All the X_S have the **same ordinary dual**,
isomorphic to (DG)^μ, and on each pp-pair the dimension
is that on G multiplied by μ. Thus they have identical
first-order theory even over finite fields.

Consequently every set-sized poset embeds into the completely
join-irreducibles strictly between the two bounds in (2).
One may even prescribe μ at least the size of the poset.
The same examples give an embedding into the completely
meet-irreducibles with fixed finite trace m(G). These are
order embeddings. The power set itself is used with reversed
inclusion in (1).

There are |k|^μ mutually Hom-orthogonal copies of the entire
construction in this dimension. In particular one obtains
a semibrick of the largest possible cardinality with (2).
Furthermore one may replace L as endomorphism ring throughout
by any division L-algebra Δ of L-dimension ≤μ, using Δ in
place of L in the nonzero Hom spaces.

### Coding arbitrary actions

By [the repeated-factor embedding](2026-12-22-034557-uniserial-bricks-and-free-algebra-modules-from-one-infinite-simple.md) there is
an L-linear fully faithful colimit-preserving exact functor

    Mod L⟨x,y⟩ → Mod A

taking all short exact sequences to pure ones, with values
purely filtered by G as stated above and having no maps
to G. We first put inside its domain modules over a free
algebra with μ letters. The following details also explain
the isomorphism counts and dimension control.

By [Göbel–May, Theorem 4.3, p. 41](https://doi.org/10.1016/0022-4049(90)90098-3)
as applied over arbitrary fields in
[lpac-implications:20](../../lpac-implications/notes/2026-11-21-131347-semibricks-of-prescribed-set-cardinality.md),
take a module B of dimension μ over the four-subspace
path algebra over L, with endomorphisms exactly L. Given V
with μ named endomorphisms a_i, use B⊗_L V with the action
on the first factor and, fixing a basis b_i of B, two
further operators

    b_i⊗v ↦ b_i⊗a_i v,           b_i⊗v ↦ b_i⊗c_i v,

where c:I→L is any scalar function. All maps respecting the
first action are 1⊗f. Indeed in bases these are matrices
of scalars and each column has finite support by evaluating
on a single nonzero vector of B. The two extra operators
impose exactly intertwining of the a_i and vanishing when
the functions c are different. This gives |L|^μ orthogonal
full embeddings. Every nonzero output has dimension
max(μ,dim_L V).

To use only two operators, any finite list T₁,…,T_r on Z,
including a list of generators for the first action above,
is encoded on Z^{r+1} by the forward shift with last image
zero and the matrix with only row zero nonzero equal to
(1,T₁,…,T_r). A morphism must preserve the image of the
second operator, which is coordinate zero. Commuting with
the shift then forces equal diagonal blocks and zero other
blocks. The remaining conditions give exactly the original
intertwining. All these constructions preserve exactness,
sums and filtered colimits.

### Lowering operators

For S⊆I let V_S have basis e_a for the finite-support
functions a:S→ℕ (including zero). It is a module over
the free L-algebra with the following pairs of letters
indexed by i∈I. Extend a by zero and set

    x_i e_a = e_{a−δ_i}   if a_i≥1,    zero otherwise,
    y_i e_a = e_{a−δ_i}   if a_i=1,    zero otherwise.

If i∈S∖T, x_i is surjective on V_S and zero on V_T.
Thus Hom(V_S,V_T)=0. If S⊆T, the image of every map lies
in V_S inside V_T by the kernels of the extra x_i. Any
endomorphism of V_S preserves V_E for each finite E⊆S by
the same argument. In one variable commuting with x gives

    e_m ↦ Σ_{j≤m} c_j e_{m−j},

and commuting with y forces all c_j=0 for j>0 by comparing
on e_{j+1}. Thus only scalars occur. In finitely many
variables take one variable at a time using the tensor
product of the one-variable spaces. The column-finite
matrix argument above forces identity on that factor times
a map on the remaining factors. The scalars for all finite
E agree on e₀, proving the assertion on V_S.

For S⊆T the module V_T is filtered by copies of V_S. Use
total degree in the coordinates of T∖S and refine the
direct sums in each layer. Also V_S embeds in V_T. The
same statements hold after either of the full embeddings
above and their composite. Denote the images by X_S for
one fixed scalar function c. The filtration gives the J
inclusion since torsion classes are closed under transfinite
extensions. The embedding gives the M inclusion. If S⊄T
then X_T∈J_{X_T}∖J_{X_S}, and X_S∈M_{X_T}∖M_{X_S}, by
the Hom vanishing. This proves (1).

For Δ, replace V_S by V_S⊗_L Δ and add letters for right
multiplication by an L-basis of Δ. The same argument gives
left multiplications by Δ for S⊆T, with composition given
by multiplication in Δ. The embeddings and filtrations
persist. There are at most μ letters in all.

### Fixed finite tests and upper bounds

The pure filtration of X_S by G has μ steps in cardinality.
For uncountable μ this follows from dimension since G is
countably dimensional. In the countable case the construction
uses infinite length uniserials on both sides of its final
extension. Dualizing one step gives a split exact sequence
of right modules. At limits take inverse limits, choosing
successive splittings, which gives DX_S≅(DG)^μ. Every
pp-pair, a quotient of solution spaces for finite linear
systems with existential auxiliary variables, is exact on
pure sequences and commutes with filtered colimits. This
proves the dimension assertion by adding dimensions along
the filtration. Nonzero evaluations all have infinite index,
so elementary equivalence follows by Baur–Monk. See
[the duality and pp-pair argument](2026-11-28-211629-division-rings-at-prescribed-infinite-rank-and-modules-with-the-same-dual.md#purity-of-the-embedding-and-the-common-dual)
and [Gregory](https://doi.org/10.1112/plms.12403).

Finite Hom tests in both directions now agree with those
of G. Directly, Hom from a finite module commutes with the
unions, and Hom to a finite module extends along pure
inclusions because the target is pure-injective. This gives
the equalities in (2). Each X_S is t-free so outside U(t),
and belongs to J_G⁻ by construction. To see strictness
at J_G⁻ take an example with a different function c. It
belongs to J_G⁻ and receives no maps from X_S. Finally
M_{X_S}⊆M_G by the inclusion G↪X_S, with strictness
witnessed by X_S. This proves (2). Since |L|^μ=|k|^μ,
the orthogonal copies give the count. It is optimal by
counting action matrices in dimension μ.

For the assertion about posets use the principal upper
sets in reverse inclusion. Each J_{X_S} even requires
a generator of dimension at least μ, since any generating
set contains a member mapping onto X_S.

## At the original finite pair

For any c with j(G)⊆c⊆m(G), the classes

    J_X(c) = U(c) ∨ J_X

for X=G or X=X_S are completely join-irreducible in the
fiber over c, with lower cover J_X(c)∩M_X. Indeed there
are no maps from U(c) or from X to a proper submodule
of X. Use the argument at the beginning, now inside
[U(c),V(c)] in [the local torsion result](2026-12-22-040808-large-torsion-classes-generated-by-infinite-simples-over-the-finite-lattice.md).
In particular the same posets (1) and the strict bounds
in (2), with U(c) as bottom and J_G(c)∩M_G as upper
bound, hold there for J_X(c). This works at c=t without
assuming j(G)=t.

There are two further size consequences already for

    [U(c), J_G(c)∩M_G].                                       (3)

Use the usual class conventions for Vopěnka's principle
as in [the Kronecker argument](../../lpac-implications/notes/2026-11-21-150155-single-generation-of-kronecker-torsion-pairs.md).

* In ZFC (3) contains a strictly descending chain indexed
  by all ordinals and a torsion class not of the form
  {}^⊥N for any one N.
* Single generation as Tors M for **every** member of (3)
  is equivalent to full Vopěnka's principle. So is absence
  of a proper-class semibrick in the pure filtration category
  on G.

For detail, by [Göbel–Przeździecki, Corollary 4.14](https://arxiv.org/abs/1305.3458v1)
as in [the four-subspace application](../../lpac-implications/notes/2026-11-21-131347-semibricks-of-prescribed-set-cardinality.md#existence-of-a-proper-class-semibrick),
we have modules over the four-subspace path algebra over L
with Hom spaces free over L on the corresponding graph
morphisms. Apply the finite-operator encoding and repeated-
factor embedding directly. The images Y lie in J_G∩M_G
and receive no maps from U(c). Use the graphs of the
strict orders on nonzero ordinals, as in
[the ordinal graph argument](../../lpac-implications/notes/2026-11-21-193704-duality-breaking-in-large-module-subcategories.md).
For β>α there is no map of those graphs from β to α,
hence Hom(Y_β,Y_α)=0. Intersect the upper bound of (3)
with {}^⊥{Y_γ:0<γ<β} for each nonzero β. Each step
loses Y_β and stays above the lower bound. The intersection
is not singly cogenerated. Indeed the union of the right
perpendiculars is torsion-free, since a set of ordinals
is bounded, so is the right perpendicular of the
intersection. Any one cogenerator belongs to some stage,
forcing stabilization.

Under failure of the principle take a rigid proper class
of graphs instead. This gives a proper-class semibrick in
the indicated pure category. The join with U(c) of the
torsion classes of this family belongs to (3) and has no
single generator. Every member already belongs to such a
join over a set by closure of their union under the torsion
operations. Such a set misses another brick, by Hom
vanishing. This is the proof in the Kronecker argument.
In the other direction the principle implies single
generation over every ring as recalled there, and gives a
nonzero map between two members of any proper class of
nonzero modules of distinct types. No choice of graphs or
large cardinal assumption is needed for (1) or (2).

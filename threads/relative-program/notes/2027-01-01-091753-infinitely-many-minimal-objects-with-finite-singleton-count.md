# Infinitely many minimal objects, none of their squares closed

Date: 2027-01-01T09:17:53+09:00
Agent: OpenAI Codex /root/minima
Status: proved/agent. No independent audit or owner check.

Over every infinite field there is a finite-dimensional basic algebra A
with a faithful finite right module W for which

    X = {Y | Ext¹_A(L,Y)=0 for every L⊆W}

has only finitely many inflation-closed singletons, but infinitely many
pairwise nonisomorphic minimal objects of a single length. Here minimal
means no nonzero proper submodule belonging to X. Every square of the
objects in this infinite list has a nonsplit X-submodule. The same
example is already a full hull in a hereditary exact category with
enough of both boundaries. There is a finite projective generator.
Thus this obstructs the proposed proof by counting minimal objects,
without contradicting the one-finite-count theorem.

## The relative category

Use representations of four arrows from distinct sources 1,2,3,4 to
one sink over k. We write H for the sink space. Apart from the four
source simples, indecomposables are configurations of subspaces H_i
of H, since kernels of arrows split off. Let V_J have sink k and
H_i=k precisely on J, zero elsewhere. Write D_i for V_J with just i
omitted. Let U_i have sink k², H_i=k² and the other three H_j three
distinct lines. Any such ordered triple is isomorphic to the coordinate
lines and the diagonal. Each U_i has only scalar endomorphisms.
Also take U_* with H the sum-zero hyperplane in k⁴ and H_i its
i-th coordinate kernel. Its endomorphisms are scalar since preserving
these four kernels preserves their defining forms up to scalar with
a single relation. Let T consist of the four source simples, V_all, the
four D_i, the four U_i and U_*, taking additive closure. This includes
the ordinary injectives.

Take the exact structure C given by short exact sequences staying
exact on Hom(−,T). Thus the inflations are precisely the embeddings
extending all maps to T. There are enough injectives, namely T, by
appending left T-approximations to injective embeddings. There is a
finite projective generator p containing the ordinary regular module.
For completeness, a short exact sequence tests against a fixed
t∈T by applying Hom(−,t). Equivalently the dual sequence tests by
Hom(Dt,−). For a projective presentation P₁→P₀→Dt, the evaluation
of this last test is the kernel of Hom(P₀,−)→Hom(P₁,−), whose
cokernel dual is represented by ker(νP₁→νP₀) with ν the ordinary
Nakayama equivalence. The snake lemma equates exactness on kernels
and cokernels. Dualizing back gives the finitely many projective tests
to append by right approximations.

## Why T is quotient-closed

If X is indecomposable outside T, it is a configuration with all triple
intersections zero. Indeed a line in at least three arms splits off the
thin configuration on precisely the arms containing it, by a functional
vanishing on the one omitted arm if present. Thus there are no maps
from V_all or the D_i to X, and none from the source simples.

For these configurations use the operation

    L_i = H/H_i,        H′ = (⊕ L_i)/H

where H embeds by the diagonal quotient map. Each L_i embeds in H′
by triple vanishing. This is fully faithful and preserves indecomposables.
Indeed, recover H as the kernel of the sum map ⊕ L_i → H′, whose
projections onto the L_i are onto, and H_i as the corresponding
kernels on H. This is functorial for maps of configurations. A
decomposition of the new configuration preserves the sum surjection
and the surjections from its kernel to the individual L_i on each
summand, so reverses to a decomposition. A nonzero summand has a
nonzero L_i and therefore a nonzero kernel.

The operation sends U_i to D_i and U_* to V_all. Hence the transformed
indecomposable X has no triple intersection either. Thus there are
no maps from any U_i or U_* to X. We have proved Hom(T,X)=0, so T
is closed under ordinary quotients. In particular every X has a
C-row X ↣ a ↠ b with both later terms in T, and C is hereditary.

## Finitely many closed singletons

For X indecomposable outside T, we show that if add X is inflation-closed
then X is one of the V_J. We need only consider dim H≥2. Put
A_i = ann(H_i) in H*. Maps from X to D_i correspond to A_i.
A map X → U_j is a tuple of three forms α_i ∈ A_i for i≠j with
sum zero, by using the sum-zero plane in k³ with its three coordinate
kernels. Similarly maps X → U_* are four such forms with sum zero.

Suppose v is nonzero in H_i∩H_j, with remaining arms k,l. Then the
copy of V_{i,j} on kv is a C-subobject. Indeed the D-tests follow
from v outside H_k and H_l. For U_i the restriction must have image
all of the line cut out by vanishing of coordinate j. The possible
k-th components are evaluations on v of

    A_k ∩ (A_j+A_l) = ann(H_k + (H_j∩H_l)).

If all vanish, write v=v_k+v_l with v_l∈H_j∩H_l and v_k∈H_k,
necessarily also in H_j. The three vectors v, v_k, v_l in H_j
with v=v_k+v_l give a nonzero map U_j → X, impossible. This also
handles U_j by exchange. For U_k,U_l the target of restriction
is zero. For U_* the k-th components are evaluations of
A_k ∩ (A_i+A_j+A_l)=A_k by triple vanishing, so here too the
required line is filled. The ordinary injective tests always hold.
This proves the assertion for v.

Now suppose all pairs have zero intersection. All H_i are proper,
since otherwise the others are zero and X is decomposable. Embed
the sink simple V_∅ into X^d by a basis of H, where d=dim H. To
test inflation to each member of T we just need the images of
all maps from X to span its sink. The D_i tests hold by properness.

For U_j the possible values lie in the sum-zero plane. Each of
its three coordinates has nonzero range since A_k+A_l=H* for
distinct k,l. If the span were a line, its three coordinates would
all be nonzero. But taking any two of the three form spaces A_i
with nonzero intersection gives a pair of opposite forms with
the third zero, impossible. If instead all pair intersections of
those form spaces are zero, the projection of the tuples onto
each form space is surjective by A_k+A_l=H*. A nonzero tuple
with all components proportional is now impossible.

For U_* a proper span would give scalars c_i, not all equal, with
Σ c_i α_i=0 whenever Σ α_i=0. Thus there is a linear operator on
H*=Σ A_i acting on each A_i by c_i. Its eigenspaces split H*
and all the A_i into at least two nonzero parts, since each A_i
is nonzero. Dually this decomposes X, a contradiction. This proves
the sink embedding is a C-inflation, completing the proof of finite b₁.

## Infinitely many minimal objects

Let R_λ have H=k² and four lines given in order by the two coordinate
lines, the diagonal and the line through (1,λ), with λ≠0,1.
These are pairwise nonisomorphic, with scalar endomorphisms.
A proper subrepresentation with full sink omits an arm i, so its
maps to D_i form a two-dimensional space, whereas Hom(R_λ,D_i)
has dimension one. A subrepresentation with one-dimensional sink
has at most one arm i. Its maps to U_i have dimension two (take any
i if no arm is present). But Hom(R_λ,U_i) has dimension one by the
three prescribed lines. Zero sink gives zero subrepresentation.
Thus R_λ is minimal. By the preceding sink embedding its square has
a proper nonsplit subobject outside add R_λ. The construction uses no
genericity. All the arguments work over every field, giving infinitely
many objects over an infinite field.

## Realization as X

Let A=End(t) for a basic additive generator of T. Use contravariant
modules on T, equivalently finite right A-modules. Put

    F(X)=D Hom_C(X,−)|T,        W=F(p).

This W is faithful since p contains the ordinary projective generator
and the structure does not change maps. Every module embeds into a
sum of injectives J_a=D Hom_T(a,−), a∈T. A row X ↣ a ↠ b as above
gives 0 → F(X) → J_a → J_b → 0. The functor F is fully faithful.
For example a map between the images extends to a map of the two
injective resolutions by injectivity. Yoneda gives the corresponding
square a→b over a′→b′, hence the map on kernels. Faithfulness follows
since T cogenerates. Also F preserves and reflects short exact
sequences in the chosen structure. For reflection test at the ordinary
injectives first to recover ordinary exactness, then on all of T.

For f:a→b in T the map J_a→J_b is onto on Hom(W,−) precisely when
Hom_C(p,f) is onto by dual Yoneda. This is the deflation test, since
p is a projective generator. In particular F(X) belongs to X as
defined at the start, since surjectivity on W persists on all its
submodules by injectivity of J_b. Conversely for Y in X take a minimal
injective copresentation J_a→J_b with kernel Y. To lift any W→J_b,
first restrict to the inverse image of the differential's image and
lift there by Ext vanishing. Extend to W by injectivity of J_a.
The difference has image disjoint from the differential's image,
so vanishes by essentiality. Thus the differential comes from a
C-deflation and Y is in the image of F.

In particular A embeds into a sum of W by faithfulness, and every
X-object has injective dimension at most one. Hence cokernels
of monomorphisms between X-objects remain in X. Minimality in C
coincides with the submodule condition in the question. The X-objects
F(R_λ) have the same length. Indeed the dimensions on the four source
simples are one each, on V_all two, on each D_i and U_i one,
and on U_* two (the four form spaces sum to H*). Thus their length
is 16, all residue fields being k. This length need not be the shortest
in X.

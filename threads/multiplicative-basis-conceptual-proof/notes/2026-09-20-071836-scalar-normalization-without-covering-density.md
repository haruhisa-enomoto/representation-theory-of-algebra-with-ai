Date: 2026-09-20T07:18:36+09:00
Agent: Codex (GPT-6)
Status: proved/agent; author-side checks, without an independent audit

# Scalar normalization without classifying modules on the cover

The scalar-normalization proof needs only the lifted evaluation modules
coming from the original finite module category. It need not show that
these are all the indecomposable modules on the universal mesh-walk cover.
Finite representation type of its finite projective subcategories follows
directly from a homogeneous projection. This removes the pullback–pushdown
density argument and its infinite direct sums from both the non-two route
and the common scalar and integral-weight stages.

Height supplies a second reduction: an object-fixing automorphism of
the lifted mesh category scales its actual arrows. After the mesh
weights are removed, it is the identity on the entire category.
There is no separate higher-radical correction to check.

The projection is the one already used for the local ray arguments in
[direct homogeneous transfer](2026-09-19-165652-direct-homogeneous-transfer-and-exceptional-certificates.md),
Section 1. Its proof works for arbitrary group gradings, including the
nonabelian free deck group. The new application separates two assertions:
finite representation type follows from a bimodule retraction, while
full faithfulness of the selected evaluations follows from finite Hom
decompositions. Essential surjectivity of evaluation is unnecessary.

We use right modules and left-to-right composition. Section 1 works over
any field; the scalar application assumes an algebraically closed field k.
The elementary walk cover, its free deck group, and the projective-support
basis construction remain inputs. In the common route the downstairs
graded category is realized by the retained theorem. In the non-two route
it is already the original module category after normalization.

The later [simple-module and extension proof](2026-09-20-074108-graded-realization-from-simple-modules-and-extensions.md)
replaces the retained downstairs realization theorem in the common route
by a direct argument from the two mesh resolutions. The scalar proof
below needs the resulting evaluation equivalence, irrespective of which
realization proof supplies it.

## 1. Homogeneous transfer for any group

Let A be a finite-dimensional k-category of finite representation type,
graded by a group G, written multiplicatively. Thus

```text
A(x,y)=⊕_(g∈G) A(x,y)_g,
A(x,y)_g A(y,z)_h ⊆ A(x,z)_(gh),
1_x ∈ A(x,x)_1.
```

Choose finitely many labels i, objects x_i of A and elements g_i∈G.
Objects and degrees may repeat. Define

```text
H(i,j)=A(x_i,x_j)_(g_i^(-1)g_j).                       (1.1)
```

**Proposition 1.** H has finite representation type. No commutativity
or finiteness of G, and no gradability assertion for A-modules, is needed.

**Proof.** Let B have the same labels, with B(i,j)=A(x_i,x_j).
It is Morita equivalent to the full corner of A on the distinct x_i.
That corner is representation-finite: induction into A is fully faithful
because its restriction to the corner is the original module. The same
is therefore true of B.

Projection onto the component in (1.1) is an H-bimodule retraction
π:B→H. For p∈H(i,u), q∈H(v,j) and b∈B(u,v), the only degree of b
that can contribute to the requested degree of pbq is g_u^(-1)g_v,
since

```text
(g_i^(-1)g_u)(g_u^(-1)g_v)(g_v^(-1)g_j)=g_i^(-1)g_j.
```

Cancellation in the group proves uniqueness of that degree, without
commuting any factors. Hence π(pbq)=pπ(b)q and π|_H=id.

For any finite right H-module M, tensor the split bimodule maps
H→B→H with M. They exhibit M as a direct summand of
Res_H(M⊗_H B). Decompose the latter induced B-module into the finite
list of indecomposable B-module types. By Krull–Schmidt, an
indecomposable M must occur among the indecomposable summands of
the restrictions of that fixed list. There are only finitely many
such summands. ∎

The map π need not be an algebra homomorphism. Its bimodule property
is exactly what the tensor splitting uses.

## 2. Finite parts of the projective cover

Let C be a finite graded scalar mesh category, identified by projective
evaluation with the indecomposable modules of a basic representation-finite
algebra A. In the common proof, A denotes the graded companion A₀ at
this point. Let C̃ be the lifted mesh category
on the universal mesh-walk cover, G its deck group, and L the opposite
full subcategory on the lifted projectives.

The literal-path construction already gives the covering identities for
Hom spaces: after fixing one lift of a source, its Hom spaces to all
lifts of a target sum to the downstairs Hom space. Contextual mesh
relations lift with the same endpoints. This is a statement about paths
and linear relations, before considering any modules on L.

Choose a lift x̃ of each projective label x. The projective covering
identity gives a group grading of A:

```text
A(x,y)_g = L(x̃,g ỹ).                                  (2.1)
```

For composition, lift a morphism of degree h at y to the morphism
starting at g ỹ by applying g. Its endpoint is gh z̃, so the
product degree is gh, with exactly the order in Proposition 1.

A finite full subcategory of L on objects g_i x̃_i consequently has
Hom spaces

```text
L(g_i x̃_i,g_j x̃_j)=A(x_i,x_j)_(g_i^(-1)g_j).
```

**Corollary 2.** Every finite full subcategory of L is
representation-finite.

**Proof.** Apply Proposition 1. ∎

The categorical height makes L directed and gives L(x,x)=k.
It is thin as well. Otherwise a full subcategory on two objects
would have a morphism space of dimension at least two in one direction,
and no morphisms in the reverse direction. A quotient is the Kronecker
category. Its dimension-(1,1) representations with arrow maps 1 and λ
are pairwise nonisomorphic indecomposables, contradicting Corollary 2.

Thus local finite type and thinness require no classification of
L-modules. Local boundedness and finite support of the evaluations below
follow from the finite Hom decompositions, or from the uniform bound
on lengths of nonzero paths.

## 3. The selected evaluation modules suffice

For a lifted object X̃ of C̃, define

```text
V_X̃(x̃)=C̃(P_x̃,X̃).
```

Precomposition with projective morphisms defines its right L-action.
Combining its finitely many values over each projective label gives
the original A-module X, by the covering identity and projective
evaluation downstairs. Only this finite sum is needed.

**Proposition 3.** Evaluation C̃→mod L is fully faithful and its
objects V_X̃ are finite indecomposable modules. Its image contains
the representable projectives of L.

**Proof.** Faithfulness follows by combining the projective values:
a morphism evaluating to zero induces the zero A-map downstairs.
Projective evaluation downstairs is faithful, and the covering Hom
decomposition is a direct sum, so the original lifted morphism is zero.

For fullness, let u:V_X̃→V_Ỹ be an L-map. Combining its blocks gives
an A-map X→Y. Full faithfulness of evaluation downstairs and the
covering identity decompose it uniquely as a finite sum

```text
Σ_(g∈G) f_g,           f_g∈C̃(X̃,gỸ).                 (3.1)
```

On evaluation, the g-component sends the block at a lifted projective
P̃ to the block at g^(-1)P̃ of V_Ỹ. The map u preserves each
P̃-block. Freeness of the deck action makes these target blocks
distinct for distinct g. All evaluations of f_g with g≠1 therefore
vanish; faithfulness makes f_g=0. The remaining f_1 evaluates to u.

Height increases by one on every ordinary arrow. Thus a Hom space
C̃(X̃,Ỹ) is concentrated in degree h(Ỹ)−h(X̃), and
End_C̃(X̃)=k. Full faithfulness makes each V_X̃ a brick and hence
indecomposable. At a lifted projective the evaluation module is
the corresponding representable, by the definition of L. ∎

The category L is connected. Each selected indecomposable is supported
on one connected component. A nonzero morphism in C̃ gives a nonzero
map between its evaluations, so their components agree. The ordinary
arrow quiver of C̃ is connected, and the selected family contains
the projectives of every component. Hence there is only one component.

## 4. Scalar automorphisms use only the selected family

The projective-support construction now applies: Corollary 2 and
thinness give a multiplicative basis of L. Its scalar-weight group
D(L) is a product of copies of k*, and is therefore abelian and
divisible. These are precisely Sections 1–2 of
[the projective-support proof](2026-09-19-221013-scalar-normalization-by-projective-supports-and-free-generators.md).

For each finite set S of objects of L, the indecomposable L-modules
supported in S form a finite set of isomorphism classes. Restriction
to the finite full subcategory L|S preserves endomorphisms and
isomorphisms of these modules: values outside S are zero. Corollary 2
therefore supplies the needed finiteness. No assertion that every
L|S-module extends to L is being used.

Scalar automorphisms preserve supports. The action of D(L) on the
finite set just described has finite, abelian and divisible image,
so its image is trivial. In particular each scalar automorphism α
fixes the isomorphism class of every selected V_X̃.

Choose isomorphisms of their transports with the selected modules,
where transport along α twists the action by α^(-1). At projectives
use the canonical identification obtained by applying α to morphisms.
Full faithfulness from Proposition 3 gives an object-fixing automorphism
Φ of C̃, restricting
to α on its opposite projective category. This is the only place
where the scalar proof used the identification of C̃ with a module
category. A fully faithful, invariant selected family is sufficient.

There is also a shorter final step. For the endpoints of an ordinary
arrow a the height difference is one, so their entire Hom space is
the one-dimensional span of a. Consequently Φ(a)=w(a)a exactly.
Preservation of each quadratic relation line gives

```text
w(σa)w(a)=ν_X.
```

Assign ν_X to the added mesh edge t_X. Simple connectedness of the
walk cover gives values q_X with w(a)=q_target(a)/q_source(a).
Conjugation by these values fixes every arrow, hence every morphism,
since arrows generate C̃. Restricting to the opposite projective
category proves that every scalar weight on L is a ratio of object
values. Explicitly, for r:x→y of L its scalar is
q_(P_x)/q_(P_y), so the required values are a_x=q_(P_x)^(-1).

This avoids passage to J/J² and the last radical layer of each
projective Hom. No higher-degree term can occur between the fixed
endpoints of an arrow in the height-graded cover.

Equations along the free deck generators then make the constructed
multiplicative basis invariant. The basis descends as before.
The [integral and mesh-weight proof](2026-09-19-222513-integral-weights-and-mesh-gradings-from-object-values.md)
uses only this scalar conclusion, the free presentation obtained by
projective-support extension, and the selected projective evaluations.
It requires no further module-density assertion.

## 5. What the replacement removes

The current scalar proof can omit the assertion
`C̃≃ind(mod L)`. In particular it can omit the argument that pulls
back the pushdown of an arbitrary L-module, identifies it with an
infinite sum of translates, decomposes the downstairs module, and
extracts an indecomposable summand by locality. It can also omit
the resulting uniform bound on all indecomposables of L.

The earlier density theorem remains valid; this proof simply does not
need it. The elementary projection now handles finite representation
type both on the universal projective cover and in the finite labelled
categories used for local ray arguments. Height gives the shorter
automorphism argument of Section 4; the remaining scalar descent and
integral steps retain their established proofs.

This is a reduction of the covering machinery used in both branches,
not a removal of the universal walk cover. Its construction, the free
deck group, and the scalar object-value argument remain. The Dynkin
calculations are unchanged, and graded realization still enters the
common route downstairs. No new case analysis or computer calculation
is added.

The author-side checks include the multiplication order for nonabelian
group degrees, the bimodule rather than algebra retraction, finite-type
transfer with repeated labels, block separation in (3.1), connectedness,
invariance of the selected family under scalar automorphisms, and
concentration of each Hom space in its endpoint height difference.
The replacement has not had an independent audit.

## Canonical implications

Claim 64 now applies to arbitrary group gradings. Section 3 of the
common research assembly uses this transfer and only the fully faithful
selected evaluations; the non-two scalar route has the same replacement.
The integral-weight consequences remain in force. Evidence status is
proved/agent, and the live manuscript is unchanged.

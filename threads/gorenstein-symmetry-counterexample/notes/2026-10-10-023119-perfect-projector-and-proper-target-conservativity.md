# A perfect projector and the boundary of arrow compression

Date: 2026-10-10T02:31:19+09:00
Agent: /root/adjoint_construction; assembled by /root
Status: proved/agent; new construction, not independently audited or
owner-checked. No computation, canonical edit, or GSC refutation.

The source is the formal70-dimensional coefficient H with exceptional
objects a=N_F and b=F, one degree2 arrow a→b and s=67 degree2 arrows
b→a, all radical products zero. The previous construction is recorded in
`2026-10-10-020151-compact-mutation-and-the-nonproper-serre-module-enlargement.md`.
Its input coefficient comes from /root/cotilting_construction. This note
constructs an actual projector with an enveloping-perfect kernel and
compact right adjoint, then determines what happens to the proposed
arrow-compression and mutation-channel constructions.

## 1. Notation and the partial Serre pairing

All modules are right dg modules. Write

    P_a=e_aH=Hom_H(-,a),       P_b=e_bH=Hom_H(-,b),
    I_a=D(H e_a)=P_b[2].                                  (1)

The last identity is the actual dual representable identity supplied by
the arrow pairing. We use H^i(X[t])=H^(i+t)(X). Let

    r_a(X)=RHom_H(P_a,X)=X e_a.

Besides the usual adjunction P_a⊗− ⊣ r_a, identity(1) supplies

    r_a ⊣ I_a⊗−.                                         (2)

It holds with the standard evaluation and coevaluation maps, since
RHom_H(X,I_a)=D(Xe_a). Both adjoints in(2) take finite-dimensional
complexes to perfect H-modules.

## 2. An explicit enveloping-perfect compact return

Define

    F(X)=P_a⊗r_a(X),       G(X)=I_a⊗r_a(X).                 (3)

Then F⊣G. Tensor kernels, with the first factor carrying the left
H-action, are

    Q=H e_a⊗_k e_aH,
    Q^R=H e_a⊗_k I_a = H e_a⊗_k P_b[2].                   (4)

Both are perfect over the enveloping dg algebra: they are external
products of shifted representable projectives. In particular this
construction has stronger kernel finiteness than the previous
right-mutation kernel, which involved the nonsmooth diagonal.

The identities r_a(P_a)=k and r_a(I_a)=k give natural isomorphisms

    F²=F,       G²=G,       FG=F,       GF=G.              (5)

Under these identifications the actual counit ε:FG→Id is

    P_a⊗r_a(X) → X,

the representable evaluation. The actual unit η:Id→GF is

    X → I_a⊗r_a(X),

the dual representable coevaluation. Applying r_a to either map is
the identity of r_a(X), using the dual basis pairing at a. Thus

    F ε is invertible,       G η is invertible.            (6)

This is a finite compact adjunction with both intrinsic tests after
one step, not an object assignment without its maps.

There is an explicit nonzero killed perfect object. Let
α:P_a→P_b[2]=I_a be the degree-zero form of the unique forward arrow,
and put

    C=cone(α).                                            (7)

The map r_a(α):k→k is an isomorphism, so F(C)=G(C)=0.
The object C is nonzero: P_a and P_b[2] are not isomorphic, as their
vertex cohomology spaces show. Both F and G are nonzero because
F(P_a)=P_a and G(P_a)=I_a. Their finite lifetimes are bounded by one,
and their kernel categories coincide. Therefore this construction
does not give an asymmetric adjunction condition or a GSC refutation.

## 3. A minimum-generator lemma for the local survivor

The surviving coefficient of right mutation at a is

    Λ=k⊕V,       dim V=s,       |V|=3,       V²=0.          (8)

We prove a new obstruction that does not assume a common-coefficient
normalization from a hereditary source.

**Lemma.** Every nonzero enhanced exact functor from Perf(Λ) to a proper
dg category is conservative on objects. In particular every nonzero
compact tensor endofunctor of Perf(Λ) is conservative. No adjoint
assumption is needed for this assertion.

Here proper means that the total cohomology of each Hom complex is
finite-dimensional. The same proof works when V is in any set of
degrees at least2, with V²=0.

First, every perfect Λ-module has a finite minimal graded-free model.
For completeness, start with a finite cell model, cancel differential
entries that are invertible scalars, and obtain a differential with
entries in V. A perfect object may initially be a retract of such a
model. An idempotent in its homotopy category lifts to a strict chain
idempotent: null-homotopic degree-zero maps have matrices with entries
in V, and their ideal has square zero. If e²−e=δ lies in this ideal,
replace e by e+(1−2e)δ. This is a chain idempotent in every
characteristic and represents the same homotopy class. Its graded
image is finite graded-projective, hence graded-free over Λ by
graded Nakayama. Its differential still has entries in V.

For a generator of degree g, such a differential can only land in
generators of degrees at most g−1. Indeed an entry of degree d≥2
lands in degree g+1−d. Consequently every resulting minimal model
is again a finite cell model, filtered by increasing generator degree.

Let P≠0 be such a model, g its smallest generator degree, and t>0
the multiplicity of that degree. Its bottom free cells form a
submodule Λ[−g]^t with zero attaching differential. The quotient
has all generator degrees at least g+1.

Let T be the given functor and B=T(Λ)≠0. Apply RHom(B,−) after T.
If m is the smallest degree with H^m End(B)≠0, the bottom cells
contribute End(B)[−g]^t, whose first cohomology is in degree m+g.
The filtered quotient has no cohomology below m+g+1. The exact
triangle therefore gives an injection

    H^m End(B)^t ↪ H^(m+g) RHom(B,T(P)).                   (9)

Its source is nonzero. Thus T(P)≠0, proving the lemma. If T(Λ)=0,
then T is zero because Λ generates its perfect category.

This excludes a nonzero killed-object return entirely inside the
68-dimensional local survivor, regardless of cohomology width or
right-adjoint compactness. A further construction must retain more
than this local coefficient, or use a different coefficient whose
minimal differential does not have this strict degree decrease.

There is a useful consequence on the original two-object source.
Let W be any enhanced exact endofunctor of Perf(H) with W(a)=0.
Right mutation R_a has image Perf(Λ), and its triangle gives
W≅U R_a, where U is the restriction of W to that image. If W≠0,
then U is conservative by the lemma. The endofunctor R_a U of
Perf(Λ) is either zero or conservative by the same lemma. In the
first case W²=0. In the second case

    ker(W^n)=ker(R_a)=thick(a),       n≥1.                 (10)

Thus a return that kills the vertex a has no finite lifetimes longer
than two. Swapping the vertices gives the same conclusion when
W(b)=0: the opposite mutation survivor has the same local algebra
k⊕k[-3]^s. This concerns actual object mortality and needs no
right-adjoint assumption. It does not cover a general killed
complex whose thick closure contains neither vertex.

## 4. The actual two-mutation return cannot be split into channels

Let R_a,R_b be right mutations at the two exceptional vertices and
put

    T=R_a R_b,       E=R_a(b).

Their right adjoints are the compact left mutations, so
T^R=L_b L_a is compact. The defining triangles give, with their
actual maps,

    T(a)=E[1],       T(b)=0,       T(E)=E[2]^s.             (11)

For the first identity apply R_a to
R_b(a)→a→b[2]. For the last apply T to
E→b→a[2]^s. Thus the apparent return has s=67 channels, each
shifted by2, on the surviving local generator.

Nevertheless T has no nontrivial direct-sum decomposition as a tensor
functor. A natural idempotent on T evaluates at a to an idempotent of

    End⁰(E[1])=k,

so it is either zero or the identity there. At b the value of T is
zero. Splitting this idempotent in the derived category of bimodules,
one summand therefore vanishes at both generators a,b and is zero.
This argument also allows derived natural transformations and
idempotent-complete bimodule categories; it does not assume a strict
matrix idempotent in a chosen model.

Hence no natural idempotent can select one of the67 summands in
T(E)=E[2]^67. The summands appear only after evaluation on E.
The full functor remembers the indivisible image T(a)=E[1].

Moreover T lands in thick(E), and its restriction there is nonzero.
The lemma of section3 makes that restriction conservative. Therefore

    ker(T^n)=ker(T),       n≥1.                            (12)

There is no growing finite-lifetime filtration in this return. Its
actual eventual counit also fails: on K0(H), in the basis a,b, its
matrix is [[s,0],[−1,0]]. If T^(n+1)T^R and T^n were isomorphic,
the (1,1) entry would force s·(T^R)_11=1 after dividing the
nonzero integer s^n. This is impossible for s=67. This numerical
consequence excludes an isomorphism of the actual functors; no
numerical equality is being used to establish a counit.

## 5. Arrow compression and its right-adjoint defect

Choose bases α:a→b and β_1,...,β_s:b→a. Let φ:H→H fix the
idempotents, α and β_1, and send β_2,...,β_s to zero. It is the
split arrow compression through the two-way one-arrow quotient.
The forward compact functor and its right adjoint on derived modules are

    F_φ(X)=X⊗_H^L {}_φH,       G_φ(Y)=Y_φ.                (13)

The kernel in(13) is free as a right module. However its right dual
is not compact. The twisted projective (P_a)_φ decomposes as

    (P_a)_φ = J_a ⊕ S_b[-2]^(s−1).                         (14)

where J_a has basis e_a,β_1 and only the retained β_1 action is
nonzero. The other β_i basis vectors are isolated simple summands.
The augmentation simple S_b is nonperfect, with bar self-Ext
H^(−2n)=k^(s^n). Therefore G_φ(H)=H_φ is nonperfect, and the
right adjoint in(13) does not preserve Perf(H).

There is also a forward obstruction. Every endomorphism of this
graded H that fixes or permutes the primitive idempotents gives a
conservative extension functor on Perf(H). The minimal-model proof
of section3 works with the two projective types: after extension
their images are representables, all with lowest cohomology degree0.
The least generator-degree cells survive in bottom cohomology.
In particular F_φ kills no nonzero perfect object. Killing arrows
does not kill a perfect complex here.

Finally, finite corrections whose adjoints are already compact cannot
repair the particular defect(14) by cone attachments. For example, if
a triangle of forward kernels Q'→{}_φH→P has P with compact right
dual, then the triangle of right duals shows that Q' can have compact
right dual only if H_φ does. The same argument applies to any finite
sequence of these attachments, shifts, and additions of compact-dual
kernels. It does not exclude a correction with its own nonperfect
adjoint contribution arranged to cancel the tail, nor does it
exclude taking a specially constructed retract. Such a repair would
have to provide that cancellation explicitly; it is not supplied by
the split arrow compression or a finite perfect attachment.

## 6. Construction interface left open

The positive new interface is(4): an enveloping-perfect bimodule and
enveloping-perfect right dual on the nonhereditary70-dimensional
source, with actual maps, a nonzero killed compact cone, and both
intrinsic tests after one step. It can be transported to a later
ordinary enlargement if that enlargement retains this partial Serre
pairing and both evaluation maps.

For a nonsymmetric continuation, the two-object coefficient must be
used more substantially. A nonzero return confined to the local
survivor cannot kill any object. The two-mutation return has no
natural single-channel summand, and the split arrow compression is
both conservative and noncompact on the adjoint side. None of these
statements excludes general coupled kernels on the original
two-object coefficient with different projective-image objects.

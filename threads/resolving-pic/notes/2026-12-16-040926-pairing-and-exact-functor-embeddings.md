# A pairing of arbitrary modules and an exact embedding on each side

Date: 2026-12-16T04:09:26+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Use a basic finite-dimensional complex algebra A, a complete hereditary
cotorsion pair (C,V) with basic core T, and B=End_A(T)^op. Use the
[counterpart pair](2026-10-08-195746-good-wakamatsu-equivalences.md)
(Y,Z) on B, with core DT and equivalences

    Z X = D Hom_A(X,T)      (X in C),
    Y N = Hom_A(T,N)        (N in V).

Use E_A for the [hereditary exact structure](2026-12-14-142210-hereditary-exact-structure-and-two-additive-quotients.md)
on mod A testing short exact sequences by Hom_A(C,−) and Hom_A(−,V),
and define E_B analogously. Write F_B for the abelian category of
finitely presented contravariant functors on mod B, with

    P_L = Hom_B(−,L),          J_L = D Hom_B(L,−).

These are projective and injective respectively. The second is
finitely presented by dualizing Hom on a projective presentation of L.
Use the notation P_Z and J_Y also for the respective families.

## Result

There is a bifunctor R(M,I), covariant in M in mod A and contravariant
in I in mod B. On interchanging the two algebras and pairs one gets
D R(M,I) in the opposite order. Its restrictions are

    R(X,I) = Hom_B(I,Z X),      R(N,I) = D Hom_B(Y N,I),
    R(M,Z X) = Hom_A(X,M),      R(M,Y N) = D Hom_A(M,N)         (1)

for X in C and N in V, with natural isomorphisms understood. For the
simple S_j at the projective Y(T_j), dim R(M,S_j) is the multiplicity
of T_j in the [minimal middle object](2026-12-14-135621-two-term-models-and-middle-core-multiplicities.md)
of M. In particular the two simple tests are transposes.

The functor M ↦ R(M,−) gives an exact equivalence

    (mod A,E_A)   ≃   add(P_Z * J_Y)  in F_B,                   (2)

where the star consists of extensions with subobject in P_Z and
quotient in J_Y. The right side is extension closed, with the inherited
exact structure. The inverse is evaluation at DT. In particular the
underlying additive category on the right is abelian. The inherited
exact structure is the one specified in (2).

The B-side equivalence takes I to D R(−,I). The pairing uses ranks of
ordinary compositions and has a formula in terms of three Hom dimensions
below. It is exact in the indicated structures and half-exact in each
variable on ordinary short exact sequences.

## Construction

Recall the natural pairing

    Hom_A(X,N) ≅ D Hom_B(Y N,Z X).                             (3)

It follows by presenting N in V by two objects of add T and applying
Hom_A(X,−), as in the [image tests](2026-12-16-033917-simples-of-the-counterpart-pair.md).
Choose minimal special approximations and use their composite

    f : x=C_M  ↠  M  ↪  V^M=y.

Apply (3) to view f as a map P_(Z x)→J_(Y y) by Yoneda. Define
R_M=R(M,−) as its image. At I the pairing giving this image is

    Hom_B(I,Z x) × Hom_B(Y y,I) → ℂ,
                   (v,w) ↦ ⟨f,vw⟩.                           (4)

The map from the projective onto this image is a projective cover
and the map from the image into the injective is an injective
envelope. Indeed an endomorphism of x preserving f is invertible
by the precover minimality, and dually for y. Use full faithfulness
of Z and Y and the Yoneda identifications.

For the functoriality, a map M→M' lifts to x→x' and extends to y→y'
by approximation. The resulting square gives a map of images.
More explicitly, restriction of R_M to Z gives Hom_A(−,M) on C:
at Z X the map giving the image is Hom_A(X,x)→Hom_A(X,y) by (3).
Dually the restriction to Y gives D Hom_A(M,−) on V. A map out of
R_M is determined by its restriction to Z, by its projective cover.
On this restriction the map of images is the given map on Hom.
This proves independence of choices and functoriality, and gives
the second line of (1). It also proves full faithfulness. Indeed
a transformation on the restricted Hom functors is determined by
its value at A, since maps A→X detect maps out of X. That value
is A-linear by naturality. Under Z A=DT this is the stated evaluation.

If M=X in C, then x=X and y is its minimal core envelope. In (4)
the corresponding map Z X→Z y is monic and Z y is injective.
Here J_(Y y)=P_(Z y) by projective Nakayama duality. This gives
the first equality in (1). The dual argument for N in V gives the
second. Evaluating the first construction at S_j for a general M,
the image in (4) is the entire Hom_B(S_j,Z x) on the first side
of the pairing, in the sense that its left radical is zero.
In fact f factors through the minimal middle object T_M and
Z x→Z(T_M) and Y(T_M)→Y y are the injective envelope and projective
cover. Thus (4) on S_j pairs the j-th socle and top by the ordinary
perfect pairing for this middle term.

## Symmetry and the dimension formula

For I take the analogous composite in B-modules

    k : Y b  ↠  I  ↪  Z a,             a in C, b in V.

In (4) write v as the restriction of Z u for u:a→x. Likewise w is
the composite of Y z with the map Y b→I for some z:y→b. These
representations are available by the approximation properties.
The resulting bilinear form is

    ⟨f,(Z u) k (Y z)⟩ = ⟨z f u,k⟩.                             (5)

The two variables on the right can be taken as arbitrary maps a→M
and M→b, again by the approximation properties. By (3) and the
counterpart equivalences this is exactly the opposite construction
at I, with the two variable spaces interchanged. The forms have the
same image up to duality. These identifications are natural since
(5) is compatible with maps lifted on either pair of approximations.
Concretely, identify R(M,I) with the image of

    Hom_A(a,M) → D Hom_A(M,b),     g ↦ (h ↦ ⟨h g,k⟩).            (6)

Write the minimal middle factorization of k through the counterpart
core as

    Y b ↪ Y(νP)=Z P ↠ Z a,

where P is A-projective and νP=D Hom_A(P,A). The two maps come from
b↪νP in V and P↠a in C. The kernel of the second B-map is contained
in the image of the first one by the middle diagram. Map (6) factors as

    Hom_A(a,M) ↪ Hom_A(P,M) ≅ D Hom_A(M,νP) ↠ D Hom_A(M,b).

The kernel of the last arrow is contained in the image of the first.
For M in C, a map P→M in the kernel corresponds to a map Z P→Z M
killing Y b by (3). Thus it factors through Z a as required. In
general this kernel is the image of D Hom_A(M,νP/b). The latter
functor takes epimorphisms to epimorphisms, so the containment follows
by using a projective epimorphism onto M. Consequently, with h denoting
dimension of Hom,

    dim R(M,I) = h_A(a,M) + h_A(M,b) − h_A(P,M).                (7)

There is a transposed formula using x,y and the B-projective Y(T_M).

For half-exactness, (6) is the middle homology of the functor complex

    D Hom_A(−,νP/b) → Hom_A(P,−) → Hom_A(ker(P→a),−).

The left functor preserves epimorphisms, the middle is exact and
the right preserves monomorphisms. A middle cycle mapping to a
boundary at the quotient can therefore be corrected by a lifted
boundary and then comes from a cycle at the subobject. This proves
exactness at the middle on every short exact sequence. Formula (6)
and the two surjectivity tests defining E_A give exactness on E_A.
Conversely, exactness after applying R is detected on Z and Y as
the two tests in (1), including ordinary exactness at Z A.

## Essential image and extension closure

The [middle exact sequence](2026-12-14-142210-hereditary-exact-structure-and-two-additive-quotients.md)
x → M ⊕ T_M → y belongs to E_A. This proves that R_M lies in the
right side of (2).

For the converse and extension closure, consider functors F with the
following properties, writing M=F(DT).

* On Z and Y the canonical comparison maps are isomorphisms

      F(Z X) → Hom_A(X,M),         D Hom_A(M,N) → F(Y N).

  The first uses evaluation on maps Z A→Z X. For the second, maps
  Y N→Y(DA)=DT give a map Hom_A(N,DA) ⊗ M → F(Y N),
  balanced over the endomorphisms at DT. Under
  Hom_A(N,DA)=D N this gives the second displayed map.
* For the approximations of every I above, F(Z a)→F(I) is onto
  and F(I)→F(Y b) is injective.

Both properties hold for R_M. For the second property use its
projective cover and injective envelope, together with the
approximation properties. For the first, the canonical maps follow
from (1), since the comparisons are the usual evaluations on the
two Hom functors. All properties persist under extensions in F_B:
for the comparisons apply the short exact sequence of functors to
the indicated objects. The first Hom functor is left exact in M
and the dual Hom functor is right exact, so isomorphisms at the
ends force isomorphisms in the middle and exactness of both tests.

These properties recover F. The composite F(Z a)→F(Y b) is (6)
under the comparisons. To see this, use that maps Y b→Z a factor
through DT up to sums, by a core inflation in Y and orthogonality
to Z. On a factorization through DT the two evaluation comparisons
give (6) by naturality of (3). Thus F(I) identifies with R(M,I).
This is natural in I: lift a map between the I's to maps on their
Y-precovers and extend it to their Z-preenvelopes. All functor
values on the images are determined by these composites. In
particular the image of R is extension closed. It is summand
closed by full faithfulness and splitting of idempotents in mod A.
It contains P_Z and J_Y by (1), proving equality in (2).

## Canonical implications

The two middle-multiplicity tests are the simple evaluations of a
single pairing on all modules. The hereditary exact structure has an
intrinsic realization by extensions of the specified projective and
injective functors over the other algebra. The equality of the two
finite counts remains open.

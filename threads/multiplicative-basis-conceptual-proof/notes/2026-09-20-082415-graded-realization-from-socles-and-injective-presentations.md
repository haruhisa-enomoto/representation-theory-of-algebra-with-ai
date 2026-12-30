Date: 2026-09-20T08:24:15+09:00
Agent: Codex (GPT-6)
Status: proved/agent; author-side proof checks, without an independent audit

# Graded realization from socles and injective presentations

Projective evaluation of the graded module category is an equivalence
once its original injective labels are recognized as injective modules.
Their socles and dimensions provide that recognition. Every module then
has an injective presentation whose lifted kernel is projective over the
auxiliary algebra.

This shortens the common reconstruction proof in every characteristic.
It retains the full-faithfulness argument from
[the simple-module and extension proof](2026-09-20-074108-graded-realization-from-simple-modules-and-extensions.md),
but removes its extension-closure argument, pushout, double dual, and
vanishing conditions on submodules of Ext². Only the right global-dimension
bound is used. The graded-mesh theorem and its strictness remain inputs.
The independent non-two route already bypasses reconstruction and is
unchanged.

We use right modules and left-to-right categorical composition. Let A be
a basic finite-dimensional representation-finite algebra over an
algebraically closed field k. Write

```text
C=gr_rad ind(mod A),        P_i=e_iA,
S_i=P_i/rad P_i,            I_i=D(Ae_i),
```

where D=Hom_k(-,k). Object labels P_i,S_i,I_i refer to the original
A-modules even when used as objects of C.

## 1. Projective evaluation is fully faithful

Let G be the sum of the objects of C in its additive closure, and put

```text
Γ=End_(add C)(G)^op,        R_X=C(G,X),
e=Σ_i e_(P_i),             B=eΓe.
```

Thus add C is identified with proj Γ by X↦R_X, and

```text
B(i,j)=C(P_j,P_i),         H(M)=Me,
(R_X e)e_i=C(P_i,X).                                  (1.1)
```

Here B is the projective companion A₀. No assertion that it has finite
representation type is assumed.

Let L_X be the simple top of R_X. For X nonprojective, the strict right
mesh gives

```text
0 → R_(τX) → ⊕_(Y→X) R_Y → R_X → L_X → 0.            (1.2)
```

The boundary resolutions at the P_i have length at most one. Hence
gl.dim Γ≤2. The opposite mesh makes the dual of (1.2) exact at its
first two terms, so

```text
Hom_Γ(L_X,Γ)=Ext¹_Γ(L_X,Γ)=0       when X is nonprojective. (1.3)
```

These are precisely the simple modules killed by e. Composition series
therefore give Hom_Γ(T,Γ)=Ext¹_Γ(T,Γ)=0 whenever Te=0.

For any Γ-module M the multiplication map

```text
(Me)⊗_B eΓ → M
```

has kernel and cokernel killed by e. For a projective Γ-module P, apply
Hom_Γ(-,P) to the two short exact sequences through its image. The
preceding vanishings and tensor–Hom adjunction give

```text
Hom_Γ(M,P) ≅ Hom_Γ((Me)⊗_B eΓ,P) ≅ Hom_B(Me,Pe).       (1.4)
```

In particular H is fully faithful on proj Γ, and projective evaluation
C→mod B is fully faithful. This part of the earlier proof is unchanged;
neither an Ext² identification nor a global-dimension calculation on the
opposite side is needed for the remainder.

## 2. Recognizing the injectives by their socles

First the simple labels evaluate to the simple B-modules. Indeed,
taking associated grading preserves each total Hom dimension, and hence

```text
dim_k C(P_j,S_i)=dim_k Hom_A(P_j,S_i)=δ_ij.
```

Since B is basic, H(R_(S_i)) is the simple B-module S_i⁰ at i.

Set N_i=H(R_(I_i)). Full faithfulness and the original simple–injective
pairing give

```text
dim_k Hom_B(S_j⁰,N_i)
 = dim_k C(S_j,I_i)
 = dim_k Hom_A(S_j,I_i)
 = δ_ij.                                              (2.1)
```

Thus the socle of N_i, the sum of its simple submodules, is S_i⁰.
Moreover, the original and companion corner dimensions agree. At every
vertex j,

```text
dim_k N_i e_j
 = dim_k Hom_A(P_j,I_i)
 = dim_k e_j A e_i
 = dim_k C(P_i,P_j)
 = dim_k e_j B e_i.                                   (2.2)
```

The last quantity is the jth dimension of the injective B-module
J_i=D(Be_i).

**Socle recognition.** A finite module with socle S_i⁰ and the same
dimension as J_i is isomorphic to J_i.

Indeed, extend an isomorphism from its socle to soc J_i along the
inclusion into the module, using injectivity of J_i. The resulting map
to J_i is injective: a nonzero kernel would contain a simple submodule
and therefore meet the socle. Equality of dimensions makes it an
isomorphism. Applying this to (2.1)–(2.2) gives

```text
H(R_(I_i)) ≅ D(Be_i).                                 (2.3)
```

The socle calculation is essential. Equal dimension vectors alone do
not identify arbitrary modules. Here the simple socle supplies an
embedding into the specified injective before dimensions are compared.

## 3. Every module is a lifted kernel

Let N be any finite B-module. Choose an injective presentation

```text
0 → N → J⁰ → J¹.
```

It exists by embedding N into its injective envelope and embedding the
cokernel into another injective. By (2.3), write J⁰=H(Q⁰) and
J¹=H(Q¹) for projective Γ-modules Q⁰,Q¹. Full faithfulness lifts the
displayed map to f:Q⁰→Q¹.

Put K=ker f and T=coker f. The exact sequence

```text
0 → K → Q⁰ → Q¹ → T → 0
```

makes K a second syzygy, hence projective because gl.dim Γ≤2.
The functor H=(-)e is exact, so Ke≅N. Therefore

```text
proj Γ ≃ mod B,       equivalently add C ≃ mod A₀.     (3.1)
```

In particular A₀ is representation-finite. Its indecomposable modules
are indexed by those of A, with unchanged labelled dimension vectors.
Original projective, simple and injective labels evaluate to the
corresponding kinds of modules over A₀.

The injective-presentation argument is the elementary completeness
criterion already used for positive deformations in
[the earlier density proof](2026-09-19-171534-direct-grading-descent-and-deformation-density.md),
Section 3. The additional step here is (2.1)–(2.3): it identifies the
injectives of the initial companion without assuming realization or a
comparison of projective and injective gradings.

## 4. Dependencies and checks

The retained graded-mesh input is Iyama, *τ-Categories I*, Theorems 5.2
and 9.2 with 9.2.1, in the scope recorded in the
graded reconstruction source.
Right strictness supplies (1.2) and its boundary resolutions; the opposite
mesh supplies (1.3). The provenance of the full-faithfulness argument is
recorded in Section 3 of
[the preceding reconstruction proof](2026-09-20-074108-graded-realization-from-simple-modules-and-extensions.md).

The replacement uses no extension-closure theorem, no pushout or
double-dual comparison, and no assertion about the grade of submodules
of Ext². The available simple and injective labels make the replacement
possible. The earlier general extension lemma remains valid.
The full graded-mesh theorem, the scalar cover and the later mesh and
characteristic-two arguments remain.

Author-side checks covered the order of the projective Hom spaces in
(1.1) and (2.2), the absence of a realization assumption in the
full-faithfulness argument, the identification of all simple B-modules,
the essential-socle embedding before the dimension comparison, exactness
of (-)e, and projectivity of the lifted kernel. No computation, independent
audit or owner verification is claimed.

## Canonical implications

Section 2.1 of the common research assembly can replace extension closure
by socle recognition and an injective presentation. Claim 47 has this
shorter proof of its projective-companion assertion, including explicit
preservation of the simple, projective and injective labels. Its later
finite-interval assertion is unchanged. The non-two route remains
independent of reconstruction.

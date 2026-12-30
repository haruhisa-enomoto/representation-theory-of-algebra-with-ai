# Recovering the concrete subspace realization from abstract existence

Date: 2026-09-10T09:56:30+09:00
Agent: Codex (GPT-6)

## Result and limits

Status: `proved/agent`. The reconstruction and grading arguments below have
not been independently reviewed or formalized.

The concrete realization of the directed primitive factor as a category of
subspaces follows from Iyama IV, Theorem 3.4(5) => (3), followed by an
elementary faithful-quotient construction and Morita theory. This replaces
the separate use of Iyama's minimal realization, the Section 3.2 diagrams,
and the explicit Nakayama-bijection calculation in Sections 3--4 of the
[earlier repair](2026-08-23-115324-iyama-incidence-hammock-free-repair.md).
It supplies a proof of the concrete bridge; it does not attribute that
bridge to the bare statement of the existence theorem. The
[earlier citation-gap diagnosis](2026-08-23-111710-hammock-free-literature-gap.md)
remains valid as a diagnosis of that unsupported attribution.

Once the concrete functor is full, purity of the grading follows by lifting
degree projections to idempotents. The existence theorem and the
homogeneous mesh model remain inputs. We do not remove tau-category theory,
standardness, or the zero-end boundary estimate, nor claim a new independent
proof of Iyama's theorem.

## 1. A faithful algebra for modules with projective socle

Use right modules in this note. Let R be an Artin algebra over a commutative
Artin ring K. Write mod_sp R for its category of finite modules with
projective socle. Let S range over the isomorphism classes of projective
simple right R-modules, and put

```text
I_0 = direct_sum_S I_R(S),
a = ann_R(I_0),                 R' = R/a.
```

**Lemma.** Inflation identifies mod_sp R' with mod_sp R, and the regular
right R'-module belongs to this category. In particular, the category
contains every projective R'-module.

Every finite-length module has essential socle. Hence a module in mod_sp R
embeds in a finite sum of copies of I_0, via its injective envelope. It is
therefore annihilated by a. Each old projective simple S is annihilated by a
and stays projective over R': exactness of Hom_R(S,-) restricts to the full
subcategory of modules annihilated by a.

The R'-module I_0 is faithful. Choose finitely many generators v_1,...,v_n
of I_0 over K. The right R'-linear map

```text
R' -> I_0^n,                    r |-> (v_1 r,...,v_n r)
```

is injective. Indeed, an element in its kernel annihilates all of I_0,
since the K-action is central. The choice of K-generators matters here;
arbitrary generators as a right R'-module would not give this argument.
Consequently every simple submodule of R' is one of the old projective
simples, so R' has projective socle.

Conversely, any projective simple R'-module is a direct summand of R': a
surjection R' -> S splits. Its embedding into I_0^n shows that it is one of
the old projective simples. The two sets of projective simples therefore
coincide. For modules annihilated by a, the R- and R'-submodule lattices
coincide, so their socles coincide. These facts prove the asserted equality
of full subcategories. The case I_0=0 gives the zero category and may be
discarded when the category under study is nonzero.

The quotient is necessary in general. For the algebra of the quiver
1 -> 2 -> 3 with its length-two path zero, use right projectives e_i R
(paths start at i). Only S_3 is simple projective, and I_R(S_3)=P_2. The
quotient R' deletes vertex 1 and is the path algebra of 2 -> 3. Both
categories mod_sp consist of direct sums of S_3 and P_2. The original P_1
has socle S_2 and is absent. Thus one cannot identify all projectives of an
arbitrary algebra in the existence theorem with the categorical boundary
before making the reduction.

## 2. Recovering projectives from the tau-category

Suppose C is a finite strict tau-category and Phi:C -> mod_sp R is an
additive equivalence. Apply Section 1 and regard its target as
Fcal=mod_sp R'. This category is closed under submodules and extensions and
contains all projective R'-modules.

**Lemma.** The indecomposable tau-projectives of C correspond exactly to
the indecomposable projective R'-modules.

For an indecomposable projective X over R', the inclusion rad X -> X is
minimal right almost split in Fcal, with zero kernel. It gives the right
tau-sequence with zero tau term. This includes rad X=0.

For an indecomposable nonprojective X in Fcal, take a minimal right almost
split map f:V -> X in Fcal, supplied by the tau-category structure. The
projective cover Q -> X lies in Fcal and is not a retraction, so factors
through f. Thus f is an epimorphism of modules. Its kernel belongs to
Fcal by submodule closure and is nonzero, since f is not an isomorphism.
The kernel inclusion is a minimal weak kernel in Fcal: it represents the
kernel of Hom_Fcal(-,f), and monicity makes it right minimal. It therefore
identifies with the first map of the right tau-sequence. The tau term is
nonzero.

Additive equivalences preserve radicals, minimal right almost split maps,
and the defining Hom exactness of tau-sequences. This proves the lemma.
The assertion concerns tau-projectives, not projectivity relative to every
categorical epimorphism of a torsionfree subcategory.

Let U be the sum of one representative of each indecomposable
tau-projective of C. Then Phi(U) is a projective generator for mod R'.
Morita equivalence, restricted to Fcal, identifies the functor

```text
H = C(U,-)
```

with Phi followed by Hom_R'(Phi(U),-). Consequently H is fully faithful,
and its essential image consists exactly of modules with projective socle
over End_C(U).

For precision, use multiplication ab=a composed with b in End_C(U).
Then H takes values in right End_C(U)-modules by h.a=h composed with a.
Equivalently one may use contravariant representations of the boundary
category; this avoids an opposite-algebra convention entirely. Morita
equivalence preserves simple modules, projectivity, and socles.

If C is k-linear and Hom-finite, the argument does not require the original
Artin-algebra realization to have been stated as k-linear. The equivalence
identifies End_C(U) with End_R'(Phi(U)) as rings, transporting its central
k-action. The module action then satisfies h.(lambda id_U)=lambda h.
Thus the resulting functor is precisely the original k-linear restricted
Yoneda functor and takes values in finite-dimensional k-modules.

## 3. Application to the primitive factor

Let A be basic, representation-finite, and representation-directed over an
algebraically closed field k. For a simple E and its primitive idempotent e,
put

```text
B = A/AeA,                 D = (mod A)/[mod B],
P = P(E),                  F = D(P,-),
d_X = dim_k F(X) = [X:E].
```

The established inputs from the
[primitive-factor repair](2026-08-23-115324-iyama-incidence-hammock-free-repair.md),
Section 1, and the
[zero-end proof](2026-08-23-135659-hammock-free-zero-end-boundary.md) are:

- D is a finite strict tau-category, with unique source P and unique sink
  I(E), and F is faithful and nonzero on every nonzero object;
- d is additive, with d^-={I(E)}=ind_0^- D in Iyama's notation;
- dim F(R)=1 for every indecomposable tau-projective R.

Choose an additive generator of D, so D is equivalent to the category of
finite projectives over an Artin endomorphism algebra, with the appropriate
module side. Iyama IV, Theorem 3.4(5) => (3), now gives an additive
equivalence D ~= mod_sp R. The exact source is Osamu Iyama,
*The relationship between homological properties and representation
theoretic realization of artin algebras*, arXiv math/0307392v1,
local TeX,
lines 707--736, especially conditions (3) and (5). These are the hypotheses
and conclusion used; condition (4)'s Nakayama description is not a separate
input to the reconstruction.

By Section 2, U, the sum of D's indecomposable tau-projectives, recovers
the concrete realization H=D(U,-). The unique source P corresponds to the
unique simple projective of the realizing algebra: a simple projective has
no incoming radical morphisms, while a nonsimple projective receives its
nonzero radical inclusion. Conversely, a source has zero tau term and so
is projective by Section 2.

Faithfulness of F and its one-dimensional boundary values give injections

```text
D(R,S) -> Hom_k(F(R),F(S)) ~= k
```

for boundary objects R,S. A composite of nonzero boundary morphisms remains
nonzero. Directedness makes the nonzero-Hom relation a partial order.
Choose bases of F(R); normalize each nonzero map by its scalar under F.
All composition constants then equal one. Since F(R)=D(P,R) is nonzero,
P is the least element in this direct Hom order.

Put the opposite order on the remaining boundary objects:

```text
T = {indecomposable tau-projectives of D} minus {P},
s <= t  iff  D(p_t,p_s) != 0.
```

Restricted Yoneda modules are representations of this incidence category
with a distinguished greatest vertex P: their coordinates V_t map
compatibly to V_P. The unique projective simple is at this sink P. A
representation has projective socle exactly when all maps V_t -> V_P are
injective. To see necessity, their kernels form a subrepresentation with
zero P-coordinate. A nonzero such representation has a simple submodule
away from P. Conversely, injectivity excludes every simple submodule away
from P. Identifying each coordinate with its image in V_P gives precisely
T-Sp, the category of vector spaces V with subspaces V_s subset V_t for
s<=t, and linear maps preserving these subspaces.

Choose the normalized nonzero map u_t:P -> p_t. The resulting equivalence
is therefore the specific functor

```text
X |-> (F(X); F_t(X)),
F_t(X) = Im[D(p_t,X) -> D(P,X)],     g |-> g u_t.       (1)
```

The map in (1) is injective: F(u_t) is a nonzero map between lines, so
g u_t=0 forces F(g)=0 and hence g=0. This proves fullness and essential
surjectivity for the concrete subspaces in (1), with no further
minimal-realization or boundary-diagram argument.

## 4. Purity by lifting degree projections

Retain the established homogeneous mesh model for mod A, with irreducible
arrows of degree one and mesh relations homogeneous of degree two. The
ideal through mod B is generated by the identities of its indecomposable
objects. These are homogeneous of degree zero. Hence the quotient D
inherits a nonnegative grading, and F(X)=D(P,X) is graded.

Each one-dimensional space D(P,p_t) is concentrated in one degree; in
particular u_t is homogeneous. Thus every F_t(X) in (1) is a graded
subspace of F(X). Projection onto any one degree of F(X) preserves every
F_t(X), and so is a T-space endomorphism. Fullness of (1) lifts it to an
endomorphism h of X. Faithfulness implies h^2=h.

For indecomposable X, End_D(X) is local and has only the idempotents zero
and one. A nonzero degree projection must therefore be the identity.
Consequently F(X) is concentrated in exactly one degree. Call it g(X);
g(P)=0. This uses fullness only for endomorphisms, without separately
realizing the individual degree summands as objects.

If a nonzero homogeneous morphism f:X -> Y has degree n, faithfulness
gives F(f)!=0 and therefore

```text
g(Y) = g(X)+n.
```

In particular every irreducible arrow raises the grade by one, and every
nonzero mesh has g(X)-g(tau X)=2. This is the grading used in the
[intrinsic support argument](2026-09-10-093756-intrinsic-term-and-thin-support-inclusions.md).
The homogeneous mesh model is still required; purity by itself does not
construct a grading on an arbitrary realization.

## Canonical implications

Claim 3's concrete realization and grading now have the reconstruction
proof above as an alternative to the older minimal-realization argument.
Together with the ordinary Ext proof of boundary compensation, this removes
the need to calculate the Nakayama pairing separately in the simplified
directed-deletion proof. Iyama's abstract existence theorem still belongs
to its dependency chain. Claim 3 and the main theorem retain `proved/agent`
status. No manuscript or formalization change is part of this checkpoint.

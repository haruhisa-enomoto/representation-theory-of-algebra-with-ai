# Finite character of triangulated realization for finite Hom and E groups

Date: 2026-09-16 05:56:00 JST
Agent: Codex (`/root`)
Status: proved/agent. The theorem has the explicit finiteness hypotheses
below and does not settle the unrestricted realization question.

## 1. The result

Let C be an essentially small extriangulated category such that
C(X,Y) and E(Y,X) are finite abelian groups for every pair X,Y.
No common cardinality bound, field, enough-projective/injective
condition, or enhancement is assumed.

**Theorem.** C admits a full extension-closed triangulated realization
of its specified extriangulated structure if and only if every finite
set of objects admits the finite partial realization defined in
Section 2.

The partial realizations need not be compatible with one another,
and their targets may differ. An ultraproduct assembles them into
an actual realization. Finiteness of the old Hom and E groups
prevents this construction from introducing extra degree-zero or
degree-one morphisms between old objects.

**Corollary.** Under the same finiteness hypotheses, a directed union
of full extension-closed extriangulated subcategories, each realizable
in some triangulated category, is realizable. No compatible system
of ambient functors is required.

In particular these statements apply to Hom- and Ext-finite input
over a finite field. They concern realization itself, not just the
visible first cone layer. They do not prove that the requisite
finite partial realizations always exist.

## 2. What a finite partial realization means

Replace C by a small skeleton and fix a zero object. For a finite
set S of objects containing zero, let C|S be the full preadditive
category on S. It need not be additive: a biproduct may lie outside S.
A finite partial realization consists of a triangulated category T_S,
a functor F_S:C|S→T_S additive on Hom groups, and isomorphisms

```
C(X,Y) ≅ T_S(F_S X,F_S Y),
E(Y,X) ≅ T_S(F_S Y,(F_S X)[1]),              X,Y∈S.    (2.1)
```

The first isomorphism is the map induced by F_S, and F_S preserves
identities and composition. The second is additive and natural with
respect to all maps between objects of S. It is a specified
identification of extension classes, not just a cardinality equality.

Require also that every specified E-triangle

```
A --x→ B --y→ C --δ⇢,
```

whose three objects belong to S is sent to a distinguished triangle

```
F_S A --F_S x→ F_S B --F_S y→ F_S C --δ_S→ (F_S A)[1], (2.2)
```

where δ_S is the image of δ under (2.1).

Since S and all relevant Hom and E groups are finite, this specifies
finite old data, including the addition, composition, extension actions,
and the labelled conflations on S. The target T_S is not required
to have finitely many objects or morphisms. The essential image of
C|S is not required to be extension-closed, since middles of other
extensions may lie outside S.

A realization of all of C restricts to such data on every S, proving
the necessary direction of the theorem. The converse is the issue.

## 3. Ultraproducts of triangulated categories

Here is the needed construction directly from the axioms; no stable
infinity-category or dg enhancement is used.

Let (T_i) be a set-indexed family of small triangulated categories
and U an ultrafilter on its index set I. Choose zero objects in
the T_i. Define a category T whose objects are sequences
A=(A_i), and whose morphism groups are

```
T(A,B)= (∏_{i∈I} T_i(A_i,B_i))/∼_U,

(f_i)∼_U(g_i) ⇔ {i:f_i=g_i}∈U.                         (3.1)
```

There is no need to quotient the object set. Objects whose coordinates
agree on a U-large set become isomorphic. Addition, composition,
identities, zero objects, and finite biproducts are coordinatewise.
The intersection of finitely many U-large sets is U-large, so all
the category and additive identities descend to (3.1).

Define the shift coordinatewise. Coordinatewise choices of inverse
equivalences and their natural isomorphisms show that it is an
autoequivalence. A triangle in T is distinguished if its representing
sequence is a distinguished triangle in T_i for a U-large set of i.
This is independent of the representatives of its three maps.

We verify the triangulated axioms explicitly at the level needed here.

- Isomorphism invariance holds because an isomorphism in T, together
  with its inverse, is represented by inverse maps on a U-large set.
  For an isomorphism of triangles all required equations involve
  finitely many maps; intersect their equality sets. Each coordinate
  triangle is then isomorphic to a distinguished one there.
- Identity triangles and the existence of a cone for every morphism
  hold by choosing the corresponding triangles in each T_i. Rotation
  and its converse, including the minus sign, hold coordinatewise.
- For the morphism axiom, the two triangles are distinguished and the
  given square commutes on a common U-large set. Choose a fill-in
  there by the morphism axiom in T_i and the zero map elsewhere.
  Its class supplies the required global fill-in.
- For the octahedral axiom, the finitely many given maps, triangles,
  and equalities satisfy its hypotheses on a common U-large set.
  Choose an octahedron in each T_i on that set. Its new objects and
  maps define sequences; use zero objects and zero maps off the set.
  Each required equality and distinguished triangle then holds on
  the same U-large set. This gives the required octahedron in T.

Thus T is triangulated. This is an ultraproduct of categories; it
does not assert existence of ultraproduct objects inside a fixed
triangulated category.

There is also a quotient check on this construction. In the ordinary
product triangulated category ∏T_i, let B consist of the objects
that are zero up to isomorphism on a U-large set. This is a thick
subcategory. The category (3.1) is equivalent to (∏T_i)/B:
a map zero on a U-large set factors through the part of its domain
supported on the complementary set and therefore vanishes in this
Verdier quotient. Conversely, in a quotient roof A←X→B whose
left map s has cone in B, the s_i are invertible on a U-large
set. Composing with s_i⁻¹ there, and using zero maps elsewhere,
represents the roof by a coordinatewise map A→B. Two such maps
are equal exactly when they agree on a U-large set. This verifies
the Hom formula independently of the cone-witness construction above.

The smallness convention entails no target restriction for the theorem.
A partial realization in a locally small target can be placed in a
small full triangulated subcategory: start with its finite object image
and repeatedly adjoin positive and negative shifts, finite sums, and a chosen cone for every
map between the objects already selected. A countable union of these
sets of objects suffices. Choose these small targets and work in a
universe containing the resulting set-indexed family and its product.
This does not address arbitrary proper-class input C.

## 4. Combining the finite partial realizations

Let I be the set of finite subsets S⊆Ob C containing zero, and choose
a partial realization (T_S,F_S) for every S. The sets

```
I_{S₀}={S∈I:S₀⊆S},                   S₀ finite,
```

have the finite intersection property. Choose an ultrafilter U
containing them. This uses the usual ultrafilter principle, available
under the axiom of choice. Form the triangulated category T of
Section 3.

For X∈C define a sequence

```
(FX)_S = F_S X if X∈S, and 0 otherwise.
```

For f:X→Y use the sequence F_S(f) on the U-large set of S
containing X,Y, and the zero map between the chosen coordinates
elsewhere. Addition, identity, and composition are preserved: each
claim involves only finitely many old objects, and on their common
tail it is the corresponding assertion for F_S. This defines a
functor F:C→T additive on Hom groups, hence an additive functor
between the additive categories C and T.

### Full faithfulness in degree zero

If f≠g in C(X,Y), full faithfulness of every F_S on the tail
containing X,Y implies F_S(f)≠F_S(g) there. Thus F is faithful.

Conversely let a:FX→FY be represented by (a_S). On the same
tail, (2.1) gives a unique f_S∈C(X,Y) with a_S=F_S(f_S).
The tail is partitioned into the finitely many sets defined by
the possible values of f_S. Exactly one part belongs to U. For
its value f, the sequence (a_S) represents F(f). Therefore

```
C(X,Y) ≅ T(FX,FY).                                     (4.1)
```

### Precisely the specified degree-one groups

For δ∈E(Y,X), use its images δ_S under (2.1) on the tail
containing X,Y and zero elsewhere. This gives an additive map

```
Φ_{Y,X}:E(Y,X)→T(FY,FX[1]).                            (4.2)
```

It is natural because each naturality identity holds on a tail
containing its finitely many old objects. It is injective because
the corresponding maps in (2.1) are injective on that tail.
For surjectivity, represent a morphism FY→FX[1] by a sequence
and lift each coordinate on the tail to its unique δ_S∈E(Y,X).
Finiteness of E(Y,X) again selects a single δ on a U-large part.
Thus (4.2) is an isomorphism, not an inclusion into a larger
ultrapower of E(Y,X).

For each old E-triangle, its three objects belong to a common tail.
Condition (2.2) and Section 3 show that F sends it, with its specified
extension class under Φ, to a distinguished triangle in T.

## 5. Extension closure and identification of the structure

It remains to check the condition that cannot be replaced by merely
preserving conflations. Take a distinguished triangle in T with old
endpoints:

```
FX → Z → FY --e→ FX[1].
```

By (4.2), e=Φ(δ) for a unique δ∈E(Y,X). Choose an old
realization X→M→Y of δ. Its image is a distinguished triangle
with the same endpoints and connecting map. Rotate both triangles
to begin with FY --e→FX[1]. The triangle morphism axiom extends
the two identity maps to a morphism of triangles, and the two-out-of-
three isomorphism property makes its remaining component an
isomorphism. Rotating back gives Z≅FM compatibly with the endpoints.

Consequently the replete essential image of F is extension-closed.
The isomorphisms (4.1) and (4.2), together with the preservation of
the labelled realizations, identify its induced extriangulated structure
with exactly (C,E,s). This proves the theorem.

## 6. Directed unions and the finite-witness consequence

Suppose C is a directed union of full extension-closed subcategories
C_i with their induced extriangulated structures, and each C_i
admits a realization. Every finite set S of objects lies in some
C_i. Restricting that realization to S gives (2.1)–(2.2): fullness
and induced E preserve all the required old groups and labels.
The theorem therefore realizes C. There is no need to compare the
chosen realizations of different C_i.

Equivalently, if C under the theorem's hypotheses is not realizable,
there is already a finite set S whose data cannot have a partial
realization in any triangulated category. In particular the failure
cannot consist solely of incompatible choices over infinitely many
otherwise realizable finite pieces.

This finite witness is not asserted to be an extriangulated category:
S may lack biproducts and middles of extensions. Nor is there a
bound on the number of objects in a witness, a bound on a realizing
target, or an algorithm deciding whether a finite partial realization
exists. A bounded finite search remains bounded.

## 7. Limits of the construction

The hypotheses require finite underlying sets for both Hom and E.
Hom- and Ext-finiteness over an infinite field does not suffice for
the argument as stated. With an infinite old group, a sequence of
different old classes need not be constant on any U-large set;
the surjectivity arguments in Section 4 then fail. Simply taking
an ultraproduct can enlarge the old morphism groups.

No assertion is made that the extriangulated axioms alone supply
the finite partial realizations of Section 2. Establishing that
would settle the finite-Hom-and-E stratum, but it is not proved
here. Likewise no enhancement of the assembled target is asserted.

This result is separate from the earlier first-layer composition
obstruction: it is a compactness theorem for full realization under
stronger finiteness hypotheses. The unrestricted question remains open.

## Canonical implications

- For essentially small input with finite Hom and E groups, realization
  has finite character in the precise partial-diagram sense of Section 2.
- Directed unions of full extension-closed realizable subcategories
  remain realizable in this class, even without compatible targets.
- A nonrealizable category in this class must already have a finite
  old-object witness; a solely infinite coherence failure cannot suffice.
  Existence or impossibility of those finite partial realizations is
  still unresolved in general.

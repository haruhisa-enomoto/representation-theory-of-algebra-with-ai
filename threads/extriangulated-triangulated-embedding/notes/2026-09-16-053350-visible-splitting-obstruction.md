# An intrinsic splitting obstruction for visible cone maps

Date: 2026-09-16 05:33:50 JST
Agent: Codex (`/root`)
Status: proved/agent. No nonzero obstruction or general realization is
established.

## 1. Statement and scope

Two old conflations with projective/injective middle decompositions
determine an exact sequence of abelian groups

```
0 → O(U,V) → Pair(U,V)/R(U,V) → K₀(U,V) → 0.          (1.1)
```

All three groups and both maps are defined before assuming a
triangulated realization. Every realization forces (1.1) to split.
Consequently its class in Ext¹_Z(K₀(U,V),O(U,V)) is an intrinsic
obstruction to every triangulated target. No nonzero example is known.

For k-linear input, with k a field, (1.1) is an exact sequence of
k-vector spaces and therefore always splits individually. Choosing
splittings compatible with composition, old maps, and other cone
presentations remains a separate problem. Even such compatible choices
would not supply the required invisible extension or triangulation.

## 2. Definitions using only the old category

Let C be essentially small and extriangulated. Fix two presentations,
indexed by T=U,V:

```
W_T --j_T=(α_T,b_T)→ I_T⊕P_T --n_T=(a_T,β_T)→ D_T --κ_T⇢,
```

where I_T is E-injective and P_T is E-projective. No global
enough-projective/injective hypothesis is needed for a selected pair.
Define the paired functors

```
H_T=coker[C(-,I_T) --a_T→ C(-,D_T)],
L_T=coker[C(P_T,-) --b_T*→ C(W_T,-)],
λ_T([x],[y])=y_*x*κ_T.
```

The two components of j_T and n_T annihilate κ_T in the appropriate
variables, so the pairing is well-defined. Pair(U,V) denotes the
abelian group of pairs of natural maps H_U→H_V and L_V→L_U
preserving λ. Yoneda identifies it with old representatives

```
d:D_U→D_V,                     w:W_U→W_V,
d a_U=a_V i  for some i,       b_V w=p b_U  for some p,
d*κ_V=w_*κ_U,                                           (2.1)
```

modulo the independent changes

```
d ↦ d+a_V ℓ,       w ↦ w+z b_U.                         (2.2)
```

Here ℓ:D_U→I_V and z:P_U→W_V. These formulas also give a
set-sized description of the group. They were established in
[the presentation note, Section 2](2026-09-16-050630-upper-triangular-cone-presentations.md#2-every-paired-map-has-old-representatives).
Thus the cross-coordinate

```
χ:Pair(U,V)→E(D_U,W_V),       χ(w,d)=d*κ_V=w_*κ_U        (2.3)
```

is intrinsic and additive.

Apply the [secondary-map construction](2026-09-16-045109-intrinsic-cone-cross-composites.md#1-a-secondary-map-defined-entirely-in-c)
to f=a_U:I_U→D_U and f'=b_V:W_V→P_V. Explicitly, put

```
K={η∈E(D_U,W_V): a_U*η=0 and (b_V)_*η=0},
Q=C(I_U,P_V)/(b_V C(I_U,W_V)+C(D_U,P_V)a_U).
```

For η∈K choose a realization W_V --i_η→M --p_η→D_U and
maps u:I_U→M, v:M→P_V with p_ηu=a_U and vi_η=b_V.
Then θ(η)=[vu] defines an additive map K→Q. Set K₀=ker θ.
Equivalently, η∈K₀ precisely when u,v can be chosen with vu=0.

Finally define

```
Sq={ (c:I_U→W_V, b:D_U→P_V): b_V c=b a_U },
N={ (c,b)∈Sq: c=r a_U and b=b_V q for some r,q:D_U→W_V },
R=Sq/N,
O=(b_V C(I_U,W_V) ∩ C(D_U,P_V)a_U)/b_V C(D_U,W_V)a_U.   (2.4)
```

The two witnesses r,q in N are independent. We will embed R in
Pair(U,V); the notation in (1.1) uses this embedding. It is only
a quotient of Hom groups, not an asserted quotient category.

## 3. Intrinsically, image χ equals K₀

First let (w,d) satisfy (2.1) and put η=d*κ_V=w_*κ_U.
The two factorization conditions in (2.1) imply η∈K.
Choose an old realization of η and a middle map m making
(id_{W_V},m,d) a morphism to the displayed realization of κ_V.
Choose u with p_ηu=a_U and choose i with d a_U=a_V i.
Then

```
n_V(m u−ι_{I_V}i)=d a_U−a_V i=0.
```

Since j_V is a weak kernel of n_V, there is c:I_U→W_V with
m u−ι_{I_V}i=j_V c. Take v=π_{P_V}m. It satisfies
vi_η=b_V and vu=b_V c. Hence θ(η)=0 in Q.
Only the realization axiom and Hom–E exactness were used; no
homotopy-cartesian choice of the middle map is required.

Conversely take η∈K₀ and choose i_η,p_η,u,v with vu=0.
Injectivity of I_V extends α_V across i_η to α:M→I_V.
The square (id_{W_V},(α,v)) between the first two terms of
the η and κ_V conflations completes by (ET3) to d:D_U→D_V,
with

```
d*κ_V=η,              d p_η=a_V α+β_V v.
```

Consequently d a_U=a_V αu. Projectivity of P_U lifts β_U
across p_η to e:P_U→M. The square ((u,e),id_{D_U})
between the last two terms of κ_U and η completes by
(ET3)ᵒᵖ to w:W_U→W_V, with

```
w_*κ_U=η,             i_ηw=uα_U+e b_U.
```

It follows that b_V w=v e b_U. Thus (w,d) satisfies all
three conditions in (2.1), and χ(w,d)=η. We have proved

```
image χ=K₀                                             (3.1)
```

without assuming any ambient realization.

## 4. The intrinsic zero-cross kernel

Define a map Sq→Pair(U,V) by the representatives

```
d=β_V b,                 w=−c α_U.                     (4.1)
```

For a commutative square, d a_U=−a_V α_V c and
b_V w=b β_U b_U, using n_Tj_T=0. Both cross extensions
are zero. Thus (4.1) is a paired map in ker χ.

More generally, every member of ker χ has representatives of the
form (4.1), without necessarily having b_V c=b a_U. Indeed
Hom–E exactness gives

```
d=a_V ℓ+β_V b,            w=−c α_U+z b_U,
```

and (2.2) removes ℓ and z. For these representatives the two
factorization conditions in (2.1) are exactly

```
b a_U∈b_V C(I_U,W_V),       b_V c∈C(D_U,P_V)a_U.        (4.2)
```

For the first equivalence, if β_V b a_U=a_V i, the column
(−i,b a_U) is killed by n_V and hence factors through j_V;
its P_V component gives (4.2). The converse follows from
β_V b_V=−a_V α_V. Dually, if b_V c α_U=p₀ b_U, the row
(b_V c,−p₀) kills j_U and factors through n_U, giving the
second condition in (4.2). Its converse uses a_U α_U=−β_U b_U.

The ambiguities in b and c are precisely

```
b ↦ b+b_V q,                c ↦ c+r a_U.               (4.3)
```

For example β_V(b'−b) factoring through a_V is equivalent,
by the weak-kernel property of j_V, to b'−b factoring through
b_V. The assertion for c follows dually from the weak-cokernel
property of n_U. These ambiguities are independent because the
H and L components of a paired map are independent once χ=0.
Consequently

```
ker χ ≅ V_c ⊕ V_b,
V_c={c:b_V c∈C(D_U,P_V)a_U}/C(D_U,W_V)a_U,
V_b={b:b a_U∈b_V C(I_U,W_V)}/b_V C(D_U,W_V).           (4.4)
```

The defect homomorphism

```
V_c⊕V_b→O,           ([c],[b])↦[b a_U−b_V c]           (4.5)
```

is well-defined by (4.2)–(4.3). It is onto: write an arbitrary
intersection element as b a_U=b_V c₀ and use (0,b).
Its kernel consists exactly of the images of commuting squares.
Indeed, if b a_U−b_V c=b_V r a_U, replacing c by c+r a_U
makes the square commute without changing its class. The kernel
of Sq→V_c⊕V_b is exactly N. Thus (4.1) embeds R, and

```
0→R→ker χ→O→0                                         (4.6)
```

is intrinsic and exact. Combining (3.1) and (4.6) gives (1.1).
The injection O→Pair/R is the inverse of the induced defect
isomorphism (ker χ)/R→O, followed by inclusion.

## 5. Every realization supplies a splitting

Suppose C is realized in an arbitrary triangulated T. The
octahedral construction for each presentation gives a cone Z_T
(here T as a subscript denotes U or V) with compatible triangles

```
I_T --a_T→ D_T --q_T→ Z_T --h_T→ I_T[1],
W_T --b_T→ P_T --g_T→ Z_T --r_T→ W_T[1],
r_T q_T=κ_T,       g_T=q_T β_T,       h_T=−α_T[1]r_T.
```

Thus its paired profile identifies with the intrinsic one in
Section 2. Write B_T(U,V)⊆Pair(U,V) for the image of actual
maps Z_U→Z_V. The
[cross-composite theorem, Sections 2–4](2026-09-16-045109-intrinsic-cone-cross-composites.md#2-exactly-which-cross-composites-occur-in-every-realization)
gives

```
χ(B_T(U,V))=K₀,            B_T(U,V)∩ker χ=R.            (5.1)
```

The signs match (4.1): a completion of the old square (c,b)
between the a_U and b_V triangles has q_Vβ_V b as its
incoming boundary and c[1]h_U=−(cα_U)[1]r_U as its outgoing
boundary. Hence the intrinsic copy of R is precisely the one
in (5.1), not merely an abstract isomorphic subgroup.

It follows that B_T/R is a subgroup of Pair/R mapping
isomorphically to K₀. The inverse of this isomorphism is an
additive section of (1.1). In particular

```
e(U,V):=[(1.1)]∈Ext¹_Z(K₀(U,V),O(U,V))                 (5.2)
```

must vanish for every selected pair in any realizable C.
This conclusion permits arbitrary triangulated targets and does not
presume linearity or an enhancement of the target.

Conversely an additive section σ of (1.1) determines an additive
subgroup B⊆Pair, the inverse image of σ(K₀) under Pair→Pair/R.
It satisfies B∩ker χ=R and χ(B)=K₀. Every subgroup satisfying
these two conditions arises in this way. If sections exist, their
set is a torsor under Hom_Z(K₀,O), by taking their differences.
These are formally admissible Hom subgroups, not asserted actual
visible images of triangulated realizations.

## 6. Limits and immediate tests

For k-linear C with k a field, the representatives, their
equivalences, χ, and (4.5) are k-linear. Hence (1.1) is an
exact sequence of vector spaces and admits a k-linear section.
In particular (5.2), considered as an abelian-group extension,
always vanishes in this case. This argument does not assert that
the visible subgroup selected by an arbitrary target is k-linear.

If K₀=0, the only formally admissible visible subgroup is R.
This recovers why the
[commutator-quotient example](2026-09-16-051736-upper-triangular-model-refuted.md)
has a uniquely forced antidiagonal visible group despite its larger
full paired group. If O=0, the unique such subgroup is Pair.
These are consistency checks, not new realization results.

The new obstruction is additive. It neither defines a composition
law on independent choices of B(U,V), nor shows that such choices
contain identities or respect changes of presentation. The subgroups
R(U,V) are not asserted to form an ideal; one cannot simply call
Pair/R a category and seek a functorial splitting. After the visible
category is chosen, the square-zero invisible extension and the
extriangulated axioms remain further requirements.

### Relation to the old middle-map ambiguity

There is a further intrinsic reduction. Let A⊆O be the image of
the lower-left blocks of middle maps k satisfying kj_U=0 and
n_Vk=0, as defined in
[the upper-triangular note, Sections 4–5](2026-09-16-050630-upper-triangular-cone-presentations.md#4-the-ambiguity-in-the-lower-left-component).
That note constructs ω:Pair→O/A with kernel B_up. On ker χ,
ω is exactly the reduction of (4.5) modulo A: the middle map
ι_{P_V}b n_U−j_Vcπ_{I_U} has lower-left block b a_U−b_Vc.
In particular ω vanishes on R and induces Pair/R→O/A whose
restriction to O is its quotient map.

Since ω(ker χ)=O/A, subtracting a zero-cross paired map makes
any paired map upper triangular without changing its χ value.
Thus there is another intrinsic exact sequence

```
0→A→B_up/R→K₀→0.                                      (6.1)
```

Its pushout along A→O is (1.1): inside Pair/R the subgroups
O and B_up/R generate the whole group and intersect in A.
Consequently e(U,V) lies in the image of
Ext¹_Z(K₀,A)→Ext¹_Z(K₀,O), and becomes zero after O→O/A.
In particular A=0 forces e=0, and then B_up is itself a
formally admissible visible subgroup, though this does not yet
produce a triangulated realization or identify every target's image.
The nonzero ambiguity in the commutator-quotient example remains
essential; it cannot be discarded as a universal vanishing lemma.

## Canonical implications

- The attainable cross-coordinate group K₀ and the sequence (1.1)
  are constructed intrinsically, without an ambient target.
- Nonvanishing of (5.2) for one pair would obstruct all realizations;
  no such example has been produced. For field-linear input this
  individual obstruction always vanishes.
- Selection of visible Hom groups is reduced to a precise additive
  splitting problem, with compatibility under composition still open.
  The upper-triangular construction remains refuted, and the campaign's
  general question remains open.

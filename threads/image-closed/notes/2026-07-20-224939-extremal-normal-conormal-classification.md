Date: 2026-07-20 22:49:39 JST
Agent: codex
Type: proof
Strand: module classification

# Extremal normalization and the normal--conormal classification

The finite-type classification in `image-closed:34` already answers the
owner's first question: image-closed subcategories are classified by their
extremal basic modules.  This note puts that result exactly into the language
of normal modules, repairs an omitted equality in the old proof, and extends
the correspondence to all compact image-closed subcategories without a
representation-finiteness hypothesis.

Throughout, `A` is a finite-dimensional algebra over a field.  For a finite
basic module `M`, considered up to isomorphism, write

```text
Fac M = Gen(add M),                  Sub M = Cogen(add M),
icl M = Fac M intersect Sub M.
```

A basic module `P` is **normal** if

```text
X notin Fac(P/X)     for every indecomposable summand X of P,
```

and `I` is **conormal** if the dual `Sub` condition holds.  Here `P/X`
denotes the complementary basic summand.  The global closures `q`, `s`, and
`h=q meet s` are finitary anti-exchange closures (`image-closed:11`), and
their compact closed objects have unique finite extreme bases
(`pretorsion-partner:65`).

## 1. Split extremes do not change after one-sided closure

**Lemma 1.**  For every additive subcategory `Z`, and hence in particular for
every image-closed `Z`,

```text
sp(Z) = sp(Gen Z),                   si(Z) = si(Cogen Z).       (1.1)
```

**Proof.**  Let `X in sp(Gen Z)`.  Since `X in Gen Z`, there is an
epimorphism `Z_0 ->> X` with `Z_0 in add Z`.  It splits by split
projectivity in `Gen Z`, so `X` is a summand of `Z_0`, hence belongs to `Z`;
restriction then gives `X in sp(Z)`.

Conversely, let `X in sp(Z)` and take an epimorphism `C ->> X` with
`C in Gen Z`.  Choose an epimorphism `Z_0 ->> C` with `Z_0 in add Z`.
The composite `Z_0 ->> X` splits.  If `u:X -> Z_0` is a section, its
composite with `Z_0 ->> C` is a section of `C ->> X`.  Thus
`X in sp(Gen Z)`.  The second equality is dual.  This supplies the reverse
inclusion left implicit in the proof of `image-closed:34(2)`.  No finiteness
assumption is used.  ∎

## 2. Extremal normalization of one module

For a finite basic module `M`, define its two one-sided normal parts by

```text
nu_q(M) = direct-sum {X | M : X notin Fac(M/X)},
nu_s(M) = direct-sum {X | M : X notin Sub(M/X)},              (2.1)
```

and define its **extremal normalization**

```text
en_I(M) = basic(nu_q(M) direct-sum nu_s(M)).                  (2.2)
```

Thus a summand occurring in both parts is retained only once in `en_I(M)`.

**Theorem 2 (extremal normalization).**  Put `Z=icl M`.  Then

```text
nu_q(M) = direct-sum sp(Z),          nu_s(M) = direct-sum si(Z),
en_I(M) = direct-sum (sp(Z) union si(Z)),                     (2.3)
icl en_I(M) = icl M,                 en_I(en_I(M)) ~= en_I(M). (2.4)
```

Consequently the following conditions on a finite basic `W` are equivalent:

```text
(a) en_I(W) is isomorphic to W;
(b) for every X | W, X notin Fac(W/X) intersect Sub(W/X);
(c) every X | W is split projective or split injective in add W. (2.5)
```

These are the modules called **free** in `image-closed:34`.  To avoid
confusion with free `A`-modules, “extremal module” is more descriptive: no
summand is redundant simultaneously on the quotient and submodule sides.
Such a module need be neither normal nor conormal.

**Proof.**  First

```text
q(icl M)=q(M),                        s(icl M)=s(M),            (2.6)
```

because `M subset icl M subset q(M)` and dually.  The compact
quotient-closed category `q(M)` has the unique normal basis `sp(q(M))`.
Within the finite spanning set `ind M`, a summand `X` belongs to that basis
exactly when deleting `X` changes the closure, equivalently when
`X notin Fac(M/X)`.  Hence `nu_q(M)=direct-sum sp(q(M))`; (1.1) and (2.6)
identify this with `direct-sum sp(Z)`.  The dual argument gives the other
equality in (2.3).

Since `Z` is compact, `pretorsion-partner:65` says that
`sp(Z) union si(Z)` is its unique finite extreme basis.  This proves (2.4)
and idempotence.  The equivalence `(a) <=> (b)` follows directly from
(2.1)--(2.2), and `(b) <=> (c)` is Lemma SP and its dual
(`image-closed:3`).  ∎

It follows at once that

```text
{compact image-closed subcategories}
        <--> {finite basic en_I-fixed modules},               (2.7)

Z |-> direct-sum(sp(Z) union si(Z)),       W |-> icl W.
```

For representation-finite `A`, every image-closed subcategory is compact,
so (2.7) is the full classification of `L_I(A)`.

## 3. The exact normal--conormal pair form

Call a pair `(P,I)` **admissible** if

```text
P is basic normal,                    I is basic conormal,
I belongs to Fac P,                   P belongs to Sub I.     (3.1)
```

The two membership conditions include all direct summands and allow `P` and
`I` to have common indecomposable summands.

**Theorem 3 (compatible normal--conormal classification).**  There are
mutually inverse bijections

```text
{compact image-closed Z}  <-->  {admissible pairs (P,I)},     (3.2)

Z |-> ( direct-sum sp(Z), direct-sum si(Z) ),
(P,I) |-> Fac P intersect Sub I.                              (3.3)
```

For the corresponding objects,

```text
Fac P = Gen Z,                       Sub I = Cogen Z,          (3.4)
W_Z = basic(P direct-sum I).                                  (3.5)
```

**Proof.**  Suppose `(P,I)` is admissible and put
`Q=Fac P`, `S=Sub I`, `Z=Q intersect S`.  The intersection of a
quotient-closed and a submodule-closed subcategory is image-closed.
Compatibility gives `P,I subset Z`, whence

```text
Gen Z=Q,                             Cogen Z=S,
Z=icl(P direct-sum I).                                       (3.6)
```

Thus `Z` is compact.  Normality and conormality say that `P` and `I` are the
unique compact extreme bases of `Q` and `S`; by (1.1), they are precisely
`sp(Z)` and `si(Z)`.

Conversely, let `Z` be compact.  Its one-sided closures are compact by
(2.6) applied to a finite spanning module.  By (1.1), `sp(Z)` and `si(Z)`
are their normal and conormal bases.  They lie in `Z`, so each lies in the
opposite one-sided closure; this is exactly (3.1).  Finally
`Z=Gen Z intersect Cogen Z` gives (3.3)--(3.4).  ∎

This is the direct analogue of the familiar one-sided correspondences

```text
quotient-closed  <--> normal module,
submodule-closed <--> conormal module.
```

A compact image-closed object, and hence every image-closed object in
representation-finite type, requires a compatible normal--conormal pair, or,
after forgetting the two colors but retaining their union, one extremal
module.

## 4. Order and lattice operations

The pair coordinates retain the order, not only the underlying set.  For
admissible pairs corresponding to `Z,Z'`,

```text
Z subset Z'
iff Fac P subset Fac P' and Sub I subset Sub I'
iff P belongs to Fac P' and I belongs to Sub I'.              (4.1)
```

Equivalently, for extremal modules `W,V`,

```text
W <=_I V  iff  W belongs to Fac V intersect Sub V.            (4.2)
```

This is antisymmetric on isomorphism classes of `en_I`-fixed basic
modules because equal closures have the same unique extremal basis.

Finite joins of compact elements stay compact and are especially simple:

```text
(P,I) join (P',I')
  = (nu_q(P direct-sum P'), nu_s(I direct-sum I')),           (4.3)

W join_I V = en_I(W direct-sum V),                            (4.4)
```

where repeated summands are basicized before normalization.  Indeed `q` and
`s` are left adjoints to the inclusions of `L_Q` and `L_S`, hence preserve
joins; the two sides of the join are `Fac(P direct-sum P')` and
`Sub(I direct-sum I')`.

In representation-finite type, the meet is obtained by intersection followed
by extremal normalization.  If

```text
T=(Fac P intersect Fac P') intersect (Sub I intersect Sub I'),
```

then

```text
(P,I) meet (P',I')=(direct-sum sp(T), direct-sum si(T)).       (4.5)
```

Unlike the join, the meet can expose a new extreme summand not present in
either input module.  For example, over equioriented `A_4`, the closures with
extremal bases

```text
W_1=M[1,2] direct-sum M[2,3],        W_2=M[1,2] direct-sum M[2,4]
```

are respectively `{M[1,2],M[2,2],M[2,3]}` and
`{M[1,2],M[2,2],M[2,4]}`.  Their intersection has extremal basis
`M[1,2] direct-sum M[2,2]`, so the second summand is new.  Outside finite
type, (4.5) is a finite module formula whenever the intersection `T` is
compact; compactness is not inferred merely from the compactness of the two
inputs.

## 5. Exact infinite-type boundary

For every image-closed `Z`,

```text
Z is compact in L_I
iff Gen Z is compact in L_Q and Cogen Z is compact in L_S.    (5.1)
```

The forward implication follows from (2.6).  Conversely, let `P` and `I`
be the finite normal and conormal bases of `Gen Z` and `Cogen Z`.
The lifting argument in Lemma 1 puts both bases inside `Z`.  Thus, with
`Q=Gen Z` and `S=Cogen Z`, one has

```text
P subset Z subset S,                 I subset Z subset Q,
Fac P=Q,                             Sub I=S.
```

It follows that `Fac(P direct-sum I)=Q` and
`Sub(P direct-sum I)=S`, hence
`icl(P direct-sum I)=Q intersect S=Z`.

Compactness is essential.  Let `A` be the Kronecker algebra over an
algebraically closed field and fix a homogeneous tube

```text
T_lambda = add{R_n(lambda) : n >= 1}.
```

This is a wide, hence image-closed, subcategory; after shifting the tube
parameter, it is equivalent as an exact abelian category to the category of
finite-dimensional nilpotent `k[t]`-modules.  For every `n` there are a
nonsplit epimorphism and a nonsplit monomorphism

```text
R_(n+1)(lambda) ->> R_n(lambda),
R_n(lambda) >-> R_(n+1)(lambda).
```

Therefore `sp(T_lambda)=si(T_lambda)=empty`, although `T_lambda` is nonzero.
It has no extremal-module basis and is not compact.  Arbitrary image-closed
subcategories remain possibly infinite joins of the point closures `icl X`
by `pretorsion-partner:65`, but a minimal extreme basis need not exist.

## Canonical implications

- Add the compact extremal-normalization and compatible normal--conormal
  classification as a new `proved/agent` claim in `image-closed`.
- Retain `image-closed:34` as the original representation-finite theorem;
  the present result strengthens its pair statement and extends its scope
  exactly to compact elements in arbitrary representation type.
- Correct the project-foundations sentence `Z=icl(sp(Z) union si(Z))` by
  adding its necessary compact/representation-finite scope.
- Record the owner's pivot away from further Coxeter-realizability and
  supersolvability work; the completed ORT-I active state is no longer live.

Date: 2026-07-21 02:18:42 JST
Agent: codex
Type: proof and structural reduction

# Compact cofinality for infinite-defect survival

## 1. Outcome

Claim 76 identifies the canonical upper-interval representatives of natural
partner JIs by the deletion condition

```text
q=Cogen(add(ind q\D(T))).                            (1.1)
```

For an infinite defect set, (1.1) is exact but still global.  This note turns
it into a finite approximation criterion.

Fix `T∈L_Q(A)` and put

```text
F₀=φ(T),   Z₀=T∩F₀,
D=D(T)=ind A\(T∪F₀),
I=[F₀,mod A]⊆L_S(A).                                 (1.2)
```

Let

```text
δ(G)=Cogen(add(ind G\D))                             (1.3)
```

be Claim 78's lower-shadow interior.  A compact `h∈I` has the unique finite
relative split-injective basis

```text
B(h)=si(h)\ind F₀.                                   (1.4)
```

Call `h` **shadow-clean** when

```text
B(h)⊆ind(T\Z₀),                                      (1.5)
```

equivalently when its finite basis has no defect root.

The main theorem is

```text
δ(q)
 =⋁{h≤q:h compact in I and shadow-clean}.            (1.6)
```

Hence (1.1) holds exactly when the shadow-clean compact elements are cofinal
among all compact elements below `q`.  Equivalently, every defect module
`X∈q` admits a finite cogeneration witness from `F₀` and objects of `T∩q`.
Thus any convenient compact exhaustion of `q` reduces survival to repeated
finite module checks.

The final section places binary join-irreducibility in the ideal completion
of the compact semilattice.  That part is an equivalent-strength structural
reformulation, not a new module-theoretic classification; the shadow-clean
cofinality test is the new discriminator.

No representation-finiteness or Gen-finiteness hypothesis is used.

## 2. Shadow-clean compact elements

### Proposition 2.1

For every compact `h∈I`, the following are equivalent:

```text
(i)   δ(h)=h;

(ii)  B(h)∩D=∅;

(iii) B(h)⊆ind(T\Z₀);

(iv)  h=Cogen(F₀∪add C)
      for some finite C⊆ind(T∩h).                    (2.1)
```

Thus compact fixed points of `δ` are exactly the shadow-clean compact
elements.

#### Proof

The principal filter `I` is the contraction of the finitary anti-exchange
Cogen closure by the closed base `F₀`.  Claims 64--65 give the finite unique
relative extreme basis (1.4) and

```text
h=Cogen(F₀∪add B(h)).                                (2.2)
```

If (iii) holds, all generators in (2.2) lie off `D`, so (1.3) gives
`δ(h)=h`.  This proves `(iii)⇒(i)` and also `(iii)⇒(iv)`.

Conversely, suppose `X∈B(h)∩D`.  The extreme-point property makes

```text
add(ind h\{X})                                       (2.3)
```

submodule-closed.  It contains every nondefect object of `h`, hence

```text
δ(h)=Cogen(add(ind h\D))
 ⊆add(ind h\{X})<h.                                 (2.4)
```

Thus `(i)⇒(ii)`.  Since every basis element lies outside `F₀`, the
nondefect alternatives for it are exactly `T\Z₀`; hence (ii) and (iii) are
equivalent.

Statement (iv) implies (i) because the displayed finite generators are
nondefects.  The preceding implications give the converse by taking
`C=B(h)`.  ∎

## 3. The compact-cofinality theorem

For `q∈I`, write

```text
Comp(q)={k∈I:k is compact and k≤q},

Clean(q)={h∈Comp(q):δ(h)=h}.                         (3.1)
```

### Theorem 3.1

For every `q∈I`,

```text
δ(q)=⋁Clean(q).                                      (3.2)
```

The family `Clean(q)` is directed.  The following are equivalent:

```text
(a) δ(q)=q;

(b) q is the directed join of Clean(q);

(c) Clean(q) is cofinal in Comp(q):
    for every k∈Comp(q), some h∈Clean(q) has k≤h;

(d) for one, equivalently every, cofinal family
    E⊆Comp(q), every e∈E is below some h∈Clean(q).    (3.3)
```

#### Proof

The interval `I` is algebraic, so

```text
q=⋁Comp(q).                                          (3.4)
```

Claim 78 says that `δ` preserves arbitrary joins.  Therefore

```text
δ(q)=⋁_{k∈Comp(q)}δ(k).                              (3.5)
```

Each `δ(k)=b(c(k))` is compact.  Indeed, the completion `c` sends compact
elements to compact partners because its right adjoint inclusion preserves
directed joins, and Claim 76 transfers compactness back through the fiber
bottom `b`.  The element `δ(k)` is fixed by `δ` and lies below `k≤q`, so it
belongs to `Clean(q)`.  This proves one inequality in (3.2).  Conversely, if
`h∈Clean(q)`, then

```text
h=δ(h)≤δ(q),                                         (3.6)
```

giving the reverse inequality.

Finite joins of compact fixed points are again compact fixed points because
`δ` preserves joins.  Thus `Clean(q)` is directed.  If (a) holds, (3.2)
expresses `q` as its directed join; compactness then puts each
`k∈Comp(q)` below one member, proving (c).  Cofinality plainly makes the join
of `Clean(q)` equal the join of all `Comp(q)`, proving the converse.
Condition (d) is the same cofinality test restricted to a cofinal subsystem.
∎

This is useful when `q` is given as a directed union of finite-seed or other
compact approximations.  One need not compute all of `q\D`: it suffices to
enlarge each chosen finite approximation, still below `q`, until its finite
relative split-injective basis contains no defect root.

### Corollary 3.2: nonsurvival is genuinely infinitary

Suppose `q` is a noncompact binary JI of `I` and `δ(q)<q`.  Then there is a
defect

```text
X∈ind(q\δ(q))⊆D                                      (3.7)
```

whose compact point hull `Cogen(F₀∪{X})` is not below any member of
`Clean(q)`.  Moreover,

```text
q=⋁^{↑}_{k∈Comp(q)}(δ(q)∨k),                         (3.8)
```

and every term `δ(q)∨k` is strictly below `q`.

Indeed, every shadow-clean `h≤q` satisfies `h≤δ(q)`, so no such `h` can
contain `X`.  Equation (3.8) follows from algebraicity.  If
`δ(q)∨k=q` at one compact stage, then both factors are proper: `δ(q)<q` by
hypothesis and `k<q` because `q` is noncompact.  This contradicts binary
join-irreducibility.  Thus failure of the survival condition cannot be
removed at any finite stage; it is an infinite defect-fiber phenomenon.

## 4. Finite module witnesses

### Theorem 4.1

For `q∈I`, put `Z_q=T∩q`.  The conditions of Theorem 3.1 are further
equivalent to each of the following:

```text
(e) for every X∈ind(q∩D), there is a finite
    C_X⊆ind Z_q with

    X∈Cogen(F₀∪add C_X);                             (4.1)

(f) for every X∈ind(q∩D), there are
    F_X∈add F₀ and C_1,...,C_m∈Z_q
    admitting a monomorphism

    X ↪ F_X⊕C_1⊕⋯⊕C_m.                              (4.2)
```

Equivalently, every defect in `q` lies in a shadow-clean compact
subcategory below `q`.

#### Proof

On indecomposables,

```text
ind q\D=ind F₀∪ind Z_q.                              (4.3)
```

Thus

```text
δ(q)=Cogen(F₀∪Z_q).                                  (4.4)
```

The nondefect objects of `q` already lie in the right side.  Hence
`δ(q)=q` exactly when every defect object of `q` also lies there.  By the
definition of `Cogen`, every individual membership has a finite witness,
which proves the equivalence with (e) and (f).

Given (e), the class

```text
h_X=Cogen(F₀∪add C_X)                                (4.5)
```

is compact relative to `I`, lies below `q`, contains `X`, and is
shadow-clean by Proposition 2.1.  Conversely, the finite basis of any
shadow-clean compact class containing `X` supplies such a set `C_X`.  ∎

If `T=Gen M` with `M` the basic split-projective generator, Claim 58 makes
this entirely explicit:

```text
F₀={Y:t_M(Y)∈Cogen(τM)},

D={Y:t_M(Y)≠Y and t_M(Y)∉Cogen(τM)}.                (4.6)
```

The survival test then asks only for the finite monomorphisms (4.2), with
`Z_q=T∩q` and the displayed `F₀`.

## 5. The remaining binary-irreducibility obstruction

This section records exactly what compact cofinality does and does not solve.
Let `L` be any algebraic lattice, let `q∈L`, and put

```text
K_q={k≤q:k is compact}.                              (5.1)
```

An ideal of `K_q` means a lower subset containing the bottom and closed under
finite joins.

### Proposition 5.1

There is a lattice isomorphism

```text
[⊥,q] ≅ Idl(K_q),

x ↦ {k∈K_q:k≤x},
J ↦ ⋁J.                                              (5.2)
```

Consequently:

```text
q is noncompact
iff K_q has no greatest element.                     (5.3)
```

Moreover, if `q≠⊥`, then `q` is a binary JI exactly when no two proper ideals
`J₀,J₁⊊K_q` have mixed joins cofinal in `K_q`, meaning

```text
for every k∈K_q, there exist j₀∈J₀ and j₁∈J₁
with k≤j₀∨j₁.                                        (5.4)
```

#### Proof

For an ideal `J`, compactness shows that every compact below `⋁J` lies below
one member of `J`, because `J` is directed.  Thus the two maps in (5.2) are
inverse.  The compactness criterion (5.3) follows immediately.

Under (5.2), the join of two ideals consists of the compact elements below
mixed joins `j₀∨j₁`.  Therefore (5.4) says exactly that the two ideals join
to the top ideal `K_q`.  Proper ideals correspond to elements strictly below
`q`; for `q≠⊥`, excluding (5.4) is therefore precisely binary
join-irreducibility.  The nonbottom hypothesis matches the convention that
the bottom element is not join-irreducible.  ∎

Apply this to `L=I`.  Claims 76 and Theorems 3.1--4.1 give a bijection between
natural noncompact partner JIs and upper-interval compact ideals `K_q`
satisfying all three conditions:

```text
(A) K_q has no greatest element;

(B) K_q has no mixed-join cofinal decomposition
    by two proper ideals;

(C) the shadow-clean compact elements are cofinal in K_q.  (5.5)
```

Conditions (A) and (B) merely transport noncompact binary irreducibility
through ideal completion.  Condition (C) is the effective new survival test:
once an interval limit JI and a compact exhaustion are known, it reduces the
defect quotient to finite basis or finite monomorphism checks.

Cardinal cofinality by itself cannot replace (B).  For example, the full
ideal of `N` under maximum is join-irreducible, while the full ideal of
`N²` under coordinatewise maximum splits through the two axis ideals; both
have countable cofinal systems.  What remains open is a representation-
theoretic label for the compact ideals satisfying (B), not the defect
survival condition (C).

## 6. Fixed-second-half dual

For fixed `F∈L_S(A)`, replace the data above by

```text
T₀=ψ(F),   Z₀'=T₀∩F,
D*(F)=ind A\(T₀∪F),
q_F(X)=X/r_F(X),
I_F=[T₀,mod A]⊆L_Q(A).                               (6.1)
```

The lower-shadow interior is

```text
δ_F(G)=Gen(add(ind G\D*(F))).                        (6.2)
```

A compact element of `I_F` is fixed by `δ_F` exactly when its finite
relative split-projective basis has no defect root, equivalently lies in
`F\Z₀'`.  These shadow-clean compacts join to `δ_F(q)` and are cofinal below
`q` exactly when `δ_F(q)=q`.  The local witnesses are finite epimorphisms
from objects in `T₀` and `F∩q` onto every defect in `q`.  Proposition 5.1 and
the three-condition limit criterion dualize verbatim.

## 7. Canonical implications

- Infinite-defect survival is equivalent to cofinality of compact
  approximations whose finite relative split-injective bases avoid the
  defect set.
- The same condition is pointwise finite: every defect in `q` must embed
  into a finite sum of objects from `F₀` and `T∩q`.
- Any chosen cofinal compact exhaustion may be used, so explicit infinite
  coordinate models need only finite shadow-clean enlargements at each stage.
- Binary irreducibility itself remains the cofinal join-indecomposability of
  the compact ideal.  This is an exact structural reduction, not yet a
  general representation-theoretic label.
- When `T=Gen M`, the entire test is expressed through the common
  split-projective data `M`, `τM`, and `t_M`, with no restriction to a
  particular algebra or orientation.

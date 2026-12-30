Date: 2026-07-21 00:02:12 JST
Agent: codex
Type: proof and explicit classification

# Interval-saturated fixed halves and Kronecker limit irreducibles

## 1. Outcome

This note gives a general criterion under which a whole fixed-half partner
lattice is an ordinary interval in `L_S` or `L_Q`.  Applied to the two
Kronecker limit classes from Claim 71, it produces an exact coordinate model
for a proper infinite fixed half and its dual.

For the algebraically closed Kronecker algebra, put

```text
P   =add(all P_n),
I   =add(all I_n),
F_∞ =add(all P_n,all R_{λ,n},I₀),
T_∞ =add(all I_n,all R_{λ,n},P₀).
```

Then

```text
Partners(T_∞)=[P,mod A] in L_S,
Partners(F_∞)=[I,mod A] in L_Q.                    (1.1)
```

Both intervals are a product of an unrestricted product of tube-height
chains, a reverse-`ω` tail attached above its top, and one Boolean
coordinate.  Their ordinary noncomplete irreducibles are classified below.
The proper-fiber placements of all these limit irreducibles fail to be
globally irreducible, even though the same boundary classes do produce the
global limit irreducibles of Claim 71 at the prescribed boundary or section
positions.

## 2. The indecomposable-covering interval lemma

### Proposition 2.1

Let `(T,F₀)` be a pretorsion theory and suppose

```text
ind A⊆T∪F₀.                                         (2.1)
```

Then every `F∈L_S(A)` satisfying `F₀⊆F` is a partner of `T`.  Consequently,

```text
[F₀,mod A]⊆Partners(T).                             (2.2)
```

If in addition `F₀=φ(T)`, then equality holds in (2.2).  Dually, if
`(T₀,F)` satisfies (2.1) and `T₀=ψ(F)`, then

```text
Partners(F)=[T₀,mod A] in L_Q(A).                  (2.3)
```

#### Proof

Fix `F⊇F₀`.  It is enough to check the trivial-morphism axiom on
indecomposable source and target.  Let `X∈T`, `Y∈F`, and consider
`f:X→Y`.  If `Y∈T`, then `f` factors through `Y∈T∩F`.  If `Y∉T`, (2.1)
puts `Y` in `F₀`; the trivial-morphism axiom for `(T,F₀)` factors `f`
through `T∩F₀⊆T∩F`.  Finite direct sums handle arbitrary source and
target.

Every indecomposable belongs to `T` or to `F₀⊆F`.  After grouping the
Krull--Schmidt summands of a module `M`, the split sequence

```text
M_T → M_T⊕M_F → M_F
```

supplies the required exact sequence with ends in `T` and `F`.  Hence
`(T,F)` is pretorsion.  If `F₀=φ(T)`, every partner of `T` contains `F₀`
by minimality, proving equality.  The dual proof gives (2.3).  ∎

The minimum-partner hypothesis is essential for the equality assertion.
Coverage alone proves only the interval containment (2.2).

## 3. The proper Kronecker fixed halves are intervals

Continue with the conventions of Claim 68.  Claim 71 proves

```text
φ(T_∞)=P,   ψ(F_∞)=I.                               (3.1)
```

Moreover,

```text
ind A=T_∞∪P=I∪F_∞.                                 (3.2)
```

Indeed, `T_∞` contains `P₀`, every regular, and every preinjective, while
`P` supplies the positive preprojectives.  Dually, `I` supplies every
preinjective and `F_∞` supplies every preprojective and regular.  Proposition
2.1 now proves (1.1).

Thus the first equality in (1.1) is not merely a coordinate coincidence:
every submodule-closed enlargement of the minimum partner `P` is
automatically a partner of `T_∞`.

## 4. Coordinate model for `[P,mod A]`

Let

```text
Λ=P¹(k),   N̄=N₀∪{∞},   H=N̄^Λ.
```

For `h∈H` and `ε∈{0,1}`, define

```text
B(h,ε)
 =add(P∪⋃_{λ∈Λ}R(λ,≤h_λ)
        ∪({I₀} if ε=1)),                            (4.1)

U_a^ε
 =add(P∪all R∪I[≥a]
        ∪({I₀} if ε=1)),       a≥1.                 (4.2)
```

Claim 68 shows that these are exactly the members of `[P,mod A]`.  In the
non-Boolean coordinate, the `B(h,0)` form the product `H`; its top is

```text
U_∞=B((∞)_λ,0)=add(P,all R),
```

and above it is the chain

```text
U_∞<⋯<U₃<U₂<U₁.                                    (4.3)
```

The full interval is this lattice times the Boolean coordinate recording
`I₀`.  The realized middle `T_∞∩F` is obtained simply by replacing the full
preprojective class `P` in (4.1)--(4.2) by `add P₀`; this does not change
the lattice coordinates.

## 5. Complete and ordinary irreducibles

Write `e_λ` for the `λ`-coordinate vector and define

```text
d_{λ,n}(λ)=n,
d_{λ,n}(μ)=∞ for μ≠λ,          n≥0.                 (5.1)
```

The complete and ordinary irreducibles in the natural inclusion order are
exactly as follows.

| Element | Kind | Complete? | Compact / cocompact |
|---|---|---|---|
| `B(ne_λ,0)`, `n≥1` | JI | yes | yes / no |
| `P_λ=B(∞e_λ,0)` | JI | no | no / no |
| `U_a^0`, `a≥1` | JI | yes | yes / yes |
| `B(0,1)=add(P,I₀)` | JI | yes | yes / no |
| `B(d_{λ,n},1)`, `n≥0` | MI | yes | no / yes |
| `U_a^1`, `a≥2` | MI | yes | yes / yes |
| `F_∞=B((∞)_λ,1)` | MI | no | no / no |
| `U₁^0=ind A\{I₀}` | MI | yes | yes / yes |

Here

```text
P_λ=add(all P_n,all R_{λ,n}).                       (5.2)
```

### 5.1 Exhaustion

In the product `H`, a nonzero binary join-irreducible has exactly one
nonzero coordinate.  A finite value `n` gives the completely
join-irreducible `ne_λ`, while the value `∞` gives the ordinary noncomplete
limit `∞e_λ`.  Two positive coordinates split into two strict factors.

Dually, a binary meet-irreducible of `H` has exactly one finite coordinate;
these are the completely meet-irreducible cuts `d_{λ,n}`.  Two finite
coordinates can be increased separately.  The all-`∞` vector is not a
meet-irreducible of `H`, since it is its top, but after attaching the tail
(4.3) it becomes binary meet-irreducible: a meet of two finite tail elements
is still a finite tail.  It is not completely meet-irreducible because

```text
U_∞=⋂_{a≥2}U_a^0,   F_∞=⋂_{a≥2}U_a^1.             (5.3)
```

Every finite `U_a` is completely join-irreducible; those with `a≥2` are
also completely meet-irreducible in the indicated product position.  The
standard product rules

```text
JI(K×2)={(j,0):j∈JI(K)}⊔{(bottom,1)},
MI(K×2)={(m,1):m∈MI(K)}⊔{(top,0)}                  (5.4)
```

give the Boolean rows and finish the exhaustion.

### 5.2 Exact compactness and cocompactness

For every Boolean value `ε`,

```text
B(h,ε) is compact
 iff supp(h) is finite and every nonzero h_λ is finite,              (5.5)

B(h,ε) is cocompact
 iff 0<#{λ:h_λ<∞}<∞.                              (5.6)
```

Every `U_a^ε`, `a≥1`, is both compact and cocompact.  Formula (5.5) is the
finite-join criterion for the axis point hulls.  Formula (5.6) is the
finite-meet criterion for the single-coordinate cuts.  The empty finite-cut
set gives `U_∞`, which is not cocompact by (5.3); an infinite finite-cut set
cannot be enforced by a finite submeet.  These formulas agree with the
general bialgebraicity theorem of Claim 67.

## 6. Ambient fixed-`T_∞` order

The natural partner order above is inclusion of second halves.  Ambient
pretorsion order reverses it in a fixed-`T_∞` fiber.  Therefore the only
ordinary noncomplete ambient join-irreducible is

```text
(T_∞,F_∞),                                         (6.1)
```

and the only ordinary noncomplete ambient meet-irreducibles are

```text
(T_∞,P_λ),   λ∈Λ.                                  (6.2)
```

All these pairs are neither compact nor cocompact in the fixed fiber.

## 7. The dual fixed-`F_∞` interval

Under Kronecker self-duality, after reindexing `λ` by the chosen
self-duality, (4.1)--(4.2) become

```text
B^∨(h,ε)
 =add(I∪⋃_{λ∈Λ}R(λ,≤h_λ)
        ∪({P₀} if ε=1)),                            (7.1)

V_a^ε
 =add(I∪all R∪P[≥a]
        ∪({P₀} if ε=1)),       a≥1.                 (7.2)
```

They are exactly `[I,mod A]⊆L_Q(A)`.  The self-duality preserves inclusion,
so their compactness and cocompactness criteria are the same coordinate
criteria (5.5)--(5.6), not exchanged ones.  Natural inclusion agrees with
ambient order in a fixed-`F_∞` fiber.  Its only
ordinary noncomplete join-irreducibles are

```text
(I_λ,F_∞),   I_λ=add(all I_n,all R_{λ,n}),          (7.3)
```

and its only ordinary noncomplete meet-irreducible is again the central
pair

```text
(T_∞,F_∞).                                         (7.4)
```

Thus the central pair is binary join-irreducible in the fixed-`T_∞` fiber
and binary meet-irreducible in the fixed-`F_∞` fiber.

## 8. None survives at its proper-fiber placement

The central pair has both strict global decompositions

```text
(T_∞,F_∞)
 =(T_∞,mod A)∨(I,F_∞),                              (8.1)

(T_∞,F_∞)
 =(mod A,F_∞)∧(T_∞,P).                              (8.2)
```

Therefore it is neither join- nor meet-irreducible in `PT(A)`.  Likewise,

```text
(T_∞,P_λ)
 =(mod A,P_λ)∧(T_∞,P),                              (8.3)

(I_λ,F_∞)
 =(I_λ,mod A)∨(I,F_∞),                              (8.4)
```

and every displayed decomposition is strict.  Hence none of the
noncomplete limit irreducibles survives globally at its proper-fiber
placement.

This is fully compatible with Claim 71.  The underlying boundary limits do
produce global irreducibles, but transversely at the required positions:

```text
global JI: (I,mod A), (I_λ,mod A), (I,F_∞),
global MI: (mod A,P), (mod A,P_λ), (T_∞,P).         (8.5)
```

In particular, `(I,F_∞)` sits at the bottom of the fixed-`F_∞` fiber and
`(T_∞,P)` at the top of the fixed-`T_∞` fiber, so neither is a proper-fiber
irreducible there.  Global irreducibility is transverse to fixed-half
irreducibility in this limit example.

## 9. Canonical implications

- An indecomposable-covering minimum pretorsion pair has a fixed-half
  partner lattice equal to an ordinary upper interval of `L_S` or `L_Q`.
- The proper Kronecker limit halves `T_∞` and `F_∞` are interval-saturated,
  and both intervals have an explicit product-plus-tail coordinate model.
- Their only natural noncomplete JIs are the one-complete-tube limits, and
  their only natural noncomplete MI is the all-regular tail limit.
- The central pair `(T_∞,F_∞)` is irreducible in opposite senses in the two
  half-fibers but reducible in both senses globally.
- The global boundary/section theorem of Claim 71 gives the exact transverse
  relocation of every limit class; fiber irreducibility alone does not
  survive enlargement to `PT(A)`.

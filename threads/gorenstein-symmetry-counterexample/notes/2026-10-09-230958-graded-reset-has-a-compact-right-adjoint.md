# The actual reset right adjoint is compact: graded induction equals coinduction

Date: 2026-10-09T23:09:58+09:00
Agent: /root/adjoint_construction
Status: proved/agent; not independently audited or owner-checked.

This is a new adjoint computation from claim25, not an audit of that claim.

The natural multiplication pairing identifies graded induction I with
graded coinduction J on every R-module. Consequently the reset right
adjoint T^R=JGa takes P to P⟨1⟩ and preserves all finite graded projectives,
hence Perf(Gr(P)). There is no completion quotient invisible to the Fock
modules in this model.

## 1. Conventions and inherited data

Let P be the graded algebra of claim25, with

```
|x_i|=1, |y_i|=−1, |t|=0,
y_i x_j=δ_ij,
t=x₁t y₁+x₁²y₂²+x₂²y₁²+x₂x₁y₁y₂.
```

Its degree-zero algebra is R. Write

```
e=1−x₁y₁−x₂y₂,
p_m=x₁^m y₁^m  (m≥0),  p_0=1.
```

The internal shift convention is `(M⟨j⟩)_d=M_(d+j)`.
All derived suspensions below, when mentioned, are external suspensions
of complexes in the ordinary abelian category Gr(P).

For a word α, x_α prepends α and y_α removes it in reverse operator order,
so y_α x_β=δ_(α,β) for words of equal length. Claim25 supplies the graded
pieces and the adjunctions

```
I=P⊗_R−  ⊣  a=(degree zero)  ⊣  J,
J(Y)_j=Hom_R(P_(−j),Y),
aI=aJ=Id.
```

The right action on the argument gives the left P-action on J:
for homogeneous c∈P_l and f∈J(Y)_j,

```
(c f)(b)=f(bc),  b∈P_(−j−l).
```

## 2. A natural isomorphism I≅J on all modules

Define for every left R-module Y a degree-preserving map

```
Φ_Y:P⊗_R Y -> J(Y),
Φ_Y(a⊗y)(b)=(ba)y,
```

where a∈P_j and b∈P_(−j), so ba∈R. The map is balanced and natural in
Y. It is P-linear because

```
Φ_Y(ca⊗y)(b)=(bca)y=(c·Φ_Y(a⊗y))(b).
```

It remains to prove that each homogeneous component is bijective.

For j≥0, P_j is a free right R-module with basis x_α, |α|=j, and
P_(−j) is a free left R-module with basis y_α. The pairings
y_α x_β=δ_(α,β) give the inverse

```
f |-> Σ_(|α|=j) x_α⊗f(y_α).
```

For j=−m<0, choose α=1^m and put p=p_m. There are module isomorphisms

```
P_(−m) -> pR,  a |-> x_α a                  (right R-modules),
P_m -> Rp,     b |-> b y_α                  (left R-modules).
```

Their inverses are r↦y_αr and r↦r x_α. Hence both
P_(−m)⊗_R Y and Hom_R(P_m,Y) identify with pY. Directly, the inverse
of Φ in this degree is

```
f |-> y_α⊗f(x_α).
```

Indeed f(x_α)∈pY, and for every b∈P_m the identity
b=(b y_α)x_α gives f(b)=(b y_α)f(x_α). Conversely

```
y_α⊗(x_α a)y=(y_αx_αa)⊗y=a⊗y.
```

Therefore Φ is an isomorphism of graded P-modules for every Y:

```
I ≅ J.                                                   (1)
```

This is an explicit multiplication-pairing isomorphism, not a conclusion
drawn from matching dimensions or Euler pairings. It does not require Y
to be finite-dimensional.

## 3. The right adjoint on the regular module and every internal shift

Let H be the exact compression for R≅k×M₂(R), and G its exact right
adjoint. Write φ:R->p_1Rp_1 for the corner isomorphism φ(r)=x₁r y₁.
Then G(R)=Rp_1, and more generally

```
G(Rp_m)=Rp_(m+1).
```

The reset and its right adjoint are

```
T=IHa,       T^R=JGa≅IGa.
```

Consequently

```
T^R(P)=I(Rp_1)=Pp_1≅P⟨1⟩.                              (2)
```

The last graded isomorphism uses multiplication by x₁ and y₁: as an
unshifted map Pp_1->P, multiplication on the right by x₁ has degree +1,
so it becomes degree zero into P⟨1⟩; its inverse multiplies by y₁.

For j≥0, P_j≅Rp_j as left R-modules. For j=−m<0, P_j is left-free
of rank 2^m. Thus the complete formula is

```
T^R(P⟨j⟩) ≅ P⟨j+1⟩                  if j≥0,
T^R(P⟨j⟩) ≅ P⟨1⟩^(2^(−j))            if j<0.           (3)
```

Each is a finite graded projective. Since finite graded projectives are
summands of finite sums of P⟨j⟩, the exact functor T^R preserves all finite
graded projectives and therefore all graded perfect complexes. The same
is true of T, whose corresponding formulas are

```
T(P⟨j⟩) ≅ P⟨j−1⟩                    if j≥1,
T(P⟨j⟩) ≅ P^(2^(1−j))                 if j≤0.
```

On the Fock projectives F_n=Pe⟨n⟩ with n≥0 one has

```
T^R(F_n)=F_(n+1).
```

For n<0, degree zero of F_n is zero, so both T(F_n) and T^R(F_n) vanish.

## 4. The actual counit and its split complement

Under the composite adjunction of claim25,

```
TT^R≅Ia,
```

and its counit is the multiplication map

```
ε_M:P⊗_R M_0 -> M,   a⊗m |-> am.                       (4)
```

The isomorphism (1) also gives a natural retraction of (4). The unit
M->J(aM) sends a homogeneous m of degree j to the function

```
b |-> bm,  b∈P_(−j).
```

Composing with Φ_(aM)^(-1) gives a map M->I(aM). On an element a⊗m
already in I(aM), the multiplication pairing makes this composite the
identity. Thus (4) is split injective on every graded module.

On P⟨j⟩ with j≥0, (4) is an isomorphism. On a negative shift
P⟨−m⟩, m>0, its domain is P^(2^m) and its complement is explicit:

```
P⟨−m⟩ ≅ P^(2^m) ⊕ ⊕_(r=1)^m (Pe⟨−r⟩)^(2^(m−r)).    (5)
```

This follows by iterating the graded decomposition

```
P≅Pe⊕P⟨1⟩².
```

The natural map (4) selects the first summand in (5), because it is the
submodule generated by degree zero, whereas every remaining Fock summand
has degree zero equal to zero. Every summand of the complement is killed
by T. This recovers the eventual-counit statement on projective generators
with the actual map and complement visible.

In particular there is no extra quotient completion in (2) or (3). The
comparison I(GR)->J(GR) is exactly the isomorphism Φ_(GR), not a proper
inclusion with a quotient invisible to the Fock tests.

## 5. A usable interface for staged enlargements

The construction now supplies the following exact package without asking
for a complete ordinary realization at this stage:

* A compact category D=Perf(Gr(P)) presented through the finite graded
  algebra P, with internal grading distinct from external suspension.
* Exact endofunctors T and T^R on D, together with their specified
  adjunction. The right adjoint is compact-preserving by (3).
* The actual counit ε:TT^R->Id, identified with (4), and the uniform
  identity that T applied to ε is an isomorphism. Equivalently, T kills
  the entire counit-defect functor cone(ε).
* Compact projective witnesses F_n, with T(F_0)=0,
  T(F_(n+1))=F_n and T^R(F_n)=F_(n+1), including the displayed maps and
  the explicit decompositions of the regular shifts.

For a later enlargement it is enough to transfer the needed parts of
this package in stages. No fully faithful functor on the whole source
category, and no preservation of the bare class [P], should be assumed:
the finite-rank K_0 obstruction rules out those straightforward global
encodings. Witnesswise complexes with cancelling Euler classes remain
available inputs.

The load-bearing compatibility is the adjunction map, rather than the
forward orbit alone. Concretely, at a finite-dimensional ordinary stage C
of finite global dimension, with a bounded finite bimodule Q, put
F=Q⊗^L− and construct its actual right
adjoint and counit. It is sufficient to control the single object

```
K=cone(ε_C:F F^R(C)->C),
```

where C is the regular module of that stage. If F^b(K)=0, then the
corresponding bimodule counit is killed after b applications: evaluating
a tensor bimodule complex on C recovers that complex as a left module,
and acyclicity is detected after forgetting its right action. This gives
the intrinsic eventual-counit test on all inputs.

Thus a staged enlargement may retain this source theorem by giving a
finite collection of exact triangles expressing its new K in terms of
transferred source defect objects and explicitly controlled extra objects.
If F kills the transferred defect objects and F^b kills all the extra
objects for one finite b, exactness kills K after the larger of the
specified bounds. Such triangles must use the actual counit of the new
adjunction; objectwise orbit matches do not substitute for them.

This interface separates two independently checkable construction tasks:
transport the chosen cancelling witness complexes and their forward maps,
and give the finite nilpotence certificate for the new regular counit
defect. Further ordinary-algebra enlargement can then use the campaign's
existing dual-regular evaluation criteria. The present theorem provides
the compact adjoint ingredient; it does not impose a final algebra size
bound or assert that those later transfers have already been built.

## 6. What this changes, and what it does not

The genuine graded reset has a compact-preserving right adjoint. A failure
of compactness in an ordinary weight-marker model is therefore a limitation
of that marker encoding, not an intrinsic failure of the claim25 adjunction.

This does not furnish a finite-dimensional ordinary base. The category of
graded perfect P-modules has infinite-rank K_0, detected by the orthogonal
Fock projectives. The finite-base algebraic-unit and global-intertwining
obstructions remain applicable to the proposed finite encodings. Their
finite-rank hypotheses do not apply to this graded category.

No algebra-engine computation is used in this adjoint calculation.

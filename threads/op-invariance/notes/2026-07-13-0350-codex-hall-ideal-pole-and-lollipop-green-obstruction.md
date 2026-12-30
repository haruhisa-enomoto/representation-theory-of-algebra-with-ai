Date: 2026-07-13 03:50 JST
Agent: codex
Type: proof

# Full Hall data recovers the OP rank as an ideal-quotient pole, but the coordinate locus and the lollipop Green defect remain

## Outcome

There is a sharper finite-field Hall reformulation of OP than the coordinate
coideal dictionary in
`2026-07-11-1634-hall-coideal-antipode-obstruction.md`.

For every finitary representation-finite module category, Green's diagonal
pairing turns a quotient-closed coordinate coideal into the orthogonal
complement **coordinate right ideal** of the ordinary Hall algebra, and turns a
submodule-closed coordinate coideal into a coordinate left ideal.  Moreover,
if `J_C` is this ideal, then

```text
Hilb(H_A/J_C;z) = product_(X in C) (1-z^length(X))^(-1).       (0.1)
```

Consequently `|C|` is exactly the pole order at `z=1`.  Thus the standard Hall
antipode, whenever it exists, does preserve the OP rank statistic: it preserves
the Hilbert series of the ideal quotient.  The earlier statement that the Hall
grading is simply the wrong grading can be refined.  The grading can recover
the right number; what the antipode fails to preserve is precisely the
**Krull--Schmidt coordinate locus** among all one-sided ideals.

Two sharp tests show that this refinement does not yet prove OP.

1. In hereditary `A2`, two quotient-closed states prove that no fixed
   module-basis term order can repair the antipode by taking a Groebner initial
   ideal.  This obstruction embeds in each arm of the mandatory hereditary
   `A3` fork and in every hereditary `D4` orientation.
2. In the `x^3` lollipop, the standard Green bialgebra is unavailable for an
   exact numerical reason, not merely because the literature assumes
   heredity.  In the extension-closed `k[x]/(x^3)` corner, multiplicativity of
   the normalized subobject coproduct fails by exactly

   ```text
   -(Q-1)/Q                                                   (0.2)
   ```

   on one displayed tensor coefficient.  The degree-two identity first forces
   every possible `K_0`-bicharacter twist on the simple direction to be
   trivial, so (0.2) cannot be repaired by the usual Green/Euler twist.

This is a sharp obstruction, not a proof or refutation of OP.  A Hall
continuation now has a precise target: a state-dependent nonlinear degeneration
of antipode ideals, or a genuinely higher coproduct correcting (0.2).  A fixed
PBW/Groebner initial operation and the standard Green/derived-Hall packages do
not supply it.

## 1. Hall pairing and coordinate one-sided ideals

Let `k=F_Q`, let `A` be representation-finite, and let `H_A` have basis `u_M`
over the isomorphism classes of finite right `A`-modules.  Put

```text
u_M * u_N = sum_L g^L_(M,N) u_L,                            (1.1)
```

where `g^L_(M,N)` is the number of submodules `N' <= L` with
`N' isomorphic to N` and `L/N' isomorphic to M`.  This multiplication is
associative for every finitary abelian category.  Write `a_M=|Aut(M)|` and
equip `H_A` with the diagonal form

```text
(u_M,u_N)_G = delta_(M,N)/a_M.                              (1.2)
```

Define the normalized exact-sequence coproduct

```text
delta_G(u_L) = sum_(M,N) (a_M a_N/a_L) g^L_(M,N)
                         u_M tensor u_N.                    (1.3)
```

No hereditary hypothesis is needed for the following adjointness: it is an
immediate coefficient calculation that

```text
(u_M*u_N,u_L)_G = (u_M tensor u_N,delta_G(u_L))_G.           (1.4)
```

The usual Riedtmann--Peng presentation and Green pairing are recorded, in the
hereditary convention used for the Hopf structure, in Xiao--Xu--Zhao,
*Ringel--Hall algebras beyond their quantum groups I*, local TeX
`references/items/arxiv/1609.03678/source/arxiv.tex`, lines 225--260.  Here
(1.3)--(1.4) are simply taken as the normalized incidence coproduct and its
tautological diagonal adjoint, so they remain valid without heredity.

For `C subset ind A`, define

```text
V_C = span{u_M : M in add C},
J_C = span{u_M : M notin add C} = V_C^perp.                 (1.5)
```

### Theorem 1.1 (Hall ideal dictionary)

With quotient first and subobject second in (1.3),

```text
C quotient-closed  <=>  J_C * H_A subset J_C,
C submodule-closed <=>  H_A * J_C subset J_C.               (1.6)
```

Thus quotient-closed states correspond to coordinate right ideals and
submodule-closed states to coordinate left ideals.

### Proof

If `C` is quotient-closed, then

```text
delta_G(V_C) subset V_C tensor H_A.                         (1.7)
```

For `x in J_C`, `y in H_A`, and `v in V_C`, equations (1.4) and (1.7) give

```text
(x*y,v)_G = (x tensor y,delta_G(v))_G = 0.
```

Hence `x*y in V_C^perp=J_C`.  Conversely, if a quotient `L ->> M` with
`L in add C` has `M notin add C`, then `u_M in J_C` and, for its kernel `N`,

```text
(u_M*u_N,u_L)_G = g^L_(M,N)/a_L != 0.
```

This contradicts the right-ideal condition.  This converse uses quotients of
arbitrary direct sums exactly as OP requires.  The submodule/left-ideal
statement is the same proof in the second tensor factor.  QED.

## 2. The OP exponent is a Hilbert-series pole

Grade modules by composition length.  Since `A` is representation-finite,
every graded piece of `H_A` is finite-dimensional.  Krull--Schmidt gives a
vector-space basis of `H_A/J_C` indexed by multiplicity vectors
`(m_X)_(X in C)`.  Therefore

```text
Hilb(H_A/J_C;z)
 = sum_(M in add C) z^length(M)
 = product_(X in C) (1-z^length(X))^(-1).                  (2.1)
```

Each factor has a simple pole at `z=1`, so

```text
ord_pole_(z=1) Hilb(H_A/J_C;z) = |C|.                     (2.2)
```

Combining Theorem 1.1 and (2.2) yields the exact finite-field reformulation

```text
R_Q(A;t) = sum_(coordinate right ideals J_C)
             t^(ord_pole Hilb(H_A/J_C)),

R_S(A;t) = sum_(coordinate left ideals J_C)
             t^(ord_pole Hilb(H_A/J_C)).                  (2.3)
```

This retains the full Hall support and also recovers the correct OP grading.

Suppose now that `H_A` has a composition-length-graded antipode `S`, as in the
hereditary Green--Xiao setting.  Since `S` is an anti-automorphism, it sends
every right ideal to a left ideal.  Since it is graded and invertible,

```text
Hilb(H_A/J;z) = Hilb(H_A/S(J);z).                          (2.4)
```

Thus the antipode gives a pole-order-preserving bijection between **all** right
and left ideals in its domain.  OP asks whether the numbers remain equal after
intersecting both sides with the Krull--Schmidt coordinate locus.  The next
section shows why neither support nor a fixed initial degeneration performs
that intersection.

As a simple sufficient criterion, any graded Hall anti-automorphism which
permutes module basis vectors up to nonzero scalars proves OP immediately via
(1.6).  Exact self-dualities give examples of this criterion, but this is only
the familiar self-opposite case and not a general mechanism.

## 3. Fixed Hall--Groebner degeneration fails already in `A2`

Use right modules for `1 -> 2` and write

```text
a=S1,  b=S2,  x=M12,  s=a direct-sum b,
0 -> b -> x -> a -> 0.                                   (3.1)
```

In the standard extended twisted Hall Hopf algebra, after suppressing the
common torus factor in the homogeneous degree `(1,1)`, the fully summed
antipode is

```text
Sbar(u_s) = Q^(-1)(u_s+u_x),
Sbar(u_x) = Q^(-1)((Q-1)u_s-u_x).                         (3.2)
```

These all-`Q` formulas and direct flag checks over `F_2,F_3` are recorded in
`2026-07-11-1702-hall-antipode-final-support.md` and
`data/op-invariance/hall_antipode_small.json`.

Consider the two quotient-closed states

```text
C_1={a,b},             C_2={a,x}=ind Fac(x).              (3.3)
```

Their coordinate right ideals have degree `(1,1)` parts

```text
(J_(C_1))_(1,1) = span(u_x),
(J_(C_2))_(1,1) = span(u_s).                              (3.4)
```

Both images in (3.2) are mixed lines with both coordinates nonzero.  Fix any
term order on the module basis in this degree.

- If `u_x` is leading, both initial lines are `span(u_x)`.  But `b` belongs to
  `J_(C_2)` and the antipode fixes its simple degree up to a unit.  Hence a
  coordinate target `J_D` would have `b notin D`; then `s=a+b` must lie in
  `J_D`, contradicting a degree part equal to `span(u_x)`.
- If `u_s` is leading, both initial lines are `span(u_s)`.  But neither simple
  belongs to `J_(C_1)`, so a coordinate target would contain both `a,b`; then
  `s=a+b` cannot lie in `J_D`, again a contradiction.

Equal weights leave the mixed line noncoordinate; tie-breaking gives one of
the two cases above.  We have proved:

### Proposition 3.1 (fixed initial-antipode no-go)

No fixed module-basis term order, or fixed diagonal one-parameter initial
degeneration, sends `Sbar(J_C)` to a coordinate left ideal for every
quotient-closed state `C`, already for hereditary `A2`.

The full subcategories supported on either arm of `1 -> 2 <- 3` are the same
hereditary `A2` category.  Hence Proposition 3.1 survives the mandatory `A3`
fork.  Likewise every orientation of hereditary `D4` contains such an arrow
subcategory, so it survives the mandatory branching control.  This is
stronger than merely observing that one antipode image is noncoordinate: a
single PBW/Groebner choice cannot repair all states simultaneously.

The proposition does not rule out a state-dependent nonlinear operation.
Such an operation would need an independent theorem proving both left-ideal
closure and injective aggregate counting; neither follows from the antipode.

## 4. Exact Green failure in the `x^3` lollipop

Let

```text
B = k(1 -a-> 2, x:2->2)/(a*x,x^3).                       (4.1)
```

The modules supported at vertex `2` form an extension-closed full abelian
subcategory equivalent to

```text
mod R,            R=k[x]/(x^3).                           (4.2)
```

Write `J_m=k[x]/(x^m)` for `m=1,2,3`, and put `S=J_1`.  We now test the
ordinary Hall multiplication and normalized coproduct (1.3) against the most
general standard Green tensor twist on this one-dimensional `K_0` direction.
If

```text
(r tensor s)(r' tensor s')
   = chi([s],[r']) (r*r') tensor (s*s'),                  (4.3)
```

where `chi` is a `K_0`-bicharacter, write
`c=chi([S],[S])`.

First,

```text
u_S*u_S = (Q+1)u_(S^2)+u_(J_2),                          (4.4)
```

and

```text
a_S=Q-1,
a_(S^2)=|GL_2(Q)|=Q(Q-1)^2(Q+1),
a_(J_2)=Q(Q-1).                                          (4.5)
```

The coefficient of `u_S tensor u_S` in the coproduct of (4.4) is therefore

```text
(Q+1) * [(Q-1)^2(Q+1)/a_(S^2)]
  + [(Q-1)^2/a_(J_2)]
= (Q+1)/Q + (Q-1)/Q
= 2.                                                      (4.6)
```

On the other hand, `delta_G(u_S)=u_S tensor 1+1 tensor u_S`, so the same
coefficient in `delta_G(u_S)^2` under (4.3) is `1+c`.  Multiplicativity forces

```text
c=1.                                                       (4.7)
```

Since `K_0(R)=Z[S]`, the bicharacter is now trivial on the whole corner.

It remains to show that the untwisted identity fails.  Embed (4.2) in the
hereditary category of all finite-dimensional nilpotent `k[x]`-modules.  Its
Euler form is zero and Green multiplicativity holds with the trivial tensor
twist.  In that ambient category,

```text
u_(J_2)*u_(J_2)
```

has exactly one additional middle-term type not annihilated by `x^3`, namely
`J_4`, and

```text
g^(J_4)_(J_2,J_2)=1.                                     (4.8)
```

All other total-length-four middle terms have Jordan blocks of size at most
three and hence belong to `mod R`.  Coproducts of objects in `mod R` agree
with their ambient coproducts.  Therefore

```text
delta_R(u_(J_2)*_R u_(J_2))
 = delta_ambient(u_(J_2)*u_(J_2))-delta_ambient(u_(J_4)).  (4.9)
```

For the coefficient `u_(J_2) tensor u_(J_2)`, the tensor-square product of
`delta(u_(J_2))` is unchanged by truncation: every multiplication producing
the target `J_2` stays inside `mod R`.  But the submodule `J_2 <= J_4` with
quotient `J_2` is unique, and

```text
a_(J_m)=(Q-1)Q^(m-1).
```

Hence the coefficient of `u_(J_2) tensor u_(J_2)` in
`delta_ambient(u_(J_4))` is

```text
(a_(J_2)^2/a_(J_4)) g^(J_4)_(J_2,J_2)
 = [(Q-1)^2 Q^2]/[(Q-1)Q^3]
 = (Q-1)/Q.                                               (4.10)
```

Combining (4.7)--(4.10) proves

```text
[u_(J_2) tensor u_(J_2)]
 ( delta_R(u_(J_2)*_R u_(J_2))
   - delta_R(u_(J_2))*delta_R(u_(J_2)) )
 = -(Q-1)/Q != 0.                                        (4.11)
```

### Proposition 4.1 (lollipop Green obstruction)

For every finite field, the ordinary Hall multiplication and normalized
exact-sequence coproduct of the `x^3` lollipop cannot be made into a Green
bialgebra by any `K_0`-bicharacter tensor twist.  The obstruction already lies
in its extension-closed `k[x]/(x^3)` corner and is the exact coefficient
(4.11).

Xiao--Xu--Zhao state the Hall product, coproduct, Hopf pairing, and Green
compatibility for the hereditary category `mod kQ` at local TeX lines
214--260 and the antipode at lines 280--313.  Proposition 4.1 explains
concretely why that Hopf package does not extend to this mandatory
nonhereditary control by merely choosing another Euler twist.

## 5. Derived and higher Hall verdict

The exact ideal dictionary and pole formula survive for every
representation-finite algebra because they need only Hall associativity,
incidence coassociativity, and the diagonal adjunction (1.4).  What does not
survive is the anti-automorphism exchanging handedness.

Toën's derived Hall construction does not fill this slot as defined: it
constructs an associative unital algebra, not a coproduct or antipode.  This
is explicit in *Derived Hall Algebras*, local TeX
`references/items/arxiv/math-0501343v4/source/d-hall.tex`, lines 48--61 and
500--522.  The hereditary root/complex doubles checked in
`2026-07-11-1702-hall-antipode-final-support.md` retain the hereditary input.
Proposition 4.1 adds that even before coordinate support is considered, the
ordinary module-heart Green identity has a nonzero `Ext^2`-boundary defect in
the lollipop.

One could try to correct (4.11) by a higher coproduct whose additional term
remembers the omitted ambient `J_4` or, intrinsically, the corresponding
higher extension.  But such an operation must then also:

1. act on the module-heart coordinate ideals from Theorem 1.1;
2. exchange right and left ideals;
3. preserve the pole order (2.2); and
4. overcome the fixed-initial obstruction of Proposition 3.1 on hereditary
   `A3` and `D4`.

No standard antipode, Green pairing, Toën multiplication, or fixed PBW
initial operation supplies these four properties.  A future Hall route should
therefore start with an explicit higher coproduct and verify (4.11) as its
first coherence equation, rather than invoke derived Hall machinery by name.

## Proposed ledger changes

1. Record Theorem 1.1 and the pole formula (2.1)--(2.3): OP is the equality,
   by ideal-quotient pole order, of Krull--Schmidt coordinate right and left
   ideals of the full finite-field Hall algebra.  This repairs the earlier
   grading objection: an antipode preserves the right rank statistic, but not
   the coordinate locus.
2. Record Proposition 3.1 as the fixed Hall--Groebner obstruction.  The two
   quotient-closed `A2` states `{a,b}` and `{a,x}` exclude every fixed
   module-basis term order; the obstruction embeds in the mandatory `A3` fork
   and hereditary `D4`.
3. Record Proposition 4.1 as the exact nonhereditary Green obstruction.  In
   the `k[x]/(x^3)` corner of the lollipop, every `K_0`-bicharacter is first
   forced to be trivial and multiplicativity then fails by `-(Q-1)/Q` on
   `u_(J_2) tensor u_(J_2)`.
4. Narrow a higher-Hall continuation to an explicit state-dependent or higher
   coproduct construction satisfying the four tests in Section 5; the named
   standard packages do not provide it.
5. Convention control for the mandatory direct-sum quotient: in hereditary
   `A3`, `1 -> 2 <- 3`, put
   `C_0={a=S1,c=S3,x=M12,y=M23}`.  With quotient first and subobject second,
   the diagonal-kernel sequences
   `0 -> b=S2 -> x+y -> t=M123 -> 0` contribute
   `(Q-1) u_t*u_b`-coefficient on `u_(x+y)`.  Thus `u_t in J_(C_0)` but
   `u_t*u_b notin J_(C_0)`, since `x+y in add C_0`.  Equivalently
   `delta_G(u_(x+y))` has the nonzero term
   `((a_t a_b/a_(x+y))(Q-1)) u_t tensor u_b`, whose first factor is outside
   `V_(C_0)`.  This explicitly detects the quotient of a direct sum which the
   `Q=1` specialization erased; no single-summand closure test has been used.
6. The surviving support-size statistic can equally be called the graded
   trace of the length-scaling operator on `H_A/J_C`:
   `Tr(z^length | H_A/J_C)=Hilb(H_A/J_C;z)`.  A graded antipode preserves this
   entire trace, not only its pole order.  The pole order is `|C|`, while the
   plethystic logarithm is `sum_(X in C) z^length(X)`; neither makes the
   antipode image coordinate in the A2/A3/D4 tests.
7. A torus-localization variant is also blocked at the same `A2` fork.  If a
   diagonal Hall-algebra automorphism has `u_M`-weight `lambda_M`, then
   `u_a*u_b=u_(a+b)+u_x` forces
   `lambda_(a+b)=lambda_x=lambda_a lambda_b`.  Hence every diagonal
   algebraic torus preserving Hall multiplication acts with the same character
   on the decomposable `a+b` and the indecomposable extension `x`.  The
   Krull--Schmidt coordinate ideals are therefore not the isolated fixed locus
   of a Hall-automorphism torus; ordinary torus/Euler-characteristic
   localization cannot select them.  This obstruction again embeds in the
   A3 fork and D4.
8. Scope warning: for a general nonhereditary `A`, Sections 1--2 use an
   associative Hall **algebra** and its separately coassociative normalized
   incidence **coalgebra**, adjoint under (1.2); they are not asserted to form
   a bialgebra, and no antipode is invoked.  Antipodes enter only under the
   explicit hereditary Green--Xiao hypothesis.  Fang--Gorsky, *Exact
   structures and degeneration of Hall algebras*, constructs associated
   graded **algebras** for smaller exact structures (local TeX
   `references/items/arxiv/2005.12130v1/source/main.tex`, lines 303--325 and
   864--899); it supplies no missing compatible coproduct.  In particular its
   split-exact PBW degeneration forgets precisely the nonsplit/joint quotient
   forcing which Theorem 1.1 must retain.  Proposition 4.1 is the explicit
   boundary preventing us from silently promoting this algebra degeneration
   to a lollipop Hopf object.

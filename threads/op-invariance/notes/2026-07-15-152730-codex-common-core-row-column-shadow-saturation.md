Date: 2026-07-15T15:27:30+09:00
Agent: codex
Type: proof
Strand: full-colon-conservation
Related strands: signed-incidence, annihilator-flags, common-core-pascal-current

# Common-core counts are row and column shadows of one fixed sandwich

## Outcome and status

The full-colon model has a stronger exact form than the previously recorded
fixed-point and annihilator-flag statements.  Each coordinate closure is the
whole residual saturation of its coordinate ideal, and the common closure is
the whole two-sided sandwich saturation.  Consequently, over a common core
`K`, the exact Q count is the number of distinct left shadows `U J_R`, while
the exact S count is the number of distinct right shadows `J_R V`, among raw
coordinates `R` with one fixed sandwich `U J_R V`.

This is an OP-equivalent-strength reformulation, not a conservation proof.  It
is retained because it exposes actual ring operations: idempotent-ideal
residuals, multiplication, quotient join-semilattices, and a Morita-context
boundary.  The separately certified loop corner obstruction rules out the
simplest invertible Morita/derived exchange of the two shadows, so any
successful conservation law must use a genuinely noninvertible, signed, or
nonlocal mechanism.

## 1. Idempotent-ideal residual saturation

Let `H` be a ring, let `U,V` be idempotent two-sided ideals, and let `J` be a
two-sided ideal.  Put

```text
L(J) = {x in H : Ux subset J},
D(J) = {x in H : xV subset J},
T(J) = {x in H : UxV subset J}.
```

All three are two-sided ideals.  The following identities and universal
properties hold:

```text
U L(J) = UJ,                       (1.1)
D(J) V = JV,                       (1.2)
L(D(J)) = D(L(J)) = T(J),          (1.3)
U T(J) V = UJV.                    (1.4)
```

Moreover:

- `L(J)` is the largest ideal `I` satisfying `UI=UJ`;
- `D(J)` is the largest ideal `I` satisfying `IV=JV`;
- `T(J)` is the largest ideal `I` satisfying `UIV=UJV`.

For (1.1), extensivity gives `UJ subset U L(J)`.  Conversely, write each
`u in U=U^2` as a finite sum `u=sum u_i u'_i`.  If `x in L(J)`, then
`u'_i x in J`, so `ux` belongs to `UJ`.  If an ideal `I` has `UI=UJ`, then
`Ux subset J` for every `x in I`, proving `I subset L(J)`.  This proves
(1.1) and its maximality statement; (1.2) is dual.

The membership descriptions immediately give (1.3).  For (1.4), one
inclusion follows from `J subset T(J)`.  For the reverse inclusion, expand
both outside factors using `U=U^2` and `V=V^2`: each term `uxv` with
`x in T(J)` becomes a sum of terms

```text
u_1 (u_2 x v_2) v_1,
```

whose middle factor lies in `J`.  Thus `U T(J) V subset UJV`.  Finally, if
`UIV=UJV`, then `UxV subset J` for every `x in I`, so `I subset T(J)`.

An immediate consequence is the exact equivalence

```text
T(J)=T(J')  iff  UJV=UJ'V,                              (1.5)
```

and its one-sided analogues for `L,D` and `UJ,JV`.

## 2. Full recovery of the coordinate closures

Use the costable Auslander setup of
`2026-07-15-132705-codex-coordinate-wall-cross-absorption-by-full-colons.md`:

```text
H = Gamma/Gamma i Gamma,
J_R = H e_R H,
U = H a H,
V = H b H.
```

The cited theorem proves

```text
c(R)=supp_idem L(J_R),          d(R)=supp_idem D(J_R),   (2.1)
c(A)=A iff L(J_A)=J_A,          d(B)=B iff D(J_B)=J_B.  (2.2)
```

In fact, for every raw coordinate `R`, not only for a fixed coordinate,

```text
L(J_R)=J_(cR),                  D(J_R)=J_(dR).           (2.3)
```

Indeed, set `A=cR`.  Equation (2.1) says that every primitive idempotent
indexed by `A` lies in `L(J_R)`, hence `J_A subset L(J_R)`.  Since
`J_R subset J_A`, monotonicity and (2.2) give

```text
L(J_R) subset L(J_A)=J_A.
```

This proves the first equality in (2.3), and the second is dual.  Combining
(1.3), (2.3), and the already proved commutation `cd=dc=j` gives

```text
T(J_R)=L(D(J_R))=D(L(J_R))=J_(jR).                     (2.4)
```

Because coordinate ideals have exactly their indicated primitive-idempotent
support, (1.1)--(1.5) and (2.3)--(2.4) yield

```text
cR=cS  iff  UJ_R=UJ_S,
dR=dS  iff  J_RV=J_SV,
jR=jS  iff  UJ_RV=UJ_SV.                               (2.5)
```

Thus the three closure relations are precisely equality of a left shadow, a
right shadow, and a sandwich shadow.

## 3. The fixed-sandwich shadow theorem

Fix a common core `K` and its raw fiber

```text
F_K={R subset Omega : jR=K},       W_K=UJ_KV.
```

By (2.5), every `R in F_K` satisfies

```text
UJ_RV=W_K.                                                (3.1)
```

The image of `R -> cR` is exactly the exact Q fiber over `K`, and the image
of `R -> dR` is exactly the exact S fiber.  Applying (2.5) therefore gives

```text
a_Q(K) = #{ UJ_R : R in F_K },
a_S(K) = #{ J_RV : R in F_K }.                           (3.2)
```

The graded statement is equally exact: the degree of a left shadow is
`|supp_idem L(J_R)|=|cR|`, and the degree of a right shadow is
`|supp_idem D(J_R)|=|dR|`.  Hence Pascal row neutrality is equality of the
degree profiles of the two shadow sets in (3.2), while total neutrality is
equality of their cardinalities.  Both remain target-strength open claims.

There is additional algebraic structure absent from a bare recounting.  The
fiber `F_K` is closed under unions, coordinate ideals satisfy
`J_(R union S)=J_R+J_S`, and therefore both shadow maps are join
homomorphisms:

```text
UJ_(R union S)=UJ_R+UJ_S,
J_(R union S)V=J_RV+J_SV.                               (3.3)
```

Thus the exact Q and S fibers are the two finite quotient join-semilattices
of the same raw join-semilattice obtained from the kernels of left and right
shadowing.  Their cardinality equality is not formal for arbitrary closure
data, but (3.3) supplies a concrete setting in which noninvertible adjunction,
semigroup, or signed-incidence tools can act.

## 4. Why inverse cell volume appeared

The left-shadow fiber through `R` is exactly the Boolean `c`-cell through
`cR`; if `A=cR`, its size is

```text
2^(|A|-|ex_c(A)|).
```

Therefore ordinary image counting gives

```text
a_Q(K)
 = sum_(R in F_K) 2^(-|cR|+|ex_c(cR)|),                 (4.1)
```

and dually

```text
a_S(K)
 = sum_(R in F_K) 2^(-|dR|+|ex_d(dR)|).                 (4.2)
```

So the inverse-volume formula is not yet a new probability conservation law;
it is the standard `1/|fiber|` formula for the cardinality of the image of
the two shadow maps.  In particular, the loop Hall obstruction to a
raw-point-supported fractional matching remains decisive against a local
stochastic proof.

## 5. Boundary of this route

The permanent loop calculation in
`2026-07-15-152144-codex-loop-boundary-corners-not-morita-or-derived-equivalent.md`
shows that `aHa` is a hereditary A3-fork algebra while `bHb=k^3`; their
Coxeter characteristic polynomials differ.  Hence neither an invertible
boundary bimodule nor a boundary-preserving two-sided tilting complex can
universally exchange the left and right shadows.  The shadow theorem should
therefore not be pursued through boundary tilting without a genuinely new
noninvertible mechanism.

The live tool-bearing forms are instead:

- a signed relation between the two quotient join-semilattices in (3.3);
- a noninvertible adjunction or Morita-context index for the fixed sandwich
  `W_K`;
- an incidence cancellation on full shadow packets rather than a pointwise
  raw-state coupling.

No such conservation is proved here.

## Proposed ledger changes

- Extend the full-colon/common-core package with `proved/agent`: full residual
  recovery `L(J_R)=J_(cR)`, `D(J_R)=J_(dR)`, and fixed-sandwich recovery
  `T(J_R)=J_(jR)` for every raw coordinate.
- Record the exact shadow count formulas (3.2), explicitly as a tool-bearing
  O12-equivalent reformulation rather than completion: row/total neutrality
  remain open.
- Record that the inverse-cell-volume formula is image counting, not by
  itself a stochastic conservation mechanism, and retain the loop Hall and
  boundary-corner obstructions against local/invertible transport.

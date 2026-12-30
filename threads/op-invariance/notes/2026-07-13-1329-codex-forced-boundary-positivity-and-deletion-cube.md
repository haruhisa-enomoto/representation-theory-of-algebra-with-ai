Date: 2026-07-13 13:29 JST
Agent: codex
Type: proof

# Forced simple-injective boundaries: positive packet defect and the exact deletion-cube criterion

## 0. Outcome

The boundary-moment residue in
`2026-07-13-1255-codex-general-rejective-packet-trace-horn-theorem.md`
has a rigid one-sided form when the Q boundary consists of simple injectives.
It is not merely an arbitrary marked refinement.

Let `E` be a finite set of pairwise nonisomorphic simple injective residual
modules.  If one forgets the `E` coordinates of a quotient-closed base, then
all bases over the same projected core form a **principal Boolean filter**

```text
{U subset E : m(C) subset U}                            (0.1)
```

for one uniquely forced subset `m(C)`.  This follows solely from injectivity,
intersection closure, and the arbitrary-direct-sum Fac criterion.

For the isolated A3 four-point packet and the D4 nine-point support packet,
this structure has a decisive consequence.  Condition the packet transfer on
`|m(C)|=s`.  Its normalized Q multiplier is `K_s`.  The previously proved
semisimple compensation is `K_0=h` for A3 and `K_0=g` for D4.  Direct
calculation gives

```text
A3:  K_1-h = q(1+q+q^2),
     K_2-h = q(3+3q+2q^2);                              (0.2)

D4:  K_s-g is a nonzero polynomial in N[q]
     for s=1,2,3.                                       (0.3)
```

Therefore, for any actual boundary-separated attachment having the same Q
packet fibers and a base-independent S packet factor `h` or `g`, over an OP
residual algebra `B`,

```text
R_Q(A;q)-R_S(A;q) is coefficientwise nonnegative,
and it is zero iff every boundary injective is projective.       (0.4)
```

In a split basic algebra a simple projective-injective is an isolated
semisimple block.  Thus an Iyama/Nakayama support pairing cannot compensate a
nontrivially forced simple-injective boundary while leaving the local A3/D4
packet tables unchanged.  Any successful nonserial attachment must add new
packet vertices or new mixed trace/joint-kernel clauses.  This explains why
continuing an A3 arm changes the `2 x 2` packet into a larger rectangle, as in
`2026-07-13-1326-codex-general-rectangle-rejective-transfer-theorem.md`.

There is also an exact general sufficient criterion.  Boolean inversion turns
any finite boundary-moment transfer into a signed linear combination of
profiles of vertex-deleted quotient algebras.  Matching these two signed
**deletion cubes** by explicit opposite/Morita equivalences proves OP
noncircularly.  Nakayama support bijections alone do not provide such a cube
matching: the hereditary A3 and D4 controls already have vertex-deletion
profiles of different degrees.

The old facts that simple-injective avoidance is a vertex quotient, and that
simple projectives are free Q coordinates, are not claimed as new here.  The
new content is the principal-filter packet assembly, the strict A3/D4
positivity theorem, and the exact signed deletion-cube matching criterion.

Modules are finite right modules.  The categorical statements hold for Artin
algebras; the explicit A3/D4 polynomials use the split packets from the cited
notes and are valid over every field in those realizations.

## 1. Simple injectives give principal-filter Q boundary fibers

Let `B` be representation-finite and let

```text
E={I_1,...,I_e} subset ind B                            (1.1)
```

consist of pairwise nonisomorphic simple injective modules.  Put

```text
K_E={C=D-E : D in L_Q(B)}.                              (1.2)
```

Thus different closed bases may have the same projected core `C`.

### Lemma 1.1 (adding a simple injective is Q-safe)

If `D` is quotient-closed and `I` is simple injective, then
`D union {I}` is quotient-closed.

Indeed, take an epimorphism from an object of `add(D union {I})` onto an
indecomposable `Y`.  A nonzero component `I -> Y` is monic because `I` is
simple, and it splits because `I` is injective.  Hence for `Y` indecomposable
and `Y not isomorphic to I` every such component is zero.  The epimorphism
then comes entirely from `add D`, so `Y in D`; if `Y=I`, it was explicitly
adjoined.  This proof uses arbitrary finite direct sums.

### Proposition 1.2 (forced-minimum decomposition)

For every `C in K_E`, there is a unique subset `m(C) subset E` such that

```text
{U subset E : C union U in L_Q(B)}
   ={U subset E : m(C) subset U}.                       (1.3)
```

Proof.  The fiber is nonempty by definition of `K_E`.  Lemma 1.1 makes it an
up-set of the Boolean lattice.  Intersections of quotient-closed
subcategories are quotient-closed, so it is also closed under intersections.
Its finite intersection is therefore a member and is its unique minimum.
Every superset of that minimum belongs by Lemma 1.1.  QED.

The residual profile consequently has the exact decomposition

```text
R_Q(B;q)
 =sum_(C in K_E) q^(|C|+|m(C)|)(1+q)^(e-|m(C)|).       (1.4)
```

This is strictly more informative than the avoidance inclusion-exclusion
formula: it identifies the actual nonuniform boundary fibers before any
signed cancellation.

### Lemma 1.3 (when every forced minimum is empty)

All `m(C)` are empty if and only if every member of `E` is projective.

If `I in E` is not projective, its indecomposable projective cover
`P ->> I` has `P notin E`.  The quotient closure of `{P}` projects to a core
containing `P`; every closed base over that core must contain `I`, so its
minimum is nonempty.

Conversely, a simple projective `P` is a free Q coordinate.  Removal is safe:
an epimorphism onto an absent `P` splits and would make `P` a direct summand
of the source.  Addition is safe as well: if

```text
tr_D(Y)+tr_P(Y)=Y
```

for an indecomposable `Y`, then `Y/tr_D(Y)` is a sum of copies of the
projective simple `P`; the quotient sequence splits.  Thus either `Y=P` or
`tr_D(Y)=Y`.  This again treats arbitrary direct sums.  Applying the argument
to every member of `E` gives a full Boolean product and `m(C)=empty`.

The literal dual says that simple projectives give principal-filter boundary
fibers on the S side, and that the fibers are Boolean exactly when those
simples are also injective.

## 2. General conditional packet transfer over a forced boundary

Suppose an ideal-quotient packet over `B` is boundary-separated in the exact
sense of the 1255 trace/kernel theorem: its Q restoration polynomial over a
base `D` depends only on

```text
U=D intersection E.                                    (2.1)
```

Assume further that it is symmetric on these boundary vertices, and denote
the packet polynomial by

```text
f_r(q) when |U|=r.                                      (2.2)
```

For a core with `|m(C)|=s`, summing over its principal filter gives

```text
sum_(U superset m(C)) q^|U| f_|U|(q)
 =q^s(1+q)^(e-s) K_s(q),                               (2.3)

K_s(q)=
 [sum_(r=s)^e binom(e-s,r-s) q^(r-s) f_r(q)]
 /(1+q)^(e-s).                                         (2.4)
```

Whenever the displayed quotient is a polynomial, the full Q transfer is

```text
R_Q(A;q)=sum_(C in K_E)
 q^(|C|+|m(C)|)(1+q)^(e-|m(C)|)K_|m(C)|(q).            (2.5)
```

Equations `(1.4)` and `(2.5)` are direct finite sums, not an OP assumption.
They remain valid as rational identities without the divisibility clause;
the A3/D4 conditional averages below are polynomials.

## 3. The A3 four-point packet has a strict forced-boundary defect

Use the exact fibers from
`2026-07-13-1247-codex-first-four-point-rejective-packet-calculus.md`:

```text
f_0=1+q,
f_1=(1+q)^2,
f_2=1+4q+5q^2+3q^3+q^4.                               (3.1)
```

The base-independent S packet polynomial is

```text
h=1+q+2q^2+q^3+q^4.                                    (3.2)
```

Substitution in `(2.4)` gives

```text
K_0=[f_0+2qf_1+q^2f_2]/(1+q)^2=h,

K_1=[f_1+qf_2]/(1+q)=(1+q+q^2)^2,
K_2=f_2,                                                (3.3)
```

and hence

```text
K_1-h=q(1+q+q^2),
K_2-h=q(3+3q+2q^2).                                    (3.4)
```

Both differences are nonzero members of `N[q]`.

Assume now that the exact S packet fiber is `h` over every S-closed residual
base, so that

```text
R_S(A;q)=h(q)R_S(B;q).                                  (3.5)
```

If `B` satisfies OP, equations `(1.4),(2.5)` give the exact defect

```text
R_Q(A;q)-R_S(A;q)
 =sum_(C in K_E)
   q^(|C|+s)(1+q)^(2-s)(K_s-h),
   s=|m(C)|.                                            (3.6)
```

Every summand has nonnegative coefficients, and `(3.4)` makes the sum
nonzero exactly when some `m(C)` is nonempty.  Lemma 1.3 proves:

> **Theorem 3.1 (A3 forced-boundary obstruction).**  For a
> boundary-separated A3 four-point packet with two simple-injective Q
> boundary objects and base-independent S fiber `(3.2)`, over an OP residual
> algebra, the extension satisfies OP if and only if both boundary simples
> are projective.  Otherwise `R_Q-R_S` is coefficientwise nonnegative and
> nonzero.

This is a theorem about an attachment satisfying the displayed exact packet
hypotheses.  It does not assert that every formal attachment is realizable or
representation-finite.

## 4. The D4 support packet has the same strict phenomenon

Use the four symmetric Q fibers `f_0,...,f_3` from
`2026-07-13-1258-codex-d4-central-rejective-packet-calculus.md` and the S
factor

```text
g=1+q+3q^2+3q^3+4q^4+4q^5
    +3q^6+3q^7+q^8+q^9.                                (4.1)
```

The semisimple compensation in
`2026-07-13-1301-codex-d4-third-order-boundary-moment-transfer.md` says

```text
K_0=[f_0+3qf_1+3q^2f_2+q^3f_3]/(1+q)^3=g.             (4.2)
```

The other three conditional averages are

```text
K_1=[f_1+2qf_2+q^2f_3]/(1+q)^2,
K_2=[f_2+qf_3]/(1+q),
K_3=f_3.                                                (4.3)
```

Direct simplification gives

```text
K_1-g
 =q(q^2+1)(q^2+q+1)(q^3+q+1),                         (4.4)

K_2-g
 =q(q^2+q+1)(2q^5+q^4+4q^3+4q^2+3q+3),               (4.5)

K_3-g
 =q(q+1)(3q^6+3q^5+10q^4+9q^3+15q^2+9q+7).           (4.6)
```

All coefficients are nonnegative and each polynomial is nonzero.  The same
argument as `(3.6)` proves:

> **Theorem 4.1 (D4 forced-boundary obstruction).**  For a
> boundary-separated D4 nine-point support packet with three simple-injective
> Q boundary objects and base-independent S factor `g`, over an OP residual
> algebra, OP holds for the extension if and only if all three boundary
> simples are projective.  Otherwise `R_Q-R_S` is coefficientwise
> nonnegative and nonzero.

Thus the exact third-order moment in the 1301 note has a sign: forced
simple-injective mass can only increase this Q packet transfer relative to
the semisimple/Boolean compensation.

## 5. Boolean inversion and the exact vertex-deletion cube

The forced-filter theorem is one way to organize boundary moments.  A second,
complementary organization is useful when deleted quotient algebras can be
matched geometrically.

Let `E` again be simple-injective Q boundary vertices, and let

```text
F_Q(U;q)=sum_(V subset U)c_V(q)                         (5.1)
```

be the unique Boolean Newton expansion of the packet fiber.  The 1255
transfer is

```text
R_Q(A;q)=sum_(V subset E)c_V(q)P_V^Q(B;q),              (5.2)

P_V^Q(B;q)=sum_(D in L_Q(B), V subset D)q^|D|.          (5.3)
```

For `W subset E`, put

```text
e_W=sum_(I_i in W)e_i,
B_W=B/Be_WB.                                            (5.4)
```

A Q-closed subcategory avoiding the simple injectives in `W` contains no
module supported at those source vertices: any such indecomposable has the
corresponding source simple as a quotient.  Hence its objects are exactly
the `B_W`-modules and

```text
sum_(D in L_Q(B), D intersection W=empty)q^|D|
 =R_Q(B_W;q).                                           (5.5)
```

Ordinary inclusion-exclusion in `(5.3)` gives

```text
P_V^Q(B;q)=sum_(W subset V)(-1)^|W|R_Q(B_W;q).          (5.6)
```

Substitution and interchange of finite sums yield the exact deletion-cube
formula

```text
R_Q(A;q)=sum_(W subset E)a_W(q)R_Q(B_W;q),              (5.7)

a_W(q)=(-1)^|W| sum_(V superset W)c_V(q).               (5.8)
```

The dual statement uses a set `F` of simple-projective S boundary vertices,
their quotient algebras `B_Z`, and Newton coefficients `d_V`:

```text
R_S(A;q)=sum_(Z subset F)b_Z(q)R_S(B_Z;q),              (5.9)

b_Z(q)=(-1)^|Z| sum_(V superset Z)d_V(q).               (5.10)
```

Here avoidance is dual: a module supported at a simple-projective sink has
that simple as a submodule.

> **Theorem 5.1 (noncircular deletion-cube matching).**  Suppose there is a
> bijection `sigma:2^E -> 2^F` such that
>
> ```text
> a_W(q)=b_(sigma W)(q),
> R_Q(B_W;q)=R_S(B_(sigma W);q)                         (5.11)
> ```
>
> for every `W subset E`.  Then the packet extension satisfies OP.

This is immediate from `(5.7)--(5.10)`, but it is a genuine smaller-input
criterion.  The second equality in `(5.11)` may be proved without OP for the
extension, for example by explicit Morita equivalences

```text
B_W equivalent to (B_(sigma W))^op,                    (5.12)
```

or by a known OP theorem for the smaller quotients together with an explicit
equivalence `B_W equivalent to B_(sigma W)`.  In an induction, `W=empty`
uses OP for the proper residual algebra `B`; every nonempty `W` has fewer
simple modules still.  What would be circular is merely asserting the
aggregate equality of `(5.7)` and `(5.9)` without proving `(5.11)`.

The theorem also allows a coefficient-preserving matching of terms rather
than a vertexwise bijection; `(5.11)` is the cleanest sufficient form.

## 6. Why a Nakayama support pairing does not provide `(5.11)`

Iyama's Nakayama-pair theorem gives a translation bijection between the
indecomposable AR supports

```text
s^-(X)-{X}  and  s^+(Y)-{Y}.                            (6.1)
```

It does not give a bijection of primitive idempotents, an equivalence of the
vertex quotients `(5.4)`, or compatibility for all subsets of a boundary.
The difference is already visible before any difficult packet is attached.

### A3 hostile control

For the hereditary fork

```text
1 -> 2 <- 3,                                           (6.2)
```

the two source simples are injective and the sink simple is projective.
Deleting either source leaves hereditary A2, whereas deleting the sink
leaves two semisimple vertices:

```text
source deletion: [2]_q[3]_q,        degree 3,
sink deletion:   [2]_q^2,           degree 2.           (6.3)
```

Thus no source-to-sink endpoint pairing can satisfy `(5.11)`.  If one
formally keeps the isolated A3 packet table over the two source injectives,
the defect from Theorem 3.1 is

```text
q^3(2+9q+20q^2+26q^3+20q^4+9q^5+2q^6),                (6.4)
```

strictly positive.  The naive quiver attachment is the affine square, so it
is not a representation-finite counterexample; in a finite-type continuation
the packet must enlarge or its mixed Horn table must change.

### D4 hostile control

For the hereditary D4 star with three sources and one central sink,

```text
delete the source:       hereditary A3,  profile [2][3][4],
delete two sources:      hereditary A2,  profile [2][3],
delete all sources:      k,               profile [2],
delete the central sink: k^3,             profile [2]^3. (6.5)
```

Again the degrees prohibit a simple endpoint pairing.  Formally retaining
the isolated D4 support-packet table over the three source injectives gives
the positive defect

```text
q^3(1+q)^3 H(q),                                        (6.6)

H(q)=3+15q+43q^2+104q^3+181q^4+258q^5+293q^6
     +289q^7+242q^8+177q^9+112q^10+59q^11
     +28q^12+9q^13+3q^14.                              (6.7)
```

The naive attachment has the `K_(3,2)` subspace graph and is outside finite
type.  These controls do not refute Nakayama-pair theory; they refute the
extra assertion that its support bijection automatically matches the
vertex-deletion cubes needed by packet moments.

In the standard module-category Nakayama correspondence, an indecomposable
injective `I_i` is paired with the projective `P_i` at the same primitive
idempotent.  If `I_i` is simple, `P_i` is generally not simple.  If both are
simple in a split basic algebra, that idempotent has no radical arrows in
either direction and is an isolated semisimple block.  Thus even at the
endpoints, nontrivial Nakayama pairing normally leaves the simple-boundary
deletion setting of Theorem 5.1.

The precise remaining opportunity is now clear: a ladder/derived argument
must either prove actual quotient equivalences `(5.11)`, or show that the
larger packet created along a nonprojective arm contributes exactly the
positive corrections `(3.4)` or `(4.4)--(4.6)` on the opposite side.  A bare
support reflection cannot do either.

## 7. Relation to the positive rectangle and star theorems

This note does not re-claim two existing results.

1. `2026-07-11-2310-semisimple-star-bridge-and-legal-circularity.md`
   already proves that source extensions by up to three split simple
   injectives, and their projective coextension duals, multiply both profiles
   by the A2/A3/D4 star factor.  On the appropriate side those extremal
   coordinates are Boolean, so all forced minima above are empty.
2. `2026-07-13-1326-codex-general-rectangle-rejective-transfer-theorem.md`
   proves the positive mechanism for independent prefix-chain arms.  When an
   A3 arm continues, the packet and its boundary rows enlarge together, and
   the weighted rectangle identity supplies the missing compensation.

The present theorem identifies the intervening obstruction: one cannot keep
the small packet fixed while replacing a Boolean/prefix boundary by a
nontrivially forced simple-injective boundary.  The forced mass has a strict
positive sign.

## Proposed ledger changes

None without owner instruction.  If later recorded, Proposition 1.2,
Theorems 3.1/4.1, and the deletion-cube criterion 5.1 are `proved/agent`.
The A3/D4 formulas are exact symbolic consequences of the audited packet
fibers.  No general Nakayama-pair boundary identity or general OP theorem is
claimed.

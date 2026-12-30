Date: 2026-07-13 09:30 JST
Agent: codex
Type: proof

# Rejective rows: the exact prefix multiplier and why rejective chains do not imply it

## 0. Outcome

The equioriented `A_n` row transfer

```text
R_Q(C;q)=[m+1]_q R_Q(C';q)                              (0.1)
```

does have a categorical abstraction, but **right rejectivity is only one of
its boundary conditions**.  The exact mechanism is a product decomposition
of factor-closure systems:

```text
L_Q(C) isomorphic to L_Q(C') x C_(m+1),                  (0.2)
```

where the second factor consists of the `m+1` prefixes of the removed
layer.  Under the natural assumption that both blocks are factor-closed,
this product decomposition is equivalent to **factor orthogonality**: an
indecomposable factor of a direct sum using both blocks must already be a
factor of one block alone.

There is a useful module-theoretic sufficient condition.  Let `E` be simple,
let the removed layer consist of all indecomposables containing `E`, assume
that all of them have simple top `E`, and assume that they form a chain under
factor modules.  Then the factor-closure lattice splits as `(0.2)`.  No
multiplicity-one hypothesis on `E` is needed.  The literal dual uses a
simple-socle submodule chain.

Iyama's theory does **not** supply factor orthogonality from a rejective
chain.  The strongest small control is already `kA_2`: removing its unique
projective-injective interval gives a cosemisimple two-sided rejective
subcategory, but the quotient profile does not acquire a `[2]_q` factor.
The availability of the removed object depends on whether its simple
quotient is already selected.

The positive theorem applies beyond equioriented `A_n`.

1. It recovers the fixed-top and fixed-socle row factors for every Nakayama
   algebra, including cyclic Nakayama algebras, via uniserial factor
   orthogonality.  This is a reformulation of the dedicated proof in
   `2026-07-12-2355-codex-nakayama-cancellation-lattice-isomorphism.md`.
2. It gives a connected non-Nakayama example: the four-vertex fork

   ```text
   0 -> 1 -> 2,              1 -> 3,
   ```

   with both displayed length-two paths starting at `0` killed.  Its
   two-object `S_0` layer contributes `[3]_q`, while the residual category is
   hereditary `A_3`.

Thus the honest Iyama-inspired induction target is not “find a rejective
chain.”  It is “find matched factor-/submodule-orthogonal prefix layers, with
matching residual profiles.”

## 1. What Iyama proves, and what it does not say about profiles

The source is Osamu Iyama, *Rejective subcategories of artin algebras and
orders*, arXiv:math/0311281.  The canonical searchable source used here is

```text
references/items/papers/iyama-rejective-subcategories/source/CHAIN.tex.
```

The title/author/abstract header is at `CHAIN.tex:279-293`.

Iyama works with left modules; the source states this convention at lines
299--304.  The campaign uses right modules, so left and right are transported
by the ordinary opposite-algebra convention below.

The exact relevant statements are as follows.

* A right rejective subcategory has monic right approximations, equivalently
  a right adjoint to the inclusion with monic counit; left rejective is the
  epic/left-adjoint dual.  See `CHAIN.tex:519-525`.
* Cosemisimplicity says that every noninvertible morphism between
  indecomposables factors through the smaller subcategory.  The radical
  characterization is `CHAIN.tex:527-532`.
* In the full module category of an artin algebra, right rejective is
  equivalent to closure under factor modules, and left rejective is
  equivalent to closure under submodules.  Iyama's proof constructs the
  right approximation by the sum of all images.  See `CHAIN.tex:534-538`.
* A one-point complement is two-sided rejectable exactly when the removed
  indecomposable is projective-injective; in the artin-algebra case it is
  also cosemisimple.  See `CHAIN.tex:669-675`.
* A rejective chain requires each successive inclusion to be cosemisimple
  one-sided rejective; totality and `Lambda`-totality are separate
  conditions.  See `CHAIN.tex:735-741`.
* Saturated complete one-sided chains in the factor-/submodule-closed setting
  arise from successive cancellations.  See `CHAIN.tex:813-821`.

None of these statements asserts that the closed-subcategory fibers over a
cancellation are uniform.  In fact, chain existence is almost vacuous for
the present counting question.  Iyama's criterion at `CHAIN.tex:837-855`
gives complete total right and left rejective chains for extremely broad
finite subcategories.  In particular, if `Lambda` is representation-finite,
take `C=mod Lambda`: its closure under all factors and submodules makes the
hypotheses automatic.  Thus every representation-finite module category has
such one-sided chains.  If chain existence alone supplied independent
`q`-integer multipliers, it would give an implausible product formula for
every representation-finite algebra before any OP work began.

Iyama's cyclic Nakayama example is compatible with this warning.  A
maximal-length projective-injective object can be rejected, leaving another
cyclic Nakayama algebra (`CHAIN.tex:823-832`).  This is a canonical
**two-sided one-object cancellation**.  The independent cutoff coordinates
of the Nakayama profile are instead whole fixed-top/fixed-socle rows; their
fiber factorization requires the uniserial argument in Section 5 below.

## 2. Exact closure-system form of a row multiplier

Let `Lambda` be an artin algebra and let `C` be a finite full additive
subcategory of `mod Lambda`, closed under factor modules.  Write

```text
L_Q(C)={D subset C : D is full additive and factor-closed},
R_Q(C;q)=sum_(D in L_Q(C)) q^(# ind D).                  (2.1)
```

Assume that the indecomposables are partitioned into two nonempty blocks

```text
ind C = ind C' disjoint_union ind H,                     (2.2)
```

and that both `C'` and `H` are themselves factor-closed.  In Iyama's
language they are right rejective in the full module category by
`CHAIN.tex:534-538`, and hence right rejective inside `C` by
`CHAIN.tex:708-716`.  This alone will not be enough.

### Definition 2.1: factor orthogonality

Call `(C',H)` **factor-orthogonal in `C`** if, for arbitrary objects
`X in C'`, `Y in H`, and every indecomposable `Z in C`,

```text
Z in ind Fac(X direct_sum Y)

implies  Z in ind Fac(X)  or  Z in ind Fac(Y).           (2.3)
```

Here `Fac(X)` permits finite direct sums of copies of the displayed object,
as in the campaign convention.  Thus `(2.3)` excludes a factor which can be
generated only by combining proper images from the two blocks.

### Theorem 2.2: factor-orthogonal product theorem

Under `(2.2)`, the following are equivalent.

1. `(C',H)` is factor-orthogonal.
2. Union induces a ranked-lattice isomorphism

   ```text
   L_Q(C') x L_Q(H) -> L_Q(C),
   (D',T) |-> add(D' union T).                            (2.4)
   ```

Consequently, if `ind H={H_1,...,H_m}` is ordered so that

```text
L_Q(H)=
 {0, add(H_1), add(H_1,H_2), ..., add(H_1,...,H_m)},     (2.5)
```

then restriction to `C'` has one fiber element in each relative rank
`0,...,m`, and

```text
R_Q(C;q)=[m+1]_q R_Q(C';q).                              (2.6)
```

#### Proof

Assume factor orthogonality.  Let `D' in L_Q(C')` and `T in L_Q(H)`, and
let an indecomposable `Z` be a factor of an object of `add(D' union T)`.
Regroup the source as `X direct_sum Y`, with `X in D'` and `Y in T`.
By `(2.3)`, `Z` is a factor of `X` or of `Y`.  Factor closure of the
corresponding block puts `Z` in `D'` or `T`.  Thus the union in `(2.4)` is
factor-closed.

Conversely, if `D in L_Q(C)`, then `D intersect C'` and `D intersect H`
are factor-closed because both ambient blocks are.  They recover `D` by
union.  This proves that `(2.4)` is an isomorphism and preserves rank.

For the reverse implication, suppose `(2.4)` is an isomorphism and take a
factor `Z` as on the left of `(2.3)`.  Put

```text
D'=Fac(X) intersect C',             T=Fac(Y) intersect H. (2.7)
```

Because the blocks are factor-closed, these are elements of their respective
closure lattices.  Their union is factor-closed by `(2.4)`, so it contains
`Z`.  The disjoint partition puts `Z` in `D'` or `T`, proving `(2.3)`.

Finally `(2.5)` makes the rank polynomial of the second factor
`1+q+...+q^m`.  Multiplying rank polynomials in `(2.4)` proves `(2.6)`.
QED.

The theorem characterizes the **product/prefix mechanism**.  The bare
polynomial equality `(2.6)` could hold accidentally by cancellations among
nonuniform fibers; it does not imply `(2.3)` or `(2.4)` without the stated
fiber information.

Equivalently, for the restriction map define

```text
Phi_(D')(q)=sum_(D in L_Q(C), D intersect C'=D')
                 q^(#(ind D intersect ind H)).           (2.8)
```

Then

```text
R_Q(C;q)=sum_(D' in L_Q(C')) q^(#ind D') Phi_(D')(q).    (2.9)
```

The row-prefix conclusion is precisely the coefficientwise statement

```text
Phi_(D')(q)=[m+1]_q             for every D'.            (2.10)
```

Rejectivity says that `D'` and the ambient block are legal factor-closed
categories; it does not make `(2.10)` constant.

## 3. A checkable simple-top row criterion

The factor-orthogonality condition has a clean local sufficient criterion.

### Theorem 3.1: composition-exclusive simple-top row

Let `C` be as in Section 2 and let `E` be a simple module.  Put

```text
R={X in ind C : [X:E] != 0},
H=add R,                 C'=add(ind C - R).              (3.1)
```

Assume:

1. every `X in R` has simple top isomorphic to `E`;
2. there is an ordering `R={H_1,...,H_m}` such that the nonzero
   indecomposable factors of `H_j` are exactly

   ```text
   H_1,...,H_j.                                          (3.2)
   ```

Then `(C',H)` is factor-orthogonal, `(2.5)` holds, and therefore

```text
L_Q(C) isomorphic to L_Q(C') x C_(m+1),
R_Q(C;q)=[m+1]_q R_Q(C';q).                              (3.3)
```

No assumption that `E` has composition multiplicity one in the `H_j` is
needed.

#### Proof

A module with simple top `E` is local.  Every proper submodule lies in its
radical, and every nonzero factor again has simple top `E`.  A factor of an
object having no `E` composition factor again has no `E` composition factor,
so `C'` is factor-closed.

There are no nonzero maps from an `H`-object to a `C'`-object.  Indeed, a
nonzero image of a local `H`-indecomposable is a nonzero factor with top
`E`; it cannot be a submodule of an object with no `E` composition factor.
It follows that `H` is factor-closed as well.  If an indecomposable summand
of a factor of an `H`-object lay in `C'`, composing the factor epimorphism
with projection to that summand would give a forbidden nonzero map from
`H` to `C'`.  Since `C` itself is factor-closed, the summand lies in `C`,
and hence must lie in `H`.

Now let

```text
X direct_sum Y ->> Z,             X in C', Y in H.       (3.4)
```

If `Z in C'`, the `Y` component is zero, so `X ->> Z`.  Suppose `Z in H`
and let `I` be the image of `Y` in `Z`.  If `I` were proper, then
`I subset rad Z` and the `X` component would induce an epimorphism

```text
X ->> Z/I.                                                (3.5)
```

But the nonzero local module `Z/I` has top `E`, whereas `X` has no `E`
composition factor.  This is impossible.  Hence `I=Z`, so `Y ->> Z`.
This proves factor orthogonality.

It remains to check direct sums inside the row.  If

```text
direct_sum_s H_(i_s) ->> H_j,                             (3.6)
```

and no component were epic, every component image would lie in
`rad H_j`; their sum could not be all of `H_j`.  Thus one component is epic.
Together with `(3.2)`, this says that the factor-closed subcategories of `H`
are exactly the prefixes `(2.5)`.  Theorem 2.2 proves `(3.3)`.  QED.

The hypothesis that `R` contains **all** `E`-composition-factor objects is
load-bearing.  Merely taking the fixed-top-`E` row does not exclude a map
from that row into an outside object containing `E`, nor a mixed factor
assembled from the two blocks.  In a cyclic Nakayama algebra, for example,
other top rows normally contain `E`; Section 5 uses uniserial factor
orthogonality instead of Theorem 3.1.

## 4. Rejective and even cosemisimple does not imply a multiplier

Let

```text
A=k(1 -> 2)
```

in the campaign's right-module convention.  Its indecomposables are

```text
S_1,                  S_2,                  M=[1,2].      (4.1)
```

Here `M=P_1=I_2` is projective-injective and has the proper quotient
`M ->> S_1`.  Put

```text
C=mod A,                    C'=add(S_1,S_2).              (4.2)
```

By Iyama's one-point criterion `CHAIN.tex:669-675`, `C'` is a two-sided
rejective subcategory.  It is also cosemisimple: this is automatic in the
artin case from the same proposition, and directly `C/[C']` has only `M`
with endomorphism ring `k`.  Thus this is stronger than one step in a total
right rejective chain.

Nevertheless the quotient-closed sets are exactly

```text
empty,
{S_1}, {S_2},
{S_1,S_2}, {S_1,M},
{S_1,S_2,M}.                                             (4.3)
```

Therefore

```text
R_Q(C;q)=1+2q+2q^2+q^3=(1+q)(1+q+q^2),
R_Q(C';q)=(1+q)^2,                                      (4.4)
```

and

```text
R_Q(C;q) != [2]_q R_Q(C';q)=(1+q)^3.                    (4.5)
```

The restriction fibers make the failure transparent:

```text
D' contains S_1     => M is optional;
D' omits S_1        => M is forbidden.                  (4.6)
```

Thus their relative polynomials alternate between `1+q` and `1`, rather
than being the constant `[2]_q`.  Cosemisimplicity controls factorization of
radical **morphisms** through `C'`; it does not prevent the quotient leakage
`M ->> S_1` which makes the closure fiber state-dependent.
Equivalently, the rejected block `add(M)` is not factor-closed, so the
two-block hypothesis of Theorem 2.2 fails at its first substantive clause.

## 5. Applications beyond the original A_n row

### 5.1 Equioriented A_n and the Euler row transfer

For right modules over

```text
k(1 -> 2 -> ... -> n),
```

take `E=S_1`.  The indecomposables containing `S_1` are exactly

```text
M[1,1], M[1,2], ..., M[1,n].                             (5.1)
```

They all have simple top `S_1`, and their factors form the displayed chain.
The complement is `mod k(2 -> ... -> n)`.  Theorem 3.1 gives

```text
R_Q(A_n;q)=[n+1]_q R_Q(A_(n-1);q).                       (5.2)
```

Iterating proves `[n+1]!_q`.  This is the categorical version of the
coefficientwise Euler-height row transfer proved directly on the AR quiver
in `2026-07-13-0913-codex-a4-three-branch-euler-row-transfer.md`.  The two
proofs expose complementary data: the Euler proof certifies the same uniform
fiber in the deleted factor-ladder model, while Theorem 3.1 identifies the
ambient factor-orthogonality which makes it a quotient-closure product.

### 5.2 Every Nakayama top row, including the cyclic case

Let `A` be a basic finite-dimensional Nakayama algebra over an arbitrary
field.  Every indecomposable target is uniserial.  Hence, for an epimorphism

```text
direct_sum_s X_s ->> Z                                  (5.3)
```

with `Z` indecomposable, the component images are linearly ordered
submodules of `Z`; their sum is `Z` only if one component is epic.  Thus any
partition into factor-closed blocks is factor-orthogonal.

For a fixed simple top `S_i`, the modules

```text
M_i(1),...,M_i(c_i),              c_i=length P_i,        (5.4)
```

are a factor-closed chain, and the complement consisting of the other top
rows is also factor-closed.  Theorem 2.2 therefore peels the whole top row:

```text
R_Q(A;q)=[c_i+1]_q R_Q(C'_i;q).                          (5.5)
```

Doing this for all top rows gives

```text
R_Q(A;q)=product_i [c_i+1]_q.                            (5.6)
```

The submodule dual gives

```text
R_S(A;q)=product_j [d_j+1]_q,             d_j=length I_j. (5.7)
```

Counting length-`ell` indecomposables by top and by socle gives

```text
#{i:c_i>=ell}=#{j:d_j>=ell}                              (5.8)
```

for every `ell`, so the two length multisets agree and `(5.6)` equals
`(5.7)`.  This recovers the ranked-lattice theorem of
`2026-07-12-2355-codex-nakayama-cancellation-lattice-isomorphism.md`.

For cyclic Nakayama algebras, Theorem 3.1's composition-exclusive simple
need not exist: a simple normally occurs inside modules with several
different tops.  The applicable result is Theorem 2.2 plus uniseriality.
Likewise, Iyama's maximal-length PI rejection at `CHAIN.tex:823-832` is a
different, one-object two-sided chain; it should not be cited as the proof of
the top-row multiplier `(5.5)`.

### 5.3 A connected non-Nakayama factor

Let `A=kQ/I`, where

```text
Q: 0 -alpha-> 1 -beta-> 2,            1 -gamma-> 3,
I=(the paths alpha beta and alpha gamma).                (5.9)
```

This is a representation-finite string algebra.  The relations prevent a
string using `alpha` from continuing along either outgoing arm.  Hence the
indecomposables containing `S_0` are exactly

```text
R={S_0, M_alpha},                  M_alpha ->> S_0.       (5.10)
```

Both have simple top `S_0`.  The six remaining indecomposables are

```text
S_1,S_2,S_3,M_beta,M_gamma,P_1,                           (5.11)
```

and form the factor-closed category

```text
C' isomorphic to mod k(1 -> 2, 1 -> 3).                  (5.12)
```

This is hereditary type `A_3`, so its quotient profile is
`[2]_q[3]_q[4]_q`.  Theorem 3.1, with `m=2`, gives

```text
R_Q(A;q)=[3]_q[2]_q[3]_q[4]_q

 =[1,4,9,14,16,14,9,4,1].                               (5.13)
```

The example is genuinely non-Nakayama:

```text
rad P_1 = S_2 direct_sum S_3.                            (5.14)
```

Thus the prefix multiplier is not confined to serial algebras or to the
equioriented triangular AR quiver.  Formula `(5.13)` is only a quotient-side
application of the row lemma; OP for this algebra also follows independently
from the existing branch-separated theorem.

## 6. Dual theorem and the honest OP peeling corollary

There is a literal dual of Theorem 2.2.  Let `C` be finite and closed under
submodules, with a partition into submodule-closed blocks `C'` and `H`.
Call them **submodule-orthogonal** if, for arbitrary `X in C'`, `Y in H`,
and indecomposable `Z`,

```text
Z in ind Sub(X direct_sum Y)

implies Z in ind Sub(X) or Z in ind Sub(Y).              (6.1)
```

Here `Sub` permits finite direct sums of copies.  Then union gives a
ranked-lattice isomorphism

```text
L_S(C') x L_S(H) isomorphic to L_S(C).                   (6.2)
```

Conversely `(6.2)` implies `(6.1)`, by taking the submodule closures of
`X` and `Y`.  If `L_S(H)` consists of prefixes of a chain of `m` objects,

```text
R_S(C;q)=[m+1]_q R_S(C';q).                              (6.3)
```

The local dual of Theorem 3.1 takes

```text
R={X:[X:E]!=0}
```

for a simple `E`, assumes every `R`-object has simple socle `E`, and assumes
that the `R`-objects form a chain under submodules.  Every nonzero submodule
then contains `E`.  The outside block is submodule-closed because its objects
have no `E` composition factor.  Maps from an outside object into an
`R`-object vanish: a nonzero image would be a nonzero submodule containing
`E`.  This also shows that the `R` block is submodule-closed inside `C`.

Now consider a monomorphism from an indecomposable `R`-object to a mixed
direct sum.  One coordinate in the `R` block must be monic: otherwise every
`R`-coordinate kernel is nonzero and contains the common simple socle `E`;
every outside-coordinate kernel is also nonzero, since an `R`-object cannot
embed in an object with no `E` composition factor.  Their intersection would
contain `E`, contradicting monicity.  An outside indecomposable has zero
coordinates into the `R` block.  This proves submodule orthogonality; the
same kernel argument inside `R` reduces direct-sum embeddings to one monic
coordinate, so the internal chain gives `(6.3)`.

The resulting OP recursion has an exact, noncircular statement.  Suppose a
finite module category has

```text
R_Q(C;q)=[m+1]_q R_Q(B_Q;q),
R_S(C;q)=[m+1]_q R_S(B_S;q)                              (6.4)
```

from factor- and submodule-orthogonal prefix layers of the same size.  If

```text
R_Q(B_Q;q)=R_S(B_S;q),                                   (6.5)
```

for example because the two residual categories are identified with a
smaller algebra for which OP is already proved, then `(6.4)` proves OP for
`C`.  A rejective chain supplies neither the common layer size nor the
residual equality `(6.5)`; those are the substantive induction data.

## 7. Handoff

For an Iyama/tau-category attack beyond the serial cases, the next useful
question is now sharply local:

```text
Which branching hammocks admit a partition into factor-orthogonal
prefix layers, and which dual hammocks have matched submodule layers?     (7.1)
```

The right approximation/rejective property verifies closure of a proposed
residual block.  One must additionally prove:

1. no mixed direct-sum factor or submodule crosses the block boundary;
2. the internal layer closure system is a chain of prefixes;
3. the quotient and submodule layers have the same length; and
4. their residual profile states match.

The `A_2` certificate shows that even two-sided cosemisimple rejection does
not replace any of these checks.  The non-Nakayama example `(5.9)` shows
that the strengthened criterion can nevertheless survive one genuine
branch, provided relations isolate the simple-top row from that branch.

## Proposed ledger changes

None without owner instruction.  If later recorded, Theorems 2.2 and 3.1
and their duals are `proved/agent`; the `A_2` rejective-step multiplier is
refuted; and `(5.13)` is an application, not a new OP class theorem.  General
rejective-chain factorization and general OP remain open.

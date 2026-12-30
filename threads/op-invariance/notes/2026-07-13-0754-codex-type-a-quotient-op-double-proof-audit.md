Date: 2026-07-13 07:54 JST
Agent: codex
Type: proof

# Every quotient of a type-A Dynkin path algebra satisfies OP: interval audit and two existing proof mechanisms

## 0. Verdict

Let `k` be algebraically closed, let `Q` be any orientation of the Dynkin
diagram `A_n`, let `J` be an arbitrary two-sided ideal of `kQ`, and put
`A=kQ/J`. Then `A` is representation-finite and

```text
R_Q(A;q)=R_S(A;q).
```

This requested class theorem does not require the open string PV hypergraph
theorem. In fact it is already a specialization of the proved
branch-separated theorem (ledger row 5), because an arbitrary ideal in a
type-A path algebra is monomial and the branch-separation condition is
vacuous on an oriented path. The later Dynkin-factor theorem in
`2026-07-12-2126-codex-dynkin-quotient-op-theorem.md`, with its ADE repair in
`2026-07-12-2152-codex-dynkin-quotient-op-audit.md`, gives an independent
Bruhat-interval proof. Sections 1--3 below independently check the
branch-separated specialization rather than merely invoking its label.

More precisely, after deleting vertices killed by `J`, let
`w_1,...,w_r` be the maximal nontrivial strings, let `m_i` be the number of
positions of `w_i`, let `i_0` be the number of isolated surviving vertices,
and let `mu` be the number of vertices occurring in two maximal-string
positions. Then

```text
R_Q(A;q)=R_S(A;q)
        =(1+q)^i_0 product_i [m_i+1]!_q /(1+q)^mu.             (A-Q)
```

## 1. Arbitrary ideals and the surviving intervals

Write `H=kQ`. Since the underlying unoriented graph is a path, for every
ordered pair of vertices `(u,v)` the corner `e_u H e_v` has dimension at
most one: it is zero unless there is an oriented path with those endpoints,
and otherwise it is spanned by that unique path. For `x in J`, all corner
components `e_u x e_v` again lie in `J`. Hence `J` is spanned by individual
paths. In particular every two-sided ideal of `H` is monomial; this is not an
extra hypothesis.

If `e_v in J`, remove `v` and all incident paths. The remaining full
subquiver is a disjoint union of oriented type-A paths, and `H/J` is the
quotient of its path algebra by the remaining path ideal. Thus it suffices to
work with no killed primitive idempotents; the deleted-vertex case is the
componentwise version of the same proof.

The indecomposable `H`-modules are the thin interval representations
`M[a,b]`, supported on consecutive vertices `a,...,b`, with every internal
arrow acting nontrivially. The interval survives as an `A`-module exactly
when

```text
no path in J has all of its vertices in [a,b].                 (1.1)
```

Indeed a path acts nontrivially on `M[a,b]` exactly when its entire support
is contained in the interval. Inflation along `H -> A` is fully faithful, so
an indecomposable `A`-module remains indecomposable over `H`; conversely the
surviving intervals (1.1) are all the indecomposables of `A`. This also proves
representation-finiteness directly.

## 2. Why every such algebra is branch-separated

Every vertex of an oriented path has in- and out-degree at most two. If a
vertex has in-degree two, it is a sink; if it has out-degree two, it is a
source. Consequently there is no oriented path of length two through a
branch vertex at all. The branch-separated requirement

```text
rad(A) e_v rad(A)=0 at every branch vertex
```

is therefore vacuous. Together with Section 1 (monomiality and acyclicity),
this places every `A=kQ/J` in the class of ledger row 5.

For completeness, here is the specialization of that proof. Every arrow is
contained in a unique maximal string. A live direct composition continues
the same string, a zero relation ends it, and at a source or sink there is a
unique reduced turn; hence distinct maximal strings share at most vertices.
Every nonsimple indecomposable string belongs to exactly one such maximal
string, whose `m` positions form a hereditary line algebra of type `A_m`.

If `Y` is a nonsimple string and `X` lies on a different maximal string, a
graph map `X -> Y` has semisimple image: the two strings have no common
arrow. Such an image lies in `rad Y`, since a one-vertex image position is
inward-facing and cannot cover a peak of `Y`. Therefore Nakayama's lemma,
applied to the full trace of a direct sum, gives

```text
Y in Fac(add C)
iff the members of C on Y's own maximal string cover top(Y).   (2.1)
```

This explicitly handles quotients of direct sums, not only quotients of one
indecomposable. The only coupling between different strings is at simples:
`S_v` is forced precisely when a selected nonsimple has a peak at `v`.

For fixed nonsimple choices on all maximal strings, attach to every string
position the factor `q` if its simple is forced and `1+q` otherwise. The
hereditary type-`A_m` line has total profile `[m+1]!_q`; equivalently its
profile is the sum of these products over the quotient-closed nonsimple
choices. On the original algebra, a vertex occurring once contributes the
same factor. A vertex occurring twice has exactly one peakable occurrence,
while the other occurrence always contributes a redundant `1+q`; hence
divide by `1+q`. An isolated surviving vertex contributes a free `1+q`.
This proves the quotient formula (A-Q).

Passing to `A^op` reverses every maximal string and preserves the multiset
`{m_i}`, `i_0`, and `mu`. Since `R_S(A;q)=R_Q(A^op;q)`, formula (A-Q) proves
graded OP. This rechecks every load-bearing step of the row-5 proof in the
type-A specialization.

## 3. Independent Bruhat contraction and a factorization corollary

The Dynkin-factor proof gives a second mechanism. Let `omega` be an
AR-reading reduced word for the longest element `w_0 in S_(n+1)`, let
`N=ell(w_0)`, and let `B` be the positions corresponding to the deleted
ambient intervals `ind H - ind A`. The full subcategory `mod A` inside
`mod H` is closed under both submodules and quotients, including quotients of
finite direct sums. Under the ORT correspondence, `B` is therefore both the
lexicographically leftmost and the colexicographically rightmost reduced
`omega`-subword for its product `b`.

The Coxeter step is independent of OP. If another reduced subword `C` for
`b` existed, take one with maximal initial agreement with `B`. At the first
difference `i`, lex-minimality gives `i in B-C`. Strong exchange replaces a
later position `j in C-B` by `i`, producing either `B` or an alternative with
longer initial agreement. The latter is impossible, while the former says
`C=B-{i}+{j}` with `j>i`, contradicting colex maximality. Thus `B` is the
unique reduced subword for `b`. The Bruhat subword criterion now says that
an ambient ORT category lies inside `mod A` exactly when its index `v`
satisfies `b <= v`. The reverse-dual AR reading gives the same interval on
the submodule side. Hence

```text
R_Q(A;q)=R_S(A;q)
        =sum_(b <=_Bruhat v <=_Bruhat w_0) q^(N-ell(v)).        (3.1)
```

Combining the independently obtained formulas (A-Q) and (3.1) yields the
type-A Bruhat factorization

```text
sum_(b <= v <= w_0) q^(N-ell(v))
  =(1+q)^i_0 product_i [m_i+1]!_q /(1+q)^mu.                  (3.2)
```

Here `b` is not arbitrary: it is the unique deleted-position subword arising
from a path ideal. Formula (3.2) explains, in interval language, why these
particular principal Bruhat intervals have palindromic factored rank
polynomials even though general principal Bruhat intervals need not.

As the smallest nontrivial control, for `1 -> 2 -> 3` with the length-two
path killed, the two maximal strings have two positions and meet at vertex
`2`. Formula (A-Q) gives

```text
[3]!_q^2/[2]_q = [1,3,5,5,3,1],
```

the same six-rank polynomial obtained from (3.1). This is only a check, not
proof input.

## 4. Scope and relation to the open string target

This theorem covers arbitrary orientations and arbitrary two-sided ideals of
type-A Dynkin path algebras over an algebraically closed field. It uses
neither the open string PV theorem (row 25) nor a pointwise bijection of
closed sets. Row 3 alone would miss orientations containing a two-arrow
sink, but row 5 covers them because every such branch is automatically dead
for oriented length-two composition. The later DQ theorem is stronger still,
covering all ADE Dynkin factors; in type A, the branch-separated product
formula adds the explicit factorization (3.2).

## Proposed ledger changes

No separate class row is needed: the theorem is already contained in ledger
row 5 and independently in the unrecorded DQ theorem/audit. If the owner asks
to record progress, add `independently reproved: codex 2026-07-13` to the
type-A specialization of row 5 and mention the product/Bruhat identity (3.2)
as a corollary; do not change the status of the general string PV theorem.

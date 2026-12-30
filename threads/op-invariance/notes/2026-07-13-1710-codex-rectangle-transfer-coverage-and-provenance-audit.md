Date: 2026-07-13 17:10 JST
Agent: codex
Type: correction

# Rectangle-transfer coverage audit: the conditional theorem is sound, but no new connected class is yet realized

## 0. Verdict

I audited the abstract rectangle multiplier in
`2026-07-13-1326-codex-general-rectangle-rejective-transfer-theorem.md`,
with the locator correction
`2026-07-13-1327-codex-rectangle-transfer-locator-correction.md`, against
the earlier prefix-row and Iyama rejection notes.

The conclusions are:

1. The weighted rectangle identity and Theorem 6.1 are sound under their
   stated hypotheses.
2. The only fully certified module-theoretic realization in the 13:26 note
   is the split sink-oriented type-`A` interval model `A_(n,m)` (and its
   dual), possibly with disconnected product cores.
3. That realization gives no new OP coverage: its connected component is
   hereditary type `A`, and its opposite has in-degree at most one.
4. Corollary 6.2 is therefore an exact **conditional** iteration theorem,
   not yet a concrete connected infinite-family theorem.  No note in the
   thread verifies conditions 1--4 for a second nondegenerate rectangle
   attached inside a previously completed connected component.
5. Iyama's minimal rectangular rejection packets do not supply the missing
   orthogonality.  They determine the internal marked translation-quiver
   ladder and the two-sided compression, but not the residual quotient- or
   submodule-closure fibers required by `(6.2)--(6.3)`.

Thus I found no rigorously certified infinite **connected** family outside
the existing in-degree-at-most-one, semisimple-star, two-walk, and terminal
walk-chain theorems.  The smallest missing input is the simultaneous
independent-prefix statement formulated in Section 4 below.  The abstract
rectangle theorem should not presently be advertised as having additional
concrete OP coverage.

## 1. What Theorem 6.1 actually proves

For a two-sided ideal quotient `B=mod(A/I)` and a packet

```text
X_(i,j),             0<=i<n, 0<=j<m,
```

the theorem assumes four semantic facts:

```text
internal Q trace       = coordinatewise join closure;
X_(i,j)^+              = U_i direct-sum V_j, with Hom(B,X_(i,j))=0;
L_Q(B)                 = L_Q(B_0) times product_i C_(i+1)
                                     times product_j C_(j+1);
internal/residual S    = J(C_n x C_m) times L_S(B).
```

The third line includes much more than the existence of the endpoint
objects `U_i,V_j`.  For each `i` it requires an entire independent prefix
layer of length `i`, whose terminal member is `U_i`; all these layers, the
corresponding `V_j` layers, and the core must be simultaneously independent.
There is a small formal typing issue in the displayed hypothesis `(6.2)` of
the 13:26 note: an abstract ranked-poset product isomorphism, together with
an unlabelled assertion that `U_i,V_j` are terminal elements, is not enough
for the packet weighting.  The proof needs the product map to be the literal
union decomposition of the named module layers, with `U_i` (respectively
`V_j`) present exactly when its own chain coordinate is maximal.  This is
clearly the intended meaning of “semantic factor-orthogonality.”  Theorem
6.1 is sound under that strong, coordinate-compatible reading; the condition
should be sharpened before formal reuse.

Under these assumptions the proof is formal and noncircular:

```text
R_Q(B)=R_Q(B_0)[n]!_q[m]!_q,
R_Q(A)=R_Q(B_0)[n+m]!_q,
R_S(A)=Gauss(n+m,n)_q R_S(B).
```

Division gives the Q Gaussian multiplier, while the grid-ideal factor gives
the S multiplier independently.  No residual OP equality is used to derive
either recurrence.  Hence Theorem 6.1 is a valid sufficient theorem.

The point at issue is realization, not the polynomial calculation.

## 2. The certified split interval realization is already covered

In the concrete model

```text
x_(n-1) -> ... -> x_1 -> c <- y_1 <- ... <- y_(m-1),
```

deleting `c` leaves two disjoint equioriented arms.  The `n m` intervals
containing `c` form the packet; their left approximations are the two arm
prefixes `U_i direct-sum V_j`, and their common essential socle at `c`
supplies the S-side separation.  The quotient-closure systems of the two
arms are products of their usual independent top-prefix rows.  This verifies
all four assumptions exactly.

But the connected algebra is a hereditary path algebra of type
`A_(n+m-1)`.  With the arrows reversed, `c` is a source and every vertex has
in-degree at most one.  Since OP is preserved on passing to the opposite,
this family is already covered by the paper's main in-degree theorem (and,
independently, by hereditary ORT).  It is not new two-walk or walk-chain
coverage.

Adding an arbitrary disjoint core `B_0` preserves the hypotheses because
closure systems and Hom spaces split over direct products, but this merely
multiplies by `R_Q(B_0)` and `R_S(B_0)`.  It does not produce a new connected
example.

## 3. The only currently certified iterated family is a redundant product family

There is a literal infinite family realizing Corollary 6.2, but it illustrates
the coverage limitation rather than overcoming it.

Choose parameters `n_l,m_l>=2` and signs `epsilon_l in {+,-}`.  Start with
the direct product of the two equioriented residual arms for every `l`.
At step `l`, replace the corresponding arm-product factor by

```text
A_(n_l,m_l)             if epsilon_l=+,
A_(n_l,m_l)^op          if epsilon_l=-,
```

leaving all other factors as the core.  The previous algebra is the quotient
by the new central idempotent, and Sections 1--5 of the 13:26 note (or their
duals) verify the rectangle hypotheses at each step.  The final profile is

```text
product_l [n_l+m_l]!_q.
```

If both signs occur, neither the final algebra nor its opposite satisfies a
single global in-degree-at-most-one presentation: a `+` component has a
two-arrow sink, and after taking the opposite a `-` component does.  This is
only a literal escape from the wording of that hypothesis.  Componentwise,
each factor is hereditary type `A` and already satisfies OP; direct-product
factorization proves the same formula immediately.  Hence this is not new
mathematical coverage.

To obtain a genuinely new connected family, a later rectangle would have to
use boundary rows lying inside a connected residual component rather than
two fresh direct-product arms.  No such realization is checked in the
current notes.  In particular, Corollary 6.2 does not prove that conditions
1--4 are inherited after completing one rectangle.

## 4. The smallest missing orthogonality lemma

Let an actual Iyama minimal `n x m` packet have residual category `B`, epic
approximations `X_(i,j)^+=U_i direct-sum V_j`, and the expected internal
join grid.  To activate the rectangle identity one still needs the following
module-theoretic statement.

> **Rectangle-arm fiber lemma.**  There are packet-disjoint ordered layers
> `R_i^U` of lengths `i` and `R_j^V` of lengths `j`, ending respectively in
> `U_i,V_j`, and a residual core `B_0`, such that union induces a
> rank-preserving bijection
>
> ```text
> L_Q(B_0) times product_(i=1)^(n-1) C_(i+1)
>          times product_(j=1)^(m-1) C_(j+1)
>       -> L_Q(B).                                      (4.1)
> ```
>
> Equivalently, every one of these rows is an independent prefix layer in
> every fiber over all the other rows: no mixed direct sum changes the core
> or forces a row coordinate other than through its own prefix order.

The literal joint-kernel dual must also show that residual targets cannot
complete an embedding of a packet object and that packet submodule closure
is exactly `J(C_n x C_m)`.  In the split interval model the common essential
socle proves this automatically.  It is not a consequence of the abstract
marked grid.

Lemma `(4.1)` is the first bottleneck.  Once it and the dual separation are
proved, Claim 2 performs the remaining Q sum and the ordinary rectangle-ideal
bijection performs the S sum.  Without `(4.1)`, substituting the factorial
weights is exactly the unjustified replacement of boundary moments warned
against in the 12:55 and 13:26 notes.

Iyama's rejection dynamics does not prove `(4.1)`.  Its confluence is
objectwise: legal ladder topplings compute a unique principal compression of
one module.  Equation `(4.1)` is fiberwise and quantifies over every
quotient-closed residual subcategory and every combination of row prefixes.
The Krull--Schmidt bracket used in Iyama's deformation arguments is also
disjointness of summands, not Hom- or trace-orthogonality.  Therefore the
existence of his infinite families of minimal rectangular rejectable sets
cannot presently be promoted to an infinite family of trace-orthogonal
rectangle extensions.

## 5. Claim-2 provenance audit

The provenance claim in Section 4 of the 13:26 note passes, with one status
qualification.

The earlier agent record is

```text
archive/2026-07-11-structural-reset/agents/codex/
2026-07-11-0000-claim2-proved.md.
```

The same identity now appears self-contained in the current manuscript
`paper/op_invariance/op_theorem.tex` as the `alpha=empty` case of the branch
identity.  If

```text
omega(C)=q^|C|
 product_(i in pi_1(C),i>=1) q^i/[i+1]_q
 product_(j in pi_2(C),j>=1) q^j/[j+1]_q,
```

that lemma says

```text
sum_C omega(C)=Gauss(r+s+2,r+1)_q.
```

Multiplying by `[r+1]!_q[s+1]!_q` gives exactly `(0.5)` of the 13:26 note:
selected coordinates contribute the powers `q^i,q^j`, missing coordinates
retain `[i+1]_q,[j+1]_q`, and the right side becomes `[r+s+2]!_q`.
The coordinate-zero factors are `[1]_q=1`, so the two displayed indexing
conventions agree.

Moreover, Section 4 of the 13:26 note supplies its own top-row/T-constancy
proof, so Theorem 6.1 does not rely on trusting the archive memo.  The
identity is therefore `proved/agent`, not `proved/literature`; the statement
that it “appears new” is only a novelty impression and is not source-certified.
The archive memo proves the enumerative identity, not the later abstract
rejective-packet interpretation or the semantic orthogonality assumptions.

One phrase in the archive memo should not be imported literally: its
“top-row fiber = upper interval” shorthand omits the optional cells in
previously inactive columns.  The correct reconstruction is the pair
`(a,E)` used in the 13:26 note: the old active columns above the minimum `a`
form a forced tail, while an arbitrary subset `E` of inactive columns may be
adjoined.  The short two-case proof of
`T_s(Q)=q[s+1]_q` in the 13:26 note correctly incorporates this optional
set and is algebraically sound.  Also, the cleared identity has factorial
right side `[r+s+2]!_q`; it becomes the Gaussian multiplier only after
division by the two arm factorials.  Older shorthand calling the cleared
identity itself “the Gaussian binomial” is imprecise.

## 6. Scope conclusion

The rectangle theorem is best retained as a sharp recognition theorem:
when an actual packet satisfies the two-arm fiber lemma and its dual, it
gives an exact Gaussian OP-preserving step.  At present it supplies useful
structure and a precise target for Iyama ladder methods, but no additional
connected OP class beyond the already proved families.

## Proposed ledger changes

None without owner instruction.  If this package is later recorded, keep
Theorem 6.1 as a conditional `proved/agent` multiplier and Claim 2 as a
`proved/agent` combinatorial identity.  Do not list a new concrete rectangle-
filtration class until conditions `(4.1)` and its dual are verified for an
actual connected family; the product construction in Section 3 is redundant
componentwise coverage.

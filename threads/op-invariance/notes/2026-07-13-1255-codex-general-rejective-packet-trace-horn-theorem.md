Date: 2026-07-13 12:55 JST
Agent: codex
Type: proof

# Every finite two-sided rejective packet has an exact trace/kernel Horn restoration system

## 0. Outcome

The first open residue in
`2026-07-13-1132-codex-singleton-rejection-shell-horn-theorem.md` has a
general exact answer.  A finite multi-point two-sided rejectable packet always
has a direct-sum-safe finite Horn presentation.  Rejectivity separates that
presentation into two qualitatively different parts:

1. **residual spill is unary**, and is read from Iyama's epic left or monic
   right approximations;
2. **all higher-arity clauses are internal packet traces or joint kernels**.

This is stronger than the tautology that a finite closure system has an
implication basis: the two-sided adjoints prove that no mixed packet/residual
hyperedge aimed at the residual category survives.  Mixed maps into a packet
are absorbed exactly into a base trace or joint kernel.

The resulting packet transfer is finite and exact.  It is not automatically
uniform over residual closed subcategories, and equality of its aggregate Q/S
transfers for arbitrary packets would be OP-strength.  Thus the theorem solves
the local restoration-presentation problem without disguising OP as a local
lemma.

The categorical proof applies to a representation-finite Artin algebra over
any field.  Modules are finite right modules.

## 1. Setup and the adjoint boundary objects

Let `A` be representation-finite and let `I` be an ideal.  Put

```text
C  = mod A,
C' = mod(A/I),
S  = ind C-ind C'.                                      (1.1)
```

The inclusion `C' -> C` is two-sided rejective.  For `X in C`, its epic left
and monic right `C'`-approximations are

```text
epsilon_X^+ : X ->> X^+ := X/XI,
epsilon_X^- : X^- := {x in X : xI=0} -> X.              (1.2)
```

For an additive subcategory `B subset C'`, write

```text
tr_B(Y) = sum_(B in B, f:B->Y) im f,                    (1.3)
k_B(Y)  = intersection_(B in B, f:Y->B) ker f.          (1.4)
```

For a packet subset `U subset S`, define `tr_U(Y)` and `k_U(Y)` in the same
way.  Since the category is finite and all Hom spaces have finite length, the
sums/intersections are realized by evaluation maps to or from finite direct
sums.

For `Y in S`, define the Q and S packet hyperedges over `B` by

```text
H_B^Q(Y) = inclusion-minimal U subset S-{Y}
           such that tr_B(Y)+tr_U(Y)=Y,                 (1.5Q)

H_B^S(Y) = inclusion-minimal U subset S-{Y}
           such that k_B(Y) intersection k_U(Y)=0.      (1.5S)
```

Equivalently, `U in H_B^Q(Y)` means that an object of `add(B union U)`
surjects onto `Y`, and `U in H_B^S(Y)` means that `Y` embeds into an object
of `add(B union U)`.  Repeated copies are already included: trace sums and
joint kernels are precisely the evaluation by **all** maps from or to all
finite direct sums.

## 2. Exact quotient-restoration theorem

> **Theorem 2.1 (Q packet Horn theorem).**  Let `B subset ind C'` be
> quotient-closed in `C'`.  For `T subset S`, the additive subcategory
> `add(B union T)` is quotient-closed in `C` if and only if both conditions
> below hold:
>
> ```text
> (boundary)  X in T => ind X^+ subset B;               (2.1)
>
> (internal)  U subset T and U in H_B^Q(Y) => Y in T
>             for every Y in S.                         (2.2)
> ```

Thus the restoration fiber is the closed-set system of a finite Horn
hypergraph: unary clauses `X -> ind X^+` ending at fixed base vertices, and
packet clauses `U -> Y` from `(1.5Q)`.

### Proof

Suppose first that `add(B union T)` is quotient-closed.  The object `X^+` is
a factor of every selected `X`, and lies in `C'`; hence all its indecomposable
summands lie in `B`.  If `U subset T` is a Q hyperedge ending at `Y`, an
epimorphism from `add(B union U)` to `Y` forces `Y` into the selected
subcategory.  This proves necessity.

Conversely, take an epimorphism

```text
f : B_0 direct_sum T_0 ->> Y,                            (2.3)
```

where `B_0 in add B`, `T_0 in add T`, and `Y` is indecomposable.

If `Y in C'`, every component `X -> Y` from a packet summand of `T_0`
factors through the epic left approximation `X ->> X^+`.  By `(2.1)`, all
such `X^+` lie in `add B`.  Therefore `(2.3)` factors as

```text
B_0 direct_sum T_0
  -> B_0 direct_sum (direct sum of X^+'s)
  ->> Y.                                                  (2.4)
```

The last map is epic because its composite is.  Quotient closure of `B` in
`C'` gives `Y in B`.

If `Y in S` and `Y notin T`, let `U subset T` be the support of the packet
summands in `T_0`.  Equation `(2.3)` says

```text
tr_B(Y)+tr_U(Y)=Y.                                      (2.5)
```

Delete redundant source types to obtain an inclusion-minimal
`U_0 subset U`; then `U_0 in H_B^Q(Y)`.  Condition `(2.2)` forces `Y in T`,
a contradiction.  Thus every indecomposable factor belongs to `B union T`.
The proof explicitly treats arbitrary direct sums.  QED.

## 3. Exact submodule-restoration theorem

> **Theorem 3.1 (S packet Horn theorem).**  Let `B subset ind C'` be
> submodule-closed in `C'`.  Then `add(B union T)` is submodule-closed in
> `C` if and only if
>
> ```text
> (boundary)  X in T => ind X^- subset B;               (3.1)
>
> (internal)  U subset T and U in H_B^S(Y) => Y in T
>             for every Y in S.                         (3.2)
> ```

### Proof

Necessity follows from the monomorphism `X^- -> X` and from the evaluation
embedding associated with a zero joint kernel.

For sufficiency, take a monomorphism

```text
Y -> B_0 direct_sum T_0.                                (3.3)
```

If `Y in C'`, every component `Y -> X` to a selected packet summand factors
through the monic right approximation `X^- -> X`.  By `(3.1)`, all these
`X^-` lie in `add B`.  Hence `(3.3)` factors through an object of `add B`,
and the first map of the factorization is monic because its composite is.
Submodule closure of `B` gives `Y in B`.

If `Y in S-T`, the support `U subset T` of the packet containers in `(3.3)`
satisfies

```text
k_B(Y) intersection k_U(Y)=0.                           (3.4)
```

Taking an inclusion-minimal sub-support gives a hyperedge in `H_B^S(Y)`,
contradicting `(3.2)`.  QED.

## 4. Exact polynomial transfer and a boundary-moment corollary

Let

```text
F_Q(B;q)=sum_(T satisfying (2.1)--(2.2)) q^|T|,
F_S(B;q)=sum_(T satisfying (3.1)--(3.2)) q^|T|.          (4.1)
```

The theorems give the exact decompositions

```text
R_Q(A;q)=sum_(B in L_Q(A/I)) q^|B| F_Q(B;q),            (4.2Q)
R_S(A;q)=sum_(B in L_S(A/I)) q^|B| F_S(B;q).            (4.2S)
```

There is a useful finite-interface specialization.  Suppose on the Q side
that:

1. `tr_B(Y)=0` for every residual base `B` and packet object `Y` (it is
   enough that `Hom(C',S)=0`);
2. every `X^+` is supported on one fixed finite boundary set
   `E subset ind C'`.

Then all internal hyperedges are independent of `B`, and `(2.1)` depends only
on the membership bit-vector `B intersection E`.  Hence there are fixed
packet polynomials `f_U(q)` such that

```text
R_Q(A;q)=sum_(U subset E) f_U(q)
          sum_(B in L_Q(A/I), B intersection E=U) q^|B|. (4.3)
```

By Boolean Moebius inversion, `(4.3)` can equivalently be written using the
containment moments

```text
P_V(q)=sum_(B in L_Q(A/I), V subset B)q^|B|             (4.4)
```

for `V subset E`.  There is a literal joint-kernel dual on the S side.

This is the rigorous **uniform boundary-moment transfer** available for a
thin rejective packet.  To apply it to every Iyama `n x m` rectangle one must
still check the two displayed hypotheses and identify the approximation
boundary `E` from that rectangle's ambient attachment.  The OCR diagram in
Iyama's 1998 paper determines the internal translation quiver but does not
specify a universal ambient boundary attachment, so no unconditional
all-rectangle formula is asserted here.

## 5. Four-point `2 x 2` rectangle and correction of the preceding note

The packet in
`2026-07-13-1247-codex-first-four-point-rejective-packet-calculus.md` is
precisely the irreducible `2 x 2` rectangle in the current Artin-module
realization.  Its internal source sequence

```text
0 -> p -> x direct_sum y -> i -> 0
```

gives the mesh-predecessor conjunction `{x,y} -> i`; its boundary is
`E={a,c}`.  Since `Hom(C',S)=0`, formula `(4.3)` is exactly the four-state
transfer calculated there.

Two wording corrections to that append-only note are recorded here:

1. in its Section 1, the modules **annihilated** by `Ae_2A` are `a,c`; the
   excluded packet `p,x,y,i` consists of the modules **not** annihilated by
   that ideal;
2. "first" there means the first irreducible multi-point packet treated in
   this campaign/canonical `2 x 2` rectangle, not a literature claim that no
   smaller-cardinality multi-point rejectable packet exists in every Artin
   category.

Neither correction changes the trace tables, Horn systems, or polynomial
identity of that note.

## 6. Circularity audit

Theorems 2.1 and 3.1 are local structural statements proved solely from
adjoint factorization and trace/joint-kernel evaluation.  They do not use OP.
Formula `(4.2)` is an exact partition of closed subcategories by residual
base and is likewise noncircular.

On the other hand, asserting

```text
sum_B q^|B|F_Q(B;q)=sum_B q^|B|F_S(B;q)                 (6.1)
```

for arbitrary paired packets would simply assert OP for the corresponding
extension.  Ordinary OP for `A/I` does not compare the boundary moments in
`(4.3)--(4.4)`.  A valid induction therefore needs an independently proved
packet symmetry, a boundary-moment law, or a class-specific evaluation; it
cannot cite `(6.1)` as a lemma.

The theorem nevertheless sharpens the Iyama route substantially: the only
genuinely multi-point data to control are the finite packet trace and
joint-kernel hypergraphs, and all residual interaction is confined to their
base trace/kernel state plus unary adjoint boundaries.

## Proposed ledger changes

None without owner instruction.  If later recorded, Theorems 2.1 and 3.1,
the exact transfers `(4.2)`, and the conditional boundary-moment transfer
`(4.3)` are `proved/agent`.  No aggregate Q/S packet identity is claimed in
general.

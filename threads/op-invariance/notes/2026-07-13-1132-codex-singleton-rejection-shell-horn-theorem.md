Date: 2026-07-13 11:32 JST
Agent: codex
Type: proof

# One-point rejection makes the exact restoration fiber a shell Horn system

## 0. Outcome

The one-rejection Schur-rigidity question from
`2026-07-13-1023-codex-packet-restoration-schur-green-formula.md` and
`2026-07-13-1110-codex-iyama-shell-realizable-hostile-sweep.md` has a positive
answer at the level actually needed for restoration fibers.

Let `P` be a one-point two-sided rejectable indecomposable.  Then `P` is
projective-injective.  If `B` is quotient-closed and does not contain `P`, then

```text
B union {P} is quotient-closed
iff every indecomposable summand of P/soc(P) belongs to B.       (0.1Q)
```

The literal dual is

```text
B union {P} is submodule-closed
iff every indecomposable summand of rad(P) belongs to B.         (0.1S)
```

The summands in `(0.1Q)` and `(0.1S)` are respectively the outgoing and
incoming one-arrow AR neighbours of `P`.  Thus the entire singleton
restoration fiber is determined by **shell support alone**.  The positive
Green values are unnecessary in this scope.  Equivalently, the
principal-deletion sign chamber in the Schur formulas is one-shell rigid.

There is an exact extension to every saturated chain of legal one-point
rejections.  If

```text
C_0 superset C_1 superset ... superset C_m,
ind C_(i-1) - ind C_i = {P_i},                            (0.2)
```

and `B` is quotient-closed in `C_m`, then a subset `T` of the rejected packet
can be restored exactly when

```text
P_i in T  implies
ind L_i subset B union {P_j : j>i and P_j in T},          (0.3Q)

L_i := the epic left C_i-approximation of P_i
     = P_i/soc_(C_(i-1))(P_i).
```

The dual rule replaces `L_i` by

```text
R_i := the monic right C_i-approximation of P_i
     = rad_(C_(i-1))(P_i).                                (0.3S)
```

Hence a singleton rejective chain gives a finite acyclic Horn system for the
whole exact restoration fiber.  Iyama's source-map rejection calculus further
shows that every residual summand occurring in the `L_i` or `R_i` lies in the
ordinary ambient one-arrow neighbourhood of the full packet.  Consequently
the marked ordered packet and the zero pattern of the ambient scalar Green
state on that shell determine every principal-deletion sign decision for the
chain.

This does **not** prove equality of the effective Schur matrices themselves,
and it does not treat an irreducible multi-point rejectable packet which admits
no chain of one-point rejective subcategories.  Those are the open residues.

The algebra is basic representation-finite over an algebraically closed field,
and modules are finite-dimensional **right** modules.  The categorical lemma
below in fact needs neither splitness nor representation-finiteness once the
displayed rejective approximations exist.

## 1. Exact one-point extension lemma

Let `C` be a finite Krull--Schmidt module category and let `C'` be a two-sided
rejective full additive subcategory with

```text
ind C = ind C' disjoint_union {P}.                        (1.1)
```

Write

```text
epsilon^+ : P -> P^+    for the epic left C'-approximation,
epsilon^- : P^- -> P    for the monic right C'-approximation.    (1.2)
```

Here `P^+` and `P^-` are allowed to be zero or decomposable.

> **Lemma 1.1 (one-point restoration).**  For an additive subcategory
> `X subset C'`:
>
> ```text
> X quotient-closed in C'
>   => [X union {P} quotient-closed in C
>       iff P^+ belongs to X],                            (1.3Q)
>
> X submodule-closed in C'
>   => [X union {P} submodule-closed in C
>       iff P^- belongs to X].                            (1.3S)
> ```

### Proof of `(1.3Q)`

Necessity is immediate: `epsilon^+` is an epimorphism from the newly included
object `P`, and `P^+` has no `P` summand, so quotient closure forces every
summand of `P^+` into `X`.

For sufficiency, let

```text
f : X_0 direct_sum P^r -> Y                              (1.4)
```

be an epimorphism with `X_0 in X` and `Y` indecomposable.  If `Y=P`, it is
already included.  Otherwise `Y in C'`.  Since `epsilon^+` is a left
`C'`-approximation, every component `P -> Y` factors through `epsilon^+`.
Thus `(1.4)` factors as

```text
X_0 direct_sum P^r
  -> X_0 direct_sum (P^+)^r
  -> Y.                                                   (1.5)
```

The second arrow is still epic because its composite is epic.  Its source
belongs to `X`, so quotient closure of `X` gives `Y in X`.

This proof explicitly handles an arbitrary finite direct sum and therefore
does not make the single-indecomposable quotient error from the OP adversarial
checklist.

### Proof of `(1.3S)`

If `X union {P}` is submodule-closed, the monomorphism `P^- -> P` forces
`P^- in X`.  Conversely, take a monomorphism

```text
Y -> X_0 direct_sum P^r.                                 (1.6)
```

If `Y=P`, there is nothing to prove.  Otherwise `Y in C'`, and every component
`Y -> P` factors through the right approximation `P^- -> P`.  Hence `(1.6)`
factors through `X_0 direct_sum (P^-)^r`.  The first arrow in this
factorization is monic because its composite is monic.  Submodule closure of
`X` gives `Y in X`.  QED.

## 2. The approximation objects for singleton rejection

For an Artin algebra, Iyama proves that a singleton is rejectable exactly when
its object is projective-injective.  A checkable local source is Osamu Iyama,
*Rejective subcategories of artin algebras and orders*, arXiv:math/0311281v1:

```text
references/derived/text/iyama-rejective-subcategories.txt,
lines 1027--1044.                                         (2.1)
```

The same source defines rejectivity by epic left and monic right
approximations at lines 739--750, identifies one-sided rejectivity with factor
or submodule closure at lines 763--781, and identifies two-sided rejective
subcategories of `mod A` with factor algebras at lines 889--920.  The source
uses left modules; the statements here are their right-module translation.

Let `P` be indecomposable projective-injective and let

```text
C' = add(ind C - {P}).                                   (2.2)
```

The two approximations in `(1.2)` are

```text
P^+ = P/soc(P),                 P^- = rad(P).             (2.3)
```

Indeed, a map `P -> Y` with indecomposable `Y != P` cannot be a split
monomorphism.  Since `P` is injective, any monomorphism out of `P` splits;
therefore the map has nonzero kernel.  The simple essential socle of the
indecomposable injective `P` lies in that kernel, so the map factors through
`P -> P/soc(P)`.  The projection is epic, hence it is the epic left
`C'`-approximation.

Dually, a map `Y -> P` with `Y != P` cannot be a split epimorphism.  Since `P`
is projective, an epimorphism onto `P` would split.  Its image is consequently
a proper submodule of the local projective `P`, hence lies in `rad(P)`.  This
gives the right approximation `rad(P) -> P`.

Both maps are minimal: an endomorphism of their middle object which fixes the
projection or inclusion is the identity.  They are therefore the boundary
source and sink maps at `P`.  It follows that the indecomposable summands of
`P/soc(P)` are precisely the outgoing AR-arrow neighbours of `P`, while those
of `rad(P)` are the incoming neighbours, with the usual multiplicities.

Lemma 1.1 now proves `(0.1Q)--(0.1S)`.

## 3. Translation into the exact Schur downdate

Use the deleted-set plus-Euler conventions of the 1023 note.  For a
quotient-closed base `B subset C'`, put

```text
D=ind C-B,       R=D-{P},
G=Phi_D^(-1),    w=alpha_D^T G>0.                        (3.1)
```

The exact Schur criterion there is

```text
B union {P} quotient-closed
iff G_PP != 0 and
    w_R-w_P G_PP^(-1)G_PR > 0.                           (3.2)
```

Combining `(3.2)` with `(0.1Q)` gives the representation-theoretic evaluation
of this apparently dense condition:

```text
G_PP != 0 and the row in (3.2) is positive
iff supp(P/soc(P)) subset B.                             (3.3)
```

The zero-extended scalar wall state on the one-arrow shell is zero exactly on
the vertices of `B` and strictly positive on the deleted vertices.  Thus its
zero support already decides `(3.3)`.  The S downdate similarly reduces to
`supp(rad(P)) subset B`.

This proves **sign-chamber rigidity** for singleton rejection.  It does not
say that two bases with the same scalar shell state have literally equal
effective shell Schur matrices `Sigma`; matrix equality is a stronger claim
than equality of all available singleton deletion decisions and is not used.

As the smallest check, for `A=k[x]/(x^2)` the rejectable packet is the
projective-injective `P`, and

```text
P/soc(P) = rad(P) = S.                                   (3.4)
```

Thus `P` can be restored over `{S}` but not over the empty base, exactly
recovering the nonuniform two-fiber example in the 1002/1029 notes.

## 4. Exact Horn recursion along a singleton rejective chain

Assume `(0.2)`, with every inclusion `C_i subset C_(i-1)` two-sided
rejective.  By the one-point rejection theorem, `P_i` is
projective-injective in the current module category `C_(i-1)`.  Put

```text
L_i=P_i/soc_(C_(i-1))(P_i) in add C_i,
R_i=rad_(C_(i-1))(P_i) in add C_i.                       (4.1)
```

> **Theorem 4.1 (sequential packet Horn rule).**  Let `B subset C_m`.
>
> If `B` is quotient-closed in `C_m`, then for every
> `T subset {P_1,...,P_m}`,
>
> ```text
> add(B union T) is quotient-closed in C_0
> iff for every i with P_i in T,
>     ind L_i subset B union {P_j:j>i and P_j in T}.      (4.2Q)
> ```
>
> If `B` is submodule-closed in `C_m`, the dual criterion is
>
> ```text
> add(B union T) is submodule-closed in C_0
> iff for every i with P_i in T,
>     ind R_i subset B union {P_j:j>i and P_j in T}.      (4.2S)
> ```

### Proof

Start with `B` in `C_m` and restore the vertices in the reverse order

```text
P_m, P_(m-1), ..., P_1.                                  (4.3)
```

Inductively, before considering `P_i`, the current category is

```text
X_i=add(B union {P_j:j>i and P_j in T}) subset C_i.       (4.4)
```

If `P_i` is not selected, quotient closure of `X_i` remains valid in
`C_(i-1)`: every quotient of an object of `C_i` stays in `C_i` because
`C_i` is factor-closed in `C_(i-1)`.  If `P_i` is selected, Lemma 1.1 says
exactly that restoration is legal iff `L_i in X_i`.  This is `(4.2Q)`.
The same induction with submodules and `R_i` proves `(4.2S)`.  QED.

The rule is a finite acyclic Horn system: the antecedent `P_i in T` only
forces vertices in the final base or packet vertices with larger index.  It
determines the entire exact fiber, not only its rank polynomial.

For the uniserial rejection chain of `k[x]/(x^n)`, one has

```text
L_i=R_i=P_(i-1),                                         (4.5)
```

with the simple endpoint forcing nothing.  The Horn system says that the
selected indecomposables form an initial length prefix, recovering the familiar
`[n+1]_q` row by an actual rejection recursion rather than by an assumed
uniform-fiber principle.

## 5. Iyama source-map localization puts the Horn boundary in one ambient shell

The objects in `(4.1)` are defined in successive quotient categories, whose
AR arrows need not be induced ambient arrows.  Nevertheless their **residual
summands** cannot escape the ordinary ambient one-arrow shell of the full
packet.  This is where Iyama's mesh deformation gives more than the abstract
approximation lemma.

For `S_i={P_1,...,P_i}`, transitivity of rejective inclusions makes `C_i`
rejective in `C_0`.  The epic left approximation `L_i` is consequently also
the left-adjoint compression of `P_i` directly from `C_0` to `C_i`.

In the source convention, write

```text
phi^- X = X-theta^-X+tau^-X.                             (5.1)
```

Iyama's legal rejection replaces a packet summand by its source middle and
changes the numerical vector by `-phi^- T`.  A terminal rejection of `P_i`
through the prefix packet therefore has the form

```text
L_i=P_i-sum_a phi^- T_a,       T_a in N S_i.             (5.2)
```

The cited 1998 paper is

> Osamu Iyama, *A generalization of Rejection Lemma of
> Drozd--Kirichenko*, J. Math. Soc. Japan **50** (1998), 697--718.

The checkable OCR source is

```text
references/derived/text/iyama-generalization-rejection-lemma.ocr.txt.
```

It defines the free mesh operators and full marked subquiver at lines
`188--263`, constructs source-map replacement at lines `438--572`, defines
legal numerical rejection and its update at lines `689--740`, and proves
terminal uniqueness and identification with the rejective compression at
lines `1063--1111`.  Section 1.5 explicitly says that the method and proofs
pass to Artin algebras by replacing an overorder with a quotient algebra
(lines `164--170`).

Let

```text
N^-(S_i)=S_i union union_(X in S_i) supp(theta^-X).       (5.3)
```

If `Y` lies outside `N^-(S_i)`, then the coefficient of `Y` in `(5.2)` is

```text
(L_i)_Y = -sum_a (tau^-T_a)_Y <= 0.                      (5.4)
```

But `L_i` is an actual object of `C_i`, so all its Krull--Schmidt
coefficients are nonnegative.  Hence `(L_i)_Y=0`.  Since `L_i` has no packet
summand,

```text
supp L_i subset N^-(S_i)-S_i subset N_AR(S)-S,            (5.5)
```

where `N_AR(S)` is the closed undirected ambient one-arrow neighbourhood of
the full packet `S=S_m`.  Dual sink rejection gives

```text
supp R_i subset N_AR(S)-S.                               (5.6)
```

Therefore every boundary membership test in `(4.2Q)--(4.2S)` is visible in
the zero pattern of the zero-extended scalar Green shell state used in the
1012/1110 computations.  For singleton-rejectable chains, those computations
were retaining more numerical information than the proof needs.

This argument uses source-map deformation, not generic sparse-matrix
locality.  The negative translate term in `(5.4)` is harmless precisely
because the terminal compression is an honest nonnegative object; it cannot
create positive support away from a source middle attached to the packet.

## 6. Exact theorem, conditional extension, and open residue

The status is deliberately separated.

### Exact theorems proved here

1. Lemma 1.1 for one-point rejective extensions.
2. The singleton projective-injective shell criteria `(0.1Q)--(0.1S)`.
3. The full sequential Horn criteria `(4.2Q)--(4.2S)`.
4. The ambient one-shell support localization `(5.5)--(5.6)` via Iyama's
   source/sink rejection vectors.
5. Consequently, principal-deletion **sign chambers** for every saturated
   singleton rejective chain are determined by the marked ordered packet and
   shell support, hence by the scalar shell state.

### Conditional extension

For a general finite two-sided rejectable packet `S` with residual `K`, the
same approximation proof decides restoration of the **entire** packet:

```text
B union S is quotient-closed
iff X^+_K belongs to add B for every X in S,              (6.1Q)
```

and dually with right approximations for submodule closure.  Iyama's terminal
toppling localizes these full-packet approximation objects in the ambient
shell.  This does not decide a proper subset `T subsetneq S`, because maps
from `T` to the unselected packet `S-T` need not factor through `K`.

Thus `(6.1)` becomes a whole-fiber theorem only under an additional condition
such as a singleton rejective filtration of the packet.  No such filtration
is assumed for an irreducible multi-point packet.

### Open residues

1. Does a genuine multi-point rejectable packet have a comparably finite
   source-map Horn presentation for **all** of its restoration subsets?
2. If not, do scalar Green values on the ordinary shell still determine its
   principal-deletion sign chamber by a subtler ladder identity?
3. Are the effective Schur operators `Sigma` themselves fixed by the scalar
   shell state?  The results here determine every deletion sign in the
   singleton-chain scope but do not prove literal operator equality.
4. An aggregate Q/S balance across irreducible multi-point packets is still
   required for general OP.

These are strictly narrower than OP: resolving the first two questions for
one packet supplies a local transfer state but does not itself identify the
global Q and S profile enumerators.

## Proposed ledger changes

None without owner instruction.  If later recorded, Lemma 1.1, Theorem 4.1,
and the source/sink one-shell localization `(5.5)--(5.6)` are
`proved/agent`.  Literal effective-operator rigidity and the arbitrary
multi-point packet fiber remain open.

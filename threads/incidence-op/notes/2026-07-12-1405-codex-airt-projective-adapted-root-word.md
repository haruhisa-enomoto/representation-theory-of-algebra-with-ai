Date: 2026-07-12 11:50 JST
Agent: codex
Type: proof

# The AIRT two-sector word is reduced, enumerates every tilted indecomposable, and starts projectively

## Outcome

Let `H=kQ` be hereditary over an algebraically closed field, let `T` be a
basic tilting `H`-module, and put

```text
B=End_H(T).
```

Assume that `B` is representation finite.  Brenner--Butler theory and the
two finite-class theorems of Amiot--Iyama--Reiten--Todorov (AIRT) then give a
specific reduced expression

```text
Omega_Q = a b,                                               (0.1)
```

relative to the fixed tilted presentation `(H,T)` and a fixed admissible
expression for the Coxeter element `c` of `Q`.  Its ordered inversion roots
are exactly the signed derived classes of **all** indecomposable `B`-modules.
Moreover:

1. the first occurrences of the simple reflections in `Omega_Q` label
   exactly the indecomposable projective `B`-modules;
2. the first position labels a simple projective `B`-module;
3. reversing `Omega_Q` gives the opposite root presentation, by the uniform
   root isometry `beta -> -w^{-1} beta`.

The projective-first-occurrence statement is the important refinement.  A
sorting presentation must have this property already in missing rank one:
deleting one indecomposable from the full quotient-closed class is possible
exactly when that indecomposable is projective, while singleton sorted
supports occur exactly at first occurrences.

This theorem repairs the root-word obligation for every representation-finite
tilted algebra, including tilted algebras whose hereditary presentation is
Euclidean or wild.  It does **not** prove that the deletion antimatroid is the
sorting antimatroid of the literal word (0.1).  Mixed traces across the tilted
wall still require braid interleaving.  The successful new braid representative
for the six-point incidence example shows that the earlier rank-one obstruction
was an obstruction to one fixed expression, not to the Weyl element or to the
existence of an adapted expression.

The second result below makes the remaining local issue exact.  At a valid
Bautista/APR step, quotient-closed classes avoiding the old simple projective
are in bijection with a precisely defined exceptional-boundary family on the
new side.  Its polynomial has the same formal `1+q` factorization as the
Bruhat left-ascent half.  What remains open is to realize that boundary family
as the sorted supports of an adapted braid representative.

## 1. The two finite hereditary sectors

Put

```text
U = Fac_H(T),
F = {M in mod H : Hom_H(T,M)=0}.
```

Brenner--Butler theory gives equivalences

```text
Y=Hom_H(T,-)   : U -> Y_B,
X=Ext^1_H(T,-) : F -> X_B,                                  (1.1)
```

and `(X_B,Y_B)` is a splitting torsion pair in `mod B`.  Consequently

```text
ind B = ind X_B disjoint-union ind Y_B.                      (1.2)
```

Since `B` is representation finite, both `U` and `F` have finitely many
indecomposables.

Fix an admissible Coxeter word `c`.  AIRT associates to the finite torsion
class `U` a unique co-`c`-sortable word, written in their indexing convention
as

```text
a = s_(u_r) ... s_(u_1),                                    (1.3)
```

and indecomposables `U_1,...,U_r` with roots

```text
delta_j=s_(u_1)...s_(u_(j-1))(alpha_(u_j)).                  (1.4)
```

Thus `{delta_j}=Inv(a^{-1})`.  Dually, the finite torsionfree
class `F` has a unique `c`-sortable word

```text
b = s_(v_1) ... s_(v_s)                                     (1.5)
```

and indecomposables `F_1,...,F_s` with roots

```text
epsilon_j=s_(v_1)...s_(v_(j-1))(alpha_(v_j)).                (1.6)
```

Thus `{epsilon_j}=Inv(b)`.

All roots in (1.4) and (1.6) are positive real roots.  A positive real root
has a unique indecomposable `H`-module.  Since `U intersect F=0`, it follows
that

```text
Inv(a^{-1}) intersect Inv(b) = empty.                        (1.7)
```

The exact AIRT source is Claire Amiot, Osamu Iyama, Idun Reiten and Gordana
Todorov, *Preprojective algebras and c-sortable words*, Proc. LMS 104 (2012):
the layer/root formula is at
`references/items/arxiv/1002.4131/source/csortable5.tex:442-487`, the finite
torsionfree classification at lines `866-874,958-1056`, and the dual finite
torsion-class construction at lines `1060-1130`.

## 2. The quotient-oriented reduced expression

### Theorem 2.1

The literal concatenation

```text
Omega_Q = a b
        = s_(u_r)...s_(u_1)s_(v_1)...s_(v_s)                 (2.1)
```

is reduced and has length

```text
r+s=|ind B|.                                                  (2.2)
```

Under one integral root-lattice identification, its inversion sequence is
labelled in order by

```text
Y(U_r),...,Y(U_1), X(F_1),...,X(F_s).                        (2.3)
```

### Proof

The word `a` is reduced.  The root at its position indexed by `j`, where the
positions are read `r,r-1,...,1`, is

```text
s_(u_r)...s_(u_(j+1))(alpha_(u_j)) = -a(delta_j).            (2.4)
```

For the `b` block, the root at its `j`th position is

```text
a(epsilon_j).                                                (2.5)
```

By definition of the inversion set,

```text
a(epsilon_j)<0  iff  epsilon_j in Inv(a^{-1}).               (2.6)
```

Equations (1.7) and (2.6) show that every root in (2.5) is
positive.  Hence the complete root sequence (2.4)--(2.5) is positive, which
is the standard reduced-concatenation criterion.  This proves that (2.1) is
reduced.

Let

```text
G: D^b(mod B) -> D^b(mod H)
```

be the inverse derived equivalence.  On the two Brenner--Butler sectors,

```text
G(Y(U))=U,            G(X(F))=F[1],                          (2.7)
```

up to the harmless opposite shift convention.  In either convention,
`[F[1]]=-[F]` in `K_0`.  Define

```text
phi = -a o K_0(G).                                           (2.8)
```

Then (2.4), (2.5), and (2.7) give

```text
phi[Y(U_j)] = -a(delta_j),
phi[X(F_j)] =  a(epsilon_j).                                 (2.9)
```

Thus (2.3) is exactly the root sequence of `Omega_Q`.  Finally, (1.2)
gives (2.2) and shows that no indecomposable is omitted.  QED

The reversed expression

```text
Omega_root = b^{-1}a^{-1}                                   (2.10)
```

is the expression recorded in the earlier tilted-window literature note.
Equation (2.1), rather than (2.10), is the orientation appropriate to quotient
closure because of the next theorem.

## 3. First occurrences are exactly the projectives

### Theorem 3.1

In the root-position labelling (2.3), the first occurrence of each simple
reflection labels an indecomposable projective `B`-module, and every
indecomposable projective occurs this way.  The first position labels a
simple projective.

### Proof

For a vertex `i`, put

```text
t(i)=max{j : u_j=i}.                                         (3.1)
```

AIRT's co-sortable construction gives

```text
T = direct-sum_i U_(t(i))                                   (3.2)
```

up to permutation and isomorphism; equivalently, these are the
Ext-projective generators of `Fac T`.  Since `T` is a full tilting module,
every vertex occurs in `a`.

Reading `a` from left to right means reading the indices
`r,r-1,...,1`.  Therefore the occurrence with index `t(i)` is precisely the
first occurrence of `s_i` in `a`, hence also in `a b`.  By (1.1) and (3.2),

```text
Y(U_(t(i)))=Hom_H(T,U_(t(i)))                                (3.3)
```

is the corresponding indecomposable projective `B`-module.  There are as
many of these as simple reflections, so this identifies exactly all
projectives.

For the first position, use the dual of AIRT's Hom-vanishing statement for
the `c`-sortable layers:

```text
Hom_H(U_j,U_k)=0  for j<k.                                   (3.4)
```

All summands of `T` other than `U_r` have indices below `r`, so (3.4) gives

```text
Hom_H(T/U_r,U_r)=0.                                          (3.5)
```

The reflection construction starts with simples and preserves
exceptionality, hence `End_H(U_r)=k`.  It follows that
`Hom_H(T,U_r)` is one-dimensional and is a simple projective `B`-module.
QED

This theorem also explains the necessary rank-one test.  For any
representation-finite algebra, deletion of a single indecomposable `M` from
the full quotient-closed class is feasible if and only if `M` is projective:
projectivity rules out generation by the other indecomposables, while for a
nonprojective `M` its projective cover generates it.  For a reduced word, a
singleton support is lexicographically first precisely at the first
occurrence of its letter.

## 4. Opposite reversal at root level

Let

```text
Omega_Q=s_(i_1)...s_(i_N),    w=<Omega_Q>,
beta_j=s_(i_1)...s_(i_(j-1))(alpha_(i_j)).                   (4.1)
```

The root at position `N+1-j` in the reverse word is

```text
gamma_(N+1-j)=-w^{-1}(beta_j).                               (4.2)
```

Indeed, cancellation in
`w^{-1} beta_j` leaves
`s_(i_N)...s_(i_j)(alpha_(i_j))`, which is the negative of the
reverse-prefix root.  Thus, if `D:mod B -> mod B^op` is vector-space duality,
define

```text
phi_op([D M])=-w^{-1}phi([M]).                               (4.3)
```

Then the indecomposable `B^op`-modules in reverse order have exactly the
root sequence of `reverse(Omega_Q)`.  The map in (4.3) is an integral
isometry of the symmetrized root lattice.

This is an opposite theorem for roots and reduced expressions only.  It does
not say that the literal reverse word is the quotient-sorting presentation of
`B^op`; a further braid change may be necessary.

## 5. Exact residual family at a valid Bautista step

The following statement keeps the exceptional-simple obstruction without
losing arbitrary direct sums.

Let `A` have a simple projective `S` satisfying the hypotheses of the APR
equivalence in Bautista's Theorem 4.1, let `A#` be the reflected algebra, and
let `E` be its new simple injective.  Write

```text
F_0: ind A\{S} -> ind A#\{E}                                (5.1)
```

for the induced bijection.  For a set `D'` of nonexceptional indecomposables
of `A#`, impose two conditions:

```text
(Q) add(D' union {E}) is quotient closed in mod A#;

(B) if 0 -> Y' -> Z' -> E^m -> 0 is exact,
    Y' lies in add D', and Z' has no E summand,
    then Z' lies in add D'.                                  (5.2)
```

Call such a set **E-boundary closed**.

### Proposition 5.1

The map `D -> F_0(D)` is a size-preserving bijection

```text
{quotient-closed D in ind A with S notin D}
       <-> {E-boundary-closed D' in ind A#\{E}}.             (5.3)
```

Consequently, if

```text
B_E(A#;q)=sum_(D' E-boundary closed) q^|D'|,
```

then

```text
R_Q(A;q)=(1+q) B_E(A#;q).                                   (5.4)
```

### Proof

The APR derived equivalence sends every nonexceptional `A`-module to a
nonexceptional `A#`-module in degree zero and sends `S[1]` to `E`.

Suppose first that `D` is quotient closed and avoids `S`.  To prove (Q), take
an epimorphism in `mod A#` from an object of `add(F_0D union {E})` onto an
indecomposable nonexceptional target.  Every map from `E` to a different
indecomposable is zero: a nonzero map is monic and splits because `E` is
injective.  Discard the `E` source summands.  The kernel cannot have an `E`
summand, since an embedding of injective `E` into a nonexceptional source
would split.  The resulting short exact sequence is entirely in the common
sector and pulls back to an epimorphism from `add D`.  Its target lies in
`D`.  Targets isomorphic to `E` are already included, proving (Q).

An exact sequence in (B) pulls back, after rotation of its derived triangle,
to

```text
0 -> S^m -> Y -> Z -> 0.                                    (5.5)
```

If `Y` lies in `add D`, quotient closure puts `Z` in `add D`.  This proves
(B).

Conversely, suppose `D'=F_0(D)` satisfies (Q) and (B), and take an epimorphism

```text
M ->> N,       M in add D.                                  (5.6)
```

The target is not `S`, because an epimorphism onto projective `S` splits and
`M` has no `S` summand.  Decompose the kernel as

```text
ker(5.6)=K_0 direct-sum S^m,
```

where `K_0` has no `S` summand, and factor (5.6) as

```text
M ->> L=M/K_0 ->> N.                                        (5.7)
```

The module `L` has no `S` summand: otherwise the composite `M->>L->>S`
would split and put `S` in `add M`.  Hence the first epimorphism in (5.7)
lies in the common APR sector.  Its image under `F_0` is an epimorphism from
`F_0(M)`, so (Q) puts `F_0(L)` in `add D'`.  The second exact sequence is

```text
0 -> S^m -> L -> N -> 0,
```

and becomes

```text
0 -> F_0(L) -> F_0(N) -> E^m -> 0.                           (5.8)
```

Condition (B) gives `F_0(N) in add D'`, hence `N in add D`.
This proves (5.3).  Finally, membership of the projective `S` is a free
quotient coordinate, so summing the two choices gives (5.4).  QED

The local primary source is R. Bautista, *On algebras close to hereditary
Artin algebras*, Theorem 4.1 at
`references/derived/text/bautista-algebras-close-hereditary.txt:2141-2166`.
The source supplies (5.1), not Proposition 5.1; the exceptional-boundary
argument above is new.

## 6. Exact Coxeter half and the remaining adapted-braid lemma

If a reduced expression for `w` begins with `s`, then `s` is a left descent
of `w`.  The Bruhat lifting property makes left multiplication by `s` a
fixed-point-free matching of `[e,w]`, with ranks differing by one.  Therefore

```text
P_w(t)=sum_(u<=w)t^length(u)
      =(1+t) sum_(u<=w, length(su)=length(u)+1) t^length(u).  (6.1)
```

In the reversed missing-set grading, (6.1) becomes

```text
q^N P_w(q^-1)
 =(1+q) q^(N-1)
   sum_(u<=w, length(su)=length(u)+1) q^-length(u).           (6.2)
```

Equations (5.4) and (6.2) are an exact formal match.  The remaining aggregate
identity is

```text
B_E(A#;q)
 = q^(N-1) sum_(u<=w, length(su)=length(u)+1) q^-length(u).  (6.3)
```

The stronger statewise form suggested by the new six-point braid certificate
is the following local statement.

> **Exceptional-extension adapted-braid lemma.**  At every valid
> Bautista/APR step, there is a braid representative of the complete tilted
> inversion element whose exceptional first occurrence labels the old simple
> projective and whose sorted supports on the common roots encode exactly
> conditions (Q) and (B).  Under reflection, the corresponding representative
> on the new side places the simple injective boundary so that the common
> sorted masks are preserved.

This lemma would imply (6.3), but it is strictly stronger.  Iterating it from
a hereditary ORT presentation would yield a sorting theorem along any valid
reflection chain which actually reaches that presentation.

No checked source proves this lemma.  Bautista's Proposition 4.12 only
normalizes the poset of indecomposable projectives; it does not give a
reflection chain enumerating all indecomposables or a reduction to a
hereditary algebra.  ORT's hereditary proof uses exactly an exceptional
extension lemma and a preprojective-ideal reducedness argument which are not
present in Bautista.  Thus neither the full statewise theorem nor (6.3) is
being claimed here.

## 7. Correction to the interpretation of the old six-point witness

The note
`2026-07-12-1345-codex-n6-root-sorting-obstruction.md` proves that one fixed
affine-`D5` reduced expression, with its inversion-root labelling, is not the
quotient sorting presentation: its second first-occurrence root labels a
nonprojective quotient of another indecomposable.

That expression was found by an inversion-set search.  It was never
identified with the literal AIRT expression (2.1).  More importantly, a new
braid-equivalent expression

```text
15254313254132541403201542301423103421                       (7.1)
```

has first-occurrence roots equal to the six projectives and passes the exact
statewise test on all `172800` quotient-closed classes.  Therefore the old
witness refutes only the fixed reflection order, exactly as its Scope section
states.  It does not refute the adapted-braid theorem above.

The successful word (7.1) was found by a braid search constrained first by
projectives and then by the low-rank deletion antimatroid.  No AIRT or
Bautista construction of (7.1) is currently known.

## Proposed ledger changes

- Add `proved/agent`: for every representation-finite tilted algebra and a
  fixed tilted presentation, the AIRT two-sector word `Omega_Q=a b` is
  reduced and its inversion sequence is the complete ordered signed root set
  of `ind B`.
- Add `proved/agent`: the first occurrences in `Omega_Q` label exactly the
  indecomposable projectives, and the first position labels a simple
  projective.
- Add `proved/agent`: reversal gives the opposite root presentation under
  `beta -> -w^{-1}beta`; do not promote this to a closure-system theorem.
- Add `proved/agent`: Proposition 5.1, the exact exceptional-boundary
  recurrence for a valid Bautista/APR step.
- Replace any broad reading of the old n6 correction by its literal scope:
  the fixed root order fails, while an adapted braid representative succeeds.
- Keep the exceptional-extension adapted-braid lemma and the aggregate
  half-polynomial identity (6.3) `open`.

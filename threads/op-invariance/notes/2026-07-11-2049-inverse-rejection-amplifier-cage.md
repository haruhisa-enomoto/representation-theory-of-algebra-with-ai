Date: 2026-07-11 20:49 JST
Agent: codex
Type: proof

# Inverse singleton rejection and the radical-square-zero amplifier cage

## 0. Outcome

The rooted recurrence from
`2026-07-11-2010-minimal-counterexample-rejection-core.md` suggested a
counterexample amplifier: find a representation-finite quotient `B` and a
projective/injective pair with

```text
Phi_Q(B,P_i;q) != Phi_S(B,I_j;q),                     (0.1)
```

then restore a singleton projective-injective socle object.  This note
determines exactly when the restoration is legal over a split basic algebra.

> **Inverse singleton-rejection theorem.**  Let `B` be split basic, let
> `P_i=e_iB`, `I_j=D(Be_j)`, and write `S_i=top P_i`, `S_j=soc I_j`.
> There is a split basic square-zero extension
>
> ```text
> 0 -> K -> A -> B -> 0,       K=e_iKe_j is one-dimensional, (0.2)
> ```
>
> for which `e_iA=D(Ae_j)` is projective-injective and `K=soc(e_iA)` if
> and only if
>
> ```text
> rad P_i isomorphic to I_j/soc I_j.                  (0.3)
> ```
>
> Choices of the isomorphism in (0.3) can give different extension
> presentations; uniqueness is not asserted.  Every extension produced this
> way has
>
> ```text
> ind A = ind B disjoint-union {e_iA}.                 (0.4)
> ```
>
> Consequently `A` is representation-finite exactly when `B` is, and a
> nonzero rooted defect (0.1) at a legal pair would be a certified full OP
> counterexample without any further finite-type obstruction.

The lollipop and outward `D4` rooted mismatches are illegal precisely because
they fail (0.3); this is stronger than a dimension check.  Generic Nakayama
pairs in the Auslander--Reiten sense do not suffice.

There is also a broad positive cage.

> **Radical-square-zero legal-pair theorem.**  Let `k` be algebraically
> closed and let `B` be split basic, representation-finite, and satisfy
> `(rad B)^2=0`.  Every pair satisfying (0.3) has
>
> ```text
> Phi_Q(B,P_i;q)=Phi_S(B,I_j;q).                       (0.5)
> ```
>
> Therefore every legal singleton projective-injective insertion over such a
> `B` preserves OP.

The proof of (0.5) is a marked refinement of the separated-Dynkin proof of OP.
The correct Coxeter datum is the greedy **position in the ORT sorting word**,
not a standard inversion-root halfspace.  A fixed ORT module slot is not, in
general, a fixed ordinary inversion root.

Exact GF(2) controls include asymmetric separated components of types
`A3/A4` and `D4/D5`.  The largest base has 29 indecomposables and 46,080
closed sets; its inverse insertion has 30 indecomposables and 48,000 closed
sets.  Both rooted recurrences agree coefficientwise.  Thus the equality is
not coming from an automorphism swapping the two marked separated components.

## 1. The necessary four-term splice

Suppose first that `A` has a singleton rejection object

```text
X=e_iA=D(Ae_j),       K=soc X,       B=A/K.            (1.1)
```

The rejection calculation gives

```text
X/K=P_i^B,             rad X=I_j^B.                    (1.2)
```

Since `K=S_j`, quotienting the inclusion `rad X subset X` by `K` gives

```text
rad P_i^B = rad X/K = I_j^B/S_j.                       (1.3)
```

Equivalently, there is an exact two-extension

```text
0 -> S_j -> I_j -> P_i -> S_i -> 0,                   (1.4)
```

whose middle map has kernel `soc I_j`, image `rad P_i`, and cokernel
`top P_i`.  This proves the necessity of (0.3).  Notice that equality of the
dimensions of `P_i` and `I_j` is only a weak shadow of (1.3).

For example, the quick rooted mismatches in the fixed battery are all
filtered out:

- in the lollipop, neither `rad P_1` nor `rad P_2` is the required injective
  quotient;
- in outward `D4`, `P_0` has a three-simple radical while `I_0/soc I_0=0`,
  and an arm projective is simple while its same-arm injective has nonzero
  quotient;
- the legal outward-`D4` pairs instead cross a simple projective arm with the
  simple injective center, and their rooted profiles agree by the free-toggle
  argument.

Thus a Nakayama-pair label or matching endpoint is not the legality test; the
entire module isomorphism (1.3) is load-bearing.

## 2. Sufficiency through the two-extension class

We prove the converse over an arbitrary field for a split basic `B`.  Put

```text
E=B/rad B = direct-sum_l k e_l,
K={}_i k_j,
```

where the radical acts trivially on both sides of `K`, `e_i` acts as the
left identity, and `e_j` as the right identity.

### 2.1 The relative bar identification

Because `E` is separable, the normalized `E`-relative bar complexes compute
ordinary Hochschild cohomology and Ext.  In degree `m`, the relevant cochains
are

```text
Hom_(E-E)((rad B) tensor_E ... tensor_E (rad B), K)
```

on the bimodule side and

```text
Hom_E(S_i tensor_E (rad B) tensor_E ... tensor_E (rad B), S_j)
```

on the right-module side.  Taking the `(i,j)` corner identifies these
complexes, including their differentials.  Hence there is a natural
isomorphism

```text
HH^2(B,{}_i k_j) isomorphic to Ext_B^2(S_i,S_j).       (2.1)
```

At the chain level, dimension shifting along

```text
0 -> rad P_i -> P_i -> S_i -> 0                       (2.2)
```

sends a normalized Hochschild cocycle `f` to the extension cocycle obtained
by restricting `f` to `rad P_i tensor B`.

### 2.2 Constructing the algebra

Assume (0.3) and choose an isomorphism

```text
theta:I_j/S_j -> rad P_i.                             (2.3)
```

Splicing the injective-envelope sequence

```text
0 -> S_j -> I_j -> I_j/S_j -> 0                      (2.4)
```

through (2.3) with (2.2) gives a class

```text
zeta_theta in Ext_B^2(S_i,S_j).                       (2.5)
```

Choose a normalized relative Hochschild cocycle `f` representing the
preimage of (2.5) under (2.1).  On the vector space

```text
A=B direct-sum K                                      (2.6)
```

define

```text
(b,x)(b',x')=(bb', b x' + x b' + f(b,b')).            (2.7)
```

The cocycle equation is exactly associativity of (2.7).  Normalization makes
the primitive idempotents of `E` idempotents in `A`.  The ideal `K` is
square-zero, `A/K=B`, and `A/rad A=B/rad B`, so `A` is again split basic.

The right radical of the corner projective fits into

```text
0 -> K -> rad(e_iA) -> rad P_i -> 0.                  (2.8)
```

Under the chain-level dimension shift above, the extension class of (2.8)
is exactly the class of (2.4) transported through `theta`.  Therefore

```text
rad(e_iA) isomorphic to I_j                           (2.9)
```

as a `B=A/K` module.  In particular its socle is the one-dimensional module
`K=S_j`.  Every simple submodule of the nonsimple local projective `e_iA`
lies in its radical, so

```text
soc(e_iA)=K.                                          (2.10)
```

Moreover (0.3) gives

```text
dim_k P_i=dim_k I_j,
dim_k(e_iA)=dim_k D(Ae_j).                            (2.11)
```

Embed `K` into its `A`-injective envelope `D(Ae_j)`.  Injectivity extends
this embedding across `K subset e_iA`.  The kernel misses the essential
simple socle (2.10), so the extended map is injective; equality of dimensions
in (2.11) makes it an isomorphism.  Thus

```text
e_iA isomorphic to D(Ae_j),                           (2.12)
```

which proves sufficiency.

If `rad P_i=0=I_j/S_j`, the class (2.5) is zero and (2.7) is the split
square-zero algebra extension: in bound-quiver language it adds an arrow
`i->j` killed on both sides by the old radical.  If the class is nonzero,
the same construction relaxes one minimal relation direction from `i` to
`j` into a new socle element.  This is the precise relation-extension form
of inverse rejection.

### 2.3 Representation type is automatic

The ideal `K` in (2.12) is a minimal radical ideal and its corner projective
and injective coincide.  The singleton criterion from
`2026-07-11-2010-minimal-counterexample-rejection-core.md` therefore gives

```text
{M in ind A: MK != 0}={e_iA}.                         (2.13)
```

Every other indecomposable is killed by `K`, hence is exactly an
indecomposable `B`-module; conversely every indecomposable `B`-module remains
indecomposable after inflation.  This proves (0.4), including

```text
A representation-finite iff B representation-finite. (2.14)
```

Thus associativity and finite type impose no extra obstruction after (0.3).
The only remaining counterexample question in the singleton branch is the
rooted equality itself.

## 3. Consequence for the rejection amplifier

For the algebra constructed above, the exact rejection recurrence is

```text
R_Q(A;q)=R_Q(B;q)+q Phi_Q(B,P_i;q),
R_S(A;q)=R_S(B;q)+q Phi_S(B,I_j;q).                   (3.1)
```

Hence, whenever `B` is OP-positive,

```text
R_Q(A;q)-R_S(A;q)
 =q(Phi_Q(B,P_i;q)-Phi_S(B,I_j;q)).                  (3.2)
```

There is no theorem-strength hidden lemma in this reformulation: (0.3) is a
checkable module condition on the proper quotient, and (2.7) constructs the
candidate counterexample explicitly.  Conversely, (3.2) shows that proving
rooted equality for all legal pairs is exactly the safe-rejection theorem,
not ordinary OP for arbitrary marked pairs.

## 4. Radical-square-zero legal pairs always compensate

Assume now that `k` is algebraically closed, `(rad B)^2=0`, and `B` is
representation-finite.  Let `Q` be its quiver.  There are no multiple arrows,
and its separated graph `G` is a Dynkin forest.  Write `H=kG` for the
hereditary separated algebra and `v=|Q_0|`.

### 4.1 The legal condition is equality of local stars

Since all radicals are semisimple,

```text
rad P_i       = direct-sum_(i->u) S_u,
I_j/soc I_j   = direct-sum_(u->j) S_u.                (4.1)
```

Thus (0.3) is equivalent to equality of the two neighbour sets

```text
U={u:i->u}={u:u->j}.                                  (4.2)
```

In `G`, the separated lift of the nonsimple projective `P_i` is the
hereditary projective on the star

```text
i^+ -- {u^-:u in U};                                  (4.3)
```

after passing to `B^op` and dualizing, the lift of `I_j` is the corresponding
projective on the isomorphic star

```text
j^- -- {u^+:u in U}.                                  (4.4)
```

External edges may make the two ambient Dynkin components nonisomorphic;
only the marked standard parabolic stars in (4.3)--(4.4) agree.

### 4.2 Marked separated reduction

The proof of the radical-square-zero profile theorem separates a closed state
into its nonsimple part `X` and its simple choices.  Keeping a fixed
nonsimple module `M` marked gives, without changing that proof,

```text
Phi_Q(B,M;q)=Phi_Q(H,tilde M;q)/(1+q)^v.              (4.5)
```

Indeed the two sums over top-closed nonsimple sets containing `M` are

```text
B: sum_X q^(|X|+ts(X)) (1+q)^(v-ts(X)),
H: sum_X q^(|X|+ts(X)) (1+q)^(2v-ts(X)).              (4.6)
```

The second is exactly `(1+q)^v` times the first.  Dually,

```text
Phi_S(B,I_j;q)
 =Phi_Q(H_op,tilde(DI_j);q)/(1+q)^v.                 (4.7)
```

### 4.3 The Coxeter prefix-parabolic lemma

The remaining marked hereditary equality uses the following elementary
sorting-word fact.

Let `(W,S)` be finite Coxeter, let `L subset S` be pairwise commuting, and
let `s notin L`.  Suppose an ORT Coxeter block starts with the letters of
`L`, followed by `s`.  For `w in W`, scan the infinite Coxeter word from the
left to obtain its leftmost reduced subword.  At each scanned letter `a`, the
letter is selected exactly when `a` is a left descent of the current element;
if selected, replace the current element by `a w`.

Put `J=L union {s}` and take the left parabolic decomposition

```text
w=h x,       h in W_J,       x in {}^J W,
ell(w)=ell(h)+ell(x).                                  (4.8)
```

For every `g in W_J`,

```text
ell(gx)=ell(g)+ell(x).                                 (4.9)
```

Therefore all greedy decisions in the displayed prefix occur entirely in
`h`; in particular, whether the marked position `s` is selected depends only
on `h`.  The length enumerator for either choice at that position factors as

```text
P_({}^J W)(t) times the corresponding local enumerator in W_J. (4.10)
```

This is a position statement about the ORT leftmost word.  Replacing it by a
fixed ordinary inversion-root condition would be invalid already in type
`A2`.

For the separated quiver, order the first Coxeter block by listing every
minus vertex first; these reflections commute.  Put the marked `i^+` first
among the plus vertices, which also commute with one another.  Then

```text
W_J = W(star on i^+ and U^-)
      times W(A1)^(v-|U|).                            (4.11)
```

On the opposite side, list every plus vertex first and put `j^-` first among
the minus vertices.  Equation (4.2) gives an isomorphism between the two
parabolic systems (4.11).  Their local marked-position enumerators and their
Poincare polynomials agree; the ambient Weyl group is the same separated
forest with its two signs exchanged.  Formula (4.10) therefore gives

```text
Phi_Q(H,tilde P_i;q)=Phi_Q(H_op,tilde(DI_j);q).       (4.12)
```

ORT grades a closed category by `N-ell(w)` rather than `ell(w)`, but the two
sides have the same `N`, so the factorization remains valid after this grade
reversal.  Combining (4.5), (4.7), and (4.12) proves (0.5) when `U` is
nonempty.

If `U` is empty, `P_i` is simple projective and `I_j` is simple injective.
Each is a free toggle on its respective closure lattice, so

```text
Phi_Q(B,P_i;q)=q R_Q(B;q)/(1+q),
Phi_S(B,I_j;q)=q R_S(B;q)/(1+q).                      (4.13)
```

Ordinary radical-square-zero OP proves equality in (4.13).  This completes
the radical-square-zero legal-pair theorem.

## 5. Exact asymmetric controls

The paired verifier constructs the radical-square-zero bases

```text
i -a_l-> u_l -b_l-> j,       a_l b_l=0               (5.1)
```

for `1<=l<=r`.  In the tail cases it adds `u_1 -c-> t` and kills every new
length-two path.  It then constructs the inverse algebra by replacing the
relations `a_l b_l=0` with

```text
a_1b_1=a_2b_2=...=a_rb_r.                            (5.2)
```

The common path in (5.2) is the singleton socle ideal.  On one QPA module
list per algebra the verifier checks:

1. `rad P_i isomorphic to I_j/soc I_j` over the base;
2. `P_i^A isomorphic to I_j^A` after insertion;
3. `|ind A|=|ind B|+1`;
4. both exact rooted profiles and both recurrences (3.1);
5. `R_Q=R_S` for the base and the insertion.

The exact results are:

| case | separated graph of `B` | `|ind B| -> |ind A|` | `#L(B) -> #L(A)` |
|---|---|---:|---:|
| one arm | `2A2 + 2A1` | `5 -> 6` | `18 -> 24` |
| two arms | `2A3 + 2A1` | `10 -> 11` | `144 -> 168` |
| two arms + asymmetric tail | `A3 + A4 + 3A1` | `14 -> 15` | `720 -> 840` |
| three arms | `2D4 + 2A1` | `21 -> 22` | `4608 -> 4800` |
| three arms + asymmetric tail | `D4 + D5 + 3A1` | `29 -> 30` | `46080 -> 48000` |

Here `#L` is the common exact Q/S closed-set count.  The rooted counts in the
five rows are respectively `6,24,120,192,1920`; all coefficient arrays, not
just totals, agree.

Artifacts:

```text
experiments/op-invariance/rejection_amplifier_probe.py
data/op-invariance/rejection_amplifier_probe.json
results/op-invariance/rejection_amplifier_probe.md
```

Exact command:

```text
bash tools/uv-run python experiments/op-invariance/rejection_amplifier_probe.py
```

## 6. Adversarial audit

1. **Direct sums.**  Every recorded Q closure uses spans of all Hom images;
   every S closure uses joint kernels.  No single-source quotient test is
   used.
2. **Necessity versus sufficiency.**  The four-term splice is proved both
   ways.  Finite type is not inferred from a quiver sketch; it follows from
   the singleton active-locus theorem, and the verifier independently sees
   exactly one new indecomposable.
3. **Associativity.**  The inverse algebra is defined by a Hochschild
   two-cocycle; the cocycle equation is precisely the associativity check.
4. **No generic Nakayama-pair claim.**  Generic projective/injective pairs in
   the lollipop and `D4` have rooted defects.  Only the exact module condition
   (0.3) is called legal.
5. **No false inversion refinement.**  Section 4 uses greedy ORT positions
   and parabolic decomposition, not standard inversion-root membership.
6. **Field scope.**  The inverse construction is for split basic algebras over
   any field.  The proved radical-square-zero marked theorem is stated over
   an algebraically closed field, matching the proved ORT/radical-square-zero
   ledger scope.  The exact controls are separately certified over GF(2).
7. **Not a global OP reduction.**  The theorem cages only the singleton
   rejection branch over radical-square-zero quotients.  Legal pairs over
   deeper-Loewy quotients remain a genuine counterexample target.

## Proposed ledger changes

1. Record the inverse singleton-rejection criterion: over a split basic
   quotient `B`, a legal projective-injective socle insertion at `(i,j)` exists
   exactly when `rad P_i isomorphic to I_j/soc I_j`; it is constructed by the
   corresponding Hochschild/Ext-two class.
2. Record that a legal insertion adds exactly one indecomposable and preserves
   representation-finiteness; hence any legal rooted defect immediately gives
   a full OP counterexample through the exact rejection recurrence.
3. Record the radical-square-zero legal-pair theorem (algebraically closed
   scope): every legal rooted pair compensates, by marked separated reduction
   and the greedy ORT prefix-parabolic lemma.
4. Record the exact five-case GF(2) certificate, including the asymmetric
   `A3/A4` and `D4/D5` separated-component controls.

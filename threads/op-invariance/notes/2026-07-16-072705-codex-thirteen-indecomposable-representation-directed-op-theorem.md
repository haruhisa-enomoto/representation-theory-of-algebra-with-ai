Date: 2026-07-16T07:27:05+09:00
Agent: codex
Type: proof
Campaign: representation-directed-op-algebraically-closed
Strand: realizable-first-contact
Related strands: Tits-roots, low-size-sieve, counterexample-search

# Graded OP for representation-directed algebras with thirteen indecomposables

## Outcome

> **Theorem.** Let `k` be algebraically closed and let `A` be a basic
> representation-directed finite-dimensional `k`-algebra with exactly thirteen
> isomorphism classes of indecomposable modules. Then
>
> ```text
> R_Q(A;q)=R_S(A;q).
> ```

Together with claims 78--79, graded OP holds for every representation-directed
algebra over an algebraically closed field with at most thirteen
indecomposables. A representation-directed counterexample therefore has at
least fourteen indecomposables.

The proof extends the simple/arrow/wedge classification by one layer. Exactly
two genuinely asymmetric five-simple bound quivers survive. Both are
representation-directed with thirteen indecomposables, and both satisfy OP.
Their rank profiles are

```text
[1,5,15,32,53,72,82,80,67,48,29,14,5,1],
[1,5,15,33,57,81,96,96,81,57,33,15,5,1].
```

The first is a one-point extension of the commutative diamond; the second is a
no-band string algebra with one surviving length-two path. Field-independent
proofs of the displayed equalities are given below. The finite controls are
reproduced by

```text
experiments/op-invariance/representation_directed_n13_boundary.py
data/op-invariance/representation_directed_n13_boundary.json
results/op-invariance/representation_directed_n13_boundary.md.
```

## 1. Counting setup

Use the restrictions and notation of the eleven- and twelve-object theorems.
For a connected algebra, `r` is the number of simples, `m` the number of
arrows, and

```text
W(Q)=sum_v [ C(indeg(v),2)+C(outdeg(v),2) ].
```

The ordinary quiver is acyclic, simple, and triangle-free, and

```text
13=|ind A| >= r+m+W(Q).                                  (1.1)
```

Every graph cycle contributes at least two wedges. We also use the corrected
projective-exhaustion lemma:

```text
|ind A|=r+m+W(Q)  =>  rad^2 A=0.                         (1.2)
```

Indeed the displayed simples, arrow modules, and wedge modules then exhaust
all indecomposables, including every indecomposable projective, and all are
annihilated by `rad^2 A`.

Since `m>=r-1`, (1.1) gives `r<=7`.

## 2. Seven and six simples

For `r=7`, one has `m=6` and `W=0`. The connected graph is a coherently
oriented path `A_7`, so the Dynkin-quotient theorem gives OP.

For `r=6`, a cycle would give `13>=6+6+2=14`, impossible. Thus `m=5` and the
graph is a tree. If `W<=1`, its underlying graph is `A_6`, `D_6`, or `E_6`,
and the Dynkin-quotient theorem applies. If `W=2`, equality holds in (1.1), so
(1.2) and the radical-square-zero theorem give OP. Larger `W` is impossible.

## 3. Five simples: trees

Let first `m=4`. The `A_5` and `D_5` trees are covered by the
Dynkin-quotient theorem. It remains to orient the four-arm star. If `p` arms
enter the center and `4-p` leave, then

```text
W=C(p,2)+C(4-p,2).
```

### Balanced orientation

For `p=2`, encode which of the four in-arm/out-arm composites survive by a
`2 x 2` zero-one matrix. The opposite algebra transposes this matrix. Every
`2 x 2` zero-one matrix is row-column permutation equivalent to its transpose:
classify by the number of ones, and for two ones distinguish the adjacent and
matching shapes. Hence every balanced bound star is self-opposite and
satisfies graded OP, independently of its indecomposable count.

### One-in/three-out orientation

For `p=1` or `3`, the basic count is twelve. If no composite survives, the
algebra is radical-square-zero and has twelve indecomposables. If at least one
survives, kill all but one surviving composite to obtain a quotient `A'`.
Quotients of a representation-directed algebra are representation-directed.

Write the one-in/three-out quiver as

```text
a -> c -> d,e,f
```

with `acd` the unique surviving composite in `A'`. Its Tits form is

```text
q=x_a^2+x_c^2+x_d^2+x_e^2+x_f^2
  -x_a x_c-x_c(x_d+x_e+x_f)+x_a x_e+x_a x_f.
```

Its nonnegative `1`-roots are exactly

```text
(0,0,0,0,1), (0,0,0,1,0), (0,0,1,0,0),
(0,1,0,0,0), (0,1,0,0,1), (0,1,0,1,0),
(0,1,0,1,1), (0,1,1,0,0), (0,1,1,0,1),
(0,1,1,1,0), (0,1,1,1,1), (0,2,1,1,1),
(1,0,0,0,0), (1,1,0,0,0), (1,1,1,0,0).
```

The dimension-vector theorem therefore gives `|ind A'|=15`, so
`|ind A|>=15`. Thus this orientation cannot occur at thirteen. This corrects
the preliminary active-state suggestion that the asymmetric star might be an
`n=13` candidate.

The orientations with all four arms on one side already violate (1.1).

## 4. Five simples: two or more cycles

If `m=6`, the cycle lemma and (1.1) force `W=2` and equality in (1.1). Hence
`rad^2 A=0` by (1.2), and OP follows. A triangle-free graph on five vertices
has at most six edges, so no larger `m` occurs.

## 5. Five simples: the unicyclic case

It remains to take `m=5`. If `W=3`, equality in (1.1) again gives
radical-square-zero. If `W>=4`, (1.1) fails. Thus only `W=2` needs analysis.
The underlying graph is either a five-cycle or a four-cycle with one pendant
edge.

### 5.1 The five-cycle

An acyclic orientation with `W=2` has one source and one sink on the cycle.
Its two directed source-sink arms have lengths `1+4` or `2+3`.

In the `1+4` case, label the long arm

```text
s -> u -> v -> w -> t
```

and retain the direct arrow `s->t`. The thin module on the four vertices
`{s,u,w,t}`, with nonzero maps on `s->u`, `s->t`, and `w->t`, is
indecomposable and is annihilated by `rad^2 A`. It is distinct from all
simples, arrow modules, and three-vertex wedges. If `rad^2 A` were nonzero,
some indecomposable projective with nonzero radical square would be a second
extra module. Therefore thirteen forces `rad^2 A=0`.

In the `2+3` case, write the arms

```text
s -> a -> t,       s -> b -> c -> t.
```

Suppose `rad^2 A` is nonzero. A nonzero length-two path gives a projective
`P_x` and an injective `I_y`, both outside the twelve basic modules. If there
were only one extra indecomposable, they would be isomorphic. This is
impossible:

- for `s->a->t`, `P_s` contains the arrow vertex `b` while `I_t` contains the
  arrow vertex `c`;
- for `s->b->c`, `P_s` also contains `a`, while `I_c` does not; and
- for `b->c->t`, `I_t` also contains `a`, while `P_b` does not.

If more than one length-two subpath survives, distinct tops or distinct socles
already give two extra projectives or injectives. Hence nonzero radical square
forces at least fourteen indecomposables. At thirteen the algebra is
radical-square-zero and satisfies OP.

### 5.2 Four-cycle with a pendant edge

Up to reflection and passage to the opposite, the `W=2` orientations have two
forms.

In the first, the four-cycle has adjacent source and sink. There is a
four-vertex connected thin module obtained by keeping the two arrows out of
the cycle source and the remaining arrow into the cycle sink, and setting the
fourth cycle arrow to zero. It is annihilated by `rad^2 A` and is not among
the twelve basic modules. As in the `1+4` five-cycle, any nonzero radical
square supplies a distinct projective, so thirteen forces radical-square-zero.

In the second form the cycle is a diamond and the pendant arrow enters its
source (or, dually, leaves its sink):

```text
             a       c
        4 -e-> 0 ---> 1 ---> 2
                  \       /
                   b     d
                    -> 3 ->
```

There are four length-two paths `ea,eb,ac,bd`. At thirteen there is exactly
one indecomposable beyond the twelve basic modules.

- Two surviving paths with distinct starts or ends give distinct extra
  projectives or injectives.
- If exactly one of `ac,bd` survives, the two connected sincere thin modules
  obtained by killing the first or second arrow on the zero arm have the same
  dimension vector, contradicting representation-directedness.
- If both `ac,bd` survive without a relation, the affine diamond subalgebra is
  representation-infinite. A one-dimensional relation involving both paths is
  the commutative relation after rescaling.

Consequently, up to swapping the two arms and taking opposites, precisely two
non-radical-square-zero presentations survive:

```text
D:  ea=eb=0,       ac=bd;
P:  eb=ac=bd=0,    ea nonzero.
```

They are handled next.

## 6. Exceptional algebra D: a commutative-diamond extension

Let `B` be the commutative-diamond algebra on `{0,1,3,2}`. The algebra `D`
has exactly the eleven indecomposable `B`-modules plus the new simple `L` at
vertex `4` and the arrow module `P` on `4->0`. Indeed, for a `B`-module `M`,
the possible new-vertex map lands in

```text
ker(M_0->M_1) intersect ker(M_0->M_3).
```

Inspection of the eleven indecomposable diamond modules shows that this
intersection is nonzero only for the simple `S_0`. Thus the new-vertex part is
just the `A_2` category on `L,S_0,P`. This also shows field-independently that
there are thirteen indecomposables. The nonzero maps involving the new modules
point from the old category to `P` and from `P` to `L`, so directedness is
inherited from `B`.

Put

```text
B(q)=1+4q+10q^2+18q^3+25q^4+29q^5+28q^6
     +23q^7+16q^8+9q^9+4q^10+q^11.
```

For quotient closure, the new coordinates have the single implication
`P=>L`; they do not force or receive any old module. Hence

```text
R_Q(D;q)=(1+q+q^2)B(q).                                 (6.1)
```

For submodule closure, `P=>S_0` and `L` is free. Direct inspection of the
eleven thin diamond modules gives the stronger pointed fact that `S_0` is a
free coordinate in the submodule-closed family of `B`: none of the minimal
joint-kernel implications has `S_0` as target or antecedent. Therefore

```text
B(q)=(1+q)C(q),
C(q)=1+3q+7q^2+11q^3+14q^4+15q^5+13q^6
     +10q^7+6q^8+3q^9+q^10.
```

Separating whether `S_0` is absent or present gives

```text
R_S(D;q)
 =(1+q)[C(q)+q(1+q)C(q)]
 =(1+q+q^2)B(q)=R_Q(D;q).                               (6.2)
```

This proves the first displayed profile over every field for which the
diamond list has the stated split form, in particular over algebraically
closed `k`.

## 7. Exceptional algebra P: exact string Horn calculation

The algebra `P` is a no-band string algebra. Its thirteen strings have the
following dimension vectors in vertex order `(4,0,1,3,2)`:

```text
X=11100, U=01110, C=00101, D=00011, T=00001,
L=10000, E=11000, R=01010, V=00111, S=01000,
I=00100, J=00010, A=01100.
```

The string graph maps give the following complete minimal Horn rules. On the
quotient side:

```text
X=>L,E; E=>L; U=>R,S,A; R=>S; A=>S;
{C,D}=>V; C=>I; V=>I,J; D=>J.                           (7.1)
```

On the submodule side:

```text
{X,R}=>U; {R,A}=>U; V=>C,D; C=>T; D=>T; V=>T;
E=>S; X=>I; U=>I,J; A=>I; R=>J; X=>A.                  (7.2)
```

These rules are field-independent: every indecomposable is one of the listed
strings and every graph-map image is a coordinate subspace with coefficient
one. They are direct-sum-safe trace and joint-kernel rules, not merely rules
for quotients or submodules of individual strings.

Enumerating the subsets of these thirteen labels satisfying (7.1) and (7.2)
gives on both sides

```text
1+5q+15q^2+33q^3+57q^4+81q^5+96q^6+96q^7
 +81q^8+57q^9+33q^10+15q^11+5q^12+q^13.               (7.3)
```

For completeness, all nonzero maps between distinct strings point forward in
the order

```text
T,D,C,V,J,I,U,A,X,R,S,E,L.
```

Thus `P` is representation-directed. Equations (7.1)--(7.3) prove graded OP
over the algebraically closed field without transporting a finite-field module
census.

## 8. Four or fewer simples and disconnected algebras

With four simples, a tree has type `A_4` or `D_4` and the Dynkin-quotient
theorem applies. The four-cycle relation classification from the eleven- and
twelve-object theorems is independent of the requested count and supplies no
thirteen-object representation-directed case. With at most three simples the
connected graph is a Dynkin path.

If `A` is disconnected and has thirteen indecomposables, every component has
at most twelve. Claim 79 gives OP componentwise, and the closure polynomials
multiply. This completes the proof.

## 9. Adversarial checklist

- The earlier asymmetric-star candidate is explicitly refuted at `n=13`; it
  has fifteen Tits roots and is not used as a thirteen-object control.
- The unicyclic argument never assumes that a path involved in a parallel-path
  relation defines a thin module.
- Equality in the basic count uses indecomposable projectives to deduce
  `rad^2 A=0`.
- The two exceptional algebras are certified over the algebraically closed
  field by explicit module classifications; the GF(2)/GF(3) runs are
  independent reproducibility checks only.
- Horn rules (7.1)--(7.2) use traces and joint kernels, hence closure under
  quotients/submodules of arbitrary direct sums.
- The theorem closes only `n<=13`. It is not an induction for arbitrary `n`.

## Proposed ledger changes

1. Add at `proved/agent`: every representation-directed algebra over an
   algebraically closed field with `|ind A|<=13` satisfies graded OP.
2. Raise the first-counterexample floor from `n>=13` to `n>=14`.
3. Replace the incorrect active candidate at `n=13` by the two classified
   exceptional algebras `D` and `P`, both now closed positive cases.
4. Record the two exact profiles and the permanent reproduction artifacts.
5. Continue at `n=14`; no general induction has yet been obtained.

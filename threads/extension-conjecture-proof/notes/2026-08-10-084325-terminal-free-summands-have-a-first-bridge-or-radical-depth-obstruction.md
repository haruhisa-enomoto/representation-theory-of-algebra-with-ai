# Terminal free summands have a first bridge or radical-depth obstruction

Date: 2026-08-10T08:43:25+09:00
Agent: codex
Type: finite obstruction filtration for the nonzero top-Yoneda-cokernel branch

## Statement

Retain Claim 68's bounded right-module setup. Put `J=rad(A)`, let
`P_bullet->S_p` be the minimal projective resolution, and suppose

```text
q=dim coker(Ext_A^(M-1)(S_p,S_p) tensor Ext_A^1(S_p,S_p)
             -> Ext_A^M(S_p,S_p))>0.                    (1)
```

For

```text
B=A/(AfA+J^2),       L=P_bullet tensor_A B,              (2)
```

Claim 68 gives a strict terminal summand and projection

```text
L=B^q[-M] direct-sum L_red,       epsilon_B:L->L.         (3)
```

Let `ell` be the nilpotence index of `J` and set

```text
A_r=A/J^r,       P^(r)=P_bullet tensor_A A_r
                                                   (2<=r<=ell). (4)
```

The projection `epsilon_B` has a first nonzero lifting obstruction of
exactly one of the following kinds.

1. **Linear bridge obstruction.** It does not lift to a chain endomorphism
   of `P^(2)`. The obstruction is a nonzero class in the degree-one
   cohomology of the kernel of

   ```text
   End_(A_2)(P^(2)) -> End_B(L).                          (5)
   ```

2. **Radical-depth obstruction.** It lifts through `A_r` for some maximal
   `r>=2`, but no lift extends to `A_(r+1)`. For every chain lift
   `epsilon_r`, the commutator of a graded lift to `A_(r+1)` defines a
   nonzero class

   ```text
   o_r(epsilon_r) in H^1 ker(
      End_(A_(r+1))(P^(r+1)) -> End_(A_r)(P^(r))).        (6)
   ```

   The kernel in (6) consists of matrices with coefficients in the
   semisimple bimodule `J^r/J^(r+1)`.

One of these alternatives must occur. A lift through every radical layer
would give a chain endomorphism of `P_bullet` base-changing to
`epsilon_B`, which Claim 68 proves impossible. Thus the abstract
nonliftability has a first finite layer: bridge-linear or radical-deep.

## Obstruction theory

For any surjection of coefficient algebras `R'->R` occurring above, write

```text
C'=End_(R')(P tensor R'),       C=End_R(P tensor R),
K=ker(C'->C).                                             (7)
```

Take a chain endomorphism `e in Z^0(C)` and a graded lift
`tilde e in (C')^0`. Its commutator with the differential lies in `K^1`:

```text
partial(tilde e)=d tilde e-tilde e d.                    (8)
```

Equation `partial^2=0` makes (8) a cocycle. Changing the graded lift alters
it by a boundary in `K`; hence it defines a class `o(e) in H^1(K)`. The
class vanishes exactly when one can correct `tilde e` by an element of
`K^0` to obtain a chain lift. This proves (5)--(6).

At a radical step `A_(r+1)->A_r`, this obstruction theory is even more
rigid. Every coefficient of `K` lies in `J^r/J^(r+1)`, while every
minimal differential entry lies in `J`. Therefore

```text
partial(K)=0.                                             (8a)
```

Indeed, both products in the commutator lie in `J^(r+1)`. Thus
`H^1(K)=K^1`: the obstruction in (6) is the literal path-layer
commutator, and changing the graded lift in the new layer cannot alter it.
Different chain lifts at the preceding layer may still give different
literal commutators; maximality says that none of them is zero.

Every graded endomorphism lifts from `A_r` to `A_(r+1)`, because maps
between the quotient projectives are matrices in idempotent corners of the
coefficient algebra and those corner maps are surjective. The same holds
from `B` for the specific constant projection (3). Since `J^ell=0`, only
finitely many radical stages occur. If every obstruction vanished, (3)
would lift to `A`, contrary to Claim 68. This proves the dichotomy.

## Explicit form of the linear bridge obstruction

Write

```text
P_i=direct-sum_v (e_v A)^(n_(i,v))
```

and let `D_(i,a)` be the scalar coefficient matrix of an ordinary-quiver
arrow `a` in the linear part of `d_i`. If that coefficient runs from the
multiplicity space `W_(i,u)=k^(n_(i,u))` to
`W_(i-1,v)=k^(n_(i-1,v))`, a chain endomorphism of `P^(2)` has semisimple
vertex matrices `X_(i,v)` satisfying

```text
X_(i-1,v) D_(i,a)=D_(i,a) X_(i,u)                       (9)
```

for every arrow coefficient. Products of radical entries vanish modulo
`J^2`, so radical parts of the endomorphism do not change (9).

For a lift of (3), the marked matrices are prescribed:

```text
X_(M,p)=projection onto ker(ell_M),
X_(i,p)=0                                      (i!=M),   (10)
```

while all matrices at complementary vertices are unknown. Thus the linear
bridge obstruction vanishes exactly when the intertwining system
(9)--(10) has a solution along the complete linearized resolution. Because
`pA` disappears after degree `M`, the infinite part of this system lies
entirely in the complementary `fAf` tail.

## Boundary exposed

Claim 68's free terminal summand cannot be dismissed merely as a new
idempotent after base change. Its failure to lift is witnessed at a definite
place.

- A failure already in (9)--(10) is a bridge-linear obstruction carried by
  the actual incoming/outgoing arrow matrices adjoining the final marked
  term to the complementary tail.
- A first failure in (6) is supported in a definite radical layer
  `J^r/J^(r+1)`, and (8a) makes it a literal nonzero matrix rather than a
  class modulo further corrections. This is the correct input shape for
  Claim 57's strategy: lift the lower layers, factor the first commutator
  through the away-supported correction resolution, and test whether block
  stabilization forces a new marked return.

The theorem does not yet prove that either obstruction propagates. It
removes the unfiltered phrase “the idempotent does not lift” and replaces it
by the exact finite obstruction which a propagation theorem must consume.

The left-module version follows by passing to `A^op`.

## Canonical implications

- Every nonzero top-Yoneda-cokernel branch has a first obstruction either in
  the linear bridge representation or in one explicit radical layer.
- The linear obstruction is the solvability failure of (9)--(10).
- The radical-depth obstruction is a canonical commutator class in (6),
  independent of the chosen graded lift; its obstruction complex has zero
  differential.

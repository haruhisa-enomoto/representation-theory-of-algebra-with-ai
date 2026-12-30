Date: 2026-07-15T17:27:46+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: full-colon-conservation
Related strands: signed-incidence, noninvertible-morita-context, common-core-pascal-current

# Core-shadow balance is filtered Morita equivalence of two orthogonal closure projectors

## Outcome and status

The fixed-sandwich formulation admits a precise trace/Morita-context form
which is equivalent in strength but exposes a genuinely different proof tool.
On the rational vector space on one raw common-core fiber, the two closure
maps linearize to commuting idempotents.  After subtracting their common
rank-one top projector, they become orthogonal idempotents `p,q`.  Weak
core-shadow balance is Murray--von Neumann equivalence of `p,q` in the full
endomorphism algebra.  Graded core-shadow balance is exactly their equivalence
in the algebra of endomorphisms preserving the descending coordinate-rank
filtration.  Equivalently, the defect `p-q` must be a filtered cross
commutator with partial inverses.

This is not claimed as a proof of OP.  It is tool-bearing because a dense,
signed, noninvertible cross operator can prove balance by cyclic trace without
pairing raw states or shadows.  It gives a sharply testable sufficient lemma:
construct external filtered operators whose two cross corners are mutual
partial inverses.

The first canonical operators do not solve that lemma.  The algebra generated
by the closures has identically zero cross corners.  The filtered upper-zeta
operator also has zero cross corners universally.  The external lower-zeta and
lower-Mobius operators have exact cross ranks only `2/1` and `0/0` on loop
core `1991`, against relative dimension `7/7`; on mixed D5 core `519186` their
ranks are `8/8`, against `41/41`.  Thus unlabelled incidence inversion fails
even for weak balance on the mandatory controls.  A surviving operator must
carry representation-theoretic data, with the atomic channel subspaces
`L J_x R` from the concurrent fixed-sandwich package providing the first live
candidate labels.

## 1. The four simultaneous projectors

Fix one common core `K`.  Let

```text
F=F_K={R:jR=K}
```

be its raw union semilattice, and let `c,d:F->F` be the commuting extensive
join closures.  Their composite is the constant top map:

```text
cd=dc=t,             t(R)=K.
```

Over `Q`, put `V=Q[F]`, with basis `e_R`, and linearize the set maps:

```text
C(e_R)=e_(cR),       D(e_R)=e_(dR),       T(e_R)=e_K.
```

Then

```text
C^2=C,  D^2=D,  T^2=T,
CD=DC=T,  CT=TC=DT=TD=T.                              (1.1)
```

Define the relative projectors

```text
p=C-T,               q=D-T,                            (1.2)
r=I-C-D+T.
```

Direct calculation from (1.1) gives

```text
p^2=p,  q^2=q,  pq=qp=0,
T,p,q,r are pairwise orthogonal and sum to I.           (1.3)
```

Thus `V` is the simultaneous-eigenspace decomposition

```text
V = V_11 direct-sum V_10 direct-sum V_01 direct-sum V_00,
V_11=im T,  V_10=im p,  V_01=im q,  V_00=im r.         (1.4)
```

Write

```text
C_K=Fix(c),           D_K=Fix(d).
```

These are respectively the exact Q and S shadows over `K`.  For every
`A in C_K-{K}` and `B in D_K-{K}`, put

```text
u_A=e_A-e_K,          v_B=e_B-e_K.
```

Since `p(e_R)=e_(cR)-e_K` and `q(e_R)=e_(dR)-e_K`, one has the explicit bases

```text
im p = direct-sum_(A in C_K-{K}) Q u_A,
im q = direct-sum_(B in D_K-{K}) Q v_B.                (1.5)
```

In particular,

```text
dim im p=|C_K|-1,      dim im q=|D_K|-1.                (1.6)
```

This identifies the weak core defect with
`dim V_10-dim V_01`, not merely with a formal trace of unrelated matrices.

## 2. The coordinate-rank filtration recovers the graded profiles

Give `V` the descending filtration

```text
F^m V = span{e_R: |R|>=m}.                              (2.1)
```

Because `R subset cR,dR,K`, all of `C,D,T,p,q` preserve this filtration.
For `A!=K`, the vector

```text
u_A=e_A-e_K
```

lies in `F^|A| V` and has leading associated-graded term `e_A`; the second
term has strictly larger rank.  The distinct leading terms in (1.5) therefore
give

```text
Hilb(gr im p;q)=sum_(A in C_K-{K}) q^|A|,
Hilb(gr im q;q)=sum_(B in D_K-{K}) q^|B|.               (2.2)
```

Adding the common term `q^|K|` recovers the two exact core-shadow profiles.
Equivalently, if

```text
L_X(q)=sum_(R in F) X_(R,R) q^|R|
```

is the diagonal Lefschetz polynomial in the raw basis, then

```text
L_p(q)=Hilb(gr im p;q),       L_q(q)=Hilb(gr im q;q).   (2.3)
```

Indeed, the diagonal of `C` is the indicator of `Fix(c)`, while the diagonal
of `T` is one only at `K`.

## 3. Exact Morita-context equivalence

Let `End_F(V)` be the algebra of endomorphisms preserving every filtration
space in (2.1).  For idempotents `p,q` in an algebra, use the following
Murray--von Neumann convention: `p~q` when there are cross maps

```text
x=p x q,       y=q y p,       xy=p,       yx=q.         (3.1)
```

Then the following are equivalent.

1. The exact Q and S rank profiles over `K` agree.
2. `im p` and `im q`, with their induced filtrations, are strictly filtered
   isomorphic.
3. `p~q` in `End_F(V)`.

The equivalence of 1 and 2 follows from (2.2): finite filtered vector spaces
over a field are classified by their associated-graded dimensions.  If
`u:im q->im p` is a filtered isomorphism with filtered inverse, extend it and
its inverse by the two projections:

```text
x=u q,          y=u^(-1) p.
```

They lie in `End_F(V)` and satisfy (3.1).  Conversely, (3.1) restricts `x,y`
to mutually inverse filtered maps on the two images, proving 3 implies 2.

Dropping the filtration gives the weak version:

```text
|C_K|=|D_K|  iff  p~q in End_Q(V).                      (3.2)
```

Under (3.1), the defect is literally a cross commutator:

```text
p-q=xy-yx=[x,y].                                        (3.3)
```

Passing to the associated graded and taking cyclic trace proves every rank
coefficient vanishes.  This is the promised trace mechanism.  It permits
dense signed matrices and asks for no support matching.  Conversely, because
`p,q` are filtered idempotents with the bases (1.5), equality of their graded
trace classes supplies the filtered equivalence above.

Thus an independently attackable sufficient-and-necessary gate is:

> Construct representation-labelled filtered operators `H,G` such that,
> with `x=pHq` and `y=qGp`, one has `xy=p` and `yx=q`.

The equations are target-strength, so solving them remains necessary before
claiming OP.  Their new content is the allowable mechanism: a nonlocal
Morita-context index or filtered chain homotopy can replace all pointwise
matching attempts.

## 4. Closure-generated operators cannot cross the defect spaces

The most economical context fails formally.  Let

```text
A_0=Q[C,D,T] subset End_F(V).
```

It is commutative, and every element preserves all four simultaneous
eigenspaces in (1.4).  Hence, for every `a in A_0`,

```text
p a q = a p q = 0,       q a p = a q p = 0.            (4.1)
```

Unless both relative spaces vanish, no `x,y` satisfying (3.1) can be built
from the closures themselves.  A genuinely external operator is mandatory.

This agrees with, and independently reconstructs the relevant formal boundary
of
`2026-07-15-171712-codex-product-defect-pairings-and-semilattice-morita-context-collapse.md`:
Möbius diagonalization of the internal raw semilattice algebra leaves only the
common top tensor channel.  The projector calculation here additionally
identifies the exact external cross-corner equations and their graded
filtration.

## 5. The canonical incidence operators also fail

The first operator outside the closure algebra is zeta incidence.  Define

```text
Z_up(e_X)   = sum_(Y in F, X subset Y) e_Y,
Z_down(e_X) = sum_(Y in F, Y subset X) e_Y.             (5.1)
```

The upper operator preserves the descending filtration, but it cannot cross.
If `B in D_K-{K}`, then `cB=K`.  Every `Y superset B` satisfies
`cY superset cB=K`, hence `cY=K`, so `p(e_Y)=0`.  Therefore

```text
p Z_up q=0,               q Z_up p=0                    (5.2)
```

for every fixed common-core system, not just the controls.

The lower operator can cross but lowers the filtration.  In the bases
`u_A,v_B`, its first cross corner has the exact entry

```text
(p Z_down q)_(A,B)
 = |c^(-1)(A) intersect down(B)| - |c^(-1)(A)|.         (5.3)
```

If `E_A` is the extreme point of the Boolean c-cell under `A`, then (5.3) is

```text
1_(E_A subset B) 2^|(A intersect B)-E_A|
  - 2^|A-E_A|.                                          (5.4)
```

The reverse corner is the handed analogue.  Let `Mu_down=Z_down^(-1)` be the
Möbius operator of the induced raw poset.  Its entries are obtained from
(5.3) by replacing the two cell cardinalities with the corresponding sums of
`mu_F(Y,B)` and `mu_F(Y,K)`.

The exact audit reconstructs the raw fibers from the permanent Boolean-cell
certificate and computes rational ranks:

| core | raw states | relative dimensions | `p Z_up q / q Z_up p` | `p Z_down q / q Z_down p` | `p Mu_down q / q Mu_down p` |
|---|---:|---:|---:|---:|---:|
| loop `1991` | 144 | `7/7` | `0/0` | `2/1` | `0/0` |
| mixed D5 `519186` | 720 | `41/41` | `0/0` | `8/8` | `8/8` |

Thus neither zeta orientation nor Möbius inversion supplies even a weak
partial equivalence on either mandatory control.  In particular, the failure
is stronger than a bad choice of inverse: the candidate cross map itself has
very small exact rank.

Permanent artifacts:

```text
experiments/op-invariance/closure_projector_incidence_context.py
data/op-invariance/closure_projector_incidence_context.json
results/op-invariance/closure_projector_incidence_context.md
```

Exact command:

```text
uv run python experiments/op-invariance/closure_projector_incidence_context.py
```

The verifier checks the input artifact hash, reconstructs both Boolean-cell
partitions independently, verifies they give the same raw fiber and satisfy
`cd=dc=K`, computes induced-poset Möbius columns, and uses exact rational
Gaussian elimination.  Python byte-compilation and `git diff --check` pass.

## 6. Sharp remaining lemma

The filtered-projector formulation survives, but its input must be richer
than unlabelled closure and incidence.  The concurrent exact calculation in
`2026-07-15-171712-codex-product-defect-pairings-and-semilattice-morita-context-collapse.md`
shows that pairwise product subspaces `L_A R_B` also have duplicate rows, while
the first atomic channel family

```text
(A,B,x) |-> L_A J_x R_B
```

separates both shores on loop `1991` and mixed D5 `519186` (but not crossing).
That identifies the next precise construction problem:

> Build a filtered, representation-labelled operator `H_K` from inclusions
> and boundary maps among the atomic channel subspaces `L_A J_x R_B`, then
> prove that `pH_Kq` admits a filtered cross inverse (or construct reverse
> injections giving the two coefficientwise inequalities).  Add deeper words
> or an AR/boundary label where crossing remains unseparated.

This is not a rename of equality: `H_K` must be given before its rank is known,
and the partial-inverse equations then prove balance by cyclic trace.  The
loop/D5 ranks above prevent the unlabelled zeta/Möbius operator from being
silently substituted for that missing representation-theoretic differential.

## Proposed ledger changes

1. Under row 72/O12, add the tool-bearing equivalent formulation: on each raw
   core fiber, `p=C-T` and `q=D-T` are orthogonal idempotents; weak balance is
   their ordinary Murray--von Neumann equivalence and graded balance is their
   equivalence in the descending-rank-filtered endomorphism algebra.
2. Record the formal no-go `p Q[C,D,T] q=q Q[C,D,T] p=0`; a trace homotopy must
   use an external operator.
3. Record that filtered upper zeta has universally zero cross corners, while
   lower zeta/Möbius have exact ranks `2/1,0/0` on loop `1991` and `8/8,8/8`
   on mixed D5 `519186`, far below relative dimensions `7` and `41`.
4. Keep the filtered Morita-context route active with the sharp next lemma:
   construct a representation-labelled cross operator from actual atomic
   channel subspaces `L J_x R` (and deeper crossing data as needed), not from
   closure, unlabelled incidence, or pairwise product scalars alone.

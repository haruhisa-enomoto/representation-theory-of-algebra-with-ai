Date: 2026-07-11 17:26 JST
Agent: codex
Type: proof

# Source/sink peeling: an exact boundary recurrence and a minimal-counterexample cage

## Outcome

Deleting a source vertex does give an exact recurrence, but not a scalar one.
If

```text
T=B[M]=[ k  M ]
       [ 0  B ]
```

and `s=S_*` is the new simple injective, partition the indecomposables into
old, `s`, and genuinely mixed types.  Then

```text
R_Q(T;q)=(1+q)R_Q(B;q)+q F_Q(T,B;q),                    (0.1)
R_S(T;q)=(1+q)(R_S(B;q)+F_S(T,B;q)).                    (0.2)
```

The two boundary polynomials have exact fibers over old closed states.  On
the Q side a mixed object contributes its old shadow `coker(phi)`; on the S
side it contributes its entire old component `X`.  This is a strict reduction
of the full profiles to the source boundary, and it includes arbitrary direct
sums.

If `B` satisfies OP, then OP for `T` is equivalent to

```text
q F_Q=(1+q)F_S.                                         (0.3)
```

In complete generality (0.3) is still target-strength, not an induction
proof.  The certified bowtie projective tail is a finite counterexample to a
stronger scalar peeling hope: its old and new closed-set counts are `126` and
`1920`, so `R(T)` is not an integral-polynomial multiple of `R(B)`.  The thin
projective crossing tail gives the same warning (`504` and `3120`).

What survives is a precise minimal-counterexample theorem.  Over an
algebraically closed field, if a connected representation-finite algebra
minimal among OP counterexamples has a source vertex, then its attaching
module `M` must satisfy all of the following.

1. The vertex-deleted algebra `B` already satisfies OP, but the boundary
   identity (0.3) fails.
2. `M` is not split simple injective, and the mixed subspace category does not
   collapse to the two new types `{S_*,P_*}`.
3. `top M` is squarefree and has length at most three.  Equivalently, the
   source has no parallel arrows and at most three outgoing arrows.
4. For every brick `X` of `B`, `dim Hom_B(M,X)<=1`.
5. Among bricks receiving a nonzero map from `M`, there are no four which are
   pairwise Hom-orthogonal.
6. `B` is nonsemisimple.  A semisimple deletion produces only hereditary
   `A1`, `A2`, `A3`, or `D4`, all of which satisfy OP.

The dual assertions hold at a sink, with simple projective, socle,
`Hom_B(X,M)`, and coextension in place of the source data.  Thus an acyclic
minimal counterexample, if one exists, has a genuinely nonsemisimple hard
attachment at every extremal vertex; all easy star and split-simple peels are
excluded.

No OP theorem for arbitrary one-point extensions is claimed.

## 1. Source-extension partition

Use the exact triple model from
`2026-07-11-1648-one-point-extension-amplifier-wall.md`.  A right `T`-module
is

```text
Z=(V,X,phi),  phi:V tensor M -> X,
```

and a morphism `(V,X,phi)->(W,Y,psi)` is a compatible pair `(b,a)`.
Write

```text
iX=(0,X,0),
s=S_*=(k,0,0),
p=P_*=(k,M,id).
```

Every module has

```text
0 -> iX -> (V,X,phi) -> s^(dim V) -> 0.               (1.1)
```

After splitting off the kernel of the adjoint map

```text
hat(phi):V -> Hom_B(M,X),                              (1.2)
```

every new indecomposable other than `s` has injective `hat(phi)`.  Let

```text
O=i(ind B),
N=ind T minus (O union {s}).                           (1.3)
```

For `Z=(V,X,phi) in N`, define its two old shadows

```text
qsh(Z)=coker(phi),      ssh(Z)=X.                      (1.4)
```

They need not be indecomposable.  This distinction is the source of the
boundary asymmetry.

## 2. Exact boundary recurrence

For `D subset ind B`, define two fiber polynomials.  Put

```text
Phi_Q(D;q)=sum_E q^|E|,                                (2.1)
```

where the sum is over nonempty `E subset N` for which

```text
iD union E union {s} in L_Q(T),                        (2.2)
```

and put

```text
Phi_S(D;q)=sum_E q^|E|,                                (2.3)
```

where the sum is over nonempty `E subset N` for which

```text
iD union E in L_S(T).                                  (2.4)
```

Finally set

```text
F_Q(T,B;q)=sum_(D in L_Q(B)) q^|D| Phi_Q(D;q),
F_S(T,B;q)=sum_(D in L_S(B)) q^|D| Phi_S(D;q).         (2.5)
```

### Theorem 2.1 (source-boundary recurrence)

Equations (0.1)--(0.2) hold.  Moreover every nonzero term in the fibers obeys
the exact old-shadow saturation conditions

```text
ind Fac_B(add(D union {qsh(Z):Z in E}))=D              (2.6)
```

on the Q side, and

```text
ind Sub_B(add(D union {ssh(Z):Z in E}))=D              (2.7)
```

on the S side.

### Proof

First consider Q closure.  If a Q-closed set contains a mixed indecomposable
`Z`, (1.1) makes `s` a quotient of a direct sum of copies of `Z`; hence it
must contain `s`.

Conversely, old objects together with copies of `s` cannot generate a mixed
quotient.  Indeed a map `s->Z` has the form `(b,0)` and compatibility says

```text
hat(phi_Z)b=0.
```

The adjoint is injective for `Z in N`, so `b=0`.  Maps from old objects have
zero new component as well.  Thus no map from a direct sum of old objects and
`s` can be epic onto `Z`.  It follows that Q-closed sets with no mixed type
are exactly

```text
iD,  iD union {s},       D in L_Q(B).                  (2.8)
```

They contribute `(1+q)R_Q(B;q)`.  Every remaining set has the unique form
(2.2), whose extra `s` contributes the leading `q` in (0.1).

If `C=iD union E union {s}` is Q-closed, then its old part is Q-closed in
`B`.  The exact old-slice formula for the trace of arbitrary direct sums is

```text
Fac_T(add C) intersect i(mod B)
 =i Fac_B(add(D union {qsh(Z):Z in E})).                (2.9)
```

Since `C` is closed, (2.9) is exactly (2.6), not merely a necessary
single-object test.

For S closure, `s` is a free coordinate.  Here is the direct-sum proof.  If
`C` is S-closed and does not contain `s`, take

```text
L <= Y direct-sum s^r,       Y in add C.
```

Then `K=L intersect s^r` is a sum of copies of the simple injective `s`, so
`K` is injective and splits from `L`.  A complement embeds into `Y` and lies
in `add C`; hence adjoining `s` preserves S closure.  Conversely, an embedding
of `s` into a sum of indecomposables different from `s` would split and
contradict Krull--Schmidt, so deleting `s` also preserves S closure.  Therefore
every S-closed set has a unique representative not containing `s`, and the
toggle contributes the factor `(1+q)` in (0.2).

Among the representatives without `s`, those with no mixed type are exactly
`iD`, `D in L_S(B)`.  The old-slice joint-kernel formula is

```text
Sub_T(add(iD union E)) intersect i(mod B)
 =i Sub_B(add(D union {ssh(Z):Z in E})),                (2.10)
```

which gives (2.7) and completes the proof.  ∎

### Corollary 2.2 (boundary criterion)

Subtracting (0.2) from (0.1) gives

```text
R_Q(T)-R_S(T)
 =(1+q)(R_Q(B)-R_S(B))+qF_Q-(1+q)F_S.                  (2.11)
```

Thus if `B` satisfies OP, then `T` satisfies OP exactly when (0.3) holds.
This is useful as a diagnostic and in the easy cases below.  Without an
independent description of the two mixed fibers, however, (0.3) is equivalent
to the remaining OP assertion and must not be called a proof.

## 3. Two genuine peeling cases

### 3.1 Split simple-injective peel

If `M` is simple injective and `End_B(M)=k`, the compensation theorem proved
in `2026-07-11-1648-one-point-extension-amplifier-wall.md` gives

```text
R_Q(B[M];q)=[3]_q R_Q(B;q),
R_S(B[M];q)=[3]_q R_S(B;q).                            (3.1)
```

Consequently OP for `B` implies OP for `B[M]`.  Dually, a coextension by a
split simple projective is peelable.  Iterating such source and sink deletions
is a valid induction: every step multiplies both profiles by `[3]_q`.

### 3.2 Semisimple star peel

Suppose `B=k^r`, `M` is the direct sum of its `r` pairwise nonisomorphic
simples, and `T=B[M]` is connected.  Then `T` is the path algebra of the star
with one new source and `r` sinks.  It is representation-finite precisely for
`r<=3`, and in those cases

```text
r=0: A1,   R_T=[2]_q,
r=1: A2,   R_T=[2]_q[3]_q,
r=2: A3,   R_T=[2]_q[3]_q[4]_q,
r=3: D4,   R_T=[2]_q[4]_q^2[6]_q.                     (3.2)
```

Since `R_B=[2]_q^r`, this is an explicit source-peeling recurrence

```text
R_T=L_r(q)R_B,

L_0=[2],
L_1=[3],
L_2=[3](1+q^2),
L_3=[6](1+q^2)^2.                                    (3.3)
```

Both Q and S have these hereditary profiles.  For `r>=4`, killing all but
four old vertices gives the affine four-arm star, so the extension is
representation-infinite.  Thus A2, the outward A3 fork, and center-source D4
are the complete finite semisimple-deletion hierarchy; there is no next case.

The same conclusion holds with an additional disconnected factor on which
`M` is zero, by multiplicativity of both OP profiles.

## 4. Finiteness constraints from the subspace category

The source boundary is not arbitrary in finite representation type.  The
following two lemmas are useful independently of OP.

### Lemma 4.1 (brick-Hom obstruction)

Assume `k` is algebraically closed.  If `X` is a `B`-brick and

```text
d=dim_k Hom_B(M,X)>=2,
```

then `B[M]` is representation-infinite.

### Proof

For every nonzero `f:M->X`, form

```text
Z_f=(k,X,f).                                           (4.1)
```

Its adjoint is injective.  An endomorphism is a pair `(lambda,a)` with
`a in End_B(X)=k` and `af=f lambda`, so `a=lambda` and

```text
End_T(Z_f)=k.
```

Thus every `Z_f` is a brick.  Two such triples are isomorphic exactly when
`f` and `g` span the same line in `Hom_B(M,X)`.  The projective space
`P^(d-1)(k)` therefore gives infinitely many pairwise nonisomorphic
indecomposables.  ∎

For `X=S_i`, this already says that repeated multiplicity of `S_i` in
`top M` is impossible.  The direct quotient proof is field-independent: a
top multiplicity `m_i>=2` gives the `m_i`-arrow Kronecker algebra as a
quotient, as independently derived in
`2026-07-11-1711-finite-type-exposure-boundary.md`.

### Lemma 4.2 (four-orthogonal-brick obstruction)

Assume `k` is algebraically closed.  Suppose `X_1,...,X_4` are bricks such
that

```text
Hom_B(X_i,X_j)=0 for i != j,
Hom_B(M,X_i) != 0 for every i.                         (4.2)
```

Then `B[M]` is representation-infinite.

### Proof

By Lemma 4.1 one may choose a nonzero `f_i:M->X_i`, unique up to scalar if
the extension were finite.  Put `V=k^2` and choose four pairwise distinct
lines `[ell_i] in P(V^*)`.  Define

```text
phi_ell:V tensor M -> X_1+...+X_4,
phi_ell(v,m)=(ell_i(v)f_i(m))_(i=1)^4.                 (4.3)
```

The adjoint is injective.  Pairwise Hom-orthogonality makes every automorphism
of the old component diagonal by four scalars.  Hence two triples (4.3) are
isomorphic exactly when the ordered quadruples of points `[ell_i]` in
`P^1` are projectively equivalent.  Their cross-ratio is therefore an
isomorphism invariant and takes infinitely many values.  For four distinct
lines an endomorphism of `V` preserving each line is scalar, so the resulting
triples are bricks.  This gives an infinite family of indecomposables.  ∎

### Corollary 4.3 (finite source valency and exposed-brick width)

If `B[M]` is representation-finite, then

```text
dim Hom_B(M,X)<=1 for every brick X,                   (4.4)
```

and the graph of exposed bricks

```text
E_M={X brick: Hom_B(M,X) != 0},                        (4.5)
```

where two bricks are adjacent when either Hom direction is nonzero, has
independence number at most three.

In particular, distinct simples are pairwise Hom-orthogonal.  Thus `top M`
is squarefree of length at most three.  Equivalently a source of a split basic
representation-finite algebra has no parallel outgoing arrows and at most
three outgoing arrows.

For clarity, the field-independent quotient proof is completely explicit.
If `pi:B->k^r` is the semisimple quotient retaining selected top simples and
`J=ker pi`, then

```text
I=[ 0  MJ ]
  [ 0   J ]
```

is a two-sided ideal of `B[M]`, and

```text
B[M]/I = (B/J)[M/MJ].                                  (4.6)
```

Two copies of one top simple make (4.6) a generalized Kronecker algebra after
discarding the other vertices.  Four distinct top simples make it the
four-arm source star, the affine `D4` quiver.  Either quotient is
representation-infinite over any field.  This proves squarefreeness and the
length-three bound without the algebraic-closure hypothesis; Lemmas 4.1--4.2
give the stronger constraints involving arbitrary bricks.

By duality, a finite coextension has the corresponding restrictions on
`Hom_B(X,M)`, exposed bricks, and the socle of `M`.

## 5. Minimal-counterexample theorem

Call a connected split basic representation-finite algebra a *vertex-minimal
OP counterexample* if it fails OP and every connected representation-finite
algebra with fewer simple modules satisfies OP.

### Theorem 5.1 (source/sink cage)

Let `k` be algebraically closed and let `T` be a vertex-minimal OP
counterexample.

If the ordinary quiver of `T` has a source `*`, write `T=B[M]` by deleting
that source.  Then:

1. `B` is representation-finite and satisfies OP (componentwise if it is
   disconnected).
2. The exact boundary defect is nonzero:

   ```text
   qF_Q(T,B;q)-(1+q)F_S(T,B;q) != 0.                   (5.1)
   ```

3. `M` is not split simple injective.
4. `top M` is squarefree of length `1`, `2`, or `3`.
5. Conditions (4.4)--(4.5) hold: no brick receives two independent maps from
   `M`, and no four pairwise Hom-orthogonal bricks receive nonzero maps.
6. `B` is nonsemisimple.
7. There is a mixed indecomposable other than `s` and `p`; equivalently the
   subspace category does not collapse to the split-simple `A2` boundary.

At a sink, the dual seven conclusions hold with a one-point coextension,
simple projective, socle, and `Hom_B(X,M)`.

### Proof

Deleting a source gives the triangular presentation because there are no
paths entering the source.  Inflation identifies `mod B` with the old Serre
slice, so representation-finiteness of `T` implies that of every component of
`B`.  Both Q and S profiles multiply over direct products.  Each component of
`B` has fewer simples than `T`, so vertex minimality gives OP for `B`.  Equation
(5.1) now follows from Corollary 2.2 and the assumed failure of OP for `T`.

The split simple-injective compensation (3.1) proves item 3.  Corollary 4.3
proves items 4--5.  Connectedness makes `M` nonzero.

If `B` were semisimple, write `B=k^r`.  Squarefreeness and connectedness force
`M` to contain each simple exactly once, and the length bound gives `r<=3`.
Section 3.2 then identifies `T` with hereditary `A2`, `A3`, or `D4` (or `A1`
when there is no old vertex), all OP.  This contradiction proves item 6.

Finally, if `M` is not simple, a proper nonzero quotient of `M` gives a mixed
quotient of `p` distinct from `p` and `s`.  If `M` is simple but not injective,
the nonsplit inclusion into its injective envelope gives a mixed triple
`(k,I(M),M->I(M))` distinct from `p` and `s`.  This proves item 7.  The sink
statement follows by passing to opposites and applying vector-space duality.
∎

### Corollary 5.2 (acyclic extremal obstruction)

If a vertex-minimal counterexample has an acyclic ordinary quiver, then it has
both a source and a sink, and every such extremal vertex is a hard attachment
of Theorem 5.1.  In particular no extremal deletion is semisimple and no
extremal marked module is split simple injective/projective.  Any induction on
vertices only needs to confront these nonsemisimple boundary fibers.

## 6. Mandatory first-contact battery

All closures below use quotients/submodules of arbitrary direct sums.

### A2, A3, and D4

The semisimple-star theorem gives the complete first three cases:

| extension | deleted algebra | top support | local factor `R_T/R_B` |
|---|---|---:|---|
| `A2` | `k` | 1 | `[3]_q` |
| outward `A3` fork | `k^2` | 2 | `[3]_q(1+q^2)` |
| center-source `D4` | `k^3` | 3 | `[6]_q(1+q^2)^2` |

The next semisimple source has four outgoing arms and is affine `D4`, exactly
the forbidden cross-ratio/top-support threshold.  Thus the battery realizes
all three allowed values in Theorem 5.1(4).

The boundary recurrence also checks coefficientwise.  Writing

```text
G=F_Q/(1+q)=F_S/q                                      (6.1)
```

for these known OP cases gives

```text
A2: G=q,
A3 star: G=q(q+1)(q^2+q+2),
D4 star: G=q(q+1)^3(q^6+3q^4+4q^2+3).                 (6.2)
```

Substitution in (0.1)--(0.2) reproduces the hereditary profiles exactly.
The growth of (6.2) already rules out a uniform chain correction beyond A2.

### Bowtie and thin crossing tails

The certified projective-tail extension of the bowtie is a
representation-finite string algebra.  Its attaching module is the
indecomposable projective `P_1`, with simple top, so it passes the elementary
finite-type constraints.  Nevertheless

```text
#L(B)=126,       #L(B[P_1])=1920,
1920/126 is not an integer.                             (6.3)
```

Therefore there is no `F(q) in Z[q]` with

```text
R(B[P_1];q)=F(q)R(B;q).                                (6.4)
```

The exact source recurrence remains valid; since both algebras satisfy OP in
the certified `GF(2)` calculation, its boundary polynomials obey (6.1) with
`G(1)=834`.  What fails is precisely uniformity of the fibers over old states.

Thin/forest support does not rescue scalar peeling.  In the crossing algebra,
`P_1` has the three nonzero path basis elements supported one-dimensionally
along the permitted path `1->0->3`; the other continuation is killed.  Both
the crossing and its projective-tail extension are representation-finite
string algebras, but

```text
#L(B)=504,       #L(B[P_1])=3120,
3120/504 is not an integer.                             (6.5)
```

Thus even a thin indecomposable projective with simple top and a finite
subspace category does not produce a scalar recurrence.  A possible
“directing module” theorem would need additional control of the fibers
(2.1)--(2.4); directingness alone was not independently certified in this
battery and no claim about it is made here.

The source profiles and representation-finite certificates in (6.3)--(6.5)
are the existing paired artifacts

```text
experiments/op-invariance/one_point_extension_amplifier_probe.py,
data/op-invariance/one_point_extension_amplifier_probe.json,
results/op-invariance/one_point_extension_amplifier_probe.md.
```

No new census scope was opened.

## 7. Route verdict

The source simple really is peelable, but its two closure sides peel
differently: Q has a forced source-simple on every mixed state, while S has a
free source-simple on every state.  Equations (0.1)--(0.2) are the exact way
these effects compensate.

The recurrence becomes a proof in two natural situations: split
simple-injective attachments and the finite semisimple stars.  Projectivity,
simple top, thin support, and finiteness of the subspace category do not make
the fibers uniform, as the bowtie/crossing tails show.  In the general case,
asserting (0.3) is equivalent to the remaining OP identity and is therefore a
blocked route unless the fibers receive an independent computation.

The useful residue is Theorem 5.1: a minimal counterexample cannot be built by
an easy extremal attachment, and finite type confines every source/sink
boundary to squarefree valency at most three and brick-exposure width at most
three.  This turns a vague “peel a source” idea into a finite structural target:
nonsemisimple old algebra, at most three top/socle channels, and genuinely
mixed old-shadow fibers.

## Proposed ledger changes

1. Record the exact source-boundary recurrence (0.1)--(0.2), including the
   old-shadow fiber conditions (2.6)--(2.7), as `proved/agent`; record the sink
   version by duality.
2. Record the finite subspace-category constraints as `proved/agent` over an
   algebraically closed field: `dim Hom(M,X)<=1` for every brick, and no four
   pairwise Hom-orthogonal exposed bricks.  Note the field-independent
   corollary that source top (dually sink socle) is squarefree of length at
   most three.
3. Record Theorem 5.1 as a conditional minimal-counterexample reduction: every
   source/sink of a vertex-minimal counterexample is a nonsemisimple hard
   attachment satisfying the seven listed constraints.
4. Record the exact sufficient peels: split simple injective/projective, and
   semisimple stars through D4.  Do not promote (0.3) itself to an OP proof.
5. Record the bowtie and thin-crossing projective tails as finite obstructions
   to a scalar polynomial recurrence; their exact scope remains the existing
   `GF(2)` paired computation.

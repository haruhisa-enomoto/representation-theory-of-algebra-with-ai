# Durable claims: self-orthogonal tau-tilting

### 1. Counterexamples force infinite opposite finitistic dimension

Status: proved/agent

Statement: Let `A` be an Artin algebra, let `T` be a self-orthogonal
tau-tilting finitely generated left `A`-module, put `I=Ann_A(T)`, and set
`R=A/I`.  If `T` is not `1`-tilting over `A`, then

```text
findim(mod-R)=infinity.
```

In fact there are finitely generated right `R`-modules `L_j`, `j>=0`, with
`pd_{R^op}(L_j)=j+1`.  The first one is an actual infinite syzygy with
`pd_{R^op}(L_0)=1` and
`Ext^1_{R^op}(L_0,R)=Tor_2^A(R,T) != 0`.  Consequently

```text
FDC_L(R^op) => T is 1-tilting over A,
FDC_all => SτC_all.
```

Moreover, a counterexample forces `R` not to be right Co-Gorenstein.  In
particular, right Co-Gorensteinness of `R` is another sufficient condition
for `T` to be `1`-tilting over `A`.

In the same setup, `R` is self-orthogonal as a left `A`-module and
`Ext_A^{>0}(R,T)=0`; the proof note records the stronger mixed
orthogonality and the exact dual-projective-tail construction.

Evidence:
- [`2026-07-21-074451-fdc-obstruction.md`](notes/2026-07-21-074451-fdc-obstruction.md)

Dependencies: `homological-implications:54`

### 2. The obstruction is grade-two and its ladder is T-acyclic

Status: proved/agent

Statement: In the setup of claim 1, put
`N=Tor_2^A(R,T)=Tor_1^A(I,T)`.  For the right `R`-modules `L_j` constructed
there and `1<=n<=j+1`, one has

```text
Ext_{R^op}^n(L_j,R) = Tor_{j+3-n}^A(R,T),
Tor_n^R(L_j,T)       = Ext_A^{j+3-n}(T,T) = 0.
```

Furthermore,

```text
Hom_R(N,T)=Ext_R^1(N,T)=0,
Hom_R(N,R)=Ext_R^1(N,R)=0,
N=Omega_A^2(T)/I Omega_A^2(T),
L_0=Tr_R(N).
```

Consequently a counterexample requires a nonzero grade-at-least-two module
whose transpose is the nonprojective actual infinite syzygy of claim 1,
with the whole finite-projective-dimension ladder `T`-acyclic.  In
particular, if `T` is also `1`-cotilting over `R`, then `N=0` and `T` is
`1`-tilting over `A`.

Evidence:
- [`2026-07-21-081336-t-acyclic-obstruction.md`](notes/2026-07-21-081336-t-acyclic-obstruction.md)

Dependencies: `self-orthogonal-tau-tilting:1`

### 3. Counterexamples force infinite endomorphism-side finitistic dimension

Status: proved/agent

Statement: In the setup of claim 1, put
`B=End_A(T)^op=End_R(T)^op`.  If `T` is not `1`-tilting over `A`, then

```text
findim(mod-B)=infinity,
```

for finitely generated right `B`-modules.  More precisely,
`M_j=L_j tensor_R T` are nonzero right `B`-modules of finite, unbounded
projective dimensions.  Consequently,

```text
FDC_L(End_A(T)) => T is 1-tilting over A.
```

This is equivalent in strength to the quotient-side FDC criterion in
claim 1 because `A/Ann_A(T)` and `End_A(T)^op` are derived equivalent; it
is not an independent sufficient condition.

Evidence:
- [`2026-07-21-081926-endomorphism-fdc-obstruction.md`](notes/2026-07-21-081926-endomorphism-fdc-obstruction.md)

Dependencies: `self-orthogonal-tau-tilting:1`,
`self-orthogonal-tau-tilting:2`

### 4. The first annihilator layer forces a third-Ext obstruction

Status: proved/agent

Statement: In the setup of claim 1, put
`W_q=Tor_q^A(R,R)`, `H_q=Tor_q^A(R,T)`, and `N=H_2`.  Then, for every
`n>=1`,

```text
0 -> W_n tensor_R T
  -> H_n
  -> Tor_1^R(W_{n-1},T)
  -> 0.
```

In particular, `W_1=I/I^2`, and if `I!=0` there is an exact sequence

```text
0 -> Tor_2^A(R,R) tensor_R T
  -> N
  -> Tor_1^R(I/I^2,T)
  -> 0
```

whose last term is nonzero.  Moreover, for `Y=D(L_0)` one has

```text
Y in fac(T),
id_R(Y)=1,
Ext_A^1(T,Y)=0,
Ext_A^2(T,Y)=D(L_0 tensor_R N),
D End_R(N) embeds into Ext_A^3(T,Y).
```

Thus a counterexample has an explicit `Y` in `fac(T)` with
`Ext_A^3(T,Y)!=0`, and its central defect already has a nonzero quotient
forced by the first radical layer of `Ann_A(T)`.

Evidence:
- [`2026-07-21-083832-radical-layer-and-third-ext.md`](notes/2026-07-21-083832-radical-layer-and-third-ext.md)

Dependencies: `self-orthogonal-tau-tilting:1`,
`self-orthogonal-tau-tilting:2`

### 5. Square-zero counterexamples violate Strong Nakayama for the quotient

Status: proved/agent

Statement: In the setup of claim 1, assume additionally that `I^2=0`.  If
`T` is not `1`-tilting over `A`, then the nonzero `R`--`R`-bimodule `I`
satisfies

```text
Hom_R(I,R)=Ext_R^{>0}(I,R)=0,
Hom_R(I,T)=Ext_R^{>0}(I,T)=0,
I tensor_R T=0,
Tor_1^R(I,T)!=0.
```

Consequently `I` is a counterexample to `SNC_L(R)`, and

```text
SNC_L(R) => T is 1-tilting over A                              (I^2=0).
```

Equivalently, on its right side the derived image of `I` under the tilting
equivalence is the nonzero shift `Tor_1^R(I,T)[1]`, while on its left side
both `RHom_R(I,R)` and `RHom_R(I,T)` vanish.

Evidence:
- [`2026-07-21-084755-square-zero-snc-obstruction.md`](notes/2026-07-21-084755-square-zero-snc-obstruction.md)

Dependencies: `self-orthogonal-tau-tilting:1`,
`self-orthogonal-tau-tilting:4`

### 6. Every annihilator layer is left-Hom-invisible and right-derived-visible

Status: proved/agent

Statement: In a counterexample in the setup of claim 1, put
`Q_m=I^m/I^{m+1}`.  For `X=R,T` and every `m>=1`,

```text
Hom_A(I^m,X)=0,
Hom_R(Q_m,X)=0.
```

The first layer satisfies the stronger relations

```text
Hom_R(Q_1,R)=Ext_R^1(Q_1,R)=0,
Hom_R(Q_1,T)=Ext_R^1(Q_1,T)=0.
```

On its right side, every nonzero layer satisfies

```text
Q_m tensor_R T=0,
Tor_1^R(Q_m,T)!=0.
```

Thus every positive associated-graded layer of the annihilator is killed
by ordinary tensor but has a nonzero degree-one image under the tilting
derived equivalence.  The first layer has left grade at least two against
both `R` and `T`; propagating positive Ext to later layers remains open.

Evidence:
- [`2026-07-21-085314-annihilator-graded-layers.md`](notes/2026-07-21-085314-annihilator-graded-layers.md)

Dependencies: `self-orthogonal-tau-tilting:1`,
`self-orthogonal-tau-tilting:4`

### 7. Representation-finite quotient and generation--cogeneration intersection force tilting

Status: proved/agent

Statement: In the setup of claim 1, if
`R=A/Ann_A(T)` is representation-finite, then `T` is `1`-tilting over
`A`.  Consequently SτC holds for representation-finite and minimal
representation-infinite Artin algebras.

If `A` is a finite-dimensional basic algebra over an algebraically closed
field, then one also has

```text
fac_A(T) intersect sub_A(T) representation-finite
  => T is 1-tilting over A.
```

In particular, finite representation type of either `fac_A(T)` or
`sub_A(T)` is sufficient.  The second criterion combines claim 3 with
Xu--Zhang, arXiv:2606.11684v1, Theorem 5.3, which proves finiteness of the
required endomorphism-side finitistic dimension under the displayed
categorical hypothesis.

Evidence:
- [`2026-07-21-085753-representation-finite-criteria.md`](notes/2026-07-21-085753-representation-finite-criteria.md)

Dependencies: `self-orthogonal-tau-tilting:1`,
`self-orthogonal-tau-tilting:3`; Xu--Zhang, arXiv:2606.11684v1,
Theorem 5.3 (proved/literature)

### 8. Counterexamples have constrained square-zero second-order shadows

Status: proved/agent

Statement: In the setup of claim 1, put

```text
C=A/I^2,       J=I/I^2,       R=A/I.
```

Then `J=Ann_C(T)` is nonzero and square-zero, while `T` is tau-tilting
over `C` and

```text
Ext_C^1(T,T)=Ext_C^2(T,T)=0.
```

The shadow also satisfies

```text
Hom_R(J,R)=Ext_R^1(J,R)=0,
Hom_R(J,T)=Ext_R^1(J,T)=0,
J tensor_R T=0,
Tor_1^R(J,T)!=0.
```

If `I^2!=0`, multiplication has a nonzero quotient

```text
J tensor_R J -> I^2/I^3 -> 0,
```

so `J tensor_R J!=0`.  The complementary branch `I^2=0` is the
Strong-Nakayama obstruction of claim 5.

This reduction intrinsically needs all-degree information.  For every
`n>=4`, a radical-square-zero Nakayama algebra `C_n` has an explicit
nonfaithful tau-tilting module `T_n` with

```text
Ext_{C_n}^q(T_n,T_n)=0       (1<=q<=n-2),
Ext_{C_n}^{n-1}(T_n,T_n)!=0.
```

Its annihilator `J_n` has arbitrarily large finite grade against both the
faithful quotient and `T_n`, but `J_n tensor J_n=0`.  Hence no fixed
finite self-Ext or first-layer grade window can prove the conjecture, and
the multiplicative condition in the `I^2!=0` branch is a genuine extra
constraint.

Evidence:
- [`2026-07-21-094648-square-zero-second-order-shadow.md`](notes/2026-07-21-094648-square-zero-second-order-shadow.md)

Dependencies: `self-orthogonal-tau-tilting:5`,
`self-orthogonal-tau-tilting:6`; Chen--Li--Zhang--Zhao,
arXiv:2501.02466v1, TeX lines 172--174 and 191--201

### 9. Square-zero counterexamples self-replicate their Strong-Nakayama witness

Status: proved/agent

Statement: In the setup of claim 5, put

```text
K=Tor_1^R(I,T).
```

Then `K` is nonzero and

```text
RHom_R(K,R)=RHom_R(K,T)=0.
```

There are mutually linked exact sequences of left `R`-modules

```text
0 -> K   -> I_1 -> I_0 -> 0,       I_0,I_1 in add(I),
0 -> K_0 -> K_1 -> I   -> 0,       K_0,K_1 in add(K).
```

Both `I` and `K` are nonzero semi-Gorenstein-projective modules which
are not torsionless.  Consequently `R` is not left weakly Gorenstein and
has infinitely many isomorphism classes of indecomposable modules that
are simultaneously torsionless and semi-Gorenstein-projective.  Hence,
in the square-zero-annihilator stratum, each of the following conditions
forces `T` to be `1`-tilting over `A`:

```text
R is left weakly Gorenstein;
R has finite torsionless semi-Gorenstein-projective type.
```

In particular, torsionless-finiteness of `R` is sufficient.

Evidence:
- [`2026-07-21-095937-square-zero-self-replication.md`](notes/2026-07-21-095937-square-zero-self-replication.md)

Dependencies: `self-orthogonal-tau-tilting:5`; Ringel--Zhang,
arXiv:1808.01809v2, Theorems 1.2--1.3, TeX lines 79--96 and 119--149
(`proved/literature`)

### 10. Multiplicative higher-nilpotent near-counterexamples have arbitrary Ext depth

Status: proved/agent

Statement: Let `k` be any field.  For every `n>=4` and `m>=2`, there
is a finite-dimensional basic `k`-algebra `A_{n,m}` and a basic
tau-tilting module `T_n` (in the standing left convention, after taking
the opposite of the explicit right-module construction) such that, for
`I=Ann(T_n)` and `R=A_{n,m}/I`,

```text
I^m=0,                 I^(m-1)!=0,
Ext_A^q(T_n,T_n)=0     (1<=q<=n-1),
Ext_A^n(T_n,T_n)!=0.
```

For `J=I/I^2`, all the first-layer grade-two and derived-tensor
conditions of claim 8 hold, while

```text
J tensor_R J != 0.
```

If `m>=3`, then `I^2!=0`, and multiplication is an isomorphism

```text
J tensor_R J -> I^2/I^3.
```

Thus even a genuine higher-nilpotent lift with its nonzero multiplication
can satisfy an arbitrarily long finite self-Ext window.  No proof using a
fixed finite Ext window plus the full claim-8 shadow data can establish
the universal conjecture.

Evidence:
- [`2026-07-21-105639-arbitrarily-deep-multiplicative-near-counterexamples.md`](notes/2026-07-21-105639-arbitrarily-deep-multiplicative-near-counterexamples.md)

Dependencies: Chen--Li--Zhang--Zhao, arXiv:2501.02466v1,
Theorem 2.6, TeX lines 254--260 (right-module opposite of the
tau-tilting quotient criterion; `proved/literature`)

### 11. Relative derived delooping kills the second-Ext obstruction

Status: proved/agent

Statement: Let `A` be an abelian category and `E` an extension-closed exact
subcategory with enough projectives `omega`.  Assume every object of
`omega` is self-orthogonal in `A`, and fix `T in omega`.  For the relative
Guo--Igusa derived delooping level defined using syzygies and exact sequences
inside `E`,

```text
ddell_E(X)<infinity  =>  Ext_A^2(T,X)=0.
```

Consequently, if `T` is a self-orthogonal tau-tilting left module over an
Artin algebra and `R=A/Ann_A(T)`, then

```text
ddell_fac(T)(D(R))<infinity  =>  T is 1-tilting over A.
```

Equivalently, under `fac(T) ~= sub(DT)`, it is enough that `DT` have finite
relative derived delooping level inside the exact category `sub(DT)`.  This
is a conditional criterion, not a proof of the universal conjecture:
`1`-cotiltingness of `DT` does not by itself control its projective
syzygies, and no transport from ambient derived delooping is asserted.

Evidence:
- [`2026-08-07-090440-relative-derived-delooping-criterion.md`](notes/2026-08-07-090440-relative-derived-delooping-criterion.md)
- [Paper attribution, 1 October 2026](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#selftau): Gao–Liu–Zhang relative criterion and additional ambient sufficient condition in their basic finite-dimensional, algebraically closed scope ([scope correction](notes/2026-10-01-232622-relative-delooping-paper-scope-correction.md)); no proof audit in this update.

Dependencies: Chen--Li--Zhang--Zhao, arXiv:2501.02466v1,
Proposition 4.4 and Theorem 3.6; Guo--Igusa, arXiv:2311.00661v2,
Definition 2.13

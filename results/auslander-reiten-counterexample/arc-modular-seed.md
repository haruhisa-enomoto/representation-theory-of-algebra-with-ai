# A modular seed and two derivation actions over GF(64)

Date: 2026-10-16T10:44:13.487063+09:00
Agent: OpenAI coding agent
Status: verified-computationally over the specified GF(64) model only

The computation constructs a 116-dimensional characteristic-two seed with a
two-dimensional induced marked module, and computes two derivation actions
on a two-dimensional Ext3 group. The two operators have a common nonzero
kernel. This is a finite discovery calculation: it gives no ARC example,
no Gorenstein assertion for this specialization and no all-degree theorem
or extension to an infinite field. This records the finite GF(64) seed calculation.

## Algebra and modules

Use k=GF(64) in the Conway model, with primitive element q satisfying
q^6+q^4+q^3+q+1=0. In particular q has order 63. Define C by vertices e,f,
arrows x:e->e, u:e->f, t:f->e, and relations

```text
x^2=0,       utu=(1+q)xu,       tut=q(1+q)tx.
```

Native QPA gives dim C=10. Let B=C tensor C, let the generator g of C2
interchange the factors, and put

```text
D=B skew C2,      p=e_ee+e_ef+e_ff,      E=pDp.
```

The characteristic is two, so the tensor multiplication and flip have no
parity signs. The program assembles the skew multiplication from native C
products and then constructs a complete native bound-quiver presentation
of E. Its dimension is 116 and its Cartan matrix is

```text
32 16 8
16 12 8
 8  8 8
```

In vertex order ee,ef,ff the arrows are
rho0:ee->ee, x0:ee->ee, u0:ee->ef, t0:ef->ee,
x1:ef->ef, u1:ef->ff, t1:ff->ef, rho2:ff->ff.
Their images are, respectively,

```text
(e tensor e)(1+g), x tensor e, e tensor u, e tensor t,
x tensor f, u tensor f, t tensor f, (f tensor f)(1+g).
```

Let U be the corner restriction of the B-to-D induction of S_f tensor S_f.
It has dimension vector (0,0,2); g acts by interchanging a chosen basis.
The native endomorphism space has dimension two. The syzygy dimension
vectors in degrees 0 through 4 are

```text
(0,0,2), (8,8,6), (24,16,10), (40,24,14), (56,32,18).
```

The fourth syzygy has dimension 106 and Ext1 with itself zero.
For N=Omega^2 U, of dimension 50, the calculation constructs the split
marked extensions below and computes dim Ext3_E(N,N)=2.

## Derivations and their actions

Normalized derivations fix the three vertex idempotents. Their complete
linear system has 132 variables and 4988 scalar equations, with kernel
dimension 53. Give rho0,rho2 degree zero, x0,x1 degree two and the four
remaining arrows degree one. The degree-zero derivations have dimension
six, with a four-dimensional subspace of normalized inner derivations.
The selected two representatives modulo that subspace are

```text
delta_s(x0)=x0, delta_s(u0)=u0, delta_s(x1)=x1, delta_s(u1)=u1;
delta_g(rho0)=e_ee+rho0, delta_g(rho2)=e_ff+rho2.
```

All unspecified arrow images are zero. For each representative delta,
the tangent functor doubles a module and replaces an arrow matrix R_a by

```text
[ R_a  R_(delta(a)) ]
[  0       R_a     ].
```

The program splits the resulting extension of N by N and uses native
comparison lifting through a three-term projective resolution to calculate
the off-diagonal action on Ext3. In the saved ordered Ext basis its row
matrices are

```text
delta_s: [0 0]       delta_g: [0 1]
         [0 0]                [0 1].
```

The diagonal action is checked to be the identity for both functors.
The common kernel of the two displayed operators is the line spanned by
(1,1). These are the operators from the saved compatible splittings;
the result is not a classification of every functor or a uniform theorem
in the parameter q.

## Regeneration and manifest

Run from the repository root:

```bash
uv run python experiments/auslander-reiten-counterexample/check_arc_modular_seed.py
```

Program: [check_arc_modular_seed.py](../../experiments/auslander-reiten-counterexample/check_arc_modular_seed.py).
Backend: qpa-rust 0.2.1; Python 3.12.11. Exact GF(64) arithmetic uses Conway
coefficient vectors in increasing powers of q. Paths multiply in traversal
order and matrices act on rows. There is no randomized input or external
presentation file. The complete run took approximately 26 seconds.

Output, local and untracked:
`data/auslander-reiten-counterexample/arc-modular-seed/certificate.json`.
SHA-256: `25face6b7a9572350c83d1e9e1f9ca3817483923fe73f7212be5a035b119f953`.
It records the presentation and generator images, module matrices, complete
derivation kernel, two selected representatives, Ext3 representatives,
action matrices, common kernel and run provenance. The exact finite scope
and expected invariants are given above independently of that local file.

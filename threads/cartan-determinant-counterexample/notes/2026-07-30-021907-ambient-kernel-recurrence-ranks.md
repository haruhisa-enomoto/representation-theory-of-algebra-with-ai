# A kernel presentation gives an ambient recurrence rank detector

Date: 2026-07-30T02:19:07+09:00

Agent: codex, with independent proof audit by `ambient_kernel_rank_audit`

Status: proved/agent

## Statement

Retain the coordinate-module setup of Claim 57. Thus `A` has a loopless
two-vertex quiver with arrow spaces

```text
V:0->1,       W:1->0,
```

`ell:V->k` is nonzero, `a in V` satisfies `ell(a)=1`,
`u_1,...,u_m` is a basis of `ker(ell)`, and
`w_1,...,w_n` is a basis of `W`. The right module `M=M_ell` has
one-dimensional vertex spaces, `a` acts as one, and every `u_i,w_j`
acts as zero.

Let `F:P->Q` be a homomorphism of finite-dimensional right `A`-modules and
put `N=ker(F)`. Projectivity of `P` and surjectivity of `F` are not needed
for the rank formula. Use row-action matrices and write

```text
F_s:P_s->Q_s,       X=P(a),       U_i=P(u_i),       Y_j=P(w_j).
```

Columns below represent dual functionals. Define

```text
C_hat=[F_0 | U_1 ... U_m | X Y_1 ... X Y_n].
```

On

```text
Z=P_1^* direct_sum (Q_0^*)^m direct_sum (Q_1^*)^n
```

write `z=(c,(q_i),(r_j))` and define

```text
D_hat z=((U_i c+F_0q_i)_i, (Y_jXc+F_1r_j)_j),
X_hat z=Xc,
T_hat=[C_hat X_hat; 0 D_hat].
```

Then

```text
rank(T_hat)-rank(C_hat)-rank(D_hat)
```

is the matrix rank of

```text
Hom_A(M,N) x Hom_A(N,M) -> End_A(M)=k.
```

Equivalently, it is the Krull--Schmidt multiplicity of `M` in `N`.
When `N=Omega^d(M)` for `d>0`, positive excess therefore proves
`pd_A(M)=infinity`.

If

```text
p_s=dim P_s,       s_s=dim Q_s,
```

the ambient matrix sizes are

```text
C_hat: p_0 by (s_0+m p_1+n p_0),
D_hat: (m p_0+n p_1) by (p_1+m s_0+n s_1),
X_hat: p_0 by (p_1+m s_0+n s_1).
```

Thus the detector never chooses a basis of `N`.

## Proof

A map `M->N` is determined by a row `v in P_0`. It is a map into `P`,
respects all arrows, and lands in `N` exactly when

```text
vF_0=0,       vU_i=0,       vX Y_j=0.
```

The remaining containment condition `vXF_1=0` follows from the module-map
identity

```text
XF_1=F_0X_Q.
```

Consequently

```text
Hom_A(M,N)~={v:vC_hat=0}.
```

Now extend the vertex-one functional of a map `N->M` to a column
`c in P_1^*`. Its vertex-zero functional is the restriction of `Xc`.
The remaining arrow conditions say that `U_i c` annihilates `N_0` and
`Y_jXc` annihilates `N_1`. For every finite-dimensional linear map `G`,

```text
Ann(ker G)=image(G^*).
```

The arrow conditions are therefore equivalent to the existence of
multipliers satisfying

```text
U_i c+F_0q_i=0,       Y_jXc+F_1r_j=0.
```

It follows that restriction gives a surjection

```text
ker(D_hat) -> Hom_A(N,M).
```

Multiplier nonuniqueness changes no functional on `N`. Changing the
extension by `c -> c+F_1t` also changes no such functional, and

```text
X(c+F_1t)-Xc=XF_1t=F_0X_Qt.
```

Every `v` in the left kernel of `C_hat` annihilates this difference. Hence
the full kernel of the restriction map lies in the right radical of the
pulled-back pairing.

For `vC_hat=0` and `z=(c,...) in ker(D_hat)`, the composite is the scalar

```text
vXc=vX_hat z.
```

The block-rank lemma from Claim 57 gives

```text
rank(T_hat)-rank(C_hat)-rank(D_hat)
 =rank((v,z)|->vX_hat z).
```

Surjectivity and the radical observation identify this with the actual
composition-pairing rank. Claim 57 identifies that rank with the
Krull--Schmidt multiplicity.

## Scope and choice independence

The proof works over every field and for any finite-dimensional module map
`F`. Changes of bases in `P`, `Q`, `ker(ell)`, or `W`, and changes of the
normalized lift `a`, preserve the excess because it is an intrinsic pairing
rank. Different presentations of the same kernel may change the three
ambient matrices and the multiplier redundancy but not their excess.

For recurrence, the literal kernel must be the stated positive minimal
syzygy. An arbitrary nonminimal presentation can add irrelevant projective
summands and does not by itself justify an infinite-projective-dimension
conclusion.

## P9666 consequence and implementation boundary

For the first P9666 orbit, the fixed presentation of `Omega(M)` has

```text
F:P_0 direct_sum P_1 -> P_0,
(p_0,p_1)=(17,19),       (s_0,s_1)=(8,9),       (m,n)=(1,4).
```

The ambient matrices consequently have sizes

```text
C_hat:17 by 95,       D_hat:93 by 63,
X_hat:17 by 63,       T_hat:110 by 158.
```

Claim 56's complete pairing census is equivalently described by

```text
rank C_hat=14,
rank D_hat in {47,48},
rank T_hat=63.
```

Thus a symbolic family proof would only need

```text
rank C_hat<=14,       rank D_hat<=48,       rank T_hat>=63.
```

Unlike direct interpolation of QPA's pointwise kernel bases, these ambient
blocks are attached to a fixed presentation and do not switch when a kernel
pivot basis changes. This is the correct prospective symbolic boundary.
It is not yet a profile-wide P9666 certificate, and no runner integration is
justified until a live residual family has a fixed presentation and the
ambient evaluation or symbolic identities give a measured gain.

## Canonical implications

- Strengthen Claim 57 with the exact ambient-kernel form.
- Prefer this presentation-level form over interpolating pointwise QPA
  syzygy bases on the next P9666 family.

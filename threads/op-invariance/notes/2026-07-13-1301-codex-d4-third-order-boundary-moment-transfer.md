Date: 2026-07-13 13:01 JST
Agent: codex
Type: computation

# D4 packet addendum: the exact third-order boundary-moment transfer and certificate

## 0. Outcome

The four Q fibers in
`2026-07-13-1258-codex-d4-central-rejective-packet-calculus.md` admit a
Newton expansion which is the reusable form of the packet calculation.  If

```text
P_U(q)=sum_(B in L_Q(C'), U subset B)q^|B|              (0.1)
```

denotes the membership moment for a subset `U` of the three boundary objects,
then every rejective attachment having the same internal D4 packet trace table
and no base-to-packet trace has

```text
R_Q^new(q)=sum_(U subset {a_1,a_2,a_3}) c_|U|(q) P_U(q), (0.2)
```

where

```text
c_0 = 1+q,
c_1 = q(1+q),
c_2 = q(1+q)^3,
c_3 = q(1+q)^3(q^5+q^4+3q^3+3q^2+4q+1).               (0.3)
```

Thus this packet has an exact **third-order marked transfer**.  The A3
`2 x 2` rectangle is the order-two predecessor of this phenomenon.

For the semisimple D4 residual,

```text
P_U(q)=q^|U|(1+q)^(3-|U|),                              (0.4)
```

and the Q transfer equals the S transfer

```text
(1+q)^3(1+q+3q^2+3q^3+4q^4+4q^5
             +3q^6+3q^7+q^8+q^9)
 =[2]_q[4]_q^2[6]_q.                                   (0.5)
```

The new durable certificate enumerates all `2^12` subsets of the proved Horn
systems and verifies every fiber, the Q/S assembly, and `(0.5)`.

## 1. Newton inversion

Let `f_r(q)` be the Q packet fiber over a base containing exactly `r` of the
three symmetric boundary simples.  The 1258 note proves

```text
f_0 = 1+q,
f_1 = 1+2q+q^2,
f_2 = 1+4q+5q^2+3q^3+q^4,
f_3 = 1+8q+19q^2+27q^3+28q^4+23q^5
          +16q^6+9q^7+4q^8+q^9.                        (1.1)
```

There are unique symmetric multilinear coefficients with

```text
f_r=sum_(j=0)^r binom(r,j)c_j.                          (1.2)
```

Boolean inversion gives

```text
c_0=f_0,
c_1=f_1-f_0,
c_2=f_2-2f_1+f_0,
c_3=f_3-3f_2+3f_1-f_0,                                 (1.3)
```

which simplify to `(0.3)`.  For a fixed residual base `B`, equation `(1.2)`
is exactly

```text
f(B)=sum_(U subset B intersection E)c_|U|,
E={a_1,a_2,a_3}.                                       (1.4)
```

Summing `q^|B|f(B)` and interchanging the two finite sums proves `(0.2)`.
This uses no Q/S identity.

## 2. Exact certificate

The certificate artifacts are

```text
experiments/op-invariance/d4_rejective_packet_horn_certificate.py
data/op-invariance/d4_rejective_packet_horn_certificate.json
results/op-invariance/d4_rejective_packet_horn_certificate.md. (2.1)
```

Run from the repository root with

```text
bash tools/uv-run python \
  experiments/op-invariance/d4_rejective_packet_horn_certificate.py
```

Conventions printed by the script: finite-dimensional right modules for the
central-source `D4` star, equivalently arm-to-centre representations; kept-set
grading; packet vertices `M_U,H`; residual vertices `a_1,a_2,a_3`.

The exact scope is all `4096=2^12` subsets.  The recorded run at 13:00 JST
found

```text
Q-closed count = 192,
S-closed count = 192,
all 8 Q fiber checks = pass,
all 8 S fiber checks = pass,
full Q/S profile check = pass,
[2][4]^2[6] product check = pass.                       (2.2)
```

It also records the four Newton coefficient lists before factorization.  The
script enumerates the Horn systems already proved from the Hom trace and
joint-kernel calculation; it is an arithmetic/control certificate, not a
replacement for that categorical proof.

## 3. Scope and circularity

Formula `(0.2)` is useful for any independently controlled residual boundary
moments.  It does not say that the Q moments `P_U` agree with the corresponding
S statistics for an arbitrary residual algebra.  Combining `(0.2)` with the S
packet factor without an independent moment theorem would be exactly the
marked, potentially OP-strength gap identified in the 1255 general packet
theorem.

What is now proved is the full local transfer operator, including its highest
order coefficient.  For a general Iyama `n x m` rectangle, the analogous
program is therefore concrete: prove a mesh Horn presentation, locate the
finite approximation boundary, and Boolean-invert its finitely many fiber
polynomials.  Uniform OP still requires an independent dual relation among
those boundary moments.

## Proposed ledger changes

None without owner instruction.  If later recorded, the Newton transfer
`(0.2)--(0.3)` is `proved/agent`, and the exact `2^12` enumeration in `(2.1)`
is `verified-computationally` in the stated scope.

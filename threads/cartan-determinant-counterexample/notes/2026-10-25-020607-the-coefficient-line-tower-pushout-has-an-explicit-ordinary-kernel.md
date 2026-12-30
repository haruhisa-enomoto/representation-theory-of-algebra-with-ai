# The ordinary projective cover of the coupled quotient tower

Date: 2026-10-25T02:06:07+09:00
Agent: /root/graded_realization
Recorded by: /root
Coauthor construction: /root proposed the iterated target and its two
attachments; /root/geometric_orientation supplies its exact relations;
/root/field_reductions supplies the ordinary-top obstruction for maps
to T_z. Status: proved/agent over Q, not independently audited or
owner-checked. This note constructs only an ordinary R-cover and its
kernel. No evaluator-Hom exactness or finite-global-dimension conclusion
is inferred from the displayed direct summands.

## 1. The actual quotient and pushout

Keep the notation and source of `2026-10-25-020607-a-nonsplit-b-chain-pushout-blocks-a-cut-module-retraction.md`. For m≥1
let P=P2^m, with numbered copies, and put

```text
r1=z22(z) in copy 1,
ri=z22(z) in copy i − z22(f) in copy i−1,  2≤i≤m,
N_m=span_k{r1,...,rm},    Y_m=P/N_m,
beta:P→Y_m.
```

Each r_i is at vertex two and killed by rad R, and the m vectors are
independent. Thus N_m≅S2^m. The first block admits the actual map
j_f:Z→Y_m given by f at vertices one and two.

Use the actual ordinary decomposition

```text
L_A≅R0+X+J_(1-f),
kappa(r,eta,w)=(r,−f nu(r)+w−h eta,eta) in Q_A.
```

The specified attachment is

```text
alpha(r,eta,w)=j_f beta_b(r) in the first block
                 + f eta in the last block.
```

Both terms are R-linear: the first uses the killed first z relation,
and the second is left multiplication by f followed by the ordinary
radical inclusion X→P2 and beta. Form the actual pushout

```text
W_m=(Y_m+Q_A)/{(alpha(ell),−kappa(ell)):ell∈L_A}.          (1)
```

It has exact sequence 0→Y_m→W_m→A→0.

## 2. Minimal ordinary projective cover

The natural map

```text
p_W:Q_A+P2^m→W_m,       (q,p)↦[beta(p),q]               (2)
```

is an ordinary projective cover. Its kernel is contained in the
ordinary radical: q belongs to L_A⊂rad Q_A, while beta(p) lies in
the coefficient image of alpha and hence in rad Y_m. Since beta
cuts only radical vectors, this implies p∈rad P2^m. This verifies
minimality, not just surjectivity.

The exact kernel equation is

```text
K_W={ (kappa(r,eta,w),p) :
       beta(p)+j_f beta_b(r)+beta(sigma_X(eta))=0 },       (3)
```

where sigma_X:X→P2^m is f eta in the last copy. The last term has
an actual projective-target lift sigma_X. The R-linear shear

```text
(kappa(r,eta,w),p) ↦ (eta,w,(r,p+sigma_X(eta)))            (4)
```

has inverse (eta,w,(r,p'))↦(kappa(r,eta,w),p'−sigma_X(eta)).
Consequently

```text
K_W≅X+J_(1-f)+B_m,
B_m={(r,p')∈R0+P2^m: beta(p')+j_f beta_b(r)=0}.          (5)
```

In particular the X attachment does not create an ordinary extension
of X in this kernel; its lift in (4) removes that extension explicitly.

## 3. The remaining extension hits just the first relation

Choose a vector-space lift ell of −j_f beta_b from R0 into P2^m:
it sends b and ba' to −f in the first block at their respective
vertices and kills a,aa',ac,ad and all coefficient rows. For each r,
every p' in (5) is uniquely

```text
p'=ell(r)+sum_i lambda_i r_i.
```

The only defect of R-linearity of ell is on the product b d:
ell(b)d=−z in the first block=−r1, whereas ell(bd)=0.
The c product is zero because fx=0. Coefficient-ideal products are
zero on both sides, and all other directed products agree. Thus all
lambda_i for i≥2 are actual R-linear projections onto S2 summands.
Their sections are the literal vectors (0,r_i).

Writing B_b for the remaining extension and using s=−r1 as its
kernel generator, we obtain the actual ordinary decomposition

```text
B_m≅B_b+S2^(m−1),
0→S2_s→B_b→R0→0.                                       (6)
```

The extension in (6) is nonsplit. To identify its exact class, lift
(a,b):P1²→R0 into B_b by sending the first generator to (a,0)
and the second to (b,−f in the first block). On the known kernel
K_D its transgression sends

```text
J1↦0,      c↦0,      d↦s.                              (7)
```

Indeed d lifts to −fy=−z=s, while c lifts to −fx=0. Since
Hom_R(P1,S2)=0, the nonzero map (7) does not extend across P1²,
proving nonsplitting without a dimension argument.

Combining (5) and (6), the complete ordinary kernel is

```text
Omega_R W_m ≅ X + J_(1-f) + B_b + S2^(m−1).              (8)
```

All maps and signs in (8) are specified in (3)–(7). In an evaluator
using this kernel as its common action image, these ordinary summands
can be coupled again by the evaluation action. Their ordinary direct
sum does not imply a direct sum of the evaluator module, a full
relative cover, or a repeated simple syzygy. No such inference is
made here.

The source agent subsequently found an actual reverse cross-block
evaluator loop for the specified paired construction, separately
from (8). Accordingly this note stops at the ordinary kernel and
does not begin a deeper evaluator resolution for that source.

Source provenance: frozen scratch SHA256 `3cefa0514e223961c004fbea792ffa9605701948bd3f8b64526432e8e0a09680` before date, link, and record normalization.

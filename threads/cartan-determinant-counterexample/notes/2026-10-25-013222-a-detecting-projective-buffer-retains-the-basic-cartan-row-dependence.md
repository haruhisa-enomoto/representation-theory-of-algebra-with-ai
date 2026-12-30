# A detecting projective buffer and the row relation after basicization

Date: 2026-10-25T01:32:22+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Coauthor construction: `/root` proposed a projective buffer to restore
detection for the strict End(A) evaluator and identified the resulting
aggregate row relation. `/root/field_reductions` supplied the strict lift
of End(A) to its ordinary cover and its action on the kernel. The argument
below constructs the buffer and proves the relation separately on every
indecomposable evaluator summand. Status: `proved/agent` over Q; not
independently audited or owner-checked. No computation is used.

The buffer succeeds in restoring the full evaluation image and detecting
the entire domain. It nevertheless leaves a singular basic Cartan matrix.
This conclusion is not inferred merely from a nonbasic Hom matrix.

## 1. The actual strict source

Retain the current repaired R and the attached module from
`2026-10-25-012243-the-attached-augmentation-row-has-an-exact-nonunit-cartan-border.md`. In particular

```text
A=J_f+kc+kd,       J_f=(fT,fT,fT),
c z2j(t)=ft,      d z2j(t)=ht,
S=End_R(A)=k + R_S,
R_S=Hom_k(kc+kd,(fT)_2),       R_S^2=0.                      (1)
```

The field is Q. All modules are right R-modules, and S acts on their
left. If `r_(z,w)` is the radical endomorphism with
`c->z,d->w`, its image lies in the vertex-two coefficient row. Thus

```text
R_S A=(fT)_2.                                               (2)
```

Use the ordinary projective cover

```text
q:Q=P0+P2_c+P2_d -> A,
e0->f,       e2_c->c,       e2_d->d,
L=ker q.                                                    (3)
```

The strict lift of `r_(z,w)` sends the c-projective head to
`z22(z)` in the c-projective and the d-projective head to `z22(w)`
in that same c-projective. It kills P0 and the radicals of both P2
copies. These are R-maps: their outputs are coefficient-ideal vectors,
and that ideal has square zero. Their pairwise composites vanish. Along
with the scalar identity, they define the actual S-action on Q, and
`q` is S-linear.

The two P2 heads have independent images modulo the coefficient rows of
A. An element of L therefore has zero coefficient at both heads, so

```text
R_S L=0.                                                    (4)
```

Equations (2) and (4) explain the loss of detection in the unbuffered
balanced evaluator: every S-map `A->L` kills `(fT)_2`. They do not imply
that a buffered evaluator has the same loss.

## 2. One explicit buffer restores both image and detection

Choose the old projective P2 and set

```text
Q_extra=A tensor_k P2,
Q'=Q+Q_extra,       q'=(q,0):Q'->A,
L'=L+Q_extra.                                               (5)
```

The right R action on the buffer is on P2, and the left S action is
on A. Hence Q_extra is an actual R-projective module, and (5) is an
S-linear ordinary projective presentation of A. It is deliberately
nonminimal.

Let

```text
M'=Hom_S(A,L'),       B'=R semidirect M'.
```

The R-bimodule structure on M' is precomposition on A and
postcomposition on L'. These operations preserve S-linearity because
the two actions commute. Its square is zero in B'. Define

```text
E=Q'(first)+Q'(second),
(v,w)theta=(theta q'(w),0).                                 (6)
```

Formula (6) defines an actual B'-module; a second ideal action is zero
because its output is in the first copy.

Every vector of L belongs to the image of some S-map `A->L`: by (4)
such a map is any linear map from `A/R_S A` to L, and the source
quotient is nonzero. Every vector of the buffer is a sum of images of
the S-maps

```text
theta_v:A->A tensor P2,       a->a tensor v,       v in P2.
```

Thus the trace of A in L' is all of L'. Moreover `theta_e2` is a split
monomorphism of left S-modules. Its S-linear retraction is induced by
any linear functional on P2 taking e2 to one. Consequently

```text
E M'=L'(first),
ann_M' E=Q'(first)+L'(second),
E/E M'=A(first)+Q'(second).                                 (7)
```

The second equality follows directly: the ideal kills `(v,w)` exactly
when every S-map sends `q'(w)` to zero; the single detecting map
`theta_e2` forces `q'(w)=0`. Thus the proposed buffer genuinely removes
the original detection defect. No hypothesis of projectivity of A over
S is used.

## 3. The aggregate row relation

Let `Z=(0,k,k;a'=1,c=d=0)`. For the current source,

```text
dim Hom_R(Z,P_i)=1=dim(P_i)_1-dim(P_i)_0,       i=0,1,2.       (8)
```

For example, the image at vertex one must have zero directed part:
in P0 this uses the independence of `1,x`; in P1 its coefficient
action excludes the projective head. The remaining coefficient parameter
is in the unique augmentation socle `k zeta`. P2 has only the latter
possibility. These are exactly the three maps counted in (8).
Additivity gives

```text
dim Hom_R(Z,Q')=dim Q'_1-dim Q'_0.                           (9)
```

The attached-row calculation gives `Hom_R(Z,A)=0`, and
`dim A_0=dim A_1`. Apply Hom(Z,-) to (5). Left exactness alone gives

```text
Hom_R(Z,L') = Hom_R(Z,Q').                                 (10)
```

Since Z and the old projectives are inflated, all their maps into E
land in the annihilator (7). It follows from (9)--(10) that

```text
dim Hom_B'(Z,E)
 = 2 dim Hom_R(Z,Q')
 = dim Hom_B'(P1,E)-dim Hom_B'(P0,E).                        (11)
```

The same equality holds on each old projective target and on Z itself.
However (11) on the total E would not, by itself, prove a dependence
after basicization: different summands could in principle have opposite
defects. The following argument excludes that possibility.

## 4. The row relation holds on every evaluator summand

For a finite-dimensional R-module V and an R-endomorphism F define

```text
chi_Z(V,F)
 = tr(Hom_R(Z,F)) - tr(F|V_1) + tr(F|V_0).                  (12)
```

For every R-projective Q0 and every endomorphism F of Q0,

```text
chi_Z(Q0,F)=0.                                              (13)
```

To prove this, decompose Q0 into copies of P0,P1,P2. Only the diagonal
blocks contribute to each trace. Each diagonal endomorphism of P_i is
a scalar identity plus a radical element, because the old projective
endomorphism ring is split local. A radical element is nilpotent, so
its action on P_i and on Hom(Z,P_i) has trace zero. The scalar part
has zero value in (12) by (8). This proves (13) for arbitrary F,
without requiring F to be idempotent.

Now let e be any idempotent endomorphism of E, and put `V=eE`. Write
its R-blocks as `F11,F12,F21,F22` relative to the two copies of Q'.
It preserves the annihilator (7), so `F22` preserves L' and induces
an endomorphism `alpha` of `A=Q'/L'`. On the annihilator, only the two
diagonal blocks contribute to the trace. Hence

```text
chi_Z(ann_M' E,e)
 = chi_Z(Q',F11) + chi_Z(L',F22|L').                        (14)
```

The identification (10) intertwines the induced maps. Trace additivity
in `0->L'->Q'->A->0` therefore gives

```text
chi_Z(L',F22|L')
 = chi_Z(Q',F22) + tr(alpha|A_1)-tr(alpha|A_0).              (15)
```

The map `a:A_0->A_1` is an isomorphism, and it commutes with alpha.
The last two traces in (15) are equal. Both projective terms in
(14)--(15) vanish by (13), so (14) is zero.

The annihilator of the direct summand V is `e(ann_M' E)`. All maps
from inflated Z,P0,P1 into V land there. Since e is an idempotent and
the field has characteristic zero, its trace on each of these spaces
is exactly the dimension of its image. Equation (14) thus proves

```text
dim Hom_B'(Z,V)
 = dim Hom_B'(P1,V)-dim Hom_B'(P0,V)                        (16)
```

for every direct summand V of E. This includes all its indecomposable
summands, even if some are repeated or are old inflated projectives.

## 5. The basic Cartan obstruction and its scope

Let G_basic be the basicization of `R+Z+E`. The three inflated modules
P0,P1,Z are pairwise nonisomorphic split indecomposables and remain
among its summands. Equation (16), together with (8) and its Z-target
version, holds for every target summand of G_basic. Its source-Hom
matrix therefore has the nontrivial row relation

```text
row_Z = row_P1 - row_P0.                                    (17)
```

Consequently its basic Cartan determinant is zero.

The proof gives a criterion for this operation, rather than a statement
about every evaluator construction: it uses an ordinary projective
S-linear cover Q' of a domain A with `Hom(Z,A)=0` and an isomorphism
`a:A_0->A_1`, and evaluation that detects A so that the annihilator has
the form in (7). The present buffer satisfies these hypotheses by
explicit maps. Any other ordinary projective buffer satisfying the
same hypotheses has the same obstruction. No selection of a different
P_j within this buffer mechanism changes (17).

No global-dimension theorem or complete indecomposable decomposition of
E is needed for this determinant conclusion. The trace argument is
precisely what makes the conclusion independent of such a decomposition.

Source provenance: frozen scratch SHA256 `5eab01ffe94a03cdd6864adada687589903064a9d0d6fadb6b1f0d466acb3bcd` before date, link, and record normalization.

# Replacing the evaluation domain by the full cut module

Date: 2026-10-25T02:06:07+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Coauthor construction: `/root` proposed using A_C itself as evaluation
domain to remove the unused second annihilator. The tower, orthogonal
cut and projective-cover inputs retain the provenance in
`2026-10-25-020607-the-distinct-cut-target-preserves-the-tower-negative-unit.md`. Status: `proved/agent` over Q; not
independently audited or owner-checked. Only displayed scalar matrix
arithmetic is computed.

This is a changed ordinary algebra. The old second-block loops are not
carried over: their source vectors are active under the new evaluation.
No global-dimension conclusion is asserted here.

## 1. Actual changed action

Keep W_m, `N=T_w`, `U=P_W+N_zero`, `q:U->W_m`, and `K=ker q` from
the preceding note. Replace only the second evaluation quotient by

```text
A_C=A/kz_2,
pi_A:V=P0+T_z+P2 -> A_C,
L=ker pi_A.
```

This is the same ordinary cover whose kernel L embeds unchanged after
the one-line socle cut. The new source is

```text
M_new=Hom_k(A_C,K),       B_new=R semidirect M_new,
E_new=U(first)+V(second),
(u,v)theta=(theta pi_A(v),0).                              (1)
```

Since all linear maps occur, (1) gives

```text
E_new M_new=K(first),
ann E_new=U(first)+L(second),
E_new/E_new M_new=W_m(first)+V(second).                     (2)
```

The same universal operator calculation gives one scalar lambda and
the four correction spaces

```text
Hom(W_m,U),       Hom(V,U),       Hom(W_m,L),       Hom(V,L). (3)
```

The first two are unchanged. The following actual surjectivity proofs
determine the last two, rather than simply subtracting vector-space
dimensions.

## 2. Maps from V to the new kernel

There is an exact ordinary sequence

```text
0->L->Kbar->F->0,       F=(fT/kz)_2 ≅ S2^(s-1).             (4)
```

Every map from either terminal-head summand of V to F lifts through
Kbar: send that head to an arbitrary coefficient vector in the T_z
coordinate of Kbar. Such maps descend on the cut source because
coefficient outputs kill its z relation. Projection in (4) is left
multiplication by f, and `f(T/kz)=fT/kz`. The P0 source has no map to
F. Hence

```text
Hom(V,Kbar)->Hom(V,F) is onto,
rank = 2(s-1),
h(V,L)=9d-3s+6.                                           (5)
```

Equivalently the rank of `End(V)->Hom(V,A_C)` is `3s+1`: all s P0
maps, all s+1 maps from the uncut P2 head, and s maps from the cut
head. Only its d-head lift fails, exactly as in the original cut-cover
calculation.

## 3. Maps from W_m to the new kernel

The tower/pushout proof gives all maps `W_m->T_z`: the m tower heads
and the two attached heads independently have arbitrary coefficient
outputs in `T/kz`. Their ordinary-head components are zero. The
connecting obstruction has removed only the last possible head map;
it imposes no condition on these coefficient outputs.

Consequently every map from W_m to F lifts by using that coefficient
output in the T_z coordinate of Kbar. The quotient is again
`f(T/kz)=fT/kz`. Therefore

```text
Hom(W_m,Kbar)->Hom(W_m,F) is onto,
rank = (m+2)(s-1),
h(W_m,L)=3(m+2)d+2m-1-(m+2)(s-1).                         (6)
```

The ranks in (5)--(6) are the entire change in the endomorphism
calculation. Together with the unchanged first two spaces in (3),
they give

```text
End(E_new)=(m^2+12m+35)d+5m+13-(m+5)s.                     (7)
```

## 4. Basicness and complete changed border

The actual cover `V->A_C` induces an isomorphism on ordinary tops,
so `L subset rad V`. The zero-operator ideal has only its upper-right
block possibly nonzero on ordinary tops: W_m has no projective
summands and all maps `W_m->N` have radical image. Its square raises
the radical filtration. Thus E_new is split indecomposable. The
generator `R+Z+E_new` is basic with five summands.

Compared with the preceding source, only the following Cartan entries
change:

```text
Hom((P0,P1,P2),E_new)
 =u-(s-1)e2,
End(E_new)=End(E_old)-(m+4)(s-1).                           (8)
```

Here u is the preceding incoming column. The outgoing old-projective
row v is unchanged because the inflated quotient in (2) is unchanged.
Both Z entries are unchanged because `Hom(Z,F)=0`; they remain
`m+8,m+4`.

In expanded form the incoming column is

```text
((m+7)d-m-3-s,
 (m+7)d+4-s,
 (m+7)d+m+10-s)^tr.                                       (9)
```

With the old R block unchanged, the exact Schur complement is

```text
[0,          1]
[m+4-2d,     2m-2s+4].                                    (10)
```

Thus

```text
det End_Bnew(R+Z+E_new)=m+4-2d,
dimension=(m^2+18m+80)d+12m+68-(m+8)s.                     (11)
```

At the specified input `d=318351,s=297,m=2d-5`, the actual algebra has

```text
number of simples = 5,
dimension = 129057753977051732,
Cartan determinant = -1,
End(E_new) dimension = 129056537799510012.
```

Equations (10)--(11) were also checked by exact symbolic arithmetic on
the five-by-five matrix through `uv run python` and SymPy. This does
not supply a homological verdict. In particular, removing the former
unused annihilator leaves the new lower-left operator block and its
actual projective approximations to be analyzed separately.

## 5. Subsequently supplied homological verdict

The separate constructing proof by `/root/graded_realization`,
`2026-10-25-020607-the-full-domain-repair-retains-an-actual-reverse-row-loop.md`
(SHA256 `f8149d5c5404d3a570c6e222f4979f1ae68062c1cac7116c014479876e1c48ba`),
now gives an exact verdict for this specified tower source. All
second-diagonal correction maps factor through the old projectives,
but the reverse map `W_m->A->X subset L`, sending the c head to the
coefficient unit, survives the full radical square. Its augmentation
functional kills the old R/Z factorizations and evaluator-radical
products. It is therefore an actual Gabriel loop at the evaluator
vertex, and the source has infinite global dimension.

This verdict is used with the constructing agent's provenance; it is
not independently audited here. It leaves the actual source and Cartan
calculation above unchanged and does not extend to every W covered by
`2026-10-25-020607-the-two-cut-targets-and-two-domains-have-one-exact-schur-formula.md`.

Source provenance: frozen scratch SHA256 `e75d84ff236565ac3b68f39719e06cabf90d7a83d4529c0eb34d8e8a9c2cb250` before date, link, and record normalization.

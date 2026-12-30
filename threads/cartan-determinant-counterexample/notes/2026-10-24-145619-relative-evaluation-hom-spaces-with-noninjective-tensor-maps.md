# Hom formulas using actual action images in nonsplit truncations

Date: 2026-10-24T14:56:19+09:00
Agent: /root/geometric_orientation (constructing); /root (recording)

Status: `proved/agent`, arbitrary field, no independent audit, owner
check, or computation. The outward S⁴ buffer was proposed by `/root`.
Its explicit Tor dimensions below are a constructing input supplied
by `/root/graded_realization`; the Hom lemma does not require them.

This note isolates the quotient-aware formula. No full S⁴ Cartan
matrix, decomposition, or resolution verdict is asserted.

## 1. Actual image and annihilator, without an injectivity assumption

Let S=k[t]/(t^n), and let 0→I→U→X→0 be a sequence of
(S,R)-bimodules, exact as right R-modules. Let P→S_j be a right
R-projective cover of a one-dimensional simple. Put

```
D=S⊗S_j,       V=S⊗P,
B=R⋉Hom_S(D,I),       E=U⊕V
```

with evaluation action. As an S-module D is free of rank one, so the
action parameters identify with all elements i∈I. For 1≤l≤n,
write

```
U_l=U/t^lU,       V_l=S_l⊗P,       X_l=X/t^lX,
J_l=(I+t^lU)/t^lU=I/(I∩t^lU),
A_l={s∈S_l : sI⊂t^lU},       E_l=E/t^lE.            (1)
```

It is J_l, not I/t^lI, that is the actual action image E_lM.
There is always an exact quotient U_l/J_l=X_l. Define

```
K_l^act=f_l^(-1)(A_l⊗S_j)⊂V_l,
```

where f_l:V_l→S_l⊗S_j is the induced cover. Then

```
ann_M E_l=U_l⊕K_l^act,
E_l/E_lM=X_l⊕V_l.                                  (2)
```

These statements follow directly from evaluation on every i∈I.
The kernel of I/t^lI→U_l can be nonzero and is not discarded.

## 2. An unconditional finite linear Hom formula

Let F_l(i,v) denote the evaluation image of i and v in U_l. Define
the linear map

```
δ_lm:Hom_R(U_l,U_m)⊕Hom_R(V_l,V_m)
        →Hom_k(I⊗_k V_l,U_m),
δ_lm(a,d)(i,v)=a(F_l(i,v))−F_m(i,dv).
```

Writing a B-map in four blocks gives the exact decomposition

```
Hom_B(E_l,E_m)
 =ker δ_lm
  ⊕Hom_R(V_l,U_m)
  ⊕Hom_R(X_l,K_m^act).                              (3)
```

Indeed the upper-right block is arbitrary. The lower-left block must
kill J_l and have image in K_m^act, which is precisely the last
Hom space. The remaining two diagonal blocks commute with evaluation
exactly when δ_lm vanishes. Thus (3) is a usable nullity formula
even if the action of some S_l is not faithful.

For old projectives, independently of faithfulness,

```
Hom_B(P_i,E_l)=Hom_R(P_i,U_l⊕K_l^act),
Hom_B(E_l,P_i)=Hom_R(V_l⊕X_l,P_i).                   (4)
```

## 3. Simplification when the target action is faithful

If A_m=0, then K_m^act=K_m=S_m⊗ker(P→S_j), and (3)
simplifies to

```
Hom_B(E_l,E_m)
 =Hom_S(S_l,S_m)
  ⊕Hom_R(X_l,U_m) ⊕Hom_R(V_l,K_m)
  ⊕Hom_R(V_l,U_m) ⊕Hom_R(X_l,K_m).                  (5)
```

No injectivity of I/t^lI→U_l or I/t^mI→U_m is needed. In particular
no projectivity of U_l or U_m is part of this assertion.

Here are the details that make the simplification legitimate. If
(a,d)∈ker δ_lm, then d sends ker f_l into ker f_m, because all
evaluations of d(ker f_l) vanish and the target action is faithful.
It induces a k-linear map d_D:S_l→S_m on the simple-top blocks.
Set s=d_D(1). Evaluation on each i∈I says

```
a(i mod t^lU)=s i mod t^mU.
```

Apply this first to t^q i as an element of I and then to t^q in
the domain top. Faithfulness gives d_D(t^q)=t^q s. The vanishing
of t^l in the domain similarly gives t^l s=0 in S_m. Thus d_D
is an S-linear multiplication map. It lifts canonically to U_l→U_m
and V_l→V_m. After subtracting this lift, a kills the actual image
J_l and hence factors through X_l; d has image in K_m. This proves
(5). The argument works with the image J_l throughout and never
substitutes I/t^lI for it.

## 4. The outward S⁴ buffer satisfies this faithful-image hypothesis

For the concrete preceding S³ source, let

```
U'=U⊕U,       T(u,v)=(Au,u),       S'=k[t]/(t⁴),
ρ'(u,v)=ρ(u),       I'=I⊕U.
```

Then T²(u,v)=(A²u,Au), T³(u,v)=(0,A²u), and T⁴=0.
The map to X is S'-linear and X is killed by t³. Put ζ=(-ac,0,d)
in the old I and ζ'=(ζ,0) in I'. Then J'_l is faithful for every
l=1,2,3,4:

- ζ' is not in TU', since its second component is zero and its first
  is nonzero, whereas T(u,v)=(Au,u).
- Tζ'=(Aζ,ζ) is not in T²U', since ζ has a nonzero third P_1
  coordinate and therefore is not in im A.
- T²ζ' has first component A²ζ=(0,ad,0)≠0, whereas every vector
  in T³U' has first component zero.
- T³ζ'=(0,A²ζ) is nonzero.

These are exactly t^(l−1)ζ' surviving modulo t^lU'. A nonzero ideal
of S'_l contains t^(l−1), so each action is faithful. Consequently
(5) applies at all pairs of truncation levels.

The separately supplied Tor calculation makes the distinction visible:
the kernels of I'/t^lI'→U'/t^lU' have dimensions (3,3,2,0), while
the actual images J'_l have dimensions (42,55,69,82). Thus replacing
J'_l by I'/t^lI' would give the wrong action image at three levels,
even though the faithful-image Hom formula (5) remains valid.

For this buffer and any later source lift, a Cartan calculation must
still supply the actual modules U_l, X_l and their R-Hom spaces in
(4),(5), followed by basicization. This note does not infer those
terms from their dimensions or from an ordinary source resolution.

## Canonical implications

The relative-evaluation Hom formula uses the actual action image, so it remains valid when tensoring the source sequence is not left exact. Faithfulness hypotheses are stated separately from injectivity of the tensor map.

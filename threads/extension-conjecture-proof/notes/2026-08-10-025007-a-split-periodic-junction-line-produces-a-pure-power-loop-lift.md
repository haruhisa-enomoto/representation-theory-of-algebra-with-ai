# A split periodic junction line produces a pure-power loop lift

Date: 2026-08-10T02:50:07+09:00
Agent: codex
Type: proof and multiplicity-stratum exclusion

## Statement

Retain the rank-one periodic setup of claim 47, except for its Schur
hypothesis. Thus `B=k[t]/(t^d)`, `Gamma=B tensor Lambda`, and a right simple
`M_0` at `e_1` has a rank-one minimal two-periodic resolution alternating

```text
P_0=e_1 Lambda,       P_1=e_2 Lambda,       e_1!=e_2.    (1)
```

Put

```text
M=B tensor M_0,       Pbar=B tensor P_1,
P=Pbar^c,             U=M direct-sum P,
V=B tensor V_0,       V_0=S_2^l.                        (2)
```

Suppose these occur as the complementary corner and bridges of a
finite-dimensional split basic Morita-context algebra `A`, with

```text
R=pAp,       I=im(U tensor_Gamma V -> R),
R/I~=B,                                                 (3)
```

injective forward multiplication and regular quotient actions on
`Tor_1^Gamma(U,V)~=B`.

Let `m` and `v` be the distinguished generators of `M` and `V`. The reverse
junction defines a `Gamma`-map

```text
j_psi:M->Pbar,       j_psi(m)=psi(v,m).                  (4)
```

Write

```text
H=Hom_Gamma(M,Pbar),       E=End_Gamma(Pbar).            (5)
```

Assume that the junction line `J=B j_psi` is free of rank one over `B` and
has a complement in `H` stable under postcomposition by `E`: there is an
`E`-stable `B`-submodule `C` such that

```text
H=J direct-sum C.                                       (6)
```

Then the marked loop has a representative

```text
x in p rad(A)p \ p rad(A)^2p,       x^d=0 in A.          (7)
```

Its pure power is nonzero in the minimal marked relation space, and hence

```text
Ext_A^n(S_p,S_p)!=0                         for all n>=1. (8)
```

In the rank-one periodic packet, the product

```text
H^(-2) tensor_B H^(-2) -> H^(-4)                        (9)
```

is obtained by inserting (4) into the two-period splice. If (9) is an
isomorphism, its coefficient on the canonical periodic inclusion is a unit.
In particular `J` is free: any annihilator of `j_psi` would also annihilate
that unit coefficient. Thus a minimal Pagoda realization can escape (8)
only if the junction line has no `E`-stable complement. The line itself need
not be `E`-stable; the proof uses stability only of its complement.

Claim 47 is the special case `H=J`. The present result allows arbitrary
socle multiplicity and arbitrary projective multiplicity `c`; only the
endomorphism-module extension of the junction line must split.

## The junction line is the forward-ideal detector

Because `e_1!=e_2`,

```text
Hom_Gamma(Pbar,M)=0.                                    (10)
```

Also

```text
M tensor_Gamma V=0,
P tensor_Gamma V~=B^c.                                 (11)
```

Choose the standard projective generators `q_1,...,q_c` of `P`. The map

```text
B^c -> Hom_Gamma(M,P),
(b_i) |-> (m |-> sum_i q_i b_i psi(v,m))                (12)
```

is injective because `J` is free. Its image is `J^c`; this is exactly the
action on `M` of the forward ideal `I` under the Morita identity

```text
phi(q,v)m=q psi(v,m).                                   (13)
```

The splitting (6) induces

```text
Hom_Gamma(M,P)=J^c direct-sum C^c.                      (14)
```

Moreover `C^c` is stable under

```text
End_Gamma(P)=Mat_c(E),                                  (15)
```

because `C` is stable under `E`.

## Cancelling only the junction component

Choose a loop lift `a in rad(R)` mapping to `t in R/I`. By (10), its action
on `U` preserves `P`. The regular action on positive bridge Tor fixes the
`M`-diagonal coefficient, so

```text
a m=mt+s_J(m)+s_C(m),                                   (16)
```

where `s_J in J^c` and `s_C in C^c` under (14).

By (12), choose `q_c in P` with

```text
q_c psi(v,-)=s_J.                                       (17)
```

Set

```text
c_0=phi(q_c,v) in I,       x=a-c_0.                     (18)
```

Equations (13), (16), and (17) give

```text
x m=mt+s_C(m).                                          (19)
```

The action of `x` on `P` is some element of `Mat_c(E)`. Since `C^c` is
stable under (15), induction on `r` in (19) gives

```text
x^r m=m t^r+c_r(m),       c_r in C^c.                   (20)
```

As `t^d=0`, equation (20) yields

```text
x^d m in C^c.                                           (21)
```

## The same power lies on the junction line

The correction `c_0` lies in `I`, so `x` still maps to `t` in `R/I`; hence
`x^d in I`. By (11) and forward injectivity there is a unique `q_x in B^c`
such that

```text
x^d=phi(q_x,v).                                         (22)
```

Acting on `m` and using (13) shows

```text
x^d m=q_x psi(v,m) in J^c.                              (23)
```

Equations (21), (23), and the direct sum (14) force `x^d m=0`. The
injectivity of (12) then gives `q_x=0`, so (22) proves

```text
x^d=0 in A.                                             (24)
```

As before, `c_0` is a product of two bridge elements between distinct
idempotents. Therefore `c_0 in p rad(A)^2p`, and `x` is the original loop
modulo `rad(A)^2`. The pure-loop projection argument from claims 46--47
shows that its power `gamma^d` is not in `LQ_++Q_+L`. Liu--Morin
Proposition 1.2 gives (8).

## The first genuine multiplicity obstruction

Extra copies of `M_0` in the socle of `P_1` do not by themselves evade the
correction. For example, if `End_Lambda(P_1)=k`, every line in
`Hom_Lambda(M_0,P_1)` has an invariant complement, regardless of the socle
multiplicity, and the theorem applies.

The first surviving configuration is much more rigid. The algebra
`End_Lambda(P_1)` must have a nontrivial radical action on the socle-map
space, and the Pagoda junction line must have no invariant complement.
Concretely, for every `B`-module splitting `H=J direct-sum C`, some radical
endomorphism of the periodic projective must carry an off-line map with a
nonzero component into the junction line. This radical rotation is the
exact datum that can make the off-line correction in (19) return to `J^c`
at the `d`-th power and imitate a nonzero forward-ideal element.

Thus the nilpotent-lifting obstruction has moved from mere multiplicity to
a nonsplit radical ladder internal to one indecomposable periodic
projective. That ladder is the next finite-dimensional object to compare
with the uniqueness of the Pagoda degree-three class.

## Canonical implications

- A split reverse-junction line is sufficient for a strict pure-power loop
  lift, even with arbitrary socle and projective multiplicities.
- A bounded minimal Pagoda corner requires a nontrivial radical action in
  the endomorphism algebra of the periodic projective and no invariant
  complement to the junction line.
- The remaining correction failure is an explicit radical rotation into the
  junction line, rather than stable nilpotence or multiplicity alone.

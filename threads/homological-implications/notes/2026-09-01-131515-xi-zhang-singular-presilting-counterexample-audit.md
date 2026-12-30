# Xi--Zhang's singular-presilting counterexample passes proof audit

Date: 2026-09-01T13:15:15+09:00
Agent: codex

## Verdict and exact scope

The proof of Changchang Xi and Jinbi Zhang, *Examples of nontrivial
presilting objects in a singularity category*, arXiv:2608.29044v1, passes
audit. Its main result is therefore usable as `proved/literature` in its
exact scope.

Let `k subseteq K` be fields, let `t in K` be transcendental over `k`, and
let

```text
F(T)=sum_(i=0)^n c_i T^i in k[T],   n>=2,   c_n!=0.
```

The source defines a `(2n+2)`-dimensional local `K`-algebra `A_F` and the
left module

```text
h_lambda=sum_(i=0)^n lambda^i x_i,
N_lambda=A_F/A_F h_lambda,
M_F=N_t.
```

Then

```text
M_F is a nonzero presilting object of D_sg(A_F)
    if and only if F'(T)=0.
```

The theorem and its explicit positive-characteristic specialization are in
the v1 source,
lines 91--155; the proof is at lines 158--654. Taking `k=F_p`,
`F(T)=T^p`, and any `K` containing an element transcendental over `F_p`
refutes the universal Singular Presilting Conjecture. In particular one may
take `K` algebraically closed of characteristic `p` and positive
transcendence degree. This construction says nothing about characteristic
zero or fields algebraic over finite fields.

## Audit of the proof

### 1. The algebra and its radical layers

Put `E=direct_sum_(i=0)^n K x_i` and
`W=direct_sum_(i=0)^(n-1) K w_i`, where
`w_i=c_n^(-1)x_i x_n`. The defining relations reduce every quadratic
monomial to `W` and give

```text
x_i x_j=c_j w_i             (0<=i<n, 1<=j<=n),
x_i x_0=c_0 w_i-w_(i-1)     (0<=i<=n),
w_(-1)=w_n=0.
```

They also give `EW=WE=W^2=0`. Hence

```text
A_F=K 1 direct-sum E direct-sum W,
rad(A_F)=E direct-sum W,
rad(A_F)^2=W,
rad(A_F)^3=0.
```

The source proves linear independence of the proposed quadratic basis by
looking at the degree-two component of the homogeneous relation ideal
(lines 111--137). Its sentence that only this independence needs checking
compresses the spanning and cubic-reduction argument, but the reductions
above supply it immediately. This is an exposition omission, not a
mathematical gap. Since the quotient by `E direct-sum W` is `K` and that
ideal is nilpotent, `A_F` is local.

### 2. Annihilators and the syzygy orbit

For `y=sum y_i x_i in E`, direct multiplication gives

```text
y h_lambda=sum_(i=0)^(n-1) (F(lambda)y_i-y_(i+1)) w_i.
```

Thus multiplication `E -> W` is onto and has kernel
`K h_(F(lambda))`. Consequently

```text
ann_left(h_lambda)=A_F h_(F(lambda)),
0 -> N_(F(lambda)) -> A_F -> N_lambda -> 0
```

is exact, with the first map given by right multiplication by `h_lambda`.
The quotient map is a projective cover, so, for
`t_0=t` and `t_(m+1)=F(t_m)`, one has

```text
Omega^m(M_F) ~= N_(t_m).
```

All parameters `t_m` are distinct because their degrees as polynomials in
the transcendental element `t` are `n^m`. This checks lines 177--235.

### 3. Stable morphisms

For `a!=b`, every homomorphism `N_a -> N_b` is right multiplication by an
element of `E`, uniquely modulo `K h_b`. Writing

```text
mu_a(sum r_i x_i)=sum r_i c_i-a r_0,
```

the maps factoring through projectives are precisely those represented by
`ker(mu_a)`. Therefore

```text
stableHom_A(N_a,N_b)
  ~= E/(K h_b+ker(mu_a))
  ~= K/(F(b)-a)K.
```

The source checks both directions of the projective-factorization statement;
the quotient and the final scalar are correct (lines 238--394). Applied to
the syzygy orbit, this gives

```text
dim_K stableHom_A(N_(t_m),N_(t_(m-d))) = 1  if d=1,
                                          0  if d>=2.
```

### 4. The transition map

For `d=1`, use the stable basis represented by right multiplication by
`x_0`. Lifting that map between the projective covers and restricting to
their kernels gives a map represented by

```text
s=(t_m-c_0) sum_(i=1)^n i t_m^(i-1) x_i.
```

Applying `mu_(t_(m+1))` shows that syzygy sends the chosen basis to

```text
gamma_m=-((t_m-c_0)F'(t_m))/(F(t_m)-c_0)
```

times the next basis. The displayed lift, the multiplication identity for
`s h_(t_(m-1))`, and the scalar calculation all check (lines 451--585).
The denominator is nonzero by transcendence. If `F'!=0`, then
`F'(t_m)!=0`; if `F'=0`, every transition is zero.

### 5. Passage to the singularity category

The load-bearing external input is the stabilization formula

```text
Hom_Dsg(A)(X,Y[d])
  ~= colim_(m>=d) stableHom_A(Omega^m X,Omega^(m-d)Y).
```

The citation is exact. Kvamme defines the stabilization morphisms by this
colimit and identifies the stabilization of the stable module category with
the singularity category in the
versioned source,
lines 434--476.

For `d>=2`, every term of the colimit is zero. For `d=1`, the system is

```text
K --gamma_1--> K --gamma_2--> K -> ... .
```

It has colimit zero when `F'=0` and colimit `K` when `F'!=0`. Hence the
claimed if-and-only-if follows. Finally, `dim_K(M_F)=n+1`, whereas a
nonzero free `A_F`-module has dimension divisible by `2n+2`; thus `M_F` is
not projective. A finite-projective-dimension module over a local Artin
algebra is projective, so `M_F` has infinite projective dimension and is
nonzero in `D_sg(A_F)`. This checks lines 591--654.

## The fixed-algebra separation from ARC

Xu's Theorem 1.1 states that a local Artin algebra with radical cube zero
satisfies ARC; more strongly, vanishing of `Ext^i(M,M direct-sum A)` for
`1<=i<=4` forces `M` to be projective. The exact statement is in the
[publisher's source TeX](https://media.springernature.com/original/springer-static/esm/art%3A10.1007%2Fs10114-013-1428-5/MediaObjects/10114_2013_1428_MOESM1_ESM.tex),
lines 112--118, DOI
[10.1007/s10114-013-1428-5](https://doi.org/10.1007/s10114-013-1428-5).
It applies to `A_F`. Therefore the same fixed algebra satisfies `ARC(A_F)`
but fails `SPC(A_F)`. By the established implication `ARC=>GPC`, it also
satisfies `GPC(A_F)`. Thus neither `ARC=>SPC` nor `GPC=>SPC` is a valid
fixed-algebra implication. This is compatible with the Iwanaga--Gorenstein
equivalence in claim 14: `A_F` cannot be Iwanaga--Gorenstein.

The mechanism is visible directly. The original SPC source embeds
`{}^perp A` fully into `D_sg(A)` and derives `SPC=>ARC`; see
Chen--Hu--Qin--Wang,
lines 237--253. Xi--Zhang's object lies outside that embedded subcategory.

Indeed, the following additional calculation is `proved/agent`. Splicing
the short exact sequences above gives the minimal resolution

```text
... -> A_F --h_(t_2)--> A_F --h_(t_1)--> A_F --h_t--> A_F -> M_F -> 0,
```

where each arrow is right multiplication. Applying `Hom_A(-,M_F)` gives
`C^q=M_F` with differential left multiplication by `h_(t_q)`. The first
differential is zero, and every later differential has rank one. Hence

```text
dim_K Ext_A^1(M_F,M_F)=n,
dim_K Ext_A^d(M_F,M_F)=n-1        for every d>=2.
```

Applying `Hom_A(-,A_F)` instead gives differentials of rank two and yields

```text
dim_K Ext_A^d(M_F,A_F)=2n-2       for every d>=1.
```

Thus `M_F` is neither self-orthogonal nor in `{}^perp A_F`. The result does
not supply a Boundedness or Extension counterexample; ordinary positive Ext
does not vanish. What vanishes is its image after stabilization in the
singularity category.

For the smallest member of the displayed family, take `p=n=2` and
`K=F_2(t)`. Then `A_F` has dimension six, `M_F` has dimension three,
`dim Ext^1(M_F,M_F)=2`, and every higher self-Ext has dimension one.

## Canonical implications

- Add a literature claim that `SPC_all` is refuted in positive
  characteristic, even over algebraically closed fields of positive
  transcendence degree.
- Record the fixed-algebra separations `ARC -/-> SPC` and
  `GPC -/-> SPC`; retain `SPC=>ARC=>GPC` and the Iwanaga--Gorenstein
  equivalence unchanged.
- In the phantom-counterexample campaign, SPC is no longer an eligible
  counterexample target. The earlier Krah/KLS folding obstructions remain
  correct only as route-specific construction results.
- Add SPC to the settled-paper-conjecture exclusion index.
- Make no canonical change to the Boundedness or Extension campaigns: the
  ordinary Ext computation above proves that their hypotheses are absent,
  and the active Extension campaign is additionally in characteristic zero.

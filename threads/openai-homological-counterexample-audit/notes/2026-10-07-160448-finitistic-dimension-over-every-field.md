# Finitistic dimension over every field by cyclic averaging

Date: 2026-10-07T16:04:48+09:00
Agent: /root
Status: proved/agent, by a modification of the cited selection construction.

For every field k, there is one ordinary finite-dimensional k-algebra A
and finite left A-modules N_m, for every m≥1, such that
2m−2≤pd_A N_m<∞. Consequently both little and big left finitistic
dimensions of A are infinite. This includes k=F₂ and its algebraic closure.

The construction modifies OpenAI, *An algebra of infinite little finitistic
dimension* (September 23, 2026), frozen at openai/math commit
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`, in the local checkout
`openai-math`. Source locators below are relative to
`preprints/An-algebra-of-infinite-little-finitistic-dimension-September-23-2026/build/sections/`.
Its main theorem is stated over ℂ. The earlier
[characteristic-not-two extension](2026-10-07-152817-finitistic-dimension-in-characteristic-not-two.md)
keeps its group unchanged. Here the group is allowed to have central
elements of another prime order, and averaging idempotents replace the
chosen sign character. No new priority claim is made.

## The group with central elements of prime order

Choose a prime ℓ invertible in k: take ℓ=2 when char(k)≠2 and ℓ=3 when
char(k)=2. Define G_ℓ by the presentation in
`02-selection-process.tex:44–79`, replacing U_i(r)²=1 by U_i(r)^ℓ=1.
Explicitly, use commuting generators T₁,T₂,T₃ and families U_i(r), V_i(r),
W_ij(r), where i,j∈{1,2,3}, i≠j, and r∈Z. Their weights in Z³ are

```text
λ_Ui = −ε_i,    λ_Vi = ε_i,    λ_Wij = ε_i−ε_j,
T_h S(r) T_h^(−1) = S(r+λ_S,h).
```

The other relations, for all integer arguments, are:

- U_i(r)^ℓ=1;
- U_i and U_j, V_i and V_j, and U_i and V_j commute for i≠j;
- W_ij commutes with U_h when h≠i and with V_h when h≠j;
- [U_i(r),W_ij(s)]=U_j(r+s) and
  [W_ij(s),V_j(r)]=V_i(s+r), with [x,y]=xyx⁻¹y⁻¹.

This group is finitely presented by the same argument as
`02-selection-process.tex:81–166`. Retain the fifteen generators
T_h, u_i=U_i(0), v_i=V_i(0), w_ij=W_ij(0). Impose commutation of the
T_h, centralization of u_i and v_i by T_h for h≠i, and centralization
of w_ij by T_iT_j and by the remaining T_h. These impose the kernel
lattices of the displayed weights. Thus

```text
U_i(r)=T_i^(−r)u_iT_i^r,
V_i(r)=T_i^r v_iT_i^(−r),
W_ij(r)=T_i^r w_ijT_i^(−r)
```

give well-defined weight conjugates. Impose the zero-argument instance
of each remaining relation pattern, including u_i^ℓ=1. For every pair
of types occurring in these patterns the two weights map Z³ onto Z²;
the integral preimages in the source's table are unchanged. Conjugation
therefore yields every pair of arguments. Each commutator's output
weight is the sum of the input weights, and each individual weight is
surjective, so the output arguments and ℓ-th-power relations also
propagate. Conversely, these finite relations hold in the indexed
presentation. This proves finite presentation without an assumption ℓ=2.

The commutator transfer in `02-selection-process.tex:190–222` uses only
the commutation and commutator relations, not the order of U_i(r):

```text
[U_i(r),V_i(q+s)] = [U_j(r+q),V_j(s)]   (i≠j).
```

Consequently z_N=[U_i(a),V_i(b)], where a+b=N, is independent of i,a,b.
To commute z_N with U_h or V_h choose i≠h, and to commute it with
W_hj choose the internal index outside {h,j}. The two factors defining
z_N then commute with the tested generator. Conjugation by T_h preserves
a+b, so z_N is central. Centrality now gives

```text
1=[U_i(a)^ℓ,V_i(b)]=z_N^ℓ.
```

Shifting every U-argument by 1 and fixing T,V,W preserves all defining
relations, including the new power relations. The inverse shift is −1.
We obtain an automorphism α_G with α_G(z_N)=z_(N+1).

## Finite quotients and independent central elements

For each m≥1 let S_m=F_ℓ[t]/(t^m−1). In GL₅(S_m), with rows and
columns indexed by 0,1,2,3,4, use the source's matrix assignment:

```text
T_i    ↦ diag(1,…,t in position i,…,1),
U_i(r) ↦ I+t^r E_0i,
V_i(r) ↦ I+t^r E_i4,
W_ij(r)↦ I+t^r E_ij.
```

Here t is a unit. For ℓ odd the inverse of I+aE_ab is I−aE_ab.
With that inverse the same commutator formulas hold; for example
[I+aE_0i,I+bE_ij]=I+abE_0j and
[I+aE_ij,I+bE_j4]=I+abE_i4. All required commuting pairs have both
cross products zero. Diagonal conjugation gives the displayed weights,
and (I+aE_0i)^ℓ=I because E_0i²=0 and S_m has characteristic ℓ.
Thus every relation holds. Let F_m be the finite image group.

The image of z_N is I+t^N E_04, which commutes with every matrix
generator. The images of z_0,…,z_(m−1) are independent elements of order
ℓ: for c_q∈F_ℓ,

```text
∏_(q=0)^(m−1) (I+t^q E_04)^(c_q)
    = I+(Σ_(q=0)^(m−1) c_q t^q)E_04.
```

The elements 1,t,…,t^(m−1) form a basis of S_m, including when ℓ divides
m. Hence these central images generate Z_m≅(Z/ℓZ)^m. This is the
prime-order version of `02-selection-process.tex:244–304`.

## Averaging instead of choosing a character

Set R=kG_ℓ, extend α_G k-linearly to α, and define central idempotents

```text
e_i = ℓ^(−1) Σ_(a=0)^(ℓ−1) z_i^a,    e=e_0.
```

They satisfy α(e_i)=e_(i+1). Finite presentation of G_ℓ gives a finite
presentation of R as a unital k-algebra, by adding inverse generators
and translating the finitely many group relators.

Using the images of e_i in k[F_m], put

```text
p_m = e_0 e_1 ··· e_(m−2) (1−e_(m−1)),
Y_m = k[F_m]p_m.
```

For m=1 the first product is 1. Independence of the central elements
shows that the coefficient of the group element z_(m−1) in p_m is
−ℓ^(−m), which is nonzero in k. Indeed its exponents on all earlier
central generators must be zero, and its last exponent must be one.
Thus p_m≠0 and Y_m is a nonzero finite-dimensional left R-module.
The identity coefficient need not be nonzero, so it is not used here.

For 0≤i<m−1, e_i p_m=p_m; also e_(m−1)p_m=0. Since these idempotents
are central, they act as the identity and zero, respectively, on all
of Y_m. This argument requires neither ℓ-th roots of unity in k nor
semisimplicity of k[F_m]. In characteristic two with ℓ=3 it reads

```text
e_i=1+z_i+z_i²,    1−e_i=z_i+z_i².
```

In particular the construction is defined directly over F₂.

Define H(Y)={}_α(eY), where the subscript means restriction of scalars
along α. Inductively, as in `02-selection-process.tex:358–376`,

```text
H^j(Y) ≅ {}_(α^j)(e_0 e_1 ··· e_(j−1)Y).
```

It follows that H^j(Y_m)≠0 for 0≤j<m and H^m(Y_m)=0. The algebra R,
idempotent e, and automorphism α are fixed independently of m.

## Realization as an ordinary finite-dimensional algebra

The remaining source construction applies over any field to these data.
`03-localization-and-lifting.tex:4–13` begins with a finitely presented
k-algebra over an arbitrary field. The theorem in
`04-tensor-realization.tex:8–24` supplies a fixed finite-dimensional
directed algebra B and a bounded B-bimodule complex P, termwise
projective on the right, with

```text
P⊗ᴸ_B M(Y) ≅ M(H(Y)) ⊕ M(H(Y))[3].
```

Here M(Y) is its finite-dimensional B-module representation of Y, which
is nonzero when Y is nonzero. `05-ordinary-simulation.tex:9–145` then
gives an ordinary finite-dimensional algebra D of finite global
dimension on both sides, an ordinary D-bimodule X, and a fixed integer
b_* such that F=X⊗ᴸ_D− satisfies

```text
F²M(Y) ≅ M(H(Y))[b_*] ⊕ M(H(Y))[b_*+3].
```

All these choices precede the choice of m. Put A=D⋉X and inflate
N_m=M(Y_m) from D to A. Iteration gives
F^(2m)N_m=0 and F^(2m−2)N_m≠0. The binomial multiplicities appearing
in the iterate formula count direct summands; they are not scalars
reduced modulo the characteristic. Thus this nonvanishing is valid
also in characteristic two.

The bar criterion in `06-square-zero-and-conclusion.tex:19–226`,
applied exactly as at lines 291–339, now gives
2m−2≤pd_A N_m<∞ for every m≥1. This proves the assertion for one
fixed finite-dimensional algebra A over each field k.

## Canonical implications

Claim 5 is strengthened to every field. The characteristic-two finite-field
FDC boundary in the audit and implication ledgers is removed. This is a
modification of the selection construction, beyond its direct scalar
extension, and uses the source's realization and projective-dimension
machinery unchanged. It supplies no new result about ARC, Tachikawa,
Auslander–Gorenstein, ordinary Gorenstein symmetry, Extension, or finite-pd
Boundedness. The separate complex asymmetry and injective-generation
statement in claim 3 retains its recorded scope.

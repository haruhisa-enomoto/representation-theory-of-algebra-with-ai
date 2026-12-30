# Serre translates and the obstruction to projective attachments

Date: 2026-10-07T17:53:36+09:00
Agent: /root
Status: proved/agent for the deductions and general attachment criterion;
the grade-two input is verified-computationally over GF(17), with the
explicit symmetry and field-extension deductions below. No counterexample.

Use the 53-dimensional algebra B and eight modules V_i from claim 76,
with k=GF(17) and q=2. Write E_v=e_v B for its right projectives to
distinguish them from the projectives P_i of the cyclic algebra R.

## 1. The grade-two calculation

The [projective-target computation](../../../results/boundedness-counterexample/cyclic-eight-projective-targets.md)
gives the following three records for V_0:

| Target | Dimension vector | Hom | Ext¹ | Ext² |
|---|---|---:|---:|---:|
| E_0 | (1,7,36) | 0 | 0 | 1688 |
| E_1 | (0,1,7) | 0 | 0 | 344 |
| E_2 | (0,0,1) | 0 | 0 | 56 |

The automorphism of B that multiplies b,e,f by q,q²,q⁴ in both
arrow layers, and fixes a,c,d,s, preserves every defining relation.
The only relation with a nonzero constant term uses f², and q⁸=1.
Twisting by this automorphism permutes the V_i cyclically and fixes
the projective isomorphism classes E_v. Hence the table holds for all
eight V_i. Finite projective resolutions and Hom complexes commute
with extension of scalars, so it also holds over every extension of
GF(17). This argument does not assert the table in other characteristics.

In particular RHom_B(V_i,B) is concentrated in degree two. Let
S=−⊗ᴸ_B DB be the Serre functor, and set T_i=S(V_i)[−2]. Each T_i is
an ordinary module, with dimension vector

```text
(1688,344,56).
```

Its v-component is D Ext²_B(V_i,E_v). Serre duality gives

```text
Ext^t_B(V_j,T_i) = D Ext_B^(2−t)(V_i,V_j).
```

Thus every ordered pair from the original family to the new one has
Hom dimension 127, Ext¹ dimension zero and Ext² dimension one. The
T_i are themselves eight distinct bricks, have projective dimension
two, and have the same pairwise Hom/Ext profile (1,0,127) as the V_i,
because S[−2] is an equivalence. The complementary cross profile is
a new construction input; it is not positive self-orthogonality.

## 2. A general two-cohomology attachment criterion

Let A be a finite-dimensional algebra. Let M be a module with
pd M≤2 and Ext¹(M,M)=0, and let Q be projective with

```text
Hom(M,Q)=Ext¹(M,Q)=0.
```

Choose κ∈Ext²(M,Q), and define Z by the triangle

```text
Q[1] → Z → M →κ Q[2].
```

Equivalently H^(−1)(Z)=Q, H^0(Z)=M and κ is its connecting class.
Define

```text
d_κ: End(M)⊕End(Q) → Ext²(M,Q),
     (a,b) ↦ κa−b[2]κ,

c_κ: Hom(Q,M) → Ext²(M,M),
     f ↦ f[2]κ.
```

Then

```text
End(Z) ≅ ker d_κ,
0 → coker d_κ → Hom(Z,Z[1]) → ker c_κ → 0,
Hom(Z,Z[2]) ≅ coker c_κ,
Hom(Z,Z[t])=0                              (t<0 or t>2).        (6)
```

In particular Z is presilting exactly when d_κ is surjective and
c_κ is an isomorphism. The isomorphism for End respects its natural
identification with compatible endomorphisms of M and Q.

### Proof

Apply Hom(−,M[t]) to the defining triangle. Projectivity of Q and the
assumptions on M identify Hom(Z,M) with End(M) and give

```text
0 → Hom(Z,M[1]) → Hom(Q,M) →c_κ Ext²(M,M)
  → Hom(Z,M[2]) → 0.
```

The other groups Hom(Z,M[t]) vanish outside degrees 0,1,2.
Applying Hom(−,Q[t]) instead gives

```text
0 → Hom(Z,Q[1]) → End(Q) → Ext²(M,Q)
  → Hom(Z,Q[2]) → 0,
```

with the middle map b↦b[2]κ and with all other Hom(Z,Q[t]) zero.
Finally apply Hom(Z,−) to the same triangle. Its degree-zero and
degree-one sequence combines the last cokernel with the action of
End(M), giving coker d_κ and the asserted sequence for Hom(Z,Z[1]).
Its degree-two sequence identifies Hom(Z,Z[2]) with Hom(Z,M[2]).
The remaining degrees vanish. Endomorphisms are exactly compatible
pairs (a,b); the possible ambiguity in lifting such a pair is zero
because Ext¹(M,Q)=0. This proves (6).

## 3. No projective attachment repairs the cyclic family

Let M=⊕_i V_i^(n_i) be any nonzero sum of the eight inputs, put
N=Σ_i n_i, and let Q=E_0^(r_0)⊕E_1^(r_1)⊕E_2^(r_2) be any
projective. Over GF(17), or any extension of it, no choice of
κ:M→Q[2] makes Z in section 2 presilting.

All hypotheses of (6) hold by the table and the known cross-Ext
calculation. The dimensions needed by (6) are

```text
dim End(M)           = N²,
dim Ext²(M,M)        = 127N²,
dim Hom(Q,M)         = 8N(r_0+r_1+r_2),
dim Ext²(M,Q)        = N(1688r_0+344r_1+56r_2),
dim End(Q)           = r_0²+r_1²+r_2²
                      +7r_0r_1+36r_0r_2+7r_1r_2.
```

If c_κ were an isomorphism, s=r_0+r_1+r_2 would satisfy
8s=127N. Substituting r_2=s−r_0−r_1 gives

```text
dim End(M)+dim End(Q)−dim Ext²(M,Q)
 = N²+s²−56Ns
   +(34s−1632N)r_0+(5s−288N)r_1
   −34r_0²−5r_1²−34r_0r_1.
```

At s=127N/8 the first line is −40703N²/64. The two linear
coefficients are −4369N/4 and −1669N/8; every remaining term is
nonpositive. The expression is strictly negative. Therefore the
domain of d_κ is smaller than its codomain, so d_κ cannot be
surjective. The two necessary comparison conditions are incompatible.

This closes arbitrary multiplicities and all three projective types,
not just attachments at the sink. It does not cover attachments with
nonprojective negative cohomology or a longer Postnikov tower.

## 4. The fixed six-simple construction needs additional endomorphisms

There is a separate useful screen for claim 75 with B=C, X_i=Y_i
a projective resolution of V_i, and an ordinary coefficient F. Suppose
φ_i is nonzero and Z_i is presilting. Then the self-comparison must have

```text
dim K_ii^0=1,   K_ii^1=0,   dim K_ii^2=254.
```

Indeed the diagonal identity is in ker δ^0, and the nonzero φ_i makes
δ^0 have rank one; δ^1 must identify two zero groups, and δ^2 has
domain dimension 254. The only possible negative K degrees are −2,−1.
The exact sequence of claim 75 therefore gives

```text
dim End(Z_i) = 1+dim K_ii^(−1),
dim Hom(Z_i,Z_i[−1]) = dim K_ii^(−2),
χ(Z_i,Z_i)=1+dim K_ii^(−1)−dim K_ii^(−2).                     (7)
```

The projective class of V_i is (8,−48,56), divisible by eight.
Induction from either corner preserves this divisibility, so [Z_i]
is divisible by eight in K_0(proj Γ). Its self-Euler value is a
multiple of 64. Equation (7) must consequently be divisible by 64.
In particular a brick Z_i with no negative self-Hom is impossible.
Negative Hom or a larger local endomorphism algebra is part of the
construction requirement, not an optional perturbation of a brick.

## Canonical implications

The cyclic-input claim gains the grade-two table and the Serre family
with their exact characteristic-17 scope. Claim 78 records the general
projective-attachment criterion and the exclusion of the whole cyclic
attachment family. The current attack passes to genuinely coupled
coefficient complexes or nonprojective negative cohomology; finite-pd
Boundedness is still unresolved.

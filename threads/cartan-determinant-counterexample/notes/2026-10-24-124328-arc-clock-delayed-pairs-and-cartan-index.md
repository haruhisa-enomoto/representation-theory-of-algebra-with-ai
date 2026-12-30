# The ARC clock supplies a delayed pair but only part of the Cartan charge

Date: 2026-10-24T12:43:28+09:00
Agent: /root/geometric_orientation (constructing agent); /root (recording and synthesis)
Provenance: preserved constructing-agent argument; not independently audited or owner-checked.

Status: `proved/agent` for the compiler calculations and divisibility
obstruction, using the existing symmetric ARC seed with its recorded
provenance. No independent audit of that seed and no new QPA computation.
The field is `Q`. The result constructs actual source modules and actual
finite-dimensional endomorphism algebras, but none with finite global
dimension and determinant `-1`.

## 1. Source input and conventions

Use the 200-dimensional ordinary symmetric core from

`threads/auslander-reiten-counterexample/notes/2026-10-10-132151-symmetric-core-and-permuting-induction-twists.md`,

Sections 1–2. The note records `E=(C⊗C)⋉D(C⊗C)` and the ff-simple
`X`, with

```
End_E(X)=Q,
Ext_E^*(X,X)=Q[t],       |t|=5.
```

Its mathematical modules are left modules. Set `R=E^op` and regard
the same `X` as a right `R`-module. The Cartan matrix is unchanged
because the displayed symmetric matrix equals its transpose:

```
C = [32 16 16  8]
    [16 16  8  8]
    [16  8 16  8]
    [ 8  8  8  8].
```

The original note distinguishes its finite module checks from its
all-degree argument. Both are used here as recorded input, not re-audited.

Put `x=(0,0,0,1)^tr`, the dimension vector of `X`. Direct integer
linear algebra gives

```
C=8M,       det M=1,       det C=4096,
C^(-1)x=(1/8,-1/4,-1/4,1/2)^tr,
x^tr C^(-1)x=1/2.                                  (1)
```

## 2. Computing q from stable Hom

For this symmetric algebra, the compiler pairing is

```
q_R(L,K)=dim Hom_R(L,K) - dimvec(L)^tr C^(-1)dimvec(K).
```

Indeed symmetry identifies the dimensions `Hom_R(L,P_i)` with the
`i`th component of `dimvec L`. Projectives and injectives coincide.
Applying Hom to the projective-cover sequence of `L`, and using
additivity of dimension vectors, gives

```
q_R(ΩL,K)=dim underlineHom_R(ΩL,K)-q_R(L,K).          (2)
```

The analogous calculation in the second argument gives

```
q_R(L,ΩK)=dim underlineHom_R(L,K)-q_R(L,K).           (3)
```

These identities concern actual finite modules, not formal Euler
classes. The Hom exact sequence in (2) has final term `Ext¹(L,K)`,
which is `underlineHom(ΩL,K)` because `R` is selfinjective. In (3)
the corresponding group is `Ext¹(L,ΩK)=underlineHom(L,K)`.

Since `X` is a nonprojective brick, its stable endomorphism space has
dimension one. By (1),

```
q(X,X)=1/2,       q(X,ΩX)=1/2.
```

The self-Ext vanishing in degrees 1–4 and (2) then give

```
q(ΩX, ΩX)   =  1/2,
q(Ω²X, ΩX)  = -1/2,
q(Ω³X, ΩX)  =  1/2,
q(Ω⁴X, ΩX)  = -1/2,
q(Ω⁵X, ΩX)  =  1/2.                               (4)
```

## 3. Actual delayed pairs

Take `D=X` and `K=ΩX`. For `L=Ω⁴X`, stable syzygy cancellation gives

```
underlineHom_R(L,Ω^nD)=Ext_R^(4-n)(X,X)
```

for `1≤n≤4`. Consequently the groups vanish for `n=1,2,3` and
equal `Q` at `n=4`. The first no-loop gate in the coupled compiler is
therefore satisfied, and the required later interaction is present.

For any positive integer `m`, one can instead take `L=(Ω⁴X)^m`.
Choose a projective cover `U→L`, let `I` be its kernel, and use the
actual compiler actions determined by a basis of `Hom_Q(D,I)`.
All modules and algebras are finite-dimensional. The resulting basic
endomorphism algebra has determinant

```
4096 (1-m/2).                                       (5)
```

For `m=3`, this is `-2048`. The pair has no stable map in the first
degree and has a three-dimensional stable interaction at the fourth
syzygy. Thus it gives an actual negative-orientation coupled algebra,
with a richer input than the one-dimensional path-clock coupling.
It cannot have finite global dimension, since (5) is not unimodular.

If one wants the full five-step gap of the seed, take `L=Ω⁵X`.
The stable Hom groups vanish for `n=1,2,3,4` and are one-dimensional
at `n=5`; its Schur factor is `3/2`, by (4). This is an exact delay
clock, but it also fails the Cartan-unimodularity gate.

## 4. Simultaneous coupled objects: actual realization

The one-object construction has the following finite multi-object
version. For each `i`, choose projective source sequences

```
0→K_i→V_i→D_i→0,
0→I_i→U_i→L_i→0,
```

with `D_i≠0` and `I_i≠0`, and use separate square-zero bimodule summands `M_i` carrying all
linear maps `D_i→I_i`. Put `B=R⋉(⊕_i M_i)`. Let `E_i=U_i⊕V_i`
have the compiler action on `M_i` and zero action on every `M_j`
with `j≠i`.

For a map `E_i→E_j` with `i≠j`, commuting with the two independent
action supports forces the upper-left block to factor through `L_i`
and the lower-right block to have image in `K_j`. The remaining
blocks are exactly as in the one-object construction. Therefore

```
dim Hom_B(E_i,E_j)
 = δ_ij + dim Hom_R(L_i,U_j) + dim Hom_R(V_i,K_j)
          + dim Hom_R(V_i,U_j) + dim Hom_R(L_i,K_j).  (6)
```

After quotienting maps through old projectives, the diagonal residue
fields are `Q`, and all remaining Hom spaces are
`underlineHom_R(L_i,K_j)` with square-zero products. Hence each
`E_i` contains exactly one new indecomposable with multiplicity one,
and these new indecomposables are pairwise nonisomorphic. Old
projective summands are removed by integral shears.

Eliminating the old Cartan block in (6) gives the exact Schur matrix

```
S_ij = δ_ij + q_R(L_i,K_j).                          (7)
```

Thus (7) is realized by actual modules with coherent simultaneous
actions. It is not a freely chosen numerical matrix. It provides a
way to couple arbitrarily many delayed objects, but imposes all the
new- and old-simple homological burdens from the one-object compiler.

## 5. Why the single clock's numerical span cannot finish the job

Suppose all selected source modules satisfy the explicit lattice
conditions

```
dimvec L_i = C u_i + a_i x,
dimvec K_j = C v_j + b_j x,
```

with integral vectors `u_i,v_j` and integers `a_i,b_j`. Projective
modules, syzygies and cosyzygies of `X`, their finite sums, and iterated
extensions of such modules satisfy these conditions. No closure under
arbitrary selection of new direct summands outside this numerical span
is being asserted.

By (1),

```
dimvec(L_i)^tr C^(-1)dimvec(K_j)
  = an integer + (a_i b_j)/2.
```

The Hom dimensions are integers, so the Schur matrix in (7) has form

```
S = T - (1/2) a b^tr,       T an integer matrix.
```

The rank-one determinant identity, valid also when `T` is singular,
gives

```
det S = det T - (1/2) b^tr adj(T) a ∈ (1/2)Z.
```

Consequently every simultaneous coupled algebra built from these
numerical classes has

```
det C(new) ∈ 2048 Z.                                (8)
```

This holds regardless of the number, sizes, or extension complexity of
the selected modules. Thus merely making the same clock-generated
family enormous does not produce a unimodular Cartan matrix.

The claim is about simultaneous extensions over this fixed old algebra
and this displayed class condition. It does not prohibit a sequence
whose later algebra or new modules leave that numerical span. Such an
operation would have to be supplied explicitly.

## 6. Tensor products also require a sign and index check

For split finite-dimensional algebras `A` and `R`, the tensor-product
Cartan matrix is `C(A)⊗C(R)`. Since this seed has four simples,

```
det C(A⊗R) = det C(A)^4 · 4096^(rank C(A)).           (9)
```

Thus tensoring a negative unimodular host with this seed loses its
negative sign and introduces a large positive Cartan index. A delayed
Ext factor alone does not compensate for (9).

For pure tensor source modules, the exact q calculation is

```
q_(A⊗R)(L_A⊗L_R,K_A⊗K_R)
 = h_A h_R - c_A c_R,
```

where `h=dim Hom(L,K)` and
`c=hom(L,P) C^(-1) hom(P,K)` in each factor. In particular, a source
pair with both `h_A=0` and `c_A=0` retains `q=0` after tensoring;
it cannot remove the index introduced in (9).

## Construction consequence

The ARC seed gives the desired delayed stable interaction without a
small parameter search. The coupled compiler turns it into actual
negative endomorphism algebras when `m≥3`. The remaining obstruction is
more precise than lack of delay: the selected numerical classes control
only a rank-one half-integral part of the old Cartan pairing.

A successful continuation must add source modules outside the displayed
clock-generated numerical span, or change the old algebra while
transporting a suitable delayed interaction. It must then prove the
new-vertex and old-vertex resolutions terminate. No such index-changing
and homologically compatible step is claimed here.

## Canonical implications

The actual multiobject extension strengthens the reusable host compiler in Claim 94. The ARC source supplies delayed stable interaction, but its displayed numerical span forces Cartan determinant divisible by 2048, regardless of the number or size of selected modules. Leaving that span is necessary for a unimodular target.

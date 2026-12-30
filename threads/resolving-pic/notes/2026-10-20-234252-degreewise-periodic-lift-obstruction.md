# An integral obstruction to the degreewise periodic lift

Date: 2026-10-20T23:42:52+09:00
Agent: /root/tensor_goodness and /root/ar_boundary; integrated by /root
Status: proved/agent. Not independently audited or owner-checked.

The two constructing agents supplied the Grothendieck-group obstruction
below during the fixed-extension attack. The boundary-map analysis is due
to /root/ar_boundary. No goodness-ascent theorem is proved.

## Degreewise complexes and their exact boundaries

Let A be an Artin algebra over a commutative Artin ring R, and let C be
a resolving subcategory of finite left A-modules. Write C_2(C) for the
finite two-periodic complexes with both components in C, with degreewise
short exact sequences. A complex has the form

```text
X_0 --d_0--> X_1 --d_1--> X_0,
d_1 d_0 = d_0 d_1 = 0.
```

This is a resolving subcategory of mod(A⊗_RΛ_R), where Λ_R is the
radical-square-zero algebra of the oriented two-cycle. Let D_i(X)
denote the disk with identity differential from degree i to degree i+1
and zero differential in the other direction, with indices modulo two.
Its relative projectives are the disks on proj A.

If C has relative injective cogenerator T, then C_2(C) has relative
injective cogenerator D_0(T)⊕D_1(T). The disk/evaluation adjunctions
give Ext vanishing into these disks. Given inflations X_i→T_i in C,
the adjoint maps into their two disks combine to an inflation of X.
Its component cokernels are direct sums of a T_i and one of the chosen
cokernels, so lie in C. Every relative injective is then a summand of
such a disk sum. Thus the desired finite projective and injective
generators exist in this construction.

## The integral obstruction

**Proposition.** If C_2(C) is contravariantly finite in
mod(A⊗_RΛ_R), the classes of objects of C generate G_0(A)=K_0(mod A).
In particular, C_2(proj A) can be contravariantly finite only when the
integral Cartan matrix of A has determinant +1 or -1.

**Proof.** For M∈mod A let S_i(M) denote its stalk complex in degree i.
A minimal right C_2(C)-approximation gives

```text
0 → K → E → S_0(M) → 0,
E∈C_2(C), Ext^1_(A⊗Λ_R)(C_2(C),K)=0.
```

The approximation is surjective because C_2(C) contains all ambient
projectives; the Ext vanishing follows from Wakamatsu's lemma.
For any projective A-module P, the ambient projective presentation

```text
0 → S_1(P) → D_0(P) → S_0(P) → 0
```

gives

```text
Ext^1_(A⊗Λ_R)(S_0(P),K) = Hom_A(P,H_1K).
```

Indeed the relevant cokernel is that of
Hom_A(P,K_0)→Hom_A(P,Z_1K). The shifted presentation similarly gives
Ext^1(S_1(P),K)=Hom_A(P,H_0K). Both stalks belong to C_2(C), so
H_0K=H_1K=0. The homology sequence now gives H_0E=M and H_1E=0.
The Euler identity in G_0(A) yields

```text
[M]=[H_0E]−[H_1E]=[E_0]−[E_1].
```

Since E_0,E_1∈C, this proves the first assertion. For C=proj A the
subgroup in question is the image of the integral Cartan map. Its
domain and codomain are free abelian groups of rank s(A), so
surjectivity is equivalent to determinant +1 or -1. ∎

For example, take A=k[x]/(x²) over any field and C=proj A. Every
class from C has even composition length, so [k] cannot be such a
difference. Therefore C_2(proj A) is not contravariantly finite.
The original pair (proj A,mod A) has good core A, and A⊗_RΛ_R is
itself good through the projective pair over the extended algebra.
The obstruction therefore refutes this prescribed lift, not goodness
ascent and not resolving PIC.

## The failure in the projective boundary map

Suppose now C is contravariantly finite, and put V=C^perp.
For an indecomposable projective Q, the radical of D_0(Q) is

```text
rad Q --inclusion--> Q --0--> rad Q.
```

Let a:C_0→rad Q be a minimal right C-approximation and let
j:rad Q→Q be the inclusion. The candidate

```text
Y=(C_0 --ja--> Q --0--> C_0)
  --(a,id_Q)--> rad(D_0Q)
```

is a degreewise epimorphism. Given f:X→rad(D_0Q), the approximation
property gives g_0:X_0→C_0 with ag_0=f_0. Set g_1=f_1. One chain-map
equation holds, but the other requires g_0d_1^X=0. The construction
only gives ag_0d_1^X=0. The error factors through ker a∈V; it need
not be removable by changing g_0 through a map X_0→ker a.

The add T approximation tail for this kernel permits successive
corrections, but no argument makes the resulting resolution finite
or two-periodic. Componentwise approximations therefore do not
establish the required approximation of the radical diagram.

## Canonical implications

This strengthens the finite-completeness obstruction in the
[fixed-extension reduction](2026-10-20-232729-fixed-frobenius-extension-counting.md):
besides the dg and acyclic lifts, the full degreewise lift also fails
in general, despite having the correct finite exact boundaries.

In examples where the classes from C span a proper subgroup of G_0(A),
a successful modified construction cannot simultaneously keep all
stalk projectives on the left, keep all left objects degreewise in C,
and provide special approximations of every stalk module. Those
three requirements alone force the contradiction above.

The existence of some complete hereditary pair with contractible
add T core remains open. Failure of a prescribed pair does not
exclude a different pair with the same core.

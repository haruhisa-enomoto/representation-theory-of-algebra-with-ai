# CE recognition and cover enumeration from AR data

Date: 2026-09-16T15:22:03+09:00
Agent: /root
Status: proved/agent, by synthesis of the existing reconstruction and CE
theorems with the elementary approximation arguments below.

## Scope and existing theory

Let A be a representation-finite finite-dimensional algebra over a field.
Retain both valuations, the translation and projective marks in its AR
quiver. Subcategories are full, additive and summand-closed. CE means
closed under ambient cokernels of maps between their objects and under
extensions. No standardness hypothesis is imposed.

The parallel thread ce-ke-t-structures
owns the general CE structure theory. In particular its claims 33–34
give finite full Ext-progenerators for ff CE categories; claim 41 gives
finite homological recognition; claims 45 and 62 give all lower covers
and complete downward enumeration. Its claims 10 and 133 give
coreflectivity and the stronger covariance-to-ff theorem for cokernel
closure. Those theorems are prerequisites, not new results here.

In representation-finite type every additive support is functorially
finite. The [ENO-018 reconstruction](../../enomoto-questions/notes/2026-09-14-075808-eno018-minimal-approximation-reconstruction.md)
computes the source and kernel of every minimal right approximation,
and dually the target and cokernel of every minimal left approximation,
from valued AR data. The extension-closure theorem is claim 1 of this
thread. Together they give the following complete AR-only procedures.

## Cokernel closure is an approximation-kernel test

For a support S set C=add S. For each indecomposable X choose a
minimal right C-approximation

```text
f_X:C_X→X,         K_X=ker f_X.
```

Then

```text
C is cokernel-closed
  iff Hom_A(C,K_X)=0 for every indecomposable X.             (1)
```

The vanishing means Hom_A(Y,K_X)=0 for every Y in S. By additivity,
testing indecomposable X suffices. The condition says exactly that
the already surjective maps Hom_A(Y,C_X)→Hom_A(Y,X) are injective,
so every factorization through f_X is unique.

For necessity, suppose C is cokernel-closed and fg=0 for a map
g:Y→C_X with Y∈C. The cokernel t:C_X→Q belongs to C and f
factors as h t. Factor h=fv by the approximation property. Then
f=fvt, so vt is an automorphism by right minimality. Since t is
epic it follows that t is an isomorphism and g=0. This is the
direct coreflectivity argument already recorded in CE claim 133.

Conversely, suppose all these factorizations are unique. Given
g:Y→Z in C, let p:Z→Q be its ambient cokernel. Approximate Q
by f:C_Q→Q and write p=fu. Since fug=0, uniqueness for maps
from Y gives ug=0. Thus u=sp for some s:Q→C_Q, whence
fsp=p and fs=1_Q. Therefore Q is a direct summand of C_Q and
belongs to C. This proves (1).

All data in (1) are AR-computable: reconstruct K_X and use the
normalized Hom matrix to test the finitely many vanishings. No
cokernel of an arbitrary map is reconstructed. In fact this part
of the argument works for representation-finite Artin algebras.

## Recognition and exhaustive enumeration

A support S is CE exactly when it passes (1) and the existing
extension-closure criterion. Thus scanning all subsets of the finite
vertex set gives a terminating AR-only enumeration of CE supports,
their inclusion lattice, and their Hasse quiver. Intersecting all
listed supports containing a prescribed set computes its CE closure.

This already answers determination and enumeration in principle.
It uses only the established extension-closure theorem, not any
algorithm for prescribed extension middle terms. A more structural
enumeration is also available from the existing CE cover theorem.

## Relative quotients from minimal right approximations

Let E be a torsion class and V∈E. Write Fac_E V for objects X
admitting an exact sequence 0→L→V'→X→0 with V'∈add V and L∈E.
For the minimal right add V-approximation f:V_X→X, with K=ker f,

```text
X∈Fac_E V  iff f is epic and K∈E.                         (2)
```

Only necessity needs proof. Suppose g:V'→X is such a deflation.
It factors through f, so f is epic. The pullback P=V_X×_X V'
has a split projection to V', with kernel K, since g factors
through f. Also 0→L→P→V_X→0 is exact. Thus P∈E by extension
closure and K∈E by summand closure.

Epicity in (2) is itself a graph test. For every indecomposable
projective P, compute the normalized lengths of Hom(P,−). Then

```text
f epic iff h_P(V_X)−h_P(K)=h_P(X) for every such P.          (3)
```

Indeed the difference h_P(X)−h_P(V_X)+h_P(K) is
h_P(coker f); projectives detect the zero module. The approximation
source, kernel and all these lengths are AR-computable.

## Downward Hasse enumeration without endomorphism-ring multiplication

Start at C=mod A. At each nonzero CE support C:

1. Recover its basic full Ext-progenerator M: take exactly those
   indecomposables Y∈C with Ext¹_A(Y,Z)=0 for every Z∈C.
   Enough Ext-projectives follows from the existing ff CE theorem;
   Ext vanishing is computed by the existing AR stable-Hom machinery.
2. Compute E=tors_A C from Hom data as
   E={}⊥₀(C^⊥₀), where both perpendiculars use Hom vanishing.
   In a finite-length module category this is the ordinary torsion
   closure, since every torsion class has its torsion-free partner.
3. For each indecomposable summand M_i of M, put V_i=M/M_i.
   Compute D_i=Fac_E V_i vertex by vertex using (2)–(3).
4. Keep exactly those indices with M_i∉D_i. By CE claim 45,
   these D_i are precisely all global CE lower covers of C.
   Repeat, identifying already visited supports.

CE claim 45 also says that a discarded index gives D_i=C. The
same theorem supplies the full generator of a retained D_i as

```text
basic(V_i ⊕ coker a_i),
```

where a_i:M_i→V_i⁰ is a minimal left-add V_i approximation.
Its cokernel is AR-computable by the dual reconstruction theorem,
so one can carry generators along the traversal instead of repeating
the Ext test. CE claim 62 proves exhaustion; here finiteness is also
immediate from the finite set of indecomposable supports.

This translates the existing module-theoretic cover theorem into an
AR-only algorithm. In particular its Tor₂ test over End(M) need not
be implemented: the equivalent condition M_i∉Fac_E V_i uses
approximation sources and kernels instead. No original-A silting
realization, mesh equivalence or multiplication in End(M) is needed.

## Evidence and limits

The elementary proofs (1)–(3) are supplied above. The other inputs
retain their existing proved/agent status and exact scopes:

- extension-closed-subcategories:1 for extension recognition;
- op-invariance:32–33 and ENO-018 for Hom, stable Hom and
  approximation reconstruction;
- ce-ke-t-structures:33–34,45,62 for full generators, covers and
  downward exhaustion. The load-bearing cover proof is
  the general CE mutation note.

No implementation or new computation was performed. This is an
in-principle finite algorithm, without an efficiency claim or a
new classification of silting realizations. No literature novelty
claim or owner check is asserted.

## Canonical implications

Record affirmative AR-only CE determination and enumeration in this
thread, citing the general CE theory in its owning thread. The owner
has moved this investigation from prescribed extension middles to CE
subcategory reconstruction; the former remains mathematically open
and is not the current attack. Leave the parallel CE realization
program and its directions unchanged.

# A global exact Kronecker realization for every brick mouth

Date: 2026-11-06T20:00:24+09:00
Agent: Codex

Status: proved/agent. Constructing-agent proof, not independently audited or
owner-checked. No historical novelty is claimed. The functor is faithful
and exact on the whole Kronecker category; control is not proved.

Let A be a finite-dimensional algebra over an algebraically closed field k.
Let T be a homogeneous stable tube, with mouth M=M₁ and quasi-length-n
modules M_n. Assume End_A(M)=k. Write K(2) for the Kronecker algebra with
arrows 1→2, and R_(0,n) for (kⁿ,kⁿ;1,J_n(0)).

## 1. The realization theorem

There exists a k-linear faithful exact functor

```text
F: mod K(2) → mod A,       F(R_(0,n)) ≅ M_n for all n≥1.   (1)
```

More specifically, one can choose a nonzero proper submodule U⊂M and
V=M/U, and two linearly independent classes e₀,e₁∈Ext¹_A(V,U), such that
F(X,Y;α,β) is an extension of V⊗_k X by U⊗_k Y with class
e₀⊗α+e₁⊗β. The class e₀ gives M, and the first self-extension at
parameter zero is the almost split self-extension of M. There is no
tameness assumption.

We also prove a useful test: any k-linear exact functor from the nilpotent
Kronecker tube which sends its mouth to M and its first self-extension to
the almost split sequence at M sends every quasi-length-n module to M_n.
Here the brick hypothesis is essential to the proof. The result is not
asserted for arbitrary non-brick mouths.

## 2. Choose a submodule with no maps to the quotient

The mouth M is not simple, by the simple-module exclusion proved in
[the uniform-annihilator note, section 2](2026-11-06-193941-problem-12-uniform-annihilator.md#2-hom-recurrences-and-the-absence-of-simple-modules-in-t).
Choose a simple submodule S⊂M. Let U be the largest submodule of M all
of whose composition factors are S. Such a submodule exists: sums of
submodules with this property have the same property, and M has finite
length. Set V=M/U.

Then U≠0 and U≠M. Indeed, if all composition factors of the nonsimple M
were S, an epimorphism M→S followed by a monomorphism S→M would give a
nonzero noninvertible endomorphism of the brick M, a contradiction.

There is no simple submodule S in V. Its preimage in M would be an
extension of S by U, contradicting maximality of U. Every nonzero image
of U in V would have a simple submodule S, so

```text
Hom_A(U,V)=0.                                           (2)
```

Also Hom_A(V,U)=0: for a map f:V→U, the composite M→V→U→M is an
endomorphism of M with proper image. It is zero, and the surjectivity
and injectivity of the outer maps force f=0. This second vanishing is
useful context but is not needed for the lifting argument below.

Write the resulting sequence as

```text
e₀: 0 → U --i--> M --q--> V → 0.
```

## 3. Lift the almost split class to Ext¹(V,U)

Let ξ∈Ext¹_A(M,M) be the nonzero class of

```text
0 → M → M₂ → M → 0.
```

The almost split factorization properties give q_*ξ=0 and i^*ξ=0:
q is not a split monomorphism, and i is not a split epimorphism.
The long exact sequence obtained from Hom_A(M,−) therefore gives
η∈Ext¹_A(M,U) with i_*η=ξ.

Put ζ=i^*η∈Ext¹_A(U,U). Naturality gives i_*ζ=i^*ξ=0. By (2),
the exact sequence

```text
Hom_A(U,V) → Ext¹_A(U,U) --i_*--> Ext¹_A(U,M)
```

has zero first term, so i_* is injective. Thus ζ=0. The long exact
sequence obtained by applying Hom_A(−,U) to e₀ now gives a class
e₁∈Ext¹_A(V,U) such that q^*e₁=η. Consequently

```text
i_* q^* e₁ = ξ.                                        (3)
```

The classes e₀,e₁ are linearly independent. Pulling e₀ back along its
own epimorphism q gives a split sequence, so q^*e₀=0. Equation (3)
would be impossible if e₁ were a scalar multiple of e₀.

This lifting argument works for any nonzero proper U⊂M satisfying
Hom_A(U,M/U)=0. Alternatively, Ext¹_A(U,U)=0 is sufficient, since
it directly makes ζ vanish. The choice in section 2 supplies the
Hom-vanishing hypothesis for every brick mouth.

## 4. Construct an exact functor on every Kronecker module

Here use left-module matrices; applying the construction to A^op gives
the right-module convention. Choose vector-space splittings of extensions
representing e₀ and e₁. Their off-diagonal maps c_j(a):V→U satisfy

```text
c_j(ab)=ρ_U(a)c_j(b)+c_j(a)ρ_V(b),      c_j(1)=0.
```

For a Kronecker representation Z=(X,Y;α,β), put

```text
F(Z)=(U⊗Y)⊕(V⊗X),
ρ_F(Z)(a) = [ ρ_U(a)⊗1_Y   c₀(a)⊗α+c₁(a)⊗β ]
            [      0              ρ_V(a)⊗1_X  ].       (4)
```

The cocycle identities prove that (4) is an A-action. For a morphism
(f_X,f_Y), use the diagonal map (1_U⊗f_Y)⊕(1_V⊗f_X). The Kronecker
commutation equations make it A-linear. This defines a k-linear functor.
It is exact because both vertex-evaluation functors are exact, and it is
faithful because U,V are nonzero. These assertions hold on all of mod K(2),
including both simple modules and every regular parameter.

At R_(0,1), formula (4) gives e₀ and hence M. At R_(0,2), its constant
part gives two copies of M and its off-diagonal deformation is c₁
factored through M→V and U→M. Therefore the induced self-extension
has class i_*q^*e₁=ξ. It is the almost split self-extension at M.

## 5. The first extension forces the entire tube for a brick mouth

The almost split Hom recurrence gives

```text
dim_k Hom_A(M_n,M)=1     for every n≥1,
```

because End_A(M)=k. Auslander–Reiten duality and τM=M give

```text
dim_k Ext¹_A(M,M_n) ≤ dim_k Hom_A(M_n,M)=1.
```

The tube contains a nonsplit sequence 0→M_n→M_(n+1)→M→0, so this
Ext space is exactly one-dimensional. All its nonzero classes therefore
have middle module M_(n+1), up to isomorphism.

Now let H be any k-linear exact functor as in the test in section 1,
and put N_n=H(R_(0,n)). Suppose inductively that N_(n−1)≅M_(n−1).
Apply H to

```text
0 → R_(0,n−1) → R_(0,n) → R_(0,1) → 0.              (5)
```

In the nilpotent one-variable model, pushing (5) out along the quotient
R_(0,n−1)→R_(0,1) gives the length-two self-extension of R_(0,1).
An additive exact functor preserves this pushout: it is the cokernel of
the usual injective map to the direct sum. The pushout of H(5) is
therefore the nonsplit sequence at M. Hence H(5) is itself nonsplit.
The one-dimensional Ext computation identifies its middle term with M_n.
Induction proves (1), and also the test for H. In particular it applies
to the functor (4).

## 6. Why faithful exactness is not control

Even functors on the whole Kronecker category may identify distinct regular
parameters. Here is an explicit example over k=C, with target the affine
D₄ quiver having four outer vertices, all pointing to a central sink.
For Z=(X,Y;α,β), put X at every outer vertex and Y⊕Y at the center,
with the four arrow maps

```text
[α;0],       [0;α],       [α;β],       [α+β;α].
```

On morphisms use f_X at each outer vertex and f_Y⊕f_Y at the center.
This functor is faithful and exact on the whole Kronecker category.
On R_(t,1) the four columns are

```text
(1,0),       (0,1),       (1,t),       (1+t,1).
```

For t≠−1, a diagonal change of central basis and separate nonzero outer
rescalings normalize these to

```text
(1,0),       (0,1),       (1,t(t+1)),       (1,1).
```

In particular t=1 and t=−2 give isomorphic images. Those images are
bricks: preserving the first two lines makes a central endomorphism
diagonal, and preserving the third and fourth distinct lines makes it
scalar; the outer scalars are then the same. The source modules at
1 and −2 are nonisomorphic indecomposables. Ringel's control lemma thus
excludes any control class for this functor restricted to L.

This example is used only to distinguish faithful exactness from control.
No assertion that arbitrary choices of e₁ in section 3 give controlled
functors is made. A controlled choice of the extension pencil remains an
additional task in the realization theorem.

## Canonical implications

Every homogeneous tube with a brick mouth has a faithful exact realization
from the whole Kronecker category, with a two-step constant-factor filtration.
Thus the filtered-realization obstruction cannot reject any such tube;
it can only reject tubes with non-brick mouths. Control remains open even
in the brick-mouth case, and Problem 12 is not resolved. No computations
or new data outputs are used.

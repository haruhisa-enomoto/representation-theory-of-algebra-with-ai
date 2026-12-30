# Quotient syzygy growth and polynomial self-extensions

Date: 2026-09-26T00:55:36+09:00
Agent: codex
Status: proved/agent; no resolution of the Auslander--Gorenstein conjecture
Scope: finite-dimensional algebras over arbitrary fields; finite LEFT modules

## 1. The two conclusions

Let A satisfy the full Auslander condition. Let T=D(eA) be the sum of
the finite-pd injective types, and put B=A/AeA. The existing exact-grade
theorem identifies B-mod with the modules X satisfying

```text
Ext_A^i(X,A)=0 for every i>=0.                           (1)
```

If B is nonzero, its actual minimal projective resolution has

```text
dim_k Omega_A^n B -> infinity,
dim_k P_n(B) -> infinity,
dim_k Ext_A^n(B,A/rad A) -> infinity.                    (2)
```

The conclusion is divergence, not merely unboundedness. This is a
statement about syzygies of the infinite-grade quotient. It is separate
from the earlier growth result for the finite-pd regular cosyzygies.

There is an additional calculation in the symmetric-generator case.
Let Gamma be symmetric, N=Gamma direct_sum M, A=End_Gamma(N) with
ordinary composition, and e the projection onto Gamma. Assume

```text
Ext_Gamma^i(N,N)=0 for every i>0,
B=A/AeA is symmetric.                                  (3)
```

Choose a B-bimodule isomorphism DB~=B. Then the graded Yoneda algebra
of the LEFT A-module B is

```text
Ext_A^*(B,B) ~= B^op[t],       |t|=2,                    (4)
```

where t is central. In particular this applies to a split stable-brick
quotient B=k. It also applies to any nonzero symmetric quotient B,
without a semisimplicity or separability assumption.

If B is nonzero, (2) and (4) imply that

```text
Ext_A^*(B,A/rad A)
```

is not finitely generated over k[t], or equivalently over B^op[t],
with the action by Yoneda precomposition. Thus polynomial self-Ext
does not supply the missing finite-generation condition in this
hypothetical case. No nonzero B satisfying these hypotheses has been
constructed, and no counterexample is asserted.

## 2. A rigid module orthogonal to the regular module cannot have a repeated syzygy

The growth argument uses this more general observation. Suppose a
nonzero finite A-module X satisfies

```text
Ext_A^i(X,A)=0 for every i>=0,
Ext_A^1(X,X)=0.                                        (5)
```

Every syzygy belongs to the positive regular perpendicular

```text
C={Y : Ext_A^i(Y,A)=0 for every i>0}.
```

On the stable category of C, syzygy is fully faithful. Here stable
morphisms mean morphisms modulo factorizations through finite
projectives. For completeness, choose projective-cover sequences
for Y,Z in C. A map Omega Y->Omega Z, followed by the inclusion into
P_Z, extends across P_Y because Ext_A^1(Y,P_Z)=0. The extension
induces a map Y->Z, proving fullness. If an induced syzygy map
factors through a projective Q, its map Omega Y->Q likewise extends
across P_Y. Subtract this factorization from a lift. The remaining
map P_Y->P_Z vanishes on Omega Y and descends to Y->P_Z. Hence the
original map Y->Z factors through a projective, proving faithfulness.

For Y in C and any finite Z, the projective-cover sequence also gives

```text
Ext_A^1(Y,Z) ~= stable Hom_A(Omega Y,Z).                 (6)
```

Indeed every map Omega Y to a projective extends across P_Y, so the
denominator in the ordinary connecting homomorphism is exactly the
ideal of projective factorizations. Applying (6) and full faithfulness
repeatedly yields

```text
Ext_A^1(Omega^n X,Omega^n X)
   ~= Ext_A^1(X,X)=0.                                  (7)
```

There can be no repetition, even up to stable isomorphism, among
the Omega^n X. Otherwise full faithfulness cancels the common initial
power and gives a stable isomorphism X~=Omega^r X for some r>0.
Choose representatives u:X->Omega^r X and v:Omega^r X->X with
vu-id_X factoring through a projective. Since Hom_A(X,A)=0,
every map from X to a projective is zero, so vu=id_X as an ordinary
map. This embeds X as a summand of Omega^r X and hence into the
projective P_(r-1). It contradicts Hom_A(X,A)=0 and X!=0.
The same argument excludes a zero syzygy.

## 3. From rigidity to divergence

Over an algebraically closed field, a fixed finite-dimensional algebra
has only finitely many isomorphism classes of rigid modules in each
fixed vector-space dimension. One standard proof uses Rep_m(A).
First-order changes of the action modulo first-order changes of basis
give Ext_A^1(Y,Y). The stabilizer is the unit group of End_A(Y),
an open subset of that finite-dimensional vector space, and is smooth.
If Ext_A^1(Y,Y)=0, the orbit therefore has the full tangent and local
dimension. It is open in an irreducible component. The representation
variety has finitely many components, and two different open orbits
cannot lie in the same component.

Together with (7) and absence of repetition, this shows that for each
D only finitely many Omega^n X have dimension at most D. Hence their
dimensions tend to infinity.

For an arbitrary field k, extend to an algebraic closure K. The
extended projective resolution is still a resolution by finite
projectives. Finite-module Ext commutes with this flat scalar extension,
so (5), (7), and the no-repetition argument hold over K. The argument
works for the syzygies in this extended resolution; it does not need a
separate assertion about preservation of minimality. Their K-dimensions
are exactly the original k-dimensions. This proves the same divergence
over k.

Now take the minimal resolution over k. Its short exact sequences give

```text
dim_k P_n(X)=dim_k Omega^n X+dim_k Omega^(n+1) X.
```

Thus the projective terms also tend to infinity. Write P_n as a sum
of the finitely many indecomposable projective types P_i. If c is the
largest dim_k P_i, then

```text
dim_k P_n <= c * sum_i [multiplicity of P_i in P_n]
          <= c * dim_k Hom_A(P_n,A/rad A).
```

The last inequality uses the nonzero map from every P_i to A/rad A.
Minimality kills the differentials after applying Hom_A(-,A/rad A),
so the last Hom space is Ext_A^n(X,A/rad A). This proves all three
divergences in (2) for any X satisfying (5).

## 4. Applying the observation to the infinite-grade quotient

For the B in section 1, regular orthogonality is (1). Also

```text
Ext_A^1(B,B)=0.                                        (8)
```

In fact an extension of two B-modules is again a B-module: the exact
functor e(-) kills both ends and therefore kills the middle term.
The ideal AeA then kills that middle term. An extension with quotient
the left regular B-module splits in B-mod. This proves (8), without
any homological-epimorphism assumption. Inserting X=B into (5) proves
(2).

The only Auslander-condition input here is the already established
regular orthogonality of the quotient. More generally, the conclusion
holds for any nonzero idempotent quotient B=A/AeA with (1).
It is not a statement that arbitrary regular-orthogonal modules are
rigid; rigidity here comes from the actual quotient module.

## 5. The actual degree-two operator in the symmetric-generator case

Under (3), every LEFT A-module annihilated by e satisfies (1).
This can be seen directly. Apply Hom_Gamma(-,N) to a projective
resolution of N. Positive self-orthogonality makes the resulting
sequence an exact coresolution of the left regular A-module, with
terms in add(Ae). Symmetry gives

```text
Ae ~= D(eA),
Hom_A(X,Ae) ~= D(eX)=0       when eX=0.
```

Consequently those projective-injective coresolution terms compute
zero regular Ext for every B-module X, including degree zero.

Claim 3 supplies the exact A-bimodule sequence

```text
0 -> DB -> DA -> A -> B -> 0.                           (9)
```

Put I=AeA and split (9) at its image I. Since I is a submodule of A,
Hom_A(X,I)=0 for every B-module X. The first short exact sequence,
0->DB->DA->I->0, and injectivity of DA then give

```text
Ext_A^1(X,DB)=0,
Ext_A^j(X,I) ~= Ext_A^(j+1)(X,DB)       for j>=1.       (10)
```

The second, 0->I->A->B->0, and (1) give

```text
Ext_A^q(X,B) ~= Ext_A^(q+1)(X,I)        for q>=0.       (11)
```

Here q=0 also uses Hom_A(X,A)=0. Combining the two connecting
homomorphisms yields, in every degree q>=0,

```text
Ext_A^q(X,B) ~= Ext_A^(q+2)(X,DB).                     (12)
```

These are actual Yoneda-composition maps with the class of (9),
not dimension equalities or identifications up to unspecified action.
Choose the B-bimodule identification DB~=B in (3), and denote that
two-extension class by eta in Ext_A^2(B,B). Equations (10)--(12)
make composition with eta an isomorphism in every nonnegative degree.
For X=B this gives

```text
Ext_A^(2j+1)(B,B)=0,
Ext_A^(2j)(B,B)=End_A(B) eta^j=B^op eta^j,   j>=0.      (13)
```

The element eta commutes with End_A(B). Explicitly, lift b in B to
a in A and act on (9) by right multiplication by a. This is a map
of exact LEFT-module sequences. Its maps at the two ends are right
multiplication by b, because DB~=B is a bimodule identification.
The resulting equality of pushout and pullback two-extension classes
is precisely commutation with the corresponding endomorphism of B.
All graded elements in (13) are obtained this way from eta and degree
zero, and eta has even degree. No power of eta vanishes by (12).
This proves the graded algebra isomorphism (4).

This proof needs neither formality of a derived quotient nor a
minimal A-infinity model. In particular, symmetry of B is sufficient;
separability is not required.

## 6. The finite-generation boundary

Let J=rad A and let

```text
E=Ext_A^*(B,A/J).
```

Yoneda precomposition makes E a graded right module over the algebra
in (4). If E were finitely generated over k[t], choose homogeneous
generators of degrees d_1,...,d_r. In each fixed degree each generator
contributes at most one scalar multiple of one power of t. Thus

```text
dim_k E^n <= r for all n.
```

This contradicts (2) when B!=0. Since B^op[t] is finite free over
its central k[t], finite generation over either ring is equivalent
here. Thus the extra finite-generation assertion would force B=0
and make N projective; it has not been proved from (3).

In particular (4) does not imply eventual periodicity of the minimal
projective resolution. Section 2 proves that its syzygies cannot even
repeat in the hypothetical nonzero case. The bounded self-Ext groups
in (13) do not control Ext with the other simple modules. When B is
semisimple, the growing part of the Betti numbers must come from the
primitive labels retained by e, since the complementary simple
targets are summands of B and their Ext is bounded by (13).

This is a sharper necessary description of a hypothetical obstruction,
not its elimination. The full campaign goal remains open.

## Provenance and audit

The exact-grade input and idempotent quotient are the existing
[HI125 kernel theorem](../../homological-implications/notes/2026-09-10-152237-exact-grade-and-the-missing-simple-derived-kernel.md).
The bimodule extension is the campaign's
[symmetric evaluation calculation](2026-09-25-234347-the-second-tor-of-a-gendo-symmetric-quotient.md).
The stable syzygy lifting argument is also recorded in
[HI99](../../homological-implications/notes/2026-09-09-211643-the-injective-cogenerator-and-its-stable-quotient.md).
The rigid-orbit argument was previously used for different canonical
modules in
[tachikawa-i-proof:2](../../tachikawa-i-proof/notes/2026-09-13-194053-the-canonical-rigid-cosyzygy-sequence.md),
section 3. No novelty is claimed for those ingredients.

The argument here applies them to the actual infinite-grade quotient
and identifies the multiplicative degree-two operator from (9).
The lead checked the degree-zero connecting map, both short exact
sequences, the left-module/opposite-ring convention, the bimodule
commutation argument, scalar extension, and the distinction between
self-Ext and Betti numbers. There is no independent-agent or owner
check. The proof is symbolic; no algebra-engine run or data output
was used. The separately parked Tachikawa thread is not resumed.

## Canonical implications

Claim 3 gains the polynomial Yoneda-algebra conclusion under the
additional self-orthogonality and symmetric-quotient hypotheses.
Claim 5 records the general rigid regular-orthogonal growth theorem
and its Auslander quotient consequence. The ledger records the
non-finite-generation boundary and keeps the full conjecture open.

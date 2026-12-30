# First relative kernels of the column generator

Date: 2026-10-07T12:43:04+09:00
Agent: /root
Status: proved/agent

For the candidate Gamma in the
[column-generator calculation](2026-10-07-123411-column-augmented-generator-and-frobenius-restriction.md),
both regular injective dimensions belong to {6,7,8,...,infinity}.
This follows from explicit descriptions of the first relative kernels
and cokernels. Neither of the two dimensions has been proved finite.

## Four stable cones

Keep the source triangular algebra Lambda, its stable GP category C,
U=D_0(X), and Z. The scalar stable endomorphism rings of U and Z are
k. The preceding note proves

```text
Hom_C(U,Z)=Hom_C(Z,U)=k,
Hom_C(U,Z[-4])=k^2,       Hom_C(Z,U[-3])=k^2,
Hom_C(U,Z[-5])=0,         Hom_C(Z,U[-4])=0.
```

Choose bases a_1,a_2 of Hom_C(U,Z[-4]) and b_1,b_2 of
Hom_C(Z,U[-3]). They define rows and shifted columns

```text
a: U^2 -> Z[-4],          b: Z^2 -> U[-3],
a^t: U[4] -> Z^2,         b^t: Z[3] -> U^2.
```

The entries of a^t are a_i[4], and those of b^t are b_i[3]; the
notation does not denote vector-space duality. Define

```text
K_M = cone(a)[-1],        K_P = cone(b)[-1],
L_P = cone(a^t),          L_M = cone(b^t).                    (1)
```

These cones can be represented by finite GP Lambda-modules, since C
is the stable category of a Frobenius category.

They satisfy

```text
Hom_C(U,K_M)=0,           Hom_C(Z,K_P)=0,
Hom_C(L_P,Z)=0,           Hom_C(L_M,U)=0.                     (2)
```

For the first equality, apply Hom_C(U,-) to
K_M->U^2->Z[-4]->K_M[1]. The term preceding Hom_C(U,K_M) is a
quotient of Hom_C(U,Z[-5])=0. The following map is

```text
Hom_C(U,U^2)=k^2 -> Hom_C(U,Z[-4])=k^2,
```

an isomorphism by the basis choice. This proves the equality. The
second follows in the same way from Hom_C(Z,U[-4])=0 and the basis
map Hom_C(Z,Z^2)->Hom_C(Z,U[-3]).

For the third, apply Hom_C(-,Z) to U[4]->Z^2->L_P->U[5]. The
preceding term Hom_C(U[5],Z) is zero and the following map
Hom_C(Z^2,Z)->Hom_C(U[4],Z) is a basis isomorphism. The fourth
uses Hom_C(Z[4],U)=0 and Hom_C(U^2,U)->Hom_C(Z[3],U).

Each test functor in (2) is nonzero on both U and Z. Thus none of
these cones has U or Z as a stable direct summand. Each cone is
nonzero: a zero cone would identify a shift of U or Z with two
copies of the other, whereas their stable endomorphism dimensions
would then be both one and four.

## Induction gives proper relative approximations

Put S=Lambda semidirect DLambda and I=S tensor_Lambda -. On GP
modules I is exact, sends projectives to projectives, and induces
an exact functor on stable categories. These facts follow from the
complete-resolution tensor exactness used in the source's transfer
argument. We have P=I(U), M=I(Z), and G=S direct_sum P direct_sum M.

Induction is faithful on the stable Hom spaces between its source
objects. If I(f) factors through an S-projective, apply the quotient
tensor functor Lambda tensor_S - to that factorization. It sends
S-projectives to Lambda-projectives and satisfies
Lambda tensor_S I(V)=V. Hence f factors through a Lambda-projective.

The preceding note and stable Serre duality over S give

```text
Hom_(stable S)(M,P[-3])=k^2,
Hom_(stable S)(P,M[-4])=k^2,
```

with all other stable maps from P direct_sum M to the respective
targets zero. The source Hom spaces have the same dimensions, so
induction of b and a spans all these maps. Adding an ordinary
projective cover of the target makes each row an epimorphic right
add(G)-approximation. Indeed maps factoring through projectives lift
through that cover, and all remaining stable maps are spanned by
the chosen row. No minimality assumption is needed.

Their kernels, up to projective summands, are I(K_P) and I(K_M).
Dually, the induced columns a^t and b^t, supplemented by injective
envelopes, give left add(G)-approximations with cokernels stably
I(L_P) and I(L_M).

None of these four induced modules belongs to add(G), even after
adding projective summands. Otherwise applying Lambda tensor_S - to
a stable direct-summand identity would place the corresponding
nonzero cone in add(U direct_sum Z) in C, contradicting (2).
This use of the quotient tensor functor only preserves a split
identity and projectives; its exactness on arbitrary S-modules is
not being assumed.

## Consequences for the two regular dimensions

From the first proper approximations we obtain

```text
G-resdim(P[-3]) >= 2,       G-resdim(M[-4]) >= 2,
G-coresdim(M[3]) >= 2,      G-coresdim(P[4]) >= 2.             (3)
```

Infinity is allowed. For example, a proper resolution of M[-4]
of length at most one would make the kernel of every right
add(G)-approximation belong to add(G), by relative Schanuel (or by
applying Hom_S(G,-)). But the approximation above has kernel
stably I(K_M), which does not belong to add(G). The other cases
are identical or dual. This argument does not require the chosen
approximations to be minimal.

All stable maps from P direct_sum M to M[-3] vanish. Its first
relative syzygy can therefore be taken to be the ordinary syzygy
M[-4]. Similarly, all stable maps from P[3] into P direct_sum M
vanish, and its first relative cosyzygy is P[4]. Consequently

```text
G-resdim(M[-3]) >= 3,       G-coresdim(P[3]) >= 3.             (4)
```

Taking maxima over the two summands, both quantities in the
generator-cogenerator dimension formula

```text
{ 3+G-resdim((P direct_sum M)[-3]),
  3+G-coresdim((P direct_sum M)[3]) }
```

are at least six. This proves the asserted lower bound for each
regular injective dimension of Gamma.

## Canonical implications

Keep the candidate open and strengthen claim 12 by the two lower
bounds. The next undecided objects are the four cones (1), with
I(K_M) and I(L_P) occurring after the second relative step on their
respective sides. Their add(G)-approximations require the remaining
composition maps; nontermination of these first steps is not an
infinity certificate. No data files or algebra-engine calculations
were produced.

# The rectified OpenAI simulator has two infinite regular dimensions

Date: 2026-10-07T10:02:06+09:00
Agent: /root
Status: proved/agent

The ordinary algebra constructed by the displayed rectification and line
simulation in the OpenAI finitistic-dimension paper has both regular
injective dimensions infinite. This includes tight support intervals and
all choices of the lifted diagram in that construction. The argument does
not concern every other ordinary realization of the same derived functor.

The source is frozen at `openai/math` commit
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`, preprint
`An-algebra-of-infinite-little-finitistic-dimension-September-23-2026`.
Its Sections 2--6 supply the ingredients below. All tensor products over
an algebra are derived; D denotes field duality.

## The parts of the source needed here

The directed algebra B has vertices 0,1,2, arrows from 0 to 1 and from
1 to 2, and quadratic relations. There is at least one arrow in each
direction indicated. Products follow composition from right to left.
Thus e_j B e_i=0 for j<i, e_i B e_i=k, and gldim B<=2.

Section 4 constructs a bounded bimodule complex from bounded complexes
D_i of projective right B-modules:

```text
L'_0 = direct_sum_i B e_i tensor_k D_i,
L'_1 = direct_sum_(arrows u:i->j) B e_j tensor_k D_i,
L'_2 = direct_sum_(relations rho) B e_2 tensor_k D_0,
P = L'_0 direct_sum L'_1[1] direct_sum L'_2[2].
```

Its differential includes the arrow maps and relation homotopies. The
source proves e_i P is homotopy equivalent to D_i as a right-module
complex. In particular, this is a statement about the actual displayed
complex, before any alternative bimodule replacement or cancellation.

Let [a,b], with a<=0<=b, contain the support of P. Section 5 constructs
the ordinary line simulator R from P. Use the notation of the
[line-simulator calculation](2026-10-07-095017-line-simulator-evaluation-cone.md):
l=b-a, Q=P[b], and F=X tensor_S -. On the B component, F^2 is Q tensor_B -.

For every m>=1, the source supplies a nonzero B-module M_m=M(Y_m), with
e_i M_m=Y_m at every vertex, such that

```text
Q^m tensor_B M_m = 0,
Q^r tensor_B M_m != 0 for 0<=r<m.
```

Shifting and the finite direct sums in the realization formula do not
alter these assertions. Consequently Q is not tensor nilpotent. Also
M_1 is nonzero at vertex 2 and Q tensor_B M_1=0.

## What finite right injective dimension would force

Suppose id(R_R)<infinity. The previous evaluation-cone calculation gives
an integer j>=0 such that

```text
Q^(j+1) tensor_B D(P^n) = 0                       for n>a,
Q^(j+1) tensor_B D(P^a) = Q^j tensor_B DB[l].
```

The second isomorphism is induced by the actual evaluation. These
conditions continue to hold after increasing j; take j>=1.

Filter DP by its terms. All the terms except D(P^a), in cohomological
degree -a, disappear after tensoring with Q^(j+1). Since DQ=DP[-b],
the two displayed conditions give an isomorphism of bimodule complexes

```text
Q^(j+1) tensor_B DQ = Q^j tensor_B DB.                 (1)
```

Here the shift on the surviving term is a-b=-l, which cancels [l]
in the evaluation isomorphism. Right B-actions are retained throughout.

For i=0 or 1, every nonzero D_i^n contributes to P twice: to degree n
through L'_0, and to degree n-1 through an outgoing arrow in L'_1[1].
Since P has no terms below a, necessarily n>=a+1. Therefore every
D_i^n is a direct summand, as a right module, of some P^n with n>a.
The first displayed vanishing gives

```text
Q^(j+1) tensor_B D(D_i) = 0                       for i=0,1.
```

The source's equivalences D_i~e_iP now imply
Q^(j+1) tensor_B (DQ e_i)=0 for i=0,1. Taking these right idempotent
components in (1), and writing I_i=DB e_i, gives

```text
Q^j tensor_B I_0 = Q^j tensor_B I_1 = 0.              (2)
```

## Killing the first two injectives leaves only one vertex

The subcategory of D^b(B-mod) whose cohomology is supported at vertices
0 and 1 is thick(I_0,I_1). Indeed I_0 is the simple at 0; I_1 has
socle the simple at 1 and quotient a sum of simples at 0. These two
injectives therefore generate both simples, hence every bounded complex
with that support.

Restriction M->e_2M has right adjoint V->I_2 tensor_k V. The unit

```text
M -> I_2 tensor_k e_2M
```

is an isomorphism at vertex 2, since e_2 I_2=k. Its cone consequently
belongs to thick(I_0,I_1). This applies to bounded complexes as well.
Applying (2) to this triangle yields, naturally in M,

```text
Q^j tensor_B M = (Q^j tensor_B I_2) tensor_k e_2M.    (3)
```

Set M=M_1. The left side is zero because j>=1, whereas e_2M_1 is the
nonzero vector space Y_1. Tensoring a bounded complex of vector spaces
with a nonzero vector space is faithful on cohomology. Hence (3) forces
Q^j tensor_B I_2=0. Together with (2), this kills all injectives.
They generate D^b(B-mod), since B has finite global dimension, so Q^j=0.
This contradicts Q^j tensor_B M_(j+1)!=0.

Thus id(R_R)=infinity. The source already gives arbitrarily large finite
projective dimensions of left R-modules. The same-side finitistic bound
findim_L(R)<=id(_R R) gives id(_R R)=infinity as well.

## Scope and the next construction question

The proof uses the repeated terms in the displayed rectification, the
line-simulator evaluation formula, and one terminating module nonzero at
the remaining vertex. It does not require a concrete choice of the
localization lifts, a minimality assertion, or a projective-generator
condition on all higher terms. Padding is also unnecessary.

A different strict bimodule complex representing P can define a different
ordinary line simulator. A different ordinary realization can therefore
still be investigated, but retaining the source's displayed rectification
cannot produce Gorenstein asymmetry. Any replacement must be tested on its
actual dual regular module, rather than just on the selection modules.

## Canonical implications

Both the raw OpenAI algebra, with its displayed rectification, and the
Cummings enlargement are now excluded as Gorenstein-symmetry counterexamples.
The campaign must change the ordinary realization or the underlying
construction. The exact refutation target remains open and active.

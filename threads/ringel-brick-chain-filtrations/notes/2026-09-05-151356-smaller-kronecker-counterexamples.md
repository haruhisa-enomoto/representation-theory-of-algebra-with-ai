# Smaller factorial counterexamples from rectangular partitions

Date: 2026-09-05T15:13:56+09:00
Agent: Codex (GPT-6)
Status: proved/agent; not owner-checked

The length-15360 counterexample was not chosen minimally. The argument
below gives examples of lengths 370, 260, and 244 over the complex path
algebras with respectively three, four, and five parallel arrows. All
are bricks, and two-step brick chain filtrations alone exceed the
factorial bound. No minimality is established, even within these families.

## 1. The rectangular counting theorem

Let Q_q have q>=3 arrows from 1 to 2. Work over C, using column-vector
representations, equivalently right modules with traversal-order path
multiplication. For integers a,b>=1 put

```text
alpha=(a+(q-1)b,a+b),  beta=(a,a),  gamma=((q-1)b,b).
```

Let P_(a,b) be the partitions with at most a rows and at most b columns.
For q-1 partitions write `c(lambda_1,...,lambda_(q-1);nu)` for the
coefficient of s_nu in the product of their Schur functions. Define

```text
K(q,a,b) = sum_{nu,lambda_1,...,lambda_(q-1) in P_(a,b)}
          c(lambda_1,...,lambda_(q-1);nu)^2.
```

**Theorem.** On a nonempty Zariski-open subset of Rep(Q_q,alpha), every
representation M is a brick and has exactly K(q,a,b) two-step brick
chain filtrations whose first term has dimension beta. Their first
terms and quotients are bricks, and the first terms are pairwise
nonisomorphic. M has composition length `2a+qb`.

The assertion is exact for the specified first-term dimension, not for
the total number of brick chain filtrations of M.

**Counting proof.** The Euler pairing is
`<beta,gamma>=a(q-1)b+ab-qab=0`. The
Derksen--Schofield--Weyman formula used in the
[original proof](2026-09-05-144656-kronecker-factorial-counterexample.md)
therefore counts a general finite reduced fiber. With complementation
`bar(lambda)=(b-lambda_a,...,b-lambda_1)` in b^a, it gives

```text
sum_{lambda_1,...,lambda_q in P_(a,b)}
  c(lambda_1,...,lambda_q;((q-1)b)^a)
  c(bar(lambda_1),...,bar(lambda_q);b^a).
```

The two coefficients are equal by GL_a rectangle duality
`V_bar(lambda)=det^b tensor V_lambda^*`. Complement all q variables;
the result is a sum of squares of `c(lambda_1,...,lambda_q;b^a)`.
Tensor-Hom adjunction removes the last factor, replacing the output
rectangle by bar(lambda_q). This gives K(q,a,b). In particular K>0.
This uses the Schubert-class convention of DSW, whose head class is
indexed by the untransposed complement. Equivalently, use the transposed
complement in the quotient-bundle variables and transpose all partitions
when integrating on the dual Grassmannian.

**Brick loci.** Here is an argument valid for unequal a and b, replacing
the equal-size ambient matrices in the original proof. Let U have arrow
maps `I_a,D_a,E_a,0,...,0`, where D_a is diagonal with distinct entries
and E_a is all ones. Let V have its first q-1 arrow maps equal to the
coordinate projections from `(C^b)^(q-1)` to C^b, and its last arrow map
equal to `[D_b+tI_b, E_b, 0,...,0]`. Choose D_b diagonal with distinct
entries and E_b all ones. Both U and V are bricks for every t, by the
simultaneous-centralizer argument.

Moreover Hom(V,U)=0. Its first arrow forces the source component of a
map to be `[Y,0,...,0]`; the second arrow then forces Y=0. For a map
U->V, the first q-1 arrows express every source block in terms of the
target component Y. The last arrow becomes an equation
`tY+L(Y)=0`, with L independent of t on the ab-dimensional space of Y's.
For all but finitely many t this has only the zero solution. Choose
such a t. Then U,V are Hom-orthogonal bricks, and

```text
dim Ext^1(V,U) = -<gamma,beta> = q(q-2)ab > 0.
```

Any nonsplit extension `0->U->M->V->0` is a brick: Hom(U,V)=0 forces
every endomorphism to preserve U; Hom(V,U)=0 makes its induced pair of
endomorphisms injective data; and the nonzero extension class forces
the two scalars to agree. This proves nonemptiness of the ambient brick
locus in dimension alpha.

The incidence variety of beta-subrepresentations is a vector bundle over
`Gr(a,a+(q-1)b) times Gr(a,a+b)`, hence irreducible of dimension
dim Rep(Q_q,alpha). Its closed locus of nonbrick submodule or quotient
is proper, witnessed by U direct-sum V. Proper projection sends that
locus to a proper closed subset of Rep. Intersect its complement with
the nonempty ambient brick locus and the open set of finite reduced
fibers. On this intersection the K points have brick factors and
`Hom(U,M/U)=T_U Gr_beta(M)=0`. Thus all give the asserted filtrations.
Distinct first terms cannot be isomorphic, as in the original proof.

## 2. A lower bound using symmetric-group dimensions

For a partition nu of size D, let f^nu be its number of standard Young
tableaux, equivalently its complex Specht-module dimension. For any
weak composition `D=d_1+...+d_k`, restriction to
`S_(d_1) times ... times S_(d_k)` gives

```text
f^nu = sum_{lambda_i partitions of d_i}
       c(lambda_1,...,lambda_k;nu) product_i f^(lambda_i).
```

Cauchy--Schwarz, together with `sum_{lambda partitions of d}(f^lambda)^2=d!`,
gives

```text
sum_{lambda_i partitions of d_i} c(lambda_1,...,lambda_k;nu)^2
    >= (f^nu)^2 / product_i d_i!.
```

When nu lies in P_(a,b), every nonzero coefficient has all its inputs in
P_(a,b), since each input partition is contained in nu. Set k=q-1 and
sum over all weak compositions of D. The multinomial identity yields

```text
(1)   K(q,a,b) >= (q-1)^D (f^nu)^2 / D!
               = (q-1)^D D! / H(nu)^2,
```

where H(nu) is the product of the hook lengths. This is an exact rational
lower bound; its ceiling is an integer lower bound for the filtration
count. It retains just one output partition nu from the full sum for K.

The dimension identities and hook-length formula are recorded in
Pak--Panova--Yeliussizov, *On the largest Kronecker and Littlewood--Richardson
coefficients*, [arXiv:1804.04693v2](https://arxiv.org/abs/1804.04693v2).
The checked local source is
`references/items/arxiv/1804.04693v2/source/arxiv-source.tex`:
lines 681--688 give the hook-length formula; lines 716--718 the sum of
squared dimensions; lines 1165--1173 the two-factor restriction identity.
Iteration gives the k-factor version above. Their lines 1175--1199 also
give a related sum-of-squares lower bound with unrestricted output
partitions; the restriction to our rectangle and its quiver interpretation
are supplied here.

## 3. Exact smaller examples

The following choices in (1) are certified by integer arithmetic. An
exponent on a part denotes its multiplicity.

| q | a | b | nu | D | dim M | length m | certified strict bound |
|---|---|---|---|---|---|---|---|
| 3 | 74 | 74 | `(74^11,73,72,...,11)` | 3460 | `(222,148)` | 370 | `K>236 m!` |
| 4 | 52 | 39 | `(39^20,38,37,...,7)` | 1500 | `(169,91)` | 260 | `K>12 m!` |
| 5 | 47 | 30 | `(30^24,29,28,...,7)` | 1134 | `(167,77)` | 244 | `K>16 m!` |

For example the last comparison is the single integer inequality

```text
4^1134 * 1134! > 16 * 244! * H((30^24,29,...,7))^2.
```

In this case every counted first term has dimension `(47,47)`, and its
quotient has dimension `(120,30)`. The algebra has dimension seven and
is hereditary with radical square zero. As before, the existence proof
specifies a nonempty open set; no particular numerical matrices of size
77 by 167 are asserted to have been enumerated.

The [verification record](../../../results/paper-conjecture-resolutions/smaller-kronecker-counterexamples.md)
preserves the exact commands, hook multiplicities, integer lower bounds,
and small Sage/QPA comparisons. The verifier computes hook products in
two ways and checks all three Specht dimensions against Sage. For six
small rectangular cases it independently compares the generalized Schur
sum with a Chern-root coefficient. QPA checks five unequal-size brick
pairs and both cross-Hom vanishings over Q. These checks have their
recorded finite scope; Section 1 proves the generic geometric assertions.

## 4. Minimality remains open

These are sufficient examples, not certified minima. The choice of
partitions was exploratory; no exhaustive search of modules, quivers,
partitions, or even all parameters of this construction is claimed.
Failure of (1) for a smaller choice would only be failure of this lower
bound. It would not show K<=m!, and K itself counts only one class of
two-step filtrations, not all filtrations of M.

There are at least three possible sources of smaller examples: using
more of the output partitions in K, estimating the LR sums more sharply
than Cauchy--Schwarz, and using other dimension vectors or filtrations
with more steps. The original length 15360 is therefore far from the
smallest example now established, while the actual minimum is unknown.

## Canonical implications

Strengthen claim 56 with the rectangular q-arrow counting theorem and
record the smaller witnesses in its evidence. Keep the original proof
for its explicit quadratic-exponential growth family. Update the ledger
with the length-244 counterexample and the precise absence of minimality.

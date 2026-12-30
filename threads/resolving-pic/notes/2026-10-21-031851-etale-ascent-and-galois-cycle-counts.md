# Étale ascent, splitting weights, and the remaining count-descent problem

Date: 2026-10-21T03:18:51+09:00
Agent: /root/tensor_goodness; cycle-detection proposal by /root

Status: proved/agent, constructing agent `/root/tensor_goodness`, except for
the explicitly identified literature input and the finite-certificate theorem
constructed by `/root`. Not independently audited or owner-checked.
No novelty claim.

This note develops the base-change and descent consequences of the lead
agent's [finite-certificate construction](2026-10-21-031616-finite-completeness-certificates.md). It does not reprove or audit that
construction. The simultaneous quadratic-specialization obstruction below
was suggested by `/root`; the elementary formulation and proof are recorded
here with that provenance.

Let A be an Artin algebra over a commutative Artin ring R. Let (C,V) be a
finite complete hereditary cotorsion pair with core add T. Write
B=End_A(T)^op. The count of simple modules of B is |T|, independently of
whether the chosen representative T is basic.

## 1. Finite étale extensions preserve the required semisimple quotients

Let R→S be finite étale, and write A_S=A tensor_R S.
Then

```text
J(A_S)=J(A) tensor_R S.                                  (1)
```

Indeed S is flat over R, so the tensor of J(A) is an ideal of A_S; it is
nilpotent. Decompose

```text
A/J(A)= product_a M_(n_a)(D_a),
```

where D_a is a finite-dimensional division algebra over its center F_a.
The algebra F_a tensor_R S is finite étale over the field F_a, hence a
finite product of fields. Since D_a is central simple over F_a, its scalar
extension to each such field is central simple. Consequently
(A/J(A)) tensor_R S is semisimple. A nilpotent ideal with semisimple quotient
is the radical, proving (1).

For finite A-modules M,N, flatness and a resolution by finitely generated
projectives give, in every degree n≥0,

```text
Ext^n_(A_S)(M tensor S,N tensor S)
    = Ext^n_A(M,N) tensor S.                            (2)
```

In particular

```text
End_(A_S)(T tensor S)=End_A(T) tensor S.
```

Applying (1) to End_A(T) proves the analogous radical equality there.

The finite certificate supplied by `/root` therefore transfers to S:
all finite exact sequences and Ext^1 vanishings survive, and every simple
A_S-module is a summand of the scalar extension of a simple A-module.
The last assertion follows from (1), since the induced simple A-modules
collectively generate the semisimple quotient. Thus the certificate gives
goodness of T tensor_R S in finite A_S-modules.

This consequence applies to finite separable field extensions. More
generally, the same certificate argument applies to any field extension
K/k for which (A/J(A)) tensor_k K is semisimple; no finiteness of K/k is
needed for this ascending assertion. Algebraic separable extensions have
the required property: it holds at every finite separable stage and
persists in the filtered union.

For an Artin local R, every finite separable extension of its residue field
lifts to a finite étale local extension of R. This is the standard
equivalence for henselian local rings; Artin local rings are henselian.
The precise source checked is the Stacks Project,
[Lemma 10.153.7, Tag 04GK](https://stacks.math.columbia.edu/tag/04GK).
This does not remove the nilpotent or mixed-characteristic structure of R.

## 2. The exact change in both counts

For each center F_a above let c_S(F_a) denote the number of field factors
of F_a tensor_R S. Similarly write

```text
B/J(B)= product_b M_(m_b)(E_b)
```

and let Z_b=Z(E_b). Then

```text
s(A_S)= sum_a c_S(F_a),
|T tensor_R S|=s(B_S)= sum_b c_S(Z_b).                  (3)
```

There is one isomorphism class of simple modules for each central-simple
factor. Matrix sizes and Schur indices do not enter these formulas.

Suppose now that R=k is a field and both semisimple quotients are separable
k-algebras. This includes every perfect field k. Choose a finite Galois
extension K/k splitting both semisimple quotients. Then

```text
s(A_K)= sum_a [F_a:k],
|T_K| = sum_b [Z_b:k].                                 (4)
```

Indeed each separable center F has [F:k] embeddings in K, and F tensor_k K
is the product of the corresponding copies of K. The division algebra
over each center becomes a matrix algebra after the chosen splitting
extension.

Consequently ordinary PIC for the split pair gives precisely

```text
sum_a [F_a:k]=sum_b [Z_b:k],                            (5)
```

not immediately the unweighted equality s(A)=|T|.

There are useful cases where (5) does descend:

* If every F_a and every Z_b is k, both original counts are unchanged by
  splitting the central division algebras.
* More generally, if all the degrees in (5), on both sides, have one common
  positive value d, cancellation of d gives the original count.
* For a particular finite étale extension, the same conclusion holds if
  all the factor counts c_S(F_a),c_S(Z_b) have one common positive value.

These are sufficient hypotheses, not automatic properties of a good pair.
In particular splitting the division algebras alone is harmless for the
count; splitting their centers is the source of the weights.

Over an imperfect field, semisimple quotients need not be separable.
A purely inseparable center can become nonreduced after extension.
Thus even the semisimple-quotient premise of this splitting argument must
be retained outside the separable situation.

## 3. Exact Grothendieck groups do admit rational Galois descent

Assume K/k is finite Galois with group Gamma. Use the finite extension
generator G from the certificate, so

```text
C=add Filt(G),     C_K=add Filt(G tensor_k K).
```

Here Filt permits finite filtrations with factors in add of its argument.
The induced complete pair has left class C_K and right class V_K.

Induction and restriction are exact functors

```text
C  --I--> C_K,     C_K --R--> C.
```

Restriction has the stated target: Res(G tensor K) is a finite direct sum
of copies of G, and restriction preserves finite filtrations and summands.
The class C_K is Gamma-stable, since its generator is induced from k.
For exact Grothendieck groups the functors satisfy

```text
RI=[K:k] id,
IR=sum_(gamma in Gamma) gamma.                         (6)
```

The second identity is the usual decomposition of Ind Res under
K tensor_k K = product_Gamma K, applied to modules. It is an identity of
exact functors up to natural isomorphism.

It follows directly, after tensoring the groups with Q, that

```text
K0(C)_Q  ≅  K0(C_K)_Q^Gamma.                           (7)
```

Injectivity follows from the first identity in (6). For an invariant
element x, the second gives x=I(Rx/[K:k]), proving surjectivity onto
invariants.

The same conclusion holds for V. To check the required functor targets,
if N∈V_K then

```text
Ext^1_A(G,Res N)=Ext^1_(A_K)(G_K,N)=0,
```

so Res N∈V. Conversely induction sends V into V_K by (2) and the
filtration description of C_K. Thus (6) applies again.

The two boundary permutation spaces have equally precise descent:

```text
Q{indecomposable projectives of A_K}^Gamma has dimension s(A),
Q{indecomposable summands of T_K}^Gamma has dimension |T|.
```

For each original simple central block, Gamma is transitive on its
geometric factors. Distinct original blocks give disjoint orbits.

This identifies the missing equivariant information rather than supplying
it. Split PIC equates the dimensions of these two permutation spaces,
that is, their characters at the identity. The original count concerns
the multiplicities of the trivial representation, or equivalently the
averages of all character values. Equality at the identity does not
determine those averages.

For a numerical illustration respecting the already known parity, let
Gamma=C_2. Four fixed points and two free two-element orbits both have
cardinality four, but have four and two orbits respectively. They are
realized as the geometric simple-factor sets of k^4 and L×L for a
quadratic extension L/k. This is only a counterexample to the numerical
inference; no good module connecting these two algebras is asserted.

An equivariant equality of the two rational permutation characters would
give a valid unweighted descent. The ordinary scalar equality furnished
by split PIC is weaker. The exact K0 descent above does not itself upgrade
it to that character equality.

There is also a basic limitation on using the previously recorded
skew-group closure theorem here: Galois actions are semilinear over K.
Their skew algebra is a k-algebra, and ordinary Galois descent returns an
algebra Morita equivalent to the original A. It is not automatically a
split K-algebra to which split PIC can be reapplied.

## 4. Simultaneous count-preserving specialization can fail

Take the three quadratic subextensions

```text
Q(sqrt(2)), Q(sqrt(3)), Q(sqrt(6))
```

of Q(sqrt(2),sqrt(3)). At any prime outside 2 and 3, all three retain two
distinct geometric points. They cannot all specialize to fields.
Indeed, irreducibility of the first two quadratic polynomials means
that 2 and 3 are nonsquares in the finite residue field, so their product
6 is a square. The same elementary argument works over every finite
extension of that residue field.

Equivalently, Gamma=C_2×C_2 has three quotient actions on two points.
No element is transitive in all three: each nonidentity element lies in
the kernel of one quotient, and the identity lies in all three kernels.

Thus the semisimple algebra

```text
Q(sqrt(2)) × Q(sqrt(3)) × Q(sqrt(6))
```

has three simple-module classes, but every unramified finite-residue
specialization of this standard étale model has at least four. This is a
concrete obstruction to assuming that one can choose a finite residue
which preserves all original simple-block counts. It is not a
counterexample to PIC.

## 5. Cycle counts can detect a defect without preserving every block

The preceding specialization example does not exclude a different and
more useful reduction: retaining a nonzero total defect rather than each
individual original block. The following finite-group observation was
proposed by `/root`; this proof is by `/root/tensor_goodness`.

Let Gamma be a finite group and X a finite Gamma-set. For g∈Gamma set

```text
chi_X(g)=number of points fixed by g,
c_X(g)=number of orbits of the cyclic subgroup <g> on X.
```

**Lemma.** The function c_X determines the permutation character chi_X.
Consequently, for two finite Gamma-sets X,Y,

```text
#(Gamma\X) != #(Gamma\Y)
    implies c_X(g) != c_Y(g) for some g in Gamma.        (8)
```

**Proof.** Let n be the order of g. Burnside's elementary orbit formula
for <g> gives

```text
n c_X(g) = sum_(j=0)^(n-1) chi_X(g^j)
         = sum_(d|n) phi(n/d) chi_X(g^d),               (9)
```

where phi is Euler's totient function. In the second equality, the terms
with gcd(j,n)=d have the same fixed-point set as g^d, and there are
phi(n/d) of them.

The term d=1 in (9) is phi(n) chi_X(g). For d>1 the element g^d has
strictly smaller order. Since phi(n)>0, induction on the order of g
recovers chi_X(g) from c_X and the previously recovered values:

```text
chi_X(g) =
  (n c_X(g) - sum_(d|n,d>1) phi(n/d) chi_X(g^d))/phi(n).
```

For n=1 this reads chi_X(1)=c_X(1). Therefore equality c_X=c_Y implies
chi_X=chi_Y. Averaging the latter equality over Gamma equates the
numbers of Gamma-orbits, proving (8) by contraposition. This also shows
that equality of all cycle counts is equivalent to equality of the
permutation characters. □

Here is the exact specialization consequence. Suppose a connected
normal arithmetic model carries finite étale center schemes for the
semisimple quotients of A and B, trivialized by a common connected
finite Galois cover with group Gamma. Let X and Y be their geometric
point sets. Assume that:

1. the generic Gamma-orbit counts are the original s(A) and |T|;
2. the finite goodness certificate remains valid in the fibers under
   consideration; and
3. the Frobenius conjugacy class of every desired g∈Gamma occurs at
   an available finite-residue point.

At a point with Frobenius g, a finite étale algebra over its finite
residue field has one field factor per orbit of <g> on its geometric
points. Therefore the fiber counts are c_X(g) and c_Y(g).
If the generic defect is nonzero, (8) supplies a class with nonzero
cycle defect, and a fiber realizing that class is again a counting
counterexample. This argument does not require every original field
factor to stay a field in the selected fiber.

Thus a Chebotarev realization together with a valid finite-certificate
specialization theorem can convert a counterexample over a field into
one over a finite field in the separable-center situation. Those
geometric and specialization inputs are the lead agents' complementary
work, not established anew in this note. The finite-group implication
above is unconditional.
Those inputs are supplied in the [separable finite-field reduction](2026-10-21-032103-separable-finite-field-reduction.md),
using the [checked Chebotarev statement](2026-10-21-031949-chebotarev-specialization-source-check.md).

This route is distinct from deriving arbitrary-field PIC from PIC only
for split data. The detecting finite-field fiber can be nonsplit.
Moreover inseparable centers remain a scope issue for the finite étale
formulation. For example,

```text
F_p(s)[x]/(x^p-s)
```

is a field, but every finite-field fiber of this standard model is
nonreduced. Its generic simple object does not become semisimple in
such a fiber, so the semisimple-quotient certificate argument cannot be
applied without an additional construction. Perfect initial fields
avoid this particular difficulty.

## 6. What this gives, and does not give, for full Artin scope

PIC over all fields would already imply PIC for algebras over
equicharacteristic commutative Artin bases. To see this, decompose the
base into its finitely many local factors. Each equicharacteristic Artin
local factor has a coefficient field k, and is finite-dimensional over k.
The algebra A is consequently finite-dimensional over that same field.
Its module category, resolving subcategory, and two counts have not
changed: only the central base used to describe them has changed.

The coefficient-field input is the Cohen structure theorem, checked in
the Stacks Project, [Theorem 10.160.8, Tag 032A](https://stacks.math.columbia.edu/tag/032A),
together with the coefficient-ring definition
[Tag 0326](https://stacks.math.columbia.edu/tag/0326).
In the equicharacteristic case the coefficient ring is a field. Finiteness
over it follows from the finite length of the Artin ring.

Mixed-characteristic Artin factors remain outside this reduction. A
faithfully flat finite étale extension retains every nonzero nilpotent
of the base; in particular it cannot turn Z/p^n with n>1 into a field.
Reduction to the residue field is not flat, so it does not preserve the
finite exact-sequence certificate in general. Already

```text
0 -> pR -> R -> R/pR -> 0,     R=Z/p^2,
```

loses injectivity on tensoring with R/pR.

Accordingly the present argument proves finite étale ascent and precise
Galois descent of the exact K0 groups. It gives count descent under the
explicit common-weight hypotheses. It does not establish either

```text
split-field PIC => PIC over every field,
```

or

```text
PIC over every field => full Artin PIC.
```

The first still requires information controlling the Galois orbits of the
two boundary sets; the second still requires a mixed-characteristic
transfer. No impossibility of these implications is asserted.


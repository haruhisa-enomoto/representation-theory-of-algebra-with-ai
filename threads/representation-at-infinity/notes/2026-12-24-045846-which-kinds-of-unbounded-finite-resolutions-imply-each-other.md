# Which kinds of unbounded finite resolutions imply each other?

Date: 2026-12-24T04:58:46+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a nonzero finite-dimensional algebra over a field. Use
left modules. Put K_f equal to the pointwise closed cone of the
profiles d_X(M)=dim Hom_A(X,M) for finite X of finite pd. Let Φ
be induced by minimal syzygy Ω. The size of h is h(DA), with D
vector-space duality. We consider these eight properties.

| Symbol | Property |
| --- | --- |
| B | Infinite big finitistic dimension |
| U | Infinite little finitistic dimension |
| O | A nonzero two-sided orbit h_t∈K_f with Φh_t=h_{t+1} for t∈ℤ |
| R | A nonzero h∈K_f with Φh=s h for some s>0 |
| E | A nonzero orbit as in O with h_t=0 for t>0 |
| C | Finite X_j for j≥0 with X₀ nonzero projective and ΩX_{j+1}≅X_j |
| Eₑ | E with sizes at −j bounded by K c^j for all j≥0 and some finite K,c>0 |
| Cₑ | C with |X_j|≤K c^j for all j≥0 and some finite K,c>0 |

One can take h₀≠0 in E and Eₑ by shifting the index. Such h₀ is
a profile of a positive real combination of projectives. Indeed
d_X and the profile of its projective cover differ on M by at
most |M| |ΩX|. Take a limit with |ΩX| negligible. Thus E asks
for successive predecessors of a projective **in the cone**.

**Theorem.** All the implications follow from

    Cₑ ⇒ C ⇒ E ⇒ O ⇒ U ⇒ B,
    Cₑ ⇒ Eₑ ⇒ E,
    Eₑ ⇒ R ⇒ O.                                                      (1)

More precisely over **each field of characteristic zero any truth
assignment** satisfying (1) is realized by a connected split basic
finite-dimensional algebra with radical eighth power zero. One
can require both right finitistic dimensions zero and

    Δ_A=Dᵇ(A-mod)/thick(A⊕DA)=0.

Thus no additional implication, even one with several hypotheses,
is forced on these tests. In particular exponential growth and
the existence of finite predecessors are independent requirements.
One can have both C and Eₑ and fail Cₑ.

The meanings include the following equivalent tests from earlier
results of this thread.

* U is existence of a nonzero [periodic pure-injective](2026-12-24-031930-realizing-a-whole-syzygy-orbit-by-one-acyclic-complex.md#5-what-one-can-conclude-without-a-size)
  in the definable closure of the finite modules of finite pd.
* O asks for a single [acyclic complex with sizes](2026-12-24-031930-realizing-a-whole-syzygy-orbit-by-one-acyclic-complex.md)
  in matrix rank ultraproducts with all cycle profiles in K_f,
  minimal with a nonzero cycle. E asks for a bound at one end.
* R says r_f>0 by the [interval theorem](2026-12-24-010156-the-syzygy-spectrum-of-modules-of-finite-projective-dimension.md).
  Equivalently O holds with at most exponential growth backwards.
* C is the [pointwise finite functor condition](2026-12-24-012707-compatible-strings-of-syzygies-in-the-opposite-singularity-category.md)
  with one vanishing tail on the opposite singularity category.
  Its exponential version Cₑ asks for finite upper exponential
  growth there on the semisimple generator.

## 1. Implications

All implications in (1) except possibly O⇒U and Eₑ⇒R follow
immediately, using h_{−j}=d_{X_j} for a sequence in C and the
geometric orbit at a positive eigenvalue. If U fails, one power
of Φ is zero and every two-sided orbit vanishes. For a nonzero
orbit shift to h₀≠0. Write b_n for the supremum of |Ωⁿ X|/|X|
over nonzero finite X of finite pd. Continuity gives

    0<|h₀|≤b_n |h_{−n}|.

Thus even a finite liminf of |h_{−n}|^{1/n} implies r_f>0.
The interval theorem gives the converse using a geometric orbit.
This proves Eₑ⇒R, since that orbit in Eₑ has an exponential bound
backwards. If R fails, every nonzero orbit grows faster than every
exponential backwards.

## 2. Inputs

Take the [factorial substitution](2026-12-24-044820-an-exact-corner-functor-with-factorial-loss-of-dimension.md) in characteristic
zero. Write T for its exact functor and ρ for the limit of the
m-th roots of the suprema of |T^m V|/|V| on nonzero finite
terminating V. Then ρ=0. It has finite modules V(m) with
T V(m+1)≅V(m), T V(0)=0, and a character killing σ(1) given by
all letters zero.

We will also use a **constant multiplicity** version over any
field. Delete the last relation [x,y]=h(1−(h+2)u) and keep the
rest of the presentation. The compression proof still works.
Use three copies at each step, the same encoding on those three
copies, x=y=0 and h=j on the j-th space. This gives the same
compatible family, now with |V(m)|=1+3+⋯+3^m. Hence ρ≥1/3.
Repeats among the residues of the j in positive characteristic
do not affect these modules. Again the zero character works.

For a version without nonzero finite modules, tensor the constant
multiplicity presentation with the unital algebra on x_i,y_i for
i=1,2 satisfying y_i x_j=δ_{ij} and Σ_i x_i y_i=1, and extend σ
by the identity on the second factor. This is still finitely
presented. A module for the second factor is a vector space with
an isomorphism from its double and a specified inverse. Such a
nonzero module exists in infinite dimension and none exists in
finite dimension. Tensoring one with V(m) gives arbitrary modules
of unbounded finite termination lengths.

## 3. All assignments

For each property in the first column, the second column gives
an algebra with exactly that property and its consequences in
(1). Use the following two versions of the ordinary realization.

* [Identical actions](2026-12-24-044820-realizing-a-nonunital-endomorphism-in-finite-projective-resolutions.md) have the
  [moment measure](2026-12-24-045305-a-moment-measure-for-two-sided-orbits-and-an-example-with-none.md). Thus O is equivalent to R
  and E always fails.
* [Two different actions](2026-12-24-045435-compatible-predecessors-with-and-without-integral-multiplicities.md) use the character on
  the second output, with multiplicity p. They have E by (2)
  there and R exactly for ρ>0. They have C for p=1 and never
  for p>1. With constant multiplicity input, (2) gives Eₑ for
  all p and Cₑ for p=1, since intermediate finitely many syzygies
  have a uniform linear size bound.

| Property | Construction | All true properties |
| --- | --- | --- |
| B | Identical actions, input without finite modules | B |
| U | Identical actions, factorial | B,U |
| O | [Intervals with moving endpoints](2026-12-24-045621-a-nonzero-orbit-with-neither-a-positive-rate-nor-an-end.md) | B,U,O |
| R | Identical actions, constant multiplicity | B,U,O,R |
| E | Two different actions, factorial, p=2 | B,U,O,E |
| C | Two different actions, factorial, p=1 | B,U,O,E,C |
| Eₑ | Two different actions, constant multiplicity, p=2 | B,U,O,R,E,Eₑ |
| Cₑ | Two different actions, constant multiplicity, p=1 | All |

For instance the fifth and sixth lines have zero radius although
they have infinite backwards sequences of projective predecessors
in K_f. In both, writing d for the step in the two-action
construction, the same estimates as in the [factorial size proof](2026-12-24-044849-unbounded-finite-projective-dimensions-with-zero-syzygy-radius.md)
give

    −log b_n=(n/d) log n+O(n),          log D_n=(n/d) log n+O(n),

where D_n is the minimum dimension for pd exactly n. For clarity,
the upper bound on b_n is in Section 1 of that construction. For
the reverse take m=⌈n/d⌉ and use b_{dm}≤b_n b_{dm−n} with the
lower bound at dm. The inflated N(V(m)) has pd between dm and
dm+2+g by the two final homology degrees and their odd steps.
Take a bounded number of syzygies to reach n, and use D_n≥1/b_n.
This proves both estimates. The sequence constructed using (2)
there attains log |h_{−j}|=(j/d) log j+O(j) after a fixed shift,
by its upper bound and Section 1 above.

Finite direct products take **unions** of truth sets. Indeed the
profile cone is the product, syzygy acts componentwise, and one
may project a witness to a component where it is nonzero. In C
and Cₑ use a component supporting X₀. Every assignment consistent
with (1) is a union of the listed rows. Use k for the empty union.

Finally these algebras have radical eighth power zero. The three
levels have radical cube zero, the auxiliary line has radical
square zero, and their tensor product has radical fourth power
zero by the split semisimple quotients. In the square-zero
extension only one factor can come from the ideal in a nonzero
product. Use the [one additional vertex](2026-12-24-045732-one-vertex-preserving-all-long-left-resolutions-and-killing-the-quotient.md) on
the selected product. This preserves all eight tests and the
radical bound and gives the connectedness, right finitistic
dimensions and vanishing of Δ_A asserted above.

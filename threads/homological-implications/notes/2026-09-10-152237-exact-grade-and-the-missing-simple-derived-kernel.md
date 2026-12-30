# Exact grade and the missing-simple derived kernel

Date: 2026-09-10T15:22:37+09:00
Agent: /root/fresh_nakayama_route
Status: proved/agent; independently checked by the lead and the companion agents named in the evidence below
Scope: finite-dimensional algebras over arbitrary fields, finite LEFT modules

## 1. Grade is exact without assuming finite injective dimension

Let

    0 -> A -> I^0 -> I^1 -> ...

be the minimal left injective resolution and assume the full Auslander
condition pd_A I^q <= q for all q>=0. Define grade M as the least i>=0
with Ext_A^i(M,A) nonzero, or infinity if all these groups vanish. Put
grade 0=infinity. Then every finite module satisfies

    grade M = min {q : Hom_A(M,I^q) != 0}
            = min {grade S : S is a composition factor of M}.       (1)

All minima include the value infinity. In particular, for every short
exact sequence 0 -> L -> M -> N -> 0,

    grade M = min(grade L,grade N).                                (2)

No finite left or right injective dimension is used.

Here is the elementary target-dimension lemma. If Ext_A^i(M,A)=0 for
0<=i<=q and pd_A P<=q, then Hom_A(M,P)=0. A finite projective
resolution of P and the long exact sequences in the second variable
inject Hom_A(M,P) successively into

    Ext_A^1(M,Omega P), ..., Ext_A^q(M,Omega^q P)=0.

The case q=0 is immediate from P in add(A). In each preceding step
the necessary Ext groups with the projective middle term vanish by
the stated initial regular vanishing.

Apply the lemma with P=I^q. Every Hom_A(M,I^q) below grade M is zero.
At finite grade g, nonzero cohomology in Hom_A(M,I^bullet) forces
Hom_A(M,I^g) nonzero. If grade M is infinite, every Hom term is zero.
This proves the first equality in (1).

For each fixed q, Hom_A(-,I^q) is exact. A composition series therefore
shows that Hom_A(M,I^q) is nonzero precisely when it is nonzero on at
least one composition factor of M. For a simple S, minimality of the
injective resolution kills every differential on Hom_A(S,I^bullet),
so its first nonzero Hom degree is grade S. This proves the second
equality and (2).

For a finite initial Auslander segment the same proof gives the
corresponding truncated formula: if pd I^q<=q for 0<=q<n, then

    min(n,grade M)=min(n, min_{S in comp M} grade S).

The all-degree conclusion in (1) uses the full condition.

## 2. The entire regular-orthogonal category is a Serre category

Let T be a finite basic sum of all indecomposable injective types
occurring in I^bullet. Under the Auslander condition T has finite pd,
since each occurring type has finite pd and there are only finitely
many types. Choose one primitive idempotent for each occurring type,
so T=D(eA). This convention uses LEFT injectives; it therefore selects
the corresponding right projectives eA. Put

    I=AeA,       B=A/I,
    C={finite left M : eM=0}=B-mod inside A-mod.

The exact equality is

    {M : RHom_A(M,A)=0} = C.                                      (3)

Thus every composition factor of any hypothetical SNC witness for an
Auslander-condition algebra is itself a simple SNC witness. Conversely
every extension of those missing simples is a full witness. Every
threshold {grade M>=n}, including n=infinity, is Serre by (1).

In particular left SNC and left GNC have the same truth value for a
FIXED algebra satisfying the Auslander condition. This does not prove
either assertion: proving B=0 is precisely the remaining absence of
missing simple types. The equality is compatible with the established
HI94 identity pd I(S)=grade S, including infinity.

## 3. The derived-kernel assertion needs less than Auslander inequalities

The assertions (3) and their bounded-derived extension use only the
following weaker hypothesis:

    every injective type occurring in I^bullet has finite pd.       (4)

Let T be their finite sum as above. Then T is both injective and
perfect over A. For a finite module M, RHom_A(M,A)=0 implies
RHom_A(M,T)=0 because T belongs to thick(A). Hence Hom_A(M,T)=0.
Conversely Hom_A(M,T)=0 kills Hom_A(M,I^q) for every q, so it kills
every regular Ext. Finally

    Hom_A(M,D(eA)) = D(eM),

which proves (3) under (4). No numerical grade equality is needed for
this weaker-hypothesis proof.

For every X in D^b(A-mod), the exact stronger assertion is

    RHom_A(X,A)=0
      iff H^j(X) belongs to C for every j.                         (5)

If the left side holds, perfection of T gives RHom_A(X,T)=0. Since T
is injective, this is equivalent to Hom_A(H^j(X),T)=0 for every j,
which is the right side. Conversely, each cohomology module in C has
zero full regular dual by (3); the finite Postnikov filtration of X
then proves the left side. Boundedness is retained in this formulation.

Thus the kernel is the full subcategory usually denoted D^b_C(A): the
bounded complexes whose cohomology is supported on missing simple types.
This is stronger than merely producing some zero-dual modules in C,
and keeps all their regular Ext vanishings. It does not identify this
subcategory with D^b(B-mod) by derived inflation.

Under (4) alone, if d=pd T, every finite module has either grade at
most d or grade infinity. Indeed finite grade greater than d would
force Hom(M,T)=0 by the target-dimension lemma, and hence full grade
infinity by (3). Under the full Auslander condition this also follows
from (1) and HI94's bound on finite simple grades.

## 4. The actual quotient still has a higher-Tor obstruction

The ideal I=AeA is idempotent. Therefore

    Tor_1^A(B,B)=I/I^2=0.

The next obstruction is explicit:

    Tor_2^A(B,B) = ker(I tensor_A I -> I),                       (6)

where the map is multiplication. To see this, apply - tensor_A B to
0 -> I -> A -> B -> 0 to identify Tor_2(B,B) with Tor_1(I,B).
Then apply I tensor_A - to the same sequence. Since I tensor_A B=0,
the resulting exact sequence identifies Tor_1(I,B) with the kernel
of multiplication. These are natural A-bimodule identifications; the
outside actions on the Tor group factor through B.

The ordinary quotient is a homological epimorphism precisely when all
positive Tor_i^A(B,B) vanish. That would make derived inflation fully
faithful and identify its bounded essential image with D^b_C(A).
Neither (1), (3), nor (5) proves this extra vanishing. Each Tor module
is itself a finite left B-module, so (3) puts it in the zero-regular-dual
category; the category description therefore does not eliminate it.
In particular, a Serre subcategory in the standard heart is not by
itself a derived homological embedding.

The stratifying-ideal formulation concerns the actual
multiplication Ae tensor_(eAe) eA -> AeA and its higher corner Tor.
Those maps have not been proved invertible or acyclic here. No
counterexample retaining hypothetical missing types is asserted.

This is the precise stopping point: full Auslander inequalities reduce
all ordinary witnesses to missing simples and classify the bounded
regular-dual kernel, but do not yet show the kernel is zero or turn the
ordinary quotient into a homological quotient.

## 5. Source and duplication boundary

HI94 and its finite-injective-generator proof were read first. They
already identify the finite-pd injective types, their simple grades,
and the actual canonical finite-pd tilting tails. The present note
extracts the all-module and bounded-complex kernel consequences and
does not treat the old free-dual ideal/reflexivity reformulation as a
new proof of AGC.

Catalog searches for exact grade and Serre subcategories preceded
focused discovery. The following local primary source gives a close
antecedent WITH finite injective dimension:

Tal Gottesman, Viktoria Klasz, Markus Kleinau and Rene Marczinzik,
*Pure minimal injective resolutions and perfect modules for lattices*,
arXiv:2511.03385v2, source `main.tex` lines 591–605, states exactness
of grade on short exact sequences over Auslander-Gorenstein algebras
and the composition-factor consequence. It attributes the result to
Bjork, *Analytic D-modules and applications* (1993), Appendix IV,
Proposition 2.3; its bibliography is at source line 983. The original
book was not read in this bounded check, so no claim about the book's
optimal hypotheses is made. The paper's standing definition at lines
207–208 includes finite self-injective dimensions. The official arXiv
history was checked and v2 is current.

Primary source: [arXiv:2511.03385v2](https://arxiv.org/abs/2511.03385v2).

The elementary proofs above do not require finite injective dimension.
Publication novelty has not been assessed. The numerical grade argument
was independently checked by /root and /root/fresh_gsc_route; /root
supplied the weaker-hypothesis derived-kernel argument. The complete
proof was audited by /root/fresh_gsc_route.

## Canonical implications

HI claim 125 records exact grade and the full bounded regular-dual kernel.
Under the Auslander condition, the remaining Strong and Generalized
Nakayama problem is precisely the absence of missing simple types.
No higher-Tor vanishing or classical conjecture resolution is concluded.

# The finite homological core and its two regular duals

Date: 2026-09-10T15:22:37+09:00
Agent: /root/fresh_gsc_route
Status: proved/agent; independently checked by the lead and the companion agents named in the evidence below

## 1. Setup and the distinction between the two idempotents

Let A be a basic finite-dimensional algebra over any field satisfying the full Auslander condition. Use finite LEFT modules unless a side is written explicitly. The full condition is left-right symmetric, so we use

```text
pd_A I^q(_A A)<=q,
pd_(A^op) I^q(A_A)<=q                  for every q>=0.       (1)
```

Let T be the basic sum of all finite-pd indecomposable left injectives, and set d=pd_A T. By HI94 these are precisely the injective types in the minimal left regular injective resolution, and d is finite. Choose e so that

```text
T=D(eA).
```

Thus e labels the simple LEFT modules of finite grade.

Independently, let f be the sum of those primitive idempotents f_i for which the LEFT projective Af_i has finite injective dimension, and put P=Af. Equivalently D(Af_i) is a finite-pd RIGHT injective, so the right-hand version of HI94 says that f labels the simple RIGHT modules of finite grade. The idempotents e and f are not identified in this argument.

All thick subcategories below are taken in the bounded derived category of finite left modules; the objects in question are perfect, so they also lie in per(A).

## 2. The finite projective and injective resolutions give the same thick category

The full Auslander condition and HI94 give the exact estimates

```text
pd_A I^q(M) <= pd_A M+q                 if pd_A M<infinity,
id_A P_q(N) <= id_A N+q                 if id_A N<infinity.  (2)
```

The second is the k-dual of the right-module version of the first: the minimal projective resolution of N is dual to the minimal injective resolution of DN, and pd_(A^op)(DN)=id_A N. In particular every projective term in a resolution of a finite-id module belongs to add(P), and every injective term in a resolution of a finite-pd module belongs to add(T).

Each summand Af_i of P is projective and has a finite injective resolution. Its injective terms have finite pd by (2), and hence lie in add(T). Therefore

```text
P in thick(T).
```

Conversely, T is injective and has a projective resolution of length d. By the second estimate in (2), its q-th projective term has finite injective dimension at most q and hence belongs to add(P). Thus

```text
T in thick(P).
```

We obtain the exact equality

```text
thick_A(T)=thick_A(Af).                                      (3)
```

Both inclusions use actual finite resolutions. No rank comparison, admissibility hypothesis, or closure under infinite products is used. In the unbounded derived category the generated localizing subcategories also agree, simply because each of the two generators is obtained by finitely many cones and summands from the other.

There is a legitimate cardinality consequence of this equality. The functor `Af tensor_(fAf)^L -` identifies per(fAf) with thick(Af). Under its inverse f, the generator T becomes the ordinary module fT. Its finite projective resolution is obtained by applying f to the resolution of T through add(Af). It is self-orthogonal and generates per(fAf), by (3). Thus fT is an actual classical tilting module over fAf, with

```text
End_(fAf)(fT)=End_A(T)=(eAe)^op.
```

Its derived equivalence gives `|e|=|f|`, where these are numbers of primitive summand types. This counts simple types of two algebras connected by an actual tilting equivalence; it is not a rank-completion assertion for an arbitrary presilting object.

For finite modules one also has

```text
thick(T) intersect mod A
   = {M : pd_A M<infinity and id_A M<infinity}.               (4)
```

Indeed every module on the right has a finite injective resolution through add(T), by (2). Conversely T has both finite pd and finite id, and bounded complexes of projectives and bounded complexes of injectives each form a thick subcategory. Their intersection with modules consists of modules with the corresponding finite dimensions.

## 3. The actual localization is a derived idempotent quotient

Put B=fAf. Define the A-bimodule localization triangle

```text
K=Af tensor_B^L fA  --multiplication--> A --> R.              (5)
```

The functor `Af tensor_B^L -` is fully faithful because applying the exact functor f to it gives the identity of D(B). Its counit on X is the multiplication map

```text
Af tensor_B^L fX -> X.
```

Consequently `R tensor_A^L X` is the localization of a left A-complex X whose kernel is Loc(Af), and its image consists exactly of the complexes Y with fY=0. By (3), this is the actual localization at the original finite-pd injective sum T. It is not a substitute exceptional module construction.

The cone R admits the usual dg-algebra realization of this idempotent localization; the assertions below require only the specified bimodule triangle and its unit. In particular

```text
R tensor_A^L R = R,
fR=0=Rf,
R tensor_A^L T=0,
RHom_left-A(T,R)=0.                                         (6)
```

The last assertion uses T in thick(Af) and the local-object condition `RHom_A(Af,R)=fR=0`. Here T is a left A-module, naturally with a right corner action if written as D(eA). There is no generally defined reverse tensor `T tensor_A R`; T is not being regarded as an A-bimodule.

A bar or bounded-above projective model of (5) gives

```text
R in D^(<=0)(A^e),
H^0R=A/AfA,
H^(-1)R=ker(Af tensor_B fA -> A),
H^(-j)R=Tor_(j-1)^B(Af,fA)              for j>=2.            (7)
```

Every cohomology group is finite-dimensional and is an A/AfA-bimodule, because multiplication by f annihilates the entire object on either side. Thus the degree-zero unit of this actual injective localization is the ordinary SURJECTION `A -> A/AfA`. Neither injectivity of the multiplication in (7) nor higher Tor vanishing is asserted.

## 4. The full right regular dual does vanish

We use the independently checked grade-exactness lemma under the full Auslander condition:

```text
grade M = min{grade S : S a simple composition factor of M}. (8)
```

It applies on either module side, including infinite grades. One direct proof is as follows. If `Ext_A^i(M,A)=0` for 0<=i<=q and pd_A N<=q, successively applying Hom_A(M,-) to a finite projective resolution of N gives Hom_A(M,N)=0. In particular `Hom_A(M,I^q(A))=0` whenever grade M>q. The first possible nonzero Hom into the minimal regular injective resolution is therefore exactly grade M. Since Hom_A(-,I^q(A)) is exact, it detects nonzero values precisely on the simple composition factors; this proves (8). The same argument applies to A^op.

Since f consists of the finite-grade RIGHT simple labels, every finite right A/AfA-module has all regular Ext groups zero by (8). Apply this to all the cohomology modules in (7). The hyper-Ext spectral sequence

```text
E_2^(p,q)=Ext_right-A^p(H^(-q)R,A)
   ==> H^(p+q) RHom_right-A(R,A),       p,q>=0               (9)
```

has zero second page, and converges without an infinite-diagonal issue. For any fixed total degree only finitely many pairs p,q occur. Equivalently, a bounded-above projective model of R and a bounded-below injective resolution of A give finite Hom diagonals. Hence

```text
RHom_right-A(R,A)=0,
R tensor_A^L DA=0.                                          (10)
```

The second statement follows from exact k-duality of the derived tensor-Hom identity `D(R tensor_A^L DA)=RHom_right-A(R,A)`. This is the displayed order of the tensor factors. It does not authorize reversing them.

## 5. The opposite full regular dual detects the support mismatch

Write C=A/AfA, and set

```text
g=min{grade_left-A S_i : i is not a summand label of f},      (11)
```

with g=infinity if every grade in this finite set is infinite or C=0. Every finite LEFT C-module has grade at least g by (8); C itself has grade exactly g, because every simple outside f occurs in its top.

If g is infinite, applying the left-module version of (9) proves `RHom_left-A(R,A)=0`.

If g is finite, all columns p<g of the left hyper-Ext spectral sequence vanish, for every cohomology module H^(-q)R. The term `(p,q)=(g,0)` is

```text
Ext_left-A^g(C,A) != 0.
```

It has no incoming higher differential, since the source would have p<g, and no outgoing higher differential, since the target would have negative q. All other terms of total degree g have p<g. Therefore the edge gives

```text
H^i RHom_left-A(R,A)=0                  for i<g,
H^g RHom_left-A(R,A)=Ext_left-A^g(C,A) != 0.                 (12)
```

In particular

```text
RHom_left-A(R,A)=0  iff every finite-grade LEFT label lies in f,
                       equivalently e <= f,
                       equivalently e=f by |e|=|f|.         (13)
```

If this dual fails to vanish, its first nonzero degree is at most d=pd_A T. Thus the opposite full-dual condition is a concrete finite support test here, rather than a consequence of the already established right regular-dual vanishing. We have not proved e<=f or identified e and f.

The corresponding reversed tensor `DA tensor_A^L R` vanishes exactly when the dual in (13) vanishes. No assertion about `RHom_left-A(DR,A)` follows from these arguments; its source has an infinite positive tail and the regular left target is not assumed to have finite injective dimension.

## 6. What is and is not obtained

The full Auslander condition makes the actual finite-pd-injective kernel projectively generated, which is stronger than an arbitrary Wakamatsu kernel. It forces an epimorphic ordinary unit and identifies the entire localization with an actual derived quotient at the finite-id projective types. This conclusion retains the original A, its two-sided condition, and the exact resolutions.

The negative Tor groups in (7) are still uncontrolled, and even C may be nonzero. Equality e=f, if subsequently established, would give the second regular-dual vanishing, not by itself C=0. No truncation is asserted perfect over A; no corner is asserted to inherit the Auslander condition; no finite injective dimension of A is concluded.

The required prior evidence is HI94 and its note `threads/homological-implications/notes/2026-09-09-192536-finite-injective-generators-and-projective-summand-cuts.md`, sections 2–3. The left-right symmetry of the full condition is the all-n consequence of the k-Gorenstein symmetry quoted with its exact antecedent in the same note; the local survey source `references/items/arxiv/2508.19079v1/source/main.tex`, lines 301–307, was rechecked. Formula (8) is proved in the [grade and kernel note](2026-09-10-152237-exact-grade-and-the-missing-simple-derived-kernel.md).

## Canonical implications

HI claim 125 identifies the actual kernel by finite projective generators,
its ordinary quotient unit, and the exact distinction between its regular
duals. The lead checked the resolutions, sides and finite diagonals;
/root/fresh_arc_route independently audited the full proof, including
the actual tilting module fT and the simple-type count. No equality e=f,
vanishing quotient, or termination theorem has been proved.

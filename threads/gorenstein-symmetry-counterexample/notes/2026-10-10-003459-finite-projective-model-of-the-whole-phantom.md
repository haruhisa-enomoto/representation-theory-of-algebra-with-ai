# An explicit five-term projective generator for the Liu--Shen phantom

Date: 2026-10-10T00:34:59+09:00
Agent: /root/regular_ext_construction; assembled by /root
Status: proved/agent for the construction and size formulas, using the
literature and constructing-agent inputs identified below. Not independently
audited or owner-checked.

## Construction delivered

There is a finite rational matrix recipe for three bounded projective
complexes K1,K2,K3 over the ordinary Liu--Shen algebra A=A25 such that

```text
K_i represents j l(P_i),       K=K1 direct_sum K2 direct_sum K3,
```

where P_i=Ae_i, the phantom is P=thick(E,F,G)^perp, j is its inclusion,
and l=j^L. The sum K is a generator of P. The recipe gives K in degrees
-1,...,3 with total underlying A-module dimension137798. A finite dg
algebra presenting P is obtained by the explicit matrix prescription

```text
C^q = direct_sum_n Hom_A(K^n,K^(n+q)),
d(f)=d_K f - (-1)^q f d_K,
product = composition of matrices of paths modulo the seven A relations.
```

Thus P is equivalent to Perf(C) for right dg modules, or to Perf(C^op)
for left dg modules. The three summands give three strict idempotents.
C has chain degrees only -4,...,4. This is a finite assembly recipe with
actual differential and multiplication, not a claim that its cohomology
algebra has zero differential or determines the phantom.

This uses the LEFT projection generator K=j l(A). The earlier abstract
generator was G=j r(A), with r=j^R. Both generate the same admissible
phantom, so their derived endomorphism dg algebras are Morita equivalent.
No identification of the two objects is claimed.

The finite matrices for the three seed projective resolutions, and also
their Serre images, have been materialized. The137798-dimensional complex
and its endomorphism algebra have not been expanded: their existence,
dimensions and matrix assembly follow from the formulas here. The seed
calculation certifies only the finite input maps stated in section7.

## 1. Exact input and conventions

Use the rational ordinary25-dimensional algebra and modules E,F,G from
Liu--Shen, arXiv:2609.27191v1, local
`references/items/arxiv/2609.27191v1/source/draft5.tex`.
The algebra and module matrices are at source lines166--298; the forward
exceptional Ext table is at lines550--575. The [phantom source and projector note](2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md)
preserves the source scope and projection conventions.

All theoretical complexes use cohomological differentials of degree+1.
Thus k[-q] has cohomology in degree q. In particular the only forward
groups between E,F,G are

```text
RHom(E,F)=k[-2]^5,
RHom(E,G)=k[-2]^31,
RHom(F,G)=k[-2]^7.
```

The backward groups vanish, and each object is exceptional.

The seed matrices accompanying this note give projective resolutions

```text
T_E: P3^12 -> P2^10 -> P1^3,
T_F: P3^3  -> P2^3  -> P1,
T_G: P3    -> P2^2  -> P1,
```

in degrees-2,-1,0, with their actual augmentations to E,F,G. The
indecomposable projective dimensions are18,6,1. Their total resolution
dimensions are126,39,31, respectively. The matrices are over Q.

The additional exact input is

```text
RHom(E,P_i)=k[-2]^(e_i),   e=(119,50,12),
RHom(F,P_i)=k[-2]^(f_i),   f=(28,12,3),
RHom(G,P_i)=k[-2]^(g_i),   g=(6,3,1).
```

These are the cotilting strand's rational QPA calculations, not a new
calculation of this note. The complete record is the archive described in the
[higher-Serre computation manifest](../../../results/gorenstein-symmetry-counterexample/liu-shen-higher-serre.md).
Its member `higher_serre_shifted_build.json`, under `positive_serre`,
contains all nine triples in `Ext_0_1_2_into_projectives`. Its status is
`actual_shifted_modules_saved`, field Q, engine qpa-rust0.1.0.
The standalone replay is `check_liu_shen_higher_serre.py --build-only`;
the matching actual modules are in archive member `higher_serre_modules.json`.
This constructing-agent input is used without an independent audit.

## 2. Actual evaluation cones

For a bounded projective complex T representing an exceptional object
and a bounded projective complex X, form the finite vector-space complex

```text
H=Hom_A^bullet(T,X),
H^q=direct_sum_n Hom_A(T^n,X^(n+q)),
d_H(f)=d_X f - (-1)^q f d_T.
```

There is an actual chain map

```text
ev: H tensor_k T -> X,       ev(f tensor t)=f(t).
```

It is a chain map by the displayed Hom differential. Its cone computes
the left mutation L_T(X). With the explicit convention

```text
Cone(ev)^n = X^n direct_sum (H tensor T)^(n+1),
d(x,y) = (d_X x + ev(y), -d_(H tensor T)y),
```

all signs and all connecting blocks are specified. In particular the
entire construction can be made canonically with the unreduced complex H
at each stage, starting from each P_i and using T_G, then T_F, then T_E.
This already gives a finite model defined solely by the seed matrices,
the ordinary path multiplication, tensor products and the stated blocks.
No comparison map between unrelated resolutions is needed.

For the smaller five-term model, replace H by its cohomology vector
space together with actual chosen cycle representatives. More precisely,
choose a cycle map

```text
i: H^*(H) -> H
```

which induces the identity on cohomology, and use
`ev (i tensor Id_T)` in the cone. This represents the same evaluation
map in the derived category because i is a quasi-isomorphism.

There is a fully finite rational prescription for this choice. Order
the seed summands as in their matrix files and each later cone with its
X block first. Use the QPA ordered bases for each module Hom space.
In each degree take the ordered rational reduced-row-echelon basis of
boundaries, and extend it to the cycle space using its ordered
reduced-row-echelon basis. The newly added cycle vectors represent the
ordered cohomology basis and define i. This rule leaves no arbitrary
derived lift in the recipe. If implemented, module Hom spaces and maps
are obtained through QPA; the remaining coefficient-complex operations
are finite rational linear algebra.

The choices are made separately for each of the three starting P_i.
Their sum therefore retains the three strict summand idempotents. The
reduced choices need not define a strict functor on every ambient map;
that is unnecessary for the endomorphism dg algebra of these three
actual complexes.

Crucially, the evaluation blocks are the cycle maps just described. One
must not replace them by zero merely because some intermediate induced
map on vector-space cohomology vanishes. Doing so discards the extension
data that the construction is meant to retain.

## 3. The three coefficient complexes

For each i put

```text
X_(0,i)=P_i,
X_(1,i)=L_G(P_i),
X_(2,i)=L_F(X_(1,i)),
K_i=X_(3,i)=L_E(X_(2,i)).
```

Here all mutations mean the actual evaluation cones of section2 using
the fixed projective representatives T_E,T_F,T_G. The cohomology vector
spaces used at the three stages are exactly

```text
RHom(G,P_i) = k[-2]^(g_i),

RHom(F,X_(1,i))
  = k[-2]^(f_i) direct_sum k[-3]^(7 g_i),

RHom(E,X_(2,i))
  = k[-2]^(e_i)
    direct_sum k[-3]^(5 f_i+31 g_i)
    direct_sum k[-4]^(35 g_i).                    (1)
```

The equalities in(1) are isomorphisms of vector-space complexes, used
only for their cohomology dimensions. The maps back to the actual Hom
complexes remain the cycle maps in section2.

Here is the degree argument establishing(1). Apply RHom(F,-) to
the first mutation triangle. The two terms before RHom(F,X_(1,i))
are concentrated in degrees4 and2, respectively, so their degree-zero
map is zero in D(k). Its cone has dimensions f_i in degree2 and7g_i
in degree3. Likewise RHom(E,X_(1,i)) has dimensions e_i in degree2
and31g_i in degree3. Applying RHom(E,-) to the second mutation triangle,
the preceding coefficient term has dimensions5f_i in degree4 and35g_i
in degree5. Its map to the degrees2,3 term is again zero in D(k).
Its cone gives exactly the third line of(1).

This computation uses the source forward Ext table and the nine stated
Ext-into-projective inputs. It does not assert that the resulting
mutation objects split, or that their dg endomorphism algebra is formal.

## 4. Explicit terms and dimension

The five terms of K_i, before cancellation of any projective isomorphism
blocks, are the following. All unspecified differentials are supplied by
the actual cone recipe, not by these multiplicity formulas alone.

```text
degree -1:
  P3^(g_i+3 f_i+12 e_i)

degree 0:
  P_i
  direct_sum P2^(2 g_i+3 f_i+10 e_i)
  direct_sum P3^(60 f_i+393 g_i)

degree 1:
  P1^(g_i+f_i+3 e_i)
  direct_sum P2^(50 f_i+331 g_i)
  direct_sum P3^(420 g_i)

degree 2:
  P1^(15 f_i+100 g_i)
  direct_sum P2^(350 g_i)

degree 3:
  P1^(105 g_i).
```

For example the first stage adds g_i copies of T_G[-1]. The second
adds f_i copies of T_F[-1] and7g_i copies of T_F[-2]. The final stage
adds e_i copies of T_E[-1], (5f_i+31g_i) copies of T_E[-2], and35g_i
copies of T_E[-3]. This proves the listed terms, including their shifts.

Summing e_i,f_i,g_i gives181,43,10. Thus K has terms

| Degree | Projective term |
| --- | --- |
| -1 | P3^2311 |
| 0 | A direct_sum P2^1959 direct_sum P3^6510 |
| 1 | P1^596 direct_sum P2^5460 direct_sum P3^4200 |
| 2 | P1^1645 direct_sum P2^3500 |
| 3 | P1^1050 |

The total projective multiplicities, summed without signs, are
3292,10920,13022. Therefore the total vector-space dimension is

```text
18*3292 + 6*10920 + 13022 = 137798.
```

Equivalently, the three complexes have total dimensions85464,40194,
12140. The alternating multiplicity of each P_i in K is zero, as is
required for an object of the phantom. This numerical check is not the
proof that the construction lies in the phantom; that proof follows.

## 5. Projection and generation

For an exceptional Z, the evaluation triangle defining L_Z(X) makes
RHom(Z,L_Z(X)) zero. Starting with the last exceptional object G,
then F, then E, preserves the orthogonality already achieved: the
backward groups RHom(G,F), RHom(G,E), RHom(F,E) all vanish.
Hence L_E L_F L_G takes values in B^perp, where B=thick(E,F,G).

For Y in B^perp, applying RHom(-,Y) to each evaluation triangle gives

```text
RHom(L_E L_F L_G(X),Y) = RHom(X,Y).
```

Thus the actual composite is the left projection j l. Since A generates
Perf(A), and l is an exact essentially surjective projection to P,
l(A) generates P. In particular K is nonzero. This also proves that
the complete endomorphism dg algebra C is smooth and proper: it is a
dg model of the inherited smooth proper admissible phantom.

Similarly r(A) generates P because r is another exact essentially
surjective projection. This proves the claimed Morita equivalence with
the earlier right-projection model, without identifying l and r.

## 6. The finite dg presentation and its coupling interface

The three complexes K_i and the formulas below constitute a finite
three-object dg-category presentation. Its morphism complex from K_i
to K_j has degree q part

```text
direct_sum_n Hom_A(K_i^n,K_j^(n+q)).
```

For projective summands one uses
`Hom_A(Ae_s,Ae_t)=e_s A e_t`. Thus each entry is a vector of paths in
the explicitly given25-dimensional algebra. Multiplication is ordinary
composition, using the seven rational path relations. The differential
is the commutator with the five-term differentials from section2.
This determines all chain-level structure constants by a finite matrix
recipe. In particular it determines all off-diagonal complexes and
their products, not just the three diagonal derived endomorphism rings.

If p_i denotes the strict projection onto K_i, then for any cycle
u in p_j C p_i the finite matrix model gives the corresponding closed
map between the representable modules. Such maps can be assembled in
matrices and cones of perfect C-bimodules involving several p_i.
The whole diagonal C and its composition maps are available as well.
These are concrete inputs for non-rank-one inner functors and their
actual adjoints; this note does not claim that a particular such kernel
already satisfies an eventual counit or violates symmetry.

No restriction on the signs of End cohomology is inferred from its
chain-degree range. The differential and mixed chain degrees are part
of the model and must be retained in later constructions.

## 7. Seed matrix computation and replay scope

The standalone program and durable local output are:

```text
experiments/gorenstein-symmetry-counterexample/check_liu_shen_phantom_seed_maps.py
data/gorenstein-symmetry-counterexample/liu_shen_phantom_seed_maps.json
```

The program embeds its algebra and module input and does not import
another experiment. Its transcription has the cotilting strand's
provenance. From the repository root, run

```bash
uv run python experiments/gorenstein-symmetry-counterexample/check_liu_shen_phantom_seed_maps.py
```

The [computation manifest](../../../results/gorenstein-symmetry-counterexample/liu-shen-phantom-seed-maps.md)
records the output hash and exact checked scope.

The QPA preflight passed. Engine: qpa-rust0.1.0; field: Q. Data uses
QPA right-row matrices over the opposite of the paper's left algebra;
transpose the matrices for the paper-left column convention. Every
sparse entry is an exact numerator/denominator pair. The output gives
the algebra relations, E/F/G input matrices, the three indecomposable
projectives and injectives, the minimal projective terms and differential
matrices, the augmentations, and the Nakayama images of the two maps.

The run checked dim(A)=25, the stated resolution term dimension vectors,
zero projective term in resolution degree3, and both products of adjacent
maps equal to zero before and after Nakayama. It also checked that the
two independently accessed copies of the middle Nakayama term have the
same serialized matrices. This is finite seed construction and normal
internal consistency, not an independent proof audit.

Input hash, for JSON of the relation/module records with sorted keys:

```text
7eb94ccf1bd1df1d5693d42726778ba82b334066c1cb9f36acb7c2a7e91a7a9a
```

The output is34943 bytes. There was no allocation of the full complex K
or End(K). The five-term size and generation statements are the agent
argument in sections2--5, using the inherited exact Ext table. They are
separate from the finite verification scope of this seed program.

## Canonical implications

Claim29 may use this finite three-idempotent dg model in place of the
abstract right-projection model, through their derived Morita equivalence.
The construction exposes the full phantom's actual mixed-degree differential
and multiplication. It supplies neither a finite reset nor a GSC refutation.
